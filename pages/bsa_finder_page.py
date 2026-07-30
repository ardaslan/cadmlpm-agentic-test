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
            modal.wait_for(state="visible", timeout=5000)
            modal.get_by_role("button", name="Dismiss").click()
            modal.wait_for(state="hidden", timeout=5000)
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
