# Test Execution Report

Test Case: CADM-LPM-2775
Title: CDR Dashboard - Time - Download - Selectable View
Status: PASSED

## Parameter Results

- `test_cdr_dashboard_time_download_selectable_view[wide_range]`: PASSED
- `test_cdr_dashboard_time_download_selectable_view[narrow_range]`: PASSED

Overall status: PASSED (both parametrized scenarios passed).

## Discovery Summary

This test case targets a different dashboard than the prior BSA Finder test cases in this repository (CADM-LPM-2825/2827/2773/2774): the **CDR Dashboard** (OpenSearch Dashboards saved dashboard, id `7b390f90-009c-11ef-94e0-01d58f96439c`). To support this, discovery/test-writing produced a new page object `pages/cdr_dashboard_page.py`, and the shared navigation logic (dismissing the "new look & feel" modal, opening the Dashboards listing) was factored out of `pages/bsa_finder_page.py` into `pages/base_page.py` (`BasePage.dismiss_new_look_modal` / `BasePage.open_dashboards_listing`) so both dashboards reuse the same code path.

Discovery found the app's UI differs from the test case's vague prose in several important ways:

- **Selectable View**: a real native `<select id="basicSelect">` element (not a button/popover column picker) with two options — "Main Columns" (default) and "Subset of Columns". Main Columns shows 5 data columns; Subset of Columns shows 4, omitting `SourceFileAbsolutePath` — this is the only difference between the two views.
- **Row selection**: implemented as per-row checkboxes in the EuiDataGrid's leading selection column (`get_by_label('Select row N')`), plus a separate "Select all rows" header checkbox (`id='selection-toggle'`) that exists but was not exercised by this test (see Ambiguities). The Download button is confirmed disabled before any row is checked and enabled immediately (no network round-trip) after checking exactly one row.
- **Download**: a real browser file download, backed by `POST /api/cadm-lpm/download-cdr` with a JSON body `{"ids": [...]}`. Filename pattern is `cdrs-<epoch-millis>.zip` (dynamic timestamp, asserted only via regex `^cdrs-\d+\.zip$`). The downloaded zip was confirmed to contain exactly one entry — the selected row's source `.csv.gz` file (e.g. `LPM-Splunk-ECS-CDR-...csv.gz`) — not the entire filtered table. A sample download was ~63,569,446 bytes (~63MB) and confirmed non-empty.
- **Time filter**: the standard OpenSearch Dashboards global "super date picker" (quick-select menu with labels like "Last 1 year", "Last 90 days"), NOT a custom "Reference Date" control like BSA Finder uses. Default range "Last 1 year" and the narrower "Last 90 days" were both confirmed to return the same 27 non-zero CDR records (all current records happen to fall within the last 90 days).
- An unrelated API, `GET /api/cadm-lpm/getTimeFilterRange`, returns a distinct app-level "reporting cycle" concept and was explicitly noted as not applicable to the dashboard's own time filter, to avoid confusion.
- No blocking issues were recorded during discovery.

## Applied Test Data

From `test_data/CADM-LPM-2775.json` (all values derived from live discovery observations, per project rules — nothing randomly generated):

**wide_range dataset**
- Time range label: "Last 1 year"
- Expected minimum item count: 27
- Selectable View option: "Main Columns"
- Expected columns present: `SourceFileProcessTime`, `_id`, `SourceFileAbsolutePath`, `ArchiveFileAbsolutePath`, `Filename`

**narrow_range dataset**
- Time range label: "Last 90 days"
- Expected minimum item count: 27
- Selectable View option: "Subset of Columns"
- Expected columns present: `SourceFileProcessTime`, `_id`, `ArchiveFileAbsolutePath`, `Filename`
- Expected columns absent: `SourceFileAbsolutePath`

**Row selection**: `get_by_label('Select row 0')`; download button confirmed disabled before selection, enabled after single-row selection.

