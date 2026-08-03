"""CADM-LPM-2775: CDR Dashboard - Time - Download - Selectable View

Automation of the manual test case's documented steps against the CDR
Dashboard: default CDR Raw Table display, the "Selectable View" native
<select> switching visible columns between "Main Columns" and "Subset of
Columns", single-row selection enabling the Download button, a real
browser file download backed by POST /api/cadm-lpm/download-cdr, and the
global super date picker time-range filter.

Values asserted here (item counts, column header sets, filename pattern,
quick-select range labels) come only from
artifacts/discovery/CADM-LPM-2775-discovery.json and test_data/CADM-LPM-2775.json.

Test case ambiguities (reported, not silently resolved -- see the test
case's own "Known Ambiguities" section and discovery's "ambiguities"):
- The test case's step 8 literally says "Select one row"; the header
  "Select all rows" checkbox exists in the app but select-all behavior is
  out of scope here per the literal steps, and is not exercised.
- The expected download file format/filename were not specified by the
  test case; discovery resolved this empirically to a .zip file named
  "cdrs-<epoch-millis>.zip" -- asserted here only as a regex pattern
  since the timestamp is dynamic.
- Whether the download contains only selected rows or the full filtered
  table was resolved empirically by discovery for the single-row case:
  the download is scoped to only the selected row(s).
"""
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest
from playwright.sync_api import expect as pw_expect

from pages.cdr_dashboard_page import CdrDashboardPage

TEST_DATA_PATH = Path(__file__).resolve().parents[1] / "test_data" / "CADM-LPM-2775.json"
TEST_DATA = json.loads(TEST_DATA_PATH.read_text(encoding="utf-8"))
DATASETS = TEST_DATA["datasets"]

DOWNLOAD_FILENAME_RE = re.compile(TEST_DATA["download"]["expected_filename_regex"])


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2775")
@pytest.mark.parametrize("scenario_name", sorted(DATASETS.keys()))
def test_cdr_dashboard_time_download_selectable_view(logged_in_page, scenario_name):
    dataset = DATASETS[scenario_name]
    page = logged_in_page
    cdr = CdrDashboardPage(page)
    cdr.navigate_from_home()

    # Step 2 / Expected Result: CDR Raw Table displayed by default with
    # real, non-zero rows.
    default_count = cdr.get_item_count()
    assert default_count > 0, (
        f"CDR Raw Table showed {default_count} items by default; discovery "
        "confirmed a real non-zero default count of 27 items."
    )
    assert default_count >= dataset["expected_min_item_count"], (
        f"Default item count {default_count} is below the discovery-confirmed "
        f"minimum of {dataset['expected_min_item_count']}"
    )

    # Steps 3-5: Selectable View -> Main Columns, verify displayed columns.
    cdr.select_view("Main Columns")
    expect_headers = DATASETS["wide_range"]["expected_columns_present"]
    main_headers = _wait_for_headers(cdr, expect_headers)
    for column in expect_headers:
        assert column in main_headers, (
            f"Expected Main Columns header {column!r} not found in {main_headers!r}"
        )

    # Steps 6-7: Selectable View -> Subset of Columns, verify columns changed.
    cdr.select_view(dataset["selectable_view_option"])
    if dataset["selectable_view_option"] == "Subset of Columns":
        subset_expected = dataset["expected_columns_present"]
        subset_absent = dataset["expected_columns_absent"]
        subset_headers = _wait_for_headers(cdr, subset_expected)
        for column in subset_expected:
            assert column in subset_headers, (
                f"Expected Subset of Columns header {column!r} not found in {subset_headers!r}"
            )
        for column in subset_absent:
            assert column not in subset_headers, (
                f"Column {column!r} should have been removed by 'Subset of Columns' "
                f"but is still present in {subset_headers!r}"
            )

    # Step 8-9: select one row, verify Download becomes enabled.
    assert cdr.is_download_button_disabled() is True, (
        "Download button was expected to be disabled before any row is selected"
    )
    cdr.check_row(0)
    pw_expect(cdr.download_button()).to_be_enabled(timeout=10000)

    # Step 10-11: click Download, capture the real browser download.
    with TemporaryDirectory() as tmp_dir:
        download = cdr.click_download_and_capture()
        suggested_name = download.suggested_filename
        assert DOWNLOAD_FILENAME_RE.match(suggested_name), (
            f"Downloaded filename {suggested_name!r} does not match expected "
            f"pattern {DOWNLOAD_FILENAME_RE.pattern!r}"
        )
        saved_path = Path(tmp_dir) / suggested_name
        download.save_as(str(saved_path))
        assert saved_path.exists(), f"Downloaded file was not saved to {saved_path}"
        assert saved_path.stat().st_size > 0, "Downloaded file has zero size"

    # Steps 12-15: time range filter -- apply the scenario's quick range and
    # verify the dashboard still shows real, non-zero CDR data.
    time_label = dataset["time_range_label"]
    if time_label != cdr.get_current_time_range_text():
        cdr.apply_quick_range(time_label)

    filtered_count = cdr.get_item_count()
    assert filtered_count > 0, (
        f"Dashboard showed 0 items after applying time range {time_label!r}; "
        "discovery confirmed this range yields non-zero data."
    )
    assert filtered_count >= dataset["expected_min_item_count"], (
        f"Item count {filtered_count} for range {time_label!r} is below the "
        f"discovery-confirmed minimum of {dataset['expected_min_item_count']}"
    )


def _wait_for_headers(cdr: CdrDashboardPage, expected_columns: list[str], timeout_ms: int = 10000) -> list[str]:
    """Selectable View column changes are pure client-side re-renders (no
    network response to wait on per discovery), so poll the grid's header
    cells with Playwright's own polling primitive until the expected
    columns are present or the timeout elapses -- no time.sleep()/
    wait_for_timeout() involved."""
    page = cdr.page
    locator = page.locator(".euiDataGridHeaderCell__content")
    expected_text_re = "|".join(re.escape(c) for c in expected_columns)
    page.wait_for_function(
        """(args) => {
            const cells = Array.from(document.querySelectorAll('.euiDataGridHeaderCell__content'))
                .map(el => el.innerText.trim())
                .filter(t => t.length > 0);
            return args.expected.every(c => cells.includes(c));
        }""",
        arg={"expected": expected_columns},
        timeout=timeout_ms,
    )
    return cdr.get_column_headers()
