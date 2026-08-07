"""Page object for the BSA Finder dashboard's Custom Criteria filter panel.

Locators and interaction patterns here are sourced from
artifacts/CADM-LPM-2825-discovery.json, produced by
scripts/discover_cadm_lpm_2825.py against the real application. Key facts
baked in below (do not hand-guess around them without re-running discovery):

- The Custom Criteria numeric fields (Antenna Latitude, Antenna Longitude,
  Antenna Range, TxPower) are EUI "dual range" controls: each renders two
  <input type="number" name="...-minValue"/"...-maxValue"> elements with no
  stable id or data-test-subj, scoped inside a .euiFormRow that also
  contains the field's visible label text.
- Network Band, Contains Repeaters, and PRS Bandwidth are plain <select>
  elements inside their own .euiFormRow, addressable via get_by_label.
- Results are rendered in an EuiDataGrid (data-test-subj="dataGridWrapper")
  that is virtualized -- only currently-scrolled-into-view rows exist in the
  DOM, so row counts must come from the "<N> items" text and/or the network
  response, not from counting ARIA rows.
- The map is Mapbox GL (WebGL canvas) with no DOM marker elements, so
  matching filtered records to map content must go through the underlying
  POST /internal/search/opensearch network response (see
  wait_for_search_response below) rather than DOM/canvas inspection.
- Map zoom/pan controls are sourced from
  artifacts/discovery/CADM-LPM-2827-discovery.json (MapLibre GL raster-tile
  map, tiles from tile.openstreetmap.org). "Zoom in"/"Zoom out" are real
  <button aria-label="Zoom in"/"Zoom out"> elements from MapLibre's default
  NavigationControl. There is no DOM/UI element or exposed JS map instance
  that reports the numeric zoom level directly; the only reliable signal
  found is the "z" path segment of tile.openstreetmap.org/{z}/{x}/{y}.png
  requests, so zoom-level assertions must watch that network traffic (see
  wait_for_tile_zoom_level below), not the DOM.
"""
import re
import time

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect

from pages.base_page import BasePage

SEARCH_RESPONSE_URL_SUBSTRING = "/internal/search/opensearch"

DUAL_RANGE_FIELDS = {
    "tx_power": "TxPower",
    "network_band": "Network Band",  # select, handled separately
    "antenna_latitude": "Antenna Latitude",
    "antenna_longitude": "Antenna Longitude",
    "antenna_range": "Antenna Range",
}

SELECT_FIELDS = {
    "network_band": "Network Band",
    "contains_repeaters": "Contains Repeaters",
    "prs_bandwidth": "PRS Bandwidth",
}


class BsaFinderPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    # ---- Navigation ----------------------------------------------------

    def navigate_from_home(self) -> dict:
        """Navigate Home -> Dashboards -> BSA Finder and return the parsed
        JSON body of the initial POST /internal/search/opensearch response
        that populates the results grid and map, so callers can assert on
        the initial (unfiltered) result set deterministically."""
        page = self.page

        self.open_dashboards_listing()

        bsa_link = page.get_by_role("link", name="BSA Finder", exact=False)
        expect(bsa_link.first).to_be_visible(timeout=15000)

        with page.expect_response(
            lambda resp: SEARCH_RESPONSE_URL_SUBSTRING in resp.url and resp.status < 400,
            timeout=30000,
        ) as response_info:
            bsa_link.first.click()
            page.wait_for_selector(
                "[data-test-subj='embeddablePanel']", timeout=20000
            )
        return response_info.value.json()

    # ---- Custom Criteria panel ------------------------------------------

    def custom_criteria_heading(self):
        return self.page.get_by_text("BSA Finder Custom Criteria", exact=False)

    def is_custom_criteria_visible(self) -> bool:
        heading = self.custom_criteria_heading()
        return heading.count() > 0 and heading.first.is_visible()

    def _form_row_for_label(self, label: str):
        return self.page.locator(".euiFormRow", has=self.page.get_by_text(label, exact=True))

    def set_dual_range(self, label: str, min_value: float, max_value: float):
        row = self._form_row_for_label(label)
        expect(row.first).to_be_visible(timeout=10000)
        min_input = row.first.locator("input[name$='minValue']")
        max_input = row.first.locator("input[name$='maxValue']")
        min_input.fill(str(min_value))
        min_input.blur()
        max_input.fill(str(max_value))
        max_input.blur()

    def select_option(self, label: str, value: str):
        row = self._form_row_for_label(label)
        expect(row.first).to_be_visible(timeout=10000)
        select = row.first.locator("select")
        select.select_option(value)

    def reset_custom_criteria_filters(self):
        panel = self.custom_criteria_heading().first.locator(
            "xpath=ancestor::*[contains(@class,'euiPanel')][1]"
        )
        panel.get_by_role("button", name="Reset Filters").click()

    # ---- Search Criteria panel (Technology / Area Criteria / Reset) -----

    def _panel_by_heading(self, heading_text: str):
        """Scope to the [data-test-subj='embeddablePanel'] whose
        dashboardPanelTitle matches `heading_text`, the same pattern
        documented/used throughout artifacts/discovery/CADM-LPM-2773-discovery.json
        to disambiguate the two "Technology" selects and two "Reset
        Filters" buttons that exist on this dashboard."""
        return self.page.locator("[data-test-subj='embeddablePanel']").filter(
            has=self.page.locator("[data-test-subj='dashboardPanelTitle']", has_text=heading_text)
        )

    def search_criteria_technology_select(self):
        """Search Criteria panel's Technology select (options: Select../5G/
        CDMA/LTE, default ''). Structural locator (no test-id) per
        discovery: first <select> in the Search Criteria panel."""
        return self._panel_by_heading("Search Criteria").locator("select").nth(0)

    def select_search_criteria_technology(self, value: str):
        self.search_criteria_technology_select().select_option(value)

    def get_search_criteria_technology_value(self) -> str:
        return self.search_criteria_technology_select().input_value()

    def area_criteria_category_select(self):
        """Search Criteria panel's Area Criteria category select (options:
        Select../FCC Compliance Area/Network Area/Decoded Market/KPI
        Region/BSA Region). Structural locator: second <select> in the
        Search Criteria panel."""
        return self._panel_by_heading("Search Criteria").locator("select").nth(1)

    def get_area_criteria_category_value(self) -> str:
        return self.area_criteria_category_select().input_value()

    def select_area_criteria_category(self, category: str):
        """Choosing a category alone does not trigger a search (confirmed
        by discovery); it only reveals the category-specific secondary
        value select(s)."""
        self.area_criteria_category_select().select_option(category)

    def area_criteria_value_select_for(self, category: str, value: str):
        """Return the secondary Area Criteria value <select> that is
        actually visible after choosing `category`, matched by containing
        `value` as one of its options. All secondary selects for all
        categories are simultaneously present in the DOM (CSS-shown/hidden
        per discovery's documented ambiguity), so callers must select only
        the one that is currently visible."""
        panel = self._panel_by_heading("Search Criteria")
        candidates = panel.locator("select").filter(has=self.page.locator(f"option[value='{value}']"))
        visible = candidates.locator("visible=true")
        return visible

    def select_area_criteria_value(self, category: str, value: str):
        """Select the category, wait for its secondary value select to
        become visible, then choose `value` in it. Selecting a concrete
        value is what actually triggers a new results search (confirmed
        by discovery)."""
        self.select_area_criteria_category(category)
        value_select = self.area_criteria_value_select_for(category, value)
        expect(value_select.first).to_be_visible(timeout=10000)
        value_select.first.select_option(value)

    def fill_area_criteria_input(self, placeholder: str, value: str):
        """Fill a visible bare <input> revealed inside the Search Criteria
        panel after an Area Criteria category is selected (e.g. Network
        Area's 'MCC' or Decoded Market's 'MarketId') -- these fields have
        no stable id/name/aria-label, only a placeholder, and no
        enumerable option list (confirmed live by discovery). Never
        invents a value; callers must pass a real, already-observed one.
        Confirmed live: fill() + blur() triggers a new
        /internal/search/opensearch request."""
        panel = self._panel_by_heading("Search Criteria")
        field = panel.locator(f"input[placeholder='{placeholder}']").locator("visible=true")
        expect(field.first).to_be_visible(timeout=10000)
        field.first.fill(value)
        field.first.blur()

    def get_search_criteria_state_value(self) -> str:
        """The Search Criteria panel's 'State' select value, reachable via
        Area Criteria='Decoded Market' (or 'FCC Compliance Area'). Used to
        confirm map clicks and this select are two separate, unlinked
        mechanisms (per discovery)."""
        row = self._panel_by_heading("Search Criteria").locator(".euiFormRow", has=self.page.get_by_text("State", exact=True))
        select = row.first.locator("select")
        if select.count() == 0:
            return ""
        return select.first.input_value()

    def select_decoded_market_state(self, state_option_text: str):
        """Select Area Criteria='FCC Compliance Area', then choose
        `state_option_text` (e.g. 'Michigan (MI)') in the State select that
        this reveals. Per discovery, choosing the category alone does not
        trigger a search; choosing the State value does.

        Note: CADM-LPM-2774-discovery.json's prose said the State/County
        select pair is reachable via 'Decoded Market' (or 'FCC Compliance
        Area'). Live verification during test execution found the State/
        County pair is actually revealed only by 'FCC Compliance Area' --
        'Decoded Market' instead reveals unrelated Market Id/LRAMarket
        Id/Cell Id/Sector Id number fields, no State/County select. This
        method name is kept for continuity with the test module/test data
        that reference "decoded market" as the scenario label, but it now
        selects the category that was empirically confirmed, live, to
        actually contain the State select."""
        self.select_area_criteria_category("FCC Compliance Area")
        panel = self._panel_by_heading("Search Criteria")
        state_select = panel.locator("select").filter(
            has=self.page.locator("option", has_text=state_option_text)
        ).locator("visible=true")
        expect(state_select.first).to_be_visible(timeout=10000)
        state_select.first.select_option(label=state_option_text)

    def get_decoded_market_county_options(self) -> list[str]:
        """After a State has been chosen via select_decoded_market_state,
        returns the live option texts of the County select that appears
        (populated dynamically only after a State is chosen, per
        discovery/test data -- not enumerated ahead of time)."""
        panel = self._panel_by_heading("Search Criteria")
        county_row = panel.locator(".euiFormRow", has=self.page.get_by_text("County", exact=True))
        select = county_row.first.locator("select").locator("visible=true")
        expect(select.first).to_be_visible(timeout=10000)
        return select.first.locator("option").all_inner_texts()

    def select_decoded_market_county(self, county_option_text: str):
        panel = self._panel_by_heading("Search Criteria")
        county_row = panel.locator(".euiFormRow", has=self.page.get_by_text("County", exact=True))
        select = county_row.first.locator("select").locator("visible=true")
        expect(select.first).to_be_visible(timeout=10000)
        select.first.select_option(label=county_option_text)

    def reset_search_criteria_filters(self):
        """The Search-Criteria-scoped Reset Filters button (distinct from
        the BSA Finder Custom Criteria panel's own Reset Filters button;
        discovery confirmed exactly 2 such buttons exist on the dashboard,
        disambiguated here by panel heading)."""
        self._panel_by_heading("Search Criteria").get_by_role("button", name="Reset Filters").click()

    # ---- Report Generation panel ----------------------------------------

    def report_generation_technology_select(self):
        """Report Generation panel's Technology select (html id='technology',
        options: LTE/5G/LTE_5G, default 'LTE'). This is a distinct control
        from the Search Criteria panel's Technology select -- see
        discovery's ambiguities/test_case_mapping notes."""
        return self._panel_by_heading("Report Generation").locator("select#technology")

    def select_report_generation_technology(self, value: str):
        """Selects by visible option TEXT (label), not by an assumed
        <option value=...> attribute. Discovery confirmed at least one
        select on this dashboard (Area Criteria's State select) has an
        option value attribute that differs from its visible label, so
        this select must not assume the two are the same. For 'LTE' and
        '5G', label and value are identical strings, so this is
        behaviorally unchanged from before for all existing callers."""
        self.report_generation_technology_select().select_option(label=value)

    def get_report_generation_technology_value(self) -> str:
        return self.report_generation_technology_select().input_value()

    def report_name_input(self):
        return self._panel_by_heading("Report Generation").locator("input[type='text']")

    def fill_report_name(self, name: str):
        self.report_name_input().fill(name)

    def generate_report_button(self):
        return self._panel_by_heading("Report Generation").get_by_role("button", name="Generate Report")

    def click_generate_report_and_wait_for_response(self) -> tuple[dict, dict | None]:
        """Clicks Generate Report and captures the deterministic POST
        /api/cadm-lpm/generate-audit-report request payload and response
        body (both parsed JSON; request payload is None if it wasn't valid
        JSON). Discovery confirmed this POST (200, {reportName, reportId})
        is the strongest deterministic signal available -- the follow-up
        completion-polling endpoint (.../archive-reports/{reportId}/exists)
        stayed pending (202) for 60s across two live discovery attempts, so
        we do not wait for report completion here."""
        with self.page.expect_response(
            lambda resp: "/api/cadm-lpm/generate-audit-report" in resp.url and resp.status < 400,
            timeout=30000,
        ) as response_info:
            self.generate_report_button().click()
        response = response_info.value
        request_payload = response.request.post_data_json
        return response.json(), request_payload

    # ---- Reference Date --------------------------------------------------

    def reference_date_input(self):
        return self.page.locator(
            ".euiDatePicker input, input[placeholder*='DD/']"
        ).first

    def get_reference_date_value(self) -> str:
        return self.reference_date_input().input_value()

    # ---- Results grid ------------------------------------------------

    def results_grid(self):
        return self.page.locator("[data-test-subj='dataGridWrapper']")

    def get_item_count_text(self) -> str:
        locator = self.page.get_by_text(re.compile(r"^\d+\s*items?$", re.IGNORECASE))
        return locator.first.inner_text()

    def get_item_count(self) -> int:
        text = self.get_item_count_text()
        match = re.search(r"\d+", text)
        return int(match.group()) if match else 0

    # ---- Map -----------------------------------------------------------

    def map_canvas(self):
        return self.page.locator(".mapboxgl-map canvas").first

    def is_map_visible(self) -> bool:
        canvas = self.map_canvas()
        return canvas.count() > 0 and canvas.is_visible()

    def zoom_in_button(self):
        return self.page.get_by_role("button", name="Zoom in")

    def zoom_out_button(self):
        return self.page.get_by_role("button", name="Zoom out")

    def scale_control_text(self) -> str:
        return self.page.locator(".maplibregl-ctrl-scale").first.inner_text()

    TILE_ZOOM_RE = re.compile(r"tile\.openstreetmap\.org/(\d+)/(\d+)/(\d+)\.png")

    def click_zoom_in_until_level(self, target_level: int, max_clicks: int = 25) -> list[int]:
        """Clicks "Zoom in" up to `max_clicks` times (stopping early if the
        control becomes disabled at the map's real max zoom), watching the
        actual tile requests to know the real zoom level reached -- there
        is no DOM zoom-level indicator to read instead (see module
        docstring). Returns every distinct zoom level observed, in order
        seen. Raises AssertionError if `target_level` was never reached."""
        page = self.page
        seen_levels: list[int] = []

        def on_request(req):
            match = self.TILE_ZOOM_RE.search(req.url)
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
            match = self.TILE_ZOOM_RE.search(req.url)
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

    def click_map_at_fraction(self, x_fraction: float, y_fraction: float) -> list[int]:
        """Clicks the map canvas at a fractional (0-1, 0-1) position and
        returns every distinct tile zoom level observed afterward -- used
        to check whether clicking navigates/zooms the map (e.g. a
        click-on-state interaction), without assuming it does."""
        page = self.page
        seen_levels: list[int] = []

        def on_request(req):
            match = self.TILE_ZOOM_RE.search(req.url)
            if match:
                level = int(match.group(1))
                if level not in seen_levels:
                    seen_levels.append(level)

        page.on("request", on_request)
        try:
            box = self.map_canvas().bounding_box()
            page.mouse.click(box["x"] + box["width"] * x_fraction, box["y"] + box["height"] * y_fraction)
            page.wait_for_load_state("networkidle", timeout=5000)
        finally:
            page.remove_listener("request", on_request)
        return seen_levels

    def click_map_and_check_for_search_response(self, x_fraction: float, y_fraction: float, timeout: int = 3000) -> dict | None:
        """Clicks the map canvas at a fractional (0-1, 0-1) position and
        checks whether it fires a new POST /internal/search/opensearch
        request within `timeout` ms. Per discovery, this is NOT reliably
        reproducible (observed ~2-3 firings out of 5 attempts across
        different click positions, with no consistent correlation to
        position) -- MapLibre GL's click handling can incidentally trigger
        a small recenter/inertia 'moveend' event that the app listens to.
        Returns the parsed JSON response body if a search request fired
        within the timeout, else None (a non-firing click, which callers
        must treat as inconclusive, not a failure, on any single attempt)."""
        page = self.page
        box = self.map_canvas().bounding_box()
        try:
            with page.expect_response(
                lambda resp: SEARCH_RESPONSE_URL_SUBSTRING in resp.url and resp.status < 400,
                timeout=timeout,
            ) as response_info:
                page.mouse.click(box["x"] + box["width"] * x_fraction, box["y"] + box["height"] * y_fraction)
            return response_info.value.json()
        except Exception:
            return None

    # ---- Network-backed validation --------------------------------------

    def wait_for_search_response(self, action):
        """Trigger `action` (a no-arg callable) and capture the resulting
        POST /internal/search/opensearch response as parsed JSON.

        This is the deterministic wait for "results updated after applying
        filters" (no time.sleep / wait_for_timeout), and is also the
        strongest available source to validate that filtered records match
        the applied criteria and that their coordinates reached the map,
        since the map itself is a WebGL canvas with no DOM markers.

        `action` runs exactly once and is never re-run once a matching
        response has been captured. Re-running `action` after capture
        (e.g. on a subsequent response.json() body-read failure) is not
        safe in general: for a select-based `action` that already applied
        its intended value, re-running it re-selects the same value and
        does not reliably produce a new network request, which would turn
        a transient body-read failure into a guaranteed response timeout
        instead. Any body-read failure is raised as-is.
        """
        with self.page.expect_response(
            lambda resp: SEARCH_RESPONSE_URL_SUBSTRING in resp.url and resp.status < 400,
            timeout=30000,
        ) as response_info:
            action()
        response = response_info.value
        return response.json()

    def wait_for_search_event(self, action) -> None:
        """Trigger `action` (a no-arg callable) and wait only for a
        matching POST /internal/search/opensearch response *event* to
        occur -- pure event synchronization, no response body/JSON is
        read.

        Use this instead of `wait_for_search_response` when a caller only
        needs to know that the triggering UI action produced a completed
        search request (e.g. before asserting on the resulting form
        state), not the response payload itself. Because no body is read,
        this cannot fail on a transient response-body-eviction error, and
        `action` always runs exactly once with no internal retry.
        """
        with self.page.expect_response(
            lambda response: (
                SEARCH_RESPONSE_URL_SUBSTRING in response.url
                and response.status < 400
            ),
            timeout=30000,
        ):
            action()

    def wait_for_search_request_and_response(self, action):
        """Like wait_for_search_response, but also returns the triggering
        request's JSON payload (Playwright's own request.post_data_json)
        alongside the parsed response JSON, for assertions that need to
        verify the filter actually reached the backend correctly. Does
        not replace or modify wait_for_search_response -- existing
        callers of that method are unaffected.

        `action` runs exactly once. This waits for the *request* (not
        the response) that `action` triggers, then resolves that same
        Request object's associated Response via `request.response()` --
        Playwright correlates this to the exact network transaction the
        request belongs to, so an unrelated or already-in-flight response
        that happens to share the same URL substring can never be
        mismatched to it. If the response body cannot be read (e.g. a
        transient CDP "response body is not available" eviction), the
        failure is raised with the offending request's URL/status --
        `action` is never re-run, since re-running a UI action that
        already applied its intended value (e.g. reselecting an
        already-selected dropdown option) does not reliably produce a
        new network request.

        For an action that can cause the application to fire more than
        one search request in quick succession (e.g. changing Search
        Criteria Technology, which also changes the Technology-dependent
        Reference Date), the *first* request is not necessarily the one
        representing the application's settled final state -- use
        `wait_for_final_search_request_and_response` instead in that
        case. This method remains the right choice for actions -- such as
        Area Criteria selection -- that only ever trigger a single search
        request.
        """
        with self.page.expect_request(
            lambda request: (
                request.method == "POST"
                and SEARCH_RESPONSE_URL_SUBSTRING in request.url
            ),
            timeout=30000,
        ) as request_info:
            action()
        request = request_info.value
        response = request.response()
        if response is None:
            raise AssertionError(
                f"No response received for search request {request.url!r} "
                f"(method={request.method!r})"
            )
        if response.status >= 400:
            raise AssertionError(
                f"Search request to {request.url!r} failed with status {response.status}"
            )
        try:
            response_json = response.json()
        except Exception as exc:
            raise AssertionError(
                f"Could not read response body for search request {request.url!r} "
                f"(status={response.status}): {exc}"
            ) from exc
        return response_json, request.post_data_json

    @staticmethod
    def _search_query_filters(payload):
        try:
            return payload["params"]["body"]["query"]["bool"]["filter"]
        except (KeyError, TypeError):
            return []

    @classmethod
    def _search_technology_filter(cls, payload):
        for f in cls._search_query_filters(payload):
            if isinstance(f, dict) and "match_phrase" in f and "Technology" in f["match_phrase"]:
                return f["match_phrase"]["Technology"]
        return None

    @classmethod
    def _search_reference_date_range(cls, payload):
        for f in cls._search_query_filters(payload):
            if isinstance(f, dict) and "range" in f and "ReferenceDate" in f["range"]:
                return f["range"]["ReferenceDate"]
        return None

    @staticmethod
    def _iso_calendar_date(timestamp):
        """First 10 characters ('YYYY-MM-DD') of an ISO-ish timestamp
        string, or None if not a usable string."""
        if not timestamp or not isinstance(timestamp, str) or len(timestamp) < 10:
            return None
        return timestamp[:10]

    @staticmethod
    def _ui_date_to_iso_calendar_date(ui_date):
        """'MM/DD/YYYY' -> 'YYYY-MM-DD', or None if not parseable."""
        if not ui_date:
            return None
        parts = ui_date.strip().split("/")
        if len(parts) != 3:
            return None
        month, day, year = parts
        try:
            return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"
        except ValueError:
            return None

    def wait_for_final_search_request_and_response(
        self, action, technology, get_final_reference_date, timeout_ms=30000, quiet_period_ms=1000
    ):
        """Like wait_for_search_request_and_response, but for an `action`
        that can make the application fire more than one POST
        /internal/search/opensearch request in quick succession -- e.g.
        changing Search Criteria Technology, which also changes the
        Technology-dependent Reference Date: an immediate request still
        carries the previous Reference Date, followed shortly after by a
        corrected one once the application's own state has settled.

        `action` runs exactly once. Every matching request is buffered
        (payload captured immediately; response resolved and its body
        read as soon as each request is first seen, before anything else
        happens -- this SPA performs a same-document navigation shortly
        after some search requests complete, which evicts Chromium's
        buffered response body for any request whose body hasn't been
        read yet, so capturing eagerly on arrival minimizes that window).

        After `action`, this waits -- event-driven, never a fixed sleep
        -- for the request stream to go quiet: once at least one matching
        request has been seen, `quiet_period_ms` elapsing with no further
        matching request signals the stream has settled; every new
        matching request resets that quiet window. Before the first
        request is seen at all, the full remaining `timeout_ms` budget is
        used instead of the short quiet window, so a slow-to-arrive first
        request is not mistaken for "nothing coming." The overall wait
        (from the first matching request onward) is bounded by
        `timeout_ms` either way.

        Only after the stream is settled is `get_final_reference_date`
        (a no-arg callable, e.g. `self.get_reference_date_value`) called
        -- exactly once, never per-candidate -- to read the UI's settled
        Reference Date. This is deliberate: evaluating a matcher against
        the live UI once per candidate (an earlier version of this
        method's design) can accept a transient request if it happens to
        run before the UI has actually updated; reading the final date
        only after settling avoids that race entirely.

        Among buffered candidates, the LAST (arrival order) whose payload
        Technology equals `technology` and whose ReferenceDate.gte AND
        ReferenceDate.lte calendar dates both equal the settled final UI
        date (converted from 'MM/DD/YYYY' -- never a hardcoded date) is
        selected. If no candidate matches, an AssertionError names the
        Technology, the final UI date, and how many candidates were seen
        (payloads are not dumped). If the selected candidate's body could
        not be read, its own capture error is raised -- a later,
        unrelated candidate is never silently substituted for it.

        Returns (response_json, request_payload, final_ui_date).
        """
        deadline = time.monotonic() + timeout_ms / 1000
        candidates = []

        def on_request(request):
            if request.method == "POST" and SEARCH_RESPONSE_URL_SUBSTRING in request.url:
                candidates.append({"request": request, "payload": request.post_data_json})

        def is_search_request(request):
            return request.method == "POST" and SEARCH_RESPONSE_URL_SUBSTRING in request.url

        def capture(entry):
            request = entry["request"]
            try:
                response = request.response()
                if response is None:
                    entry["body_error"] = AssertionError(
                        f"No response received for search request {request.url!r} "
                        f"(method={request.method!r})"
                    )
                    return
                entry["status"] = response.status
                if response.status >= 400:
                    entry["body_error"] = AssertionError(
                        f"Search request to {request.url!r} failed with status {response.status}"
                    )
                    return
                entry["response_json"] = response.json()
            except Exception as exc:
                entry["body_error"] = AssertionError(
                    f"Could not read response body for search request {request.url!r} "
                    f"(status={entry.get('status')!r}): {exc}"
                )

        self.page.on("request", on_request)
        try:
            action()

            captured_count = 0
            while True:
                new_count = len(candidates)
                if new_count > captured_count:
                    for entry in candidates[captured_count:]:
                        capture(entry)
                    captured_count = new_count
                    continue

                if captured_count == 0:
                    remaining_ms = (deadline - time.monotonic()) * 1000
                else:
                    quiet_deadline = min(time.monotonic() + quiet_period_ms / 1000, deadline)
                    remaining_ms = (quiet_deadline - time.monotonic()) * 1000
                if remaining_ms <= 0:
                    break
                try:
                    self.page.wait_for_event(
                        "request", predicate=is_search_request, timeout=remaining_ms
                    )
                except PlaywrightTimeoutError:
                    break
        finally:
            self.page.remove_listener("request", on_request)

        final_ui_date = get_final_reference_date()
        final_iso_date = self._ui_date_to_iso_calendar_date(final_ui_date)

        selected = None
        for entry in candidates:
            payload = entry["payload"]
            if self._search_technology_filter(payload) != technology:
                continue
            date_range = self._search_reference_date_range(payload)
            if date_range is None:
                continue
            gte = self._iso_calendar_date(date_range.get("gte"))
            lte = self._iso_calendar_date(date_range.get("lte"))
            if gte == final_iso_date and lte == final_iso_date:
                selected = entry  # keep scanning -- last (arrival-order) match wins

        if selected is None:
            raise AssertionError(
                f"No search request matched Technology={technology!r} with settled "
                f"ReferenceDate={final_iso_date!r} (raw UI value {final_ui_date!r}) "
                f"among {len(candidates)} candidate(s)"
            )
        if selected.get("body_error") is not None:
            raise selected["body_error"]
        return selected["response_json"], selected["payload"], final_ui_date

    # ---- Reference Date calendar interaction -----------------------------

    def open_reference_date_calendar(self):
        """Click the Reference Date input to open its react-datepicker
        calendar popup. Returns the input locator."""
        date_input = self.reference_date_input()
        date_input.click()
        self.page.wait_for_selector(".react-datepicker", timeout=10000)
        return date_input

    def get_enabled_reference_date_days(self) -> list[str]:
        """Enabled (selectable) day numbers in the currently-shown
        calendar month. Assumes the calendar is already open (see
        open_reference_date_calendar)."""
        day_locator = self.page.locator(
            ".react-datepicker__day:not(.react-datepicker__day--disabled)"
            ":not(.react-datepicker__day--outside-month)"
        )
        return [t.strip() for t in day_locator.all_inner_texts() if t.strip()]

    def select_reference_date_day(self, day: str):
        """Click an enabled day cell (matched by its exact visible day
        number) in the currently-open calendar."""
        day_cell = self.page.locator(
            ".react-datepicker__day:not(.react-datepicker__day--disabled)"
            ":not(.react-datepicker__day--outside-month)",
            has_text=re.compile(rf"^{re.escape(day)}$"),
        ).first
        day_cell.click()

    def close_reference_date_calendar(self):
        self.page.keyboard.press("Escape")

    # ---- Report Generation: polling and download --------------------------

    def wait_for_report_ready(self, report_id: str, deadline_ms: int = 210_000) -> dict | None:
        """Polls the app's own GET /archive-reports/{report_id}/exists
        responses (fired on the app's own ~2s cadence) until one returns
        HTTP 200 (ready) or `deadline_ms` elapses. Never sleeps -- each
        iteration waits on the next real network response the app
        already produces on its own. Returns the ready response's parsed
        JSON body (or {} if the body wasn't valid JSON), or None if the
        report never reached 200 within the deadline."""
        deadline = time.monotonic() + deadline_ms / 1000
        while time.monotonic() < deadline:
            remaining_ms = int(max(1000, (deadline - time.monotonic()) * 1000))
            try:
                with self.page.expect_response(
                    lambda r: f"/api/cadm-lpm/archive-reports/{report_id}/exists" in r.url,
                    timeout=remaining_ms,
                ) as response_info:
                    pass  # the app's own JS re-fires this poll on its own cadence
                response = response_info.value
                if response.status == 200:
                    try:
                        return response.json()
                    except Exception:
                        return {}
            except PlaywrightTimeoutError:
                break
        return None

    def start_download_capture(self) -> list:
        """Arm a persistent download listener before report generation.

        Returns the list populated by the listener. The handler must be a
        regular Python function because Playwright may attach internal
        metadata to event handlers, which built-in bound methods such as
        list.append do not support.

        MUST be called BEFORE click_generate_report_and_wait_for_response,
        since discovery confirmed the report file can download
        automatically once ready, with no explicit button click required
        -- a listener armed only after the POST could miss it."""
        downloads: list = []

        def capture_download(download) -> None:
            downloads.append(download)

        self.page.on("download", capture_download)
        return downloads

    def wait_for_download(self, downloads: list, deadline_s: int = 60):
        """Waits (bounded, no fixed sleep -- paced by repeated short
        page.wait_for_load_state polls) for `downloads` (from
        start_download_capture) to receive an event. Returns the first
        Download captured, or None if none arrived within `deadline_s`."""
        deadline = time.monotonic() + deadline_s
        while not downloads and time.monotonic() < deadline:
            try:
                self.page.wait_for_load_state("networkidle", timeout=1000)
            except Exception:
                pass
        return downloads[0] if downloads else None

    def find_visible_download_control(self):
        """Returns a locator for a visible link/button whose accessible
        name mentions 'download' in the Report Generation area, or None
        if no such control is currently visible. Used as a fallback when
        no automatic download event occurred."""
        link = self.page.get_by_role("link", name=re.compile("download", re.IGNORECASE))
        if link.count() > 0 and link.first.is_visible():
            return link.first
        button = self.page.get_by_role("button", name=re.compile("download", re.IGNORECASE))
        if button.count() > 0 and button.first.is_visible():
            return button.first
        return None

    @staticmethod
    def extract_hits(search_response_json: dict) -> list:
        return search_response_json["rawResponse"]["hits"]["hits"]

    @staticmethod
    def extract_total(search_response_json: dict) -> int:
        total = search_response_json["rawResponse"]["hits"]["total"]
        # OpenSearch may return either a bare int or {"value": N, ...}
        # depending on track_total_hits settings; handle both.
        return total["value"] if isinstance(total, dict) else total
