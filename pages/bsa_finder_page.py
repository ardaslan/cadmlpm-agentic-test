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
  artifacts/discovery/CADM-LPM-2826-discovery.json (MapLibre GL raster-tile
  map, tiles from tile.openstreetmap.org). "Zoom in"/"Zoom out" are real
  <button aria-label="Zoom in"/"Zoom out"> elements from MapLibre's default
  NavigationControl. There is no DOM/UI element or exposed JS map instance
  that reports the numeric zoom level directly; the only reliable signal
  found is the "z" path segment of tile.openstreetmap.org/{z}/{x}/{y}.png
  requests, so zoom-level assertions must watch that network traffic (see
  wait_for_tile_zoom_level below), not the DOM.
"""
import re

from playwright.sync_api import Page, expect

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


class BsaFinderPage:
    def __init__(self, page: Page):
        self.page = page

    # ---- Navigation ----------------------------------------------------

    def navigate_from_home(self) -> dict:
        """Navigate Home -> Dashboards -> BSA Finder and return the parsed
        JSON body of the initial POST /internal/search/opensearch response
        that populates the results grid and map, so callers can assert on
        the initial (unfiltered) result set deterministically."""
        page = self.page

        modal = page.locator(".euiModal")
        try:
            modal.wait_for(state="visible", timeout=10000)
            modal.get_by_role("button", name="Dismiss").click()
            modal.wait_for(state="hidden", timeout=10000)
        except Exception:
            pass
        # The "new look & feel" modal's mount can lag behind
        # networkidle by a few seconds under load; if the first wait
        # above missed it, give it one more chance before giving up.
        if modal.count() > 0 and modal.first.is_visible():
            try:
                modal.get_by_role("button", name="Dismiss").click(timeout=5000)
                modal.wait_for(state="hidden", timeout=10000)
            except Exception:
                pass

        menu_button = page.locator("[data-test-subj='toggleNavButton']")
        if menu_button.count() > 0:
            try:
                menu_button.first.click(timeout=5000)
            except Exception:
                pass

        dashboards_link = page.get_by_role("link", name="Dashboards", exact=True)
        expect(dashboards_link.first).to_be_visible(timeout=15000)
        dashboards_link.first.click()
        page.wait_for_load_state("networkidle", timeout=30000)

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

    # ---- Network-backed validation --------------------------------------

    def wait_for_search_response(self, action):
        """Trigger `action` (a no-arg callable) and capture the resulting
        POST /internal/search/opensearch response as parsed JSON.

        This is the deterministic wait for "results updated after applying
        filters" (no time.sleep / wait_for_timeout), and is also the
        strongest available source to validate that filtered records match
        the applied criteria and that their coordinates reached the map,
        since the map itself is a WebGL canvas with no DOM markers.
        """
        with self.page.expect_response(
            lambda resp: SEARCH_RESPONSE_URL_SUBSTRING in resp.url and resp.status < 400,
            timeout=30000,
        ) as response_info:
            action()
        response = response_info.value
        return response.json()

    @staticmethod
    def extract_hits(search_response_json: dict) -> list:
        return search_response_json["rawResponse"]["hits"]["hits"]

    @staticmethod
    def extract_total(search_response_json: dict) -> int:
        total = search_response_json["rawResponse"]["hits"]["total"]
        # OpenSearch may return either a bare int or {"value": N, ...}
        # depending on track_total_hits settings; handle both.
        return total["value"] if isinstance(total, dict) else total
