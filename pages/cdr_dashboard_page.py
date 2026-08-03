"""Page object for the CDR Dashboard (OpenSearch Dashboards saved
dashboard, id=7b390f90-009c-11ef-94e0-01d58f96439c).

Locators and interaction patterns here are sourced from
artifacts/discovery/CADM-LPM-2775-discovery.json. Key facts baked in below
(do not hand-guess around them without re-running discovery):

- Navigation mechanics (Home -> dismiss "new look & feel" modal -> toggle
  nav -> click "Dashboards") are identical to BSA Finder's and are shared
  via BasePage.open_dashboards_listing(); only the final "click the CDR
  Dashboard tile" step is specific to this page object.
- The CDR Raw Table is an EuiDataGrid (virtualized, same pattern as BSA
  Finder's results grid) that is displayed by default -- the dashboard's
  default global time range ("Last 1 year") already yields 27 items with
  no filter action required.
- The "Selectable View" control is a REAL native <select id="basicSelect">
  with exactly two real options: "Main Columns" (default) and "Subset of
  Columns" -- NOT a button/popover column picker. Selecting "Subset of
  Columns" removes the "SourceFileAbsolutePath" header (5 data columns ->
  4); this is a pure client-side re-render with no accompanying network
  request.
- Row selection is via per-row checkboxes in the grid's leading selection
  column, aria-label="Select row N" (0-indexed), distinct from the
  aria-label="Select all rows" header checkbox. The Download button is
  disabled with 0 rows selected and becomes enabled immediately (no
  network round trip) after checking exactly one row.
- Clicking Download triggers a REAL browser file download, captured
  deterministically via page.expect_download(...), backed by a real
  POST /api/cadm-lpm/download-cdr request (body: {"ids": [...]}) that
  returns a zip file. The filename is dynamic: "cdrs-<epoch-millis>.zip".
- The time filter is the STANDARD OpenSearch Dashboards global "super date
  picker" (data-test-subj='superDatePickerShowDatesButton' /
  'superDatePickerToggleQuickMenuButton'), NOT a custom "Reference
  Date"-style single-date input like BSA Finder's. Confirmed quick-select
  ranges "Last 1 year" (default) and "Last 90 days" both yield the same
  27 non-zero items in this environment.
- GET /api/cadm-lpm/getTimeFilterRange is an UNRELATED app-level
  reporting-cycle endpoint (reportPeriods/commonlyUsedRanges) and must not
  be confused with, or used to validate, this dashboard's own time-range
  filtering of the CDR Raw Table.
"""
from __future__ import annotations

import re

from playwright.sync_api import Download, Page, expect

from pages.base_page import BasePage

SEARCH_RESPONSE_URL_SUBSTRING = "/internal/search/opensearch"
DOWNLOAD_RESPONSE_URL_SUBSTRING = "/api/cadm-lpm/download-cdr"


class CdrDashboardPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    # ---- Navigation ------------------------------------------------------

    def navigate_from_home(self) -> None:
        """Navigate Home -> Dashboards -> CDR Dashboard and wait for the
        'CDR Raw Table' panel to render (confirms the dashboard's panels
        have loaded)."""
        page = self.page
        self.open_dashboards_listing()

        page.wait_for_selector("text=CDR Dashboard", timeout=20000)
        cdr_link = page.get_by_role("link", name="CDR Dashboard", exact=True)
        expect(cdr_link.first).to_be_visible(timeout=15000)
        cdr_link.first.click()

        page.wait_for_selector("text=CDR Raw Table", timeout=20000)

        # The grid briefly renders "0 items" before the backing search
        # response resolves (observed live) -- wait deterministically for
        # the item-count label to report a real, non-zero count rather
        # than reading it immediately after the panel text appears.
        page.wait_for_function(
            """() => {
                const match = document.body.innerText.match(/(\\d+)\\s*items?(?!\\s*selected)/i);
                return match ? parseInt(match[1], 10) > 0 : false;
            }""",
            timeout=20000,
        )

    # ---- CDR Raw Table -----------------------------------------------------

    def results_grid(self):
        return self.page.locator("[data-test-subj='dataGridWrapper']")

    def get_item_count_text(self) -> str:
        """The grid's item-count label reads 'N items' with no row
        selected, but switches to 'X of N items selected' once any row
        checkbox is checked (per live observation) -- match either form so
        this keeps working regardless of row-selection state."""
        locator = self.page.get_by_text(
            re.compile(r"^(?:\d+\s*items?|\d+\s*of\s*\d+\s*items?\s*selected)$", re.IGNORECASE)
        )
        return locator.first.inner_text()

    def get_item_count(self) -> int:
        text = self.get_item_count_text()
        of_match = re.search(r"of\s*(\d+)", text, re.IGNORECASE)
        if of_match:
            return int(of_match.group(1))
        match = re.search(r"\d+", text)
        return int(match.group()) if match else 0

    def get_column_headers(self) -> list[str]:
        """Structural locator per discovery -- no stable data-test-subj was
        found per header cell. Returns non-empty header texts only (the
        first two headers are the row-selection checkbox column and the
        row-details expand column, which are unaffected by Selectable
        View and are filtered out here for a clean data-column list)."""
        headers = self.page.locator(".euiDataGridHeaderCell__content").all_inner_texts()
        return [h for h in headers if h.strip()]

    # ---- Selectable View ---------------------------------------------------

    def selectable_view_select(self):
        return self.page.locator("select").filter(
            has=self.page.locator("option", has_text="Main Columns")
        )

    def select_view(self, option_label: str):
        """Select the Selectable View option (e.g. 'Main Columns' or
        'Subset of Columns'). This is a pure client-side re-render per
        discovery -- callers should wait on the resulting column headers
        rather than a network response."""
        self.selectable_view_select().select_option(label=option_label)

    # ---- Row selection ------------------------------------------------------

    def row_checkbox(self, index: int = 0):
        return self.page.get_by_label(f"Select row {index}")

    def select_all_checkbox(self):
        return self.page.get_by_label("Select all rows")

    def check_row(self, index: int = 0):
        self.row_checkbox(index).check()

    # ---- Download -----------------------------------------------------------

    def download_button(self):
        return self.page.get_by_role("button", name=re.compile(r"^Download$", re.IGNORECASE))

    def is_download_button_disabled(self) -> bool:
        return self.download_button().is_disabled()

    def click_download_and_capture(self, timeout: int = 30000) -> Download:
        """Clicks Download and captures the real browser download
        deterministically. Backed by a real POST /api/cadm-lpm/download-cdr
        request per discovery."""
        page = self.page
        with page.expect_download(timeout=timeout) as download_info:
            self.download_button().click()
        return download_info.value

    # ---- Time filter --------------------------------------------------------

    def show_dates_button(self):
        return self.page.locator("[data-test-subj='superDatePickerShowDatesButton']")

    def get_current_time_range_text(self) -> str:
        return self.show_dates_button().inner_text()

    def open_quick_menu(self):
        self.page.locator("[data-test-subj='superDatePickerToggleQuickMenuButton']").click()

    def apply_quick_range(self, label: str):
        """Open the quick-select popover and choose a 'Commonly used'
        range by its exact visible label (e.g. 'Last 90 days')."""
        page = self.page
        self.open_quick_menu()
        option = page.get_by_text(label, exact=True)
        expect(option.first).to_be_visible(timeout=10000)
        option.first.click()

    # ---- Network-backed validation ------------------------------------------

    def wait_for_search_response(self, action) -> dict:
        return self.wait_for_response(SEARCH_RESPONSE_URL_SUBSTRING, action)

    @staticmethod
    def extract_total(search_response_json: dict) -> int:
        total = search_response_json["rawResponse"]["hits"]["total"]
        return total["value"] if isinstance(total, dict) else total
