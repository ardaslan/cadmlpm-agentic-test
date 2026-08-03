"""Page object for the "Detailed Map View" dashboard (saved-object id
a65deab0-cc8a-11ee-b442-8f3e8755134d) and the two real source dashboards
that expose a "Detailed Map" drill-through button (Position Finder, Ad hoc
Accuracy Analysis).

Locators/behavior here are sourced from
artifacts/discovery/CADM-LPM-2776-discovery.json. Key facts baked in below
(do not hand-guess around them without re-running discovery):

- The test case's third named source dashboard, "Accuracy Analysis -
  Detailed Analysis", does not exist under that title or any close variant
  in this environment. No navigation method for it is provided here --
  test-writer-agent must not fabricate one.
- The real target dashboard title is "Detailed Map View" (no trailing
  "Dashboard"). Discovery could only reach/inspect it directly via its
  saved-object id, because the real "Detailed Map" button on both existing
  source dashboards stayed DISABLED in every configuration tried (no
  record sampled had populated ground-truth GTLat/GTLon coordinates).
- The map is MapLibre GL with tile.openstreetmap.org raster tiles, same
  family of controls as BSA Finder (CADM-LPM-2827): "Zoom in"/"Zoom out"
  buttons from MapLibre's default NavigationControl, no DOM/JS-exposed
  numeric zoom readout, so zoom level must be observed via the "z" path
  segment of tile.openstreetmap.org/{z}/{x}/{y}.png requests (same
  technique as pages/bsa_finder_page.py's click_zoom_in_until_level /
  click_zoom_out). That tracking logic is duplicated here (rather than
  factored into BasePage) to avoid touching pages/bsa_finder_page.py and
  risking a regression in the already-passing CADM-LPM-2827/2825 tests;
  it is a reasonable future refactor if a third map page needs it too.
- Unlike BSA Finder, this dashboard's map DOES render a real black
  county/state boundary polygon, a "Legend" panel, and Cells/Macro Cells/
  etc. layer-toggle checkboxes when opened with its own default State:TX /
  County:Austin filters. No discrete network response carrying boundary
  geometry was found, so boundary presence must be validated via these
  real DOM elements, not via network response or pixel comparison.
"""
import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage

DETAILED_MAP_BUTTON_NAME = "Detailed Map"
TILE_ZOOM_RE = re.compile(r"tile\.openstreetmap\.org/(\d+)/(\d+)/(\d+)\.png")


class DetailedMapViewPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    # ---- Navigation ------------------------------------------------------

    def navigate_directly_to_dashboard(self, base_url: str, dashboard_id: str) -> None:
        """Open the Detailed Map View dashboard directly via its
        saved-object id. This is the honest fallback discovery used
        because the real row-selection drill-through button could not be
        enabled with any data available in this environment -- it is NOT
        the documented user navigation path from the test case, and any
        test using it must say so explicitly."""
        page = self.page
        url = f"{base_url.rstrip('/')}/app/dashboards#/view/{dashboard_id}"
        # Discovery flagged direct-navigation as flaky/intermittent in this
        # environment (net::ERR_ABORTED mid-navigation) -- retry once before
        # surfacing the error, per its explicit recommendation.
        last_error: Exception | None = None
        for attempt in range(3):
            try:
                page.goto(url)
                self.dismiss_new_look_modal()
                page.wait_for_selector("[data-test-subj='embeddablePanel']", timeout=30000)
                page.wait_for_load_state("networkidle", timeout=30000)
                return
            except Exception as exc:  # noqa: BLE001 -- deliberate bounded retry
                last_error = exc
        if last_error is not None:
            raise last_error

    def navigate_to_source_dashboard(self, base_url: str, source_dashboard_id: str) -> None:
        """Open a real source dashboard (Position Finder or Ad hoc
        Accuracy Analysis) directly by its saved-object id."""
        page = self.page
        url = f"{base_url.rstrip('/')}/app/dashboards#/view/{source_dashboard_id}"
        page.goto(url)
        self.dismiss_new_look_modal()
        page.wait_for_selector("[data-test-subj='embeddablePanel']", timeout=20000)
        page.wait_for_load_state("networkidle", timeout=30000)

    # ---- Detailed Map drill-through button (source dashboards) -----------

    def detailed_map_button(self):
        return self.page.get_by_role("button", name=DETAILED_MAP_BUTTON_NAME, exact=True)

    def is_detailed_map_button_present(self) -> bool:
        button = self.detailed_map_button()
        return button.count() > 0

    def is_detailed_map_button_enabled(self) -> bool:
        button = self.detailed_map_button()
        return button.count() > 0 and button.first.is_enabled()

    def select_row(self, row_index: int = 0) -> None:
        checkbox = self.page.get_by_role("checkbox", name=f"Select row {row_index}")
        expect(checkbox.first).to_be_visible(timeout=15000)
        checkbox.first.click()

    # ---- Target dashboard: filter pills / boundary / legend ---------------

    def state_filter_pill(self, state: str):
        return self.page.get_by_text(f"State: {state}")

    def county_filter_pill(self, county: str):
        return self.page.get_by_text(f"County: {county}")

    def legend_heading(self):
        return self.page.get_by_text("Legend", exact=True)

    def cells_checkbox(self):
        return self.page.get_by_text("Cells", exact=True)

    # ---- Call filter controls (CADM-LPM-2777) -----------------------------
    # Sourced from artifacts/discovery/CADM-LPM-2777-discovery.json's
    # "locators.detailed_map_view_dashboard" block.

    def cells_checkbox_input(self):
        """The real 'Cells' <input type=checkbox>, id=basicCheckboxId2
        (stable id observed across two separate discovery runs). Fallback
        by accessible role/name if the id ever changes.

        Note: this is a standard EUI checkbox -- the native <input> itself
        is visually hidden (position:absolute; left:-10000px) with a styled
        sibling <div class="euiCheckbox__square"> standing in for it and a
        <label for=...> carrying the visible click target. The input is
        real/interactable via the DOM and its checked state is what's
        assertable, but it must be toggled by clicking its associated
        <label> (see cells_checkbox_label below), not by clicking/checking
        the input directly -- Playwright's actionability check correctly
        refuses to click an element positioned off-screen."""
        locator = self.page.locator("#basicCheckboxId2")
        if locator.count() == 0:
            return self.page.get_by_role("checkbox", name=re.compile("^Cells$"))
        return locator

    def cells_checkbox_label(self):
        """The visible, clickable <label for="basicCheckboxId2"> that
        actually toggles the 'Cells' checkbox (see cells_checkbox_input)."""
        return self.page.locator('label[for="basicCheckboxId2"]')

    def horizontal_error_distances_checkbox(self):
        """The gating checkbox (real app typo 'Disatances' preserved
        exactly as discovery recorded it) that enables the dependent
        'Horizontal Error Distance' select below. Same visually-hidden EUI
        checkbox pattern as cells_checkbox_input -- toggle via
        horizontal_error_distances_checkbox_label, not this input
        directly."""
        return self.page.locator("#toggleHorizontalErrorDisatances")

    def horizontal_error_distances_checkbox_label(self):
        """The visible, clickable <label for="toggleHorizontalErrorDisatances">
        that actually toggles the 'Horizontal Error Distances' checkbox."""
        return self.page.locator('label[for="toggleHorizontalErrorDisatances"]')

    def horizontal_error_distance_select(self):
        """The 'Horizontal Error Distance' <select>. Its own id/data-test-subj
        is a per-render-generated value with no stable id, per discovery --
        located structurally by its distinctive '> 50m' option text
        instead."""
        return self.page.locator("select").filter(
            has=self.page.locator("option", has_text="> 50m")
        )

    def legend_cell_points_label(self):
        """STATIC Legend text label 'Cell Points' -- not an interactive
        control. See discovery's 'critical_finding_re_test_case_criteria'
        for 'Cell Points'."""
        return self.page.get_by_text("Cell Points", exact=True)

    def reference_date_input(self):
        return self.page.locator(
            'input[aria-label="Press the down key to open a popover containing a calendar."]'
        )

    def open_reference_date_calendar(self) -> None:
        input_locator = self.reference_date_input()
        expect(input_locator.first).to_be_visible(timeout=15000)
        input_locator.first.click()

    def reference_date_calendar_day_cells(self):
        return self.page.locator(".react-datepicker__day")

    def reference_date_calendar_month_header(self):
        return self.page.locator(".react-datepicker__current-month")

    def set_horizontal_error_distance(self, option_label: str) -> dict:
        """Selects `option_label` in the 'Horizontal Error Distance' select
        and captures the resulting POST /api/cadm-lpm/getViewCalls (200)
        response body -- the strongest deterministic wait/validation signal
        discovery found for this control."""
        select = self.horizontal_error_distance_select()

        def action():
            select.first.select_option(label=option_label)

        return self.wait_for_response("getViewCalls", action)

    def map_panel(self):
        return self.page.locator("[data-test-subj='embeddablePanel']").filter(
            has=self.page.locator("canvas")
        )

    def map_canvas(self):
        return self.page.locator(".maplibregl-map canvas, .mapboxgl-map canvas").first

    def is_map_visible(self) -> bool:
        canvas = self.map_canvas()
        return canvas.count() > 0 and canvas.is_visible()

    # ---- Zoom (same tile-request-parsing technique as BsaFinderPage) -----

    def zoom_in_button(self):
        return self.page.get_by_role("button", name="Zoom in")

    def zoom_out_button(self):
        return self.page.get_by_role("button", name="Zoom out")

    def click_zoom_in_until_level(self, target_level: int, max_clicks: int = 25) -> list[int]:
        """Clicks "Zoom in" up to `max_clicks` times, watching the real
        tile.openstreetmap.org/{z}/{x}/{y}.png requests to know the real
        zoom level reached (no DOM zoom-level indicator exists -- see
        module docstring). Returns every distinct zoom level observed, in
        order seen. Raises AssertionError if `target_level` was never
        reached."""
        page = self.page
        seen_levels: list[int] = []

        def on_request(req):
            match = TILE_ZOOM_RE.search(req.url)
            if match:
                level = int(match.group(1))
                if level not in seen_levels:
                    seen_levels.append(level)

        page.on("request", on_request)
        try:
            zoom_in = self.zoom_in_button()
            for _ in range(max_clicks):
                if max(seen_levels, default=0) >= target_level:
                    break
                if zoom_in.first.is_disabled():
                    break
                zoom_in.first.click(timeout=2000)
                page.wait_for_load_state("networkidle", timeout=5000)
        finally:
            page.remove_listener("request", on_request)

        assert seen_levels and max(seen_levels) >= target_level, (
            f"Map never reached zoom level {target_level}; observed levels: {seen_levels}. "
            "The zoom-in control may have hit its max (becomes disabled) before reaching this level."
        )
        return seen_levels

    def click_zoom_out(self, times: int = 4) -> list[int]:
        """Clicks "Zoom out" `times` times, returning every distinct tile
        zoom level observed while doing so."""
        page = self.page
        seen_levels: list[int] = []

        def on_request(req):
            match = TILE_ZOOM_RE.search(req.url)
            if match:
                level = int(match.group(1))
                if level not in seen_levels:
                    seen_levels.append(level)

        page.on("request", on_request)
        try:
            zoom_out = self.zoom_out_button()
            for _ in range(times):
                if zoom_out.first.is_disabled():
                    break
                zoom_out.first.click()
            page.wait_for_load_state("networkidle", timeout=5000)
        finally:
            page.remove_listener("request", on_request)
        return seen_levels