**Download**: button locator via role/name regex `^Download$`; expected filename regex `^cdrs-\d+\.zip$`; expected content type `application/zip`; observed sample filename `cdrs-1785753339864.zip`, observed sample size 63,569,446 bytes; observed zip entry count for single-row selection: 1; backing request `POST /api/cadm-lpm/download-cdr` with body shape `{"ids": ["<selected-row-_id-string>"]}`.

## Assertions

All 11 recorded assertions from `artifacts/execution/CADM-LPM-2775-execution.json` passed:

wide_range:
1. CDR Raw Table shows a non-zero default item count (>= 27) — PASSED (detail: 27)
2. Selectable View "Main Columns" shows expected column headers — PASSED
3. Download button disabled before row selection, enabled after selecting row 0 — PASSED
4. Clicking Download produces a real browser download matching `^cdrs-\d+\.zip$` and a non-empty saved file — PASSED
5. Item count remains non-zero (>= 27) for time range "Last 1 year" — PASSED (detail: 27)

narrow_range:
6. CDR Raw Table shows a non-zero default item count (>= 27) — PASSED (detail: 27)
7. Selectable View "Main Columns" shows expected column headers — PASSED
8. Selectable View "Subset of Columns" shows expected present columns and removes `SourceFileAbsolutePath` — PASSED
9. Download button disabled before row selection, enabled after selecting row 0 — PASSED
10. Clicking Download produces a real browser download matching `^cdrs-\d+\.zip$` and a non-empty saved file — PASSED
11. Item count remains non-zero (>= 27) after applying quick range "Last 90 days" — PASSED (detail: 27)

## Result Validation

- `initial_result_count`: 27
- `filtered_result_count`: 27
- Both the default time range ("Last 1 year") and the narrower "Last 90 days" range yielded the same 27 non-zero CDR records — all current records happen to fall within the last 90-day window, so both datasets exercised a genuinely non-zero, non-error result even though the counts are numerically identical in this environment at the time of the run.
- Selectable View column-visibility changes were verified by reading grid header cell text before/after selection, matching discovery's confirmed effect (5 columns for Main Columns vs. 4 for Subset of Columns, difference being `SourceFileAbsolutePath`).

**Data-handling note**: each scenario's real ~63MB download was saved and verified only inside a per-scenario `tempfile.TemporaryDirectory` context in `tests/test_cadm_lpm_2775.py`, which is cleaned up automatically on exit. The execution artifact confirms no `cdrs-*.zip` or other large file was left anywhere under the project directory after the run — the downloaded file itself was never persisted anywhere in the repository, consistent with project rules against committing potentially sensitive/large production-like data.

## Map or Visual Validation

Not applicable. Discovery explicitly recorded `map_or_visual_components.present: false` — the CDR Dashboard has no map/visual component, only the "CDR Raw Table" EuiDataGrid panel and a small "Version" panel (v1.14.0).

## Test Case Ambiguities

Cross-referencing the test case's "Known Ambiguities" section with discovery's `ambiguities` array:

1. **"selects all rows or any row" (test case) / select-all vs single-row (discovery)**: The live app has both a per-row checkbox and a header "Select all rows" checkbox (`id='selection-toggle'`). However, the test case's own Test Steps literally say only "Select one row" (step 8), so per project rules the test was written and executed against single-row selection only, per the literal step wording. Select-all behavior exists in the UI but was not exercised by this test case's automation. This ambiguity remains only partially resolved — it is a deliberate scope decision, not a defect.
2. **"expected download file format and filename are not specified"**: Resolved empirically. Format is `.zip` containing the underlying `.csv.gz` source file(s); filename pattern is `cdrs-<epoch-millis>.zip` (timestamp is dynamic and was asserted only via regex, never an exact string).
3. **"unclear whether download contains only selected rows or all currently filtered table data"**: Resolved empirically for the single-row case tested here — the downloaded zip contained exactly 1 entry matching only the 1 selected row's `Filename`, and the `download-cdr` POST body's `ids` array contained only that row's `_id`. This was **not** independently verified for a multi-row or select-all scenario, which remains out of scope per the literal test steps (see item 1).
4. **"Exact main-column and subset-column definitions are not provided"**: Resolved. The two real Selectable View options are literally labeled "Main Columns" and "Subset of Columns" in the UI; "Subset of Columns" differs from "Main Columns" only by omitting the `SourceFileAbsolutePath` column.

Additional ambiguities surfaced by discovery beyond the test case's own list:
- The dashboard's default state already shows 27 non-zero items with no filtering action required, even though step 13 implies a range may need to be actively selected to find data — both "Last 1 year" (default) and "Last 90 days" (narrower) were confirmed to yield identical non-zero counts in this environment.
- The test case/discovery task framing loosely suggested the time filter might be a custom "Reference Date"-style control (by analogy with BSA Finder). In the live CDR Dashboard it is actually the standard OpenSearch Dashboards global super date picker, not a custom per-dashboard input — recorded explicitly so this is not confused with BSA Finder's control in any future maintenance.

## Console and Network Errors

Per the execution artifact (`artifacts/execution/CADM-LPM-2775-execution.json`), during actual test execution there were:
- `console_errors`: none
- `page_errors`: none
- `failed_requests`: none
- `http_errors`: none

Note: discovery's own exploration run separately observed a set of pre-login/401 probe errors (CSP inline-script violation, and 401s on `api/ism/accountInfo`, `api/v1/restapiinfo`, `api/v1/configuration/account`, `api/v1/auth/dashboardsinfo`, `api/role-base-button-settings`, `api/v1/auth/type`) — these were noted by discovery as pre-existing, unrelated to CDR Dashboard functionality, and identical to what was seen during the prior BSA Finder (CADM-LPM-2825) discovery. They did not reappear as errors during the actual pytest execution captured in the execution artifact.

## Failure Classification

Not applicable — `failure_classification` in the execution artifact is empty (`""`) because the test passed. No failure occurred requiring classification.

## Last Successful Step

Per the execution artifact: "Both parametrized scenarios (wide_range, narrow_range) completed all documented steps: default CDR Raw Table display, Selectable View column changes, single-row selection enabling Download, real file download capture/validation, and time-range filter application with non-zero resulting item count."

Two automation-only defects were found and fixed by test-runner-agent during execution (not application defects):
1. `pages/cdr_dashboard_page.py`'s `get_item_count_text()` originally used a locator regex (`^\d+\s*items?$`) that only matched the item-count label's unselected form ("N items"). After a row checkbox is checked (step 8), the label permanently changes to "X of N items selected", which caused the wide_range scenario to time out reading item count after the time-range step. Fixed by matching both label forms and extracting the correct total from whichever is present.
2. `navigate_from_home()` originally returned as soon as the "CDR Raw Table" panel text appeared, but the item-count label can transiently render "0 items" before the backing search response resolves, causing an intermittent false-zero failure on the first assertion. Fixed with a deterministic `page.wait_for_function` poll (no `time.sleep()`/`wait_for_timeout()`) for a non-zero item count before returning.

Both fixes only changed how existing app-observed text was parsed/waited for, not what was asserted.

## Artifacts

The execution artifact recorded no persisted artifact paths for this passing run:
- `screenshots`: none listed (empty array in execution JSON)
- `traces`: none listed (empty array in execution JSON)
- `videos`: none listed (empty array in execution JSON)

Per execution notes: stale screenshot/trace artifacts from earlier failing diagnostic runs for this test case were removed after the fixes were verified and the suite passed twice in a row, consistent with `conftest.py`'s policy of only persisting these on failure. The real ~63MB download files produced during each scenario were saved only inside per-scenario `tempfile.TemporaryDirectory` contexts and were confirmed cleaned up automatically — no downloaded file is available in the repository to inspect.

Source artifacts consulted for this report:
- `test_cases/CADM-LPM-2775.md`
- `artifacts/discovery/CADM-LPM-2775-discovery.json`
- `test_data/CADM-LPM-2775.json`
- `artifacts/execution/CADM-LPM-2775-execution.json`

No credentials, cookies, or tokens were observed in any artifact read for this report; nothing required redaction.
