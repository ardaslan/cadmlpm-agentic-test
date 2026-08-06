# Test Execution Report

Test Case: CADM-LPM-2773
Title: BSA Finder - Time - Search Criteria - Audit Report Generation
Status: PASSED

## Parameter Results

| Test | Result |
|---|---|
| test_technology_and_area_criteria_filters[chromium-wide_range] | PASSED |
| test_technology_and_area_criteria_filters[chromium-narrow_range] | PASSED |
| test_reset_filters_clears_search_criteria[chromium-wide_range] | PASSED |
| test_reset_filters_clears_search_criteria[chromium-narrow_range] | PASSED |
| test_reference_date_component_discovery_only[chromium] | PASSED |
| test_generate_audit_report[chromium-wide_range] | PASSED |
| test_generate_audit_report[chromium-narrow_range] | PASSED |

All 7 parameterized scenarios passed. Overall status recorded in the execution artifact: `PASSED`.

## Discovery Summary

- Application: OpenSearch Dashboards, target page "BSA Finder dashboard" (`https://devops-orionlpm-x-yz-t-000-dashboard.apps.lab.ocp.lan/`).
- Login flow: placeholder-based `Username`/`Password` fields and a plain `Log in` button were the reliable locators in this discovery run (test-id based locators from a prior test case's discovery were not reliable here).
- Navigation: after login, the "Introducing new OpenSearch Dashboards look & feel" modal is dismissed, then the app is navigated directly to the Dashboards listing URL and the "BSA Finder" link is clicked.
- Dashboard panels discovered: Reference Date, Report Generation, Search Criteria, BSA Finder Custom Criteria, BSA Finder Results, Version.
- Two distinct Technology selects exist on the dashboard: one in "Search Criteria" (options: Select../5G/CDMA/LTE, drives the results table/map) and one in "Report Generation" (html id `technology`, options: LTE/5G/LTE_5G, feeds only the Generate Report call). Discovery mapped test case steps 2-3 to the Search Criteria select and step 12 to the Report Generation select.
- Area Criteria select has 5 categories (FCC Compliance Area, Network Area, Decoded Market, BSA Region, KPI Region), each of which reveals a secondary, category-specific value select; a results-affecting network call only fires once a concrete secondary value is chosen, not on category selection alone.
- Two separate "Reset Filters" buttons exist on the dashboard (Search Criteria scope and BSA Finder Custom Criteria scope); this test case uses only the Search Criteria-scoped one.
- Reference Date picker: in this environment, the calendar's default month (September 2025) had only one enabled day (day 9, matching the existing default 09/09/2025); no other selectable date was confirmed available within the discovery run's time budget.
- Generate Report button: clicking it does not trigger a direct browser download; instead it POSTs to `/api/cadm-lpm/generate-audit-report` (200, returns `reportId`/`reportName`), shows a "Report Status" toast, and the app polls `/api/cadm-lpm/archive-reports/{reportId}/exists`, which stayed at HTTP 202 (not-yet-ready) throughout two separate ~60s discovery observation windows. Discovery recommended asserting on the POST response (200 + non-empty `reportId`) rather than on a completed/downloadable report.
- `blocking_issues` in the discovery artifact: none recorded (empty list).

## Applied Test Data

Source: `test_data/CADM-LPM-2773.json`, all values derived from real DOM options/defaults observed live (no randomly generated data), per discovery notes.

**wide_range dataset**
- Search Criteria Technology: `LTE`
- Area Criteria category / value: `KPI Region` / `Great Lakes KPI Region`
- Reference Date: `09/09/2025`
- Report Generation Technology: `LTE`
- Report Name: `AuditReportWide`

**narrow_range dataset**
- Search Criteria Technology: `5G`
- Area Criteria category / value: `BSA Region` / `Atlanta`
- Reference Date: `09/09/2025`
- Report Generation Technology: `5G`
- Report Name: `AuditReportNarrow`

## Assertions

Per the execution artifact, the following assertions were made (each executed against both wide_range and narrow_range datasets unless otherwise noted):

- Raw data records present before filtering (initial_total > 0).
- Map visible before filtering.
- Technology filter never widens the result set, and result Technology field matches the applied filter.
- Map visible after Technology filter.
- Area Criteria filter never widens the result set, and result Technology/Area field matches the applied filters.
- Map visible after Area Criteria filter.
- Rendered item count >= 1 after filters.
- Search Criteria Technology and Area Criteria category values match the applied filters before reset.
- Search Criteria Technology and Area Criteria category values revert to `''` after clicking Reset Filters.
- Reference Date heading and date input control are present (dataset-independent).
- Reference Date default value matches the discovery-observed default (dataset-independent).
- Report Generation Technology select accepts and reflects the selected value.
- Generate Report response contains a non-empty `reportId`.
- Generate Report response `reportName` matches the submitted Report Name.
- Generate Report request payload `bsaAuditReportOptionsDto.technology` matches the previously selected Technology filter.

## Result Validation

The execution artifact records `initial_result_count` and `filtered_result_count` as `null` (not populated with concrete numeric values in this artifact), so exact record counts are unknown from this artifact. Validation of filtering behavior was instead performed via the assertions above (result set never widening, Technology/Area field matching applied filters, rendered item count >= 1). No discrepancy or failure was recorded for any of these checks.

## Map or Visual Validation

Map visibility was explicitly asserted before filtering, after the Technology filter, and after the Area Criteria filter, for both datasets, and all such assertions passed per the execution artifact. Per discovery, the map is a MapLibre GL raster-tile component with no DOM marker elements to assert on directly, so visibility (not marker-level content) was the validation signal used. No numeric/visual diff data (e.g., candidate marker counts) is recorded in the execution artifact beyond the pass/fail visibility assertions listed above.

## Test Case Ambiguities

Carried over from `test_cases/CADM-LPM-2773.md` "Known Ambiguities" and cross-referenced with `discovery.json`'s `ambiguities` array:

1. Exact Technology and Area Criteria values are not specified in the test case (test case ambiguity) — discovery resolved this by deriving concrete real values (LTE/5G Technology; KPI Region+Great Lakes KPI Region and BSA Region+Atlanta for Area Criteria) from live DOM state; test data was built from these.
2. The test case does not define whether Area Criteria options must be tested independently or in combination — the execution only exercised one category per dataset (KPI Region for wide_range, BSA Region for narrow_range), not multiple categories in combination; this remains unresolved as a test case ambiguity.
3. The report format, filename, download behavior, and required report fields are not specified in the test case — discovery found empirically that Generate Report does not produce a direct browser download; it triggers an async server-side job that stayed pending (HTTP 202) for 60+ seconds in two discovery attempts. Execution accordingly asserted on the `POST /api/cadm-lpm/generate-audit-report` response (200, non-empty `reportId`, matching `reportName`) rather than on a completed/downloaded report file, per the discovery agent's recommendation and the test case's own note to "verify at minimum that the selected Technology value is present." Whether a fully completed, downloadable report ever exists in this environment remains unconfirmed.
4. The wording "previously filtered values" is unclear given the reset-then-reselect step ordering — execution's assertion "Generate Report request payload `bsaAuditReportOptionsDto.technology` matches previously selected Technology filter" (passed) addresses the Report Generation panel's Technology field specifically, per discovery's mapping of step 12 to that control; the ambiguity around whether "previously selected" refers to Search Criteria's (reset) Technology value or the Report Generation panel's own Technology selection is not fully resolved by this execution.
5. Discovery-only finding (not in the test case text): there are two distinct Technology selects on the dashboard (Search Criteria vs. Report Generation panels) which the test case's Criteria section does not distinguish; discovery mapped steps 2-3 to the former and step 12 to the latter, and execution's test names/assertions follow that mapping.
6. Discovery-only finding: in this environment, the Reference Date calendar's default month had only one enabled/selectable day (matching the existing default), so step 10 could not be exercised as an actual value change. Execution addressed this via `test_reference_date_component_discovery_only`, which asserts the control's presence and default value rather than a changed value — this is a discovery-only/reduced-scope test relative to the literal step 10 wording ("Select an available date"), and remains an open ambiguity regarding whether any other date is ever selectable in this environment.
7. Discovery-only finding: selecting an Area Criteria category alone does not trigger a search; only selecting a concrete secondary value does. Test case step 5's wording ("Select one or more valid options from the Area Criteria field") does not make this two-step requirement explicit; execution's test logic chained category + value selection per the discovery guidance.

## Console and Network Errors

Per the execution artifact: `console_errors`: none recorded (empty list); `page_errors`: none recorded (empty list); `failed_requests`: none recorded (empty list); `http_errors`: none recorded (empty list).

Note: discovery's own artifact separately recorded pre-login/redirect-window console errors (a CSP inline-script violation) and several 401 HTTP errors during the brief pre-login window (e.g. `/api/ism/accountInfo`, `/api/v1/restapiinfo`, etc.) — these were observed during discovery exploration, not during this test execution run, and the execution artifact itself reports zero console/page/network errors.

## Failure Classification

Not applicable — `failure_classification` in the execution artifact is an empty string, and `overall_status` is `PASSED`. No failure occurred in this run.

## Last Successful Step

"Step 15: verified Generate Report request payload reflects previously selected Technology filter (all steps completed)" — as recorded verbatim in the execution artifact's `last_successful_step` field. All 15 test case steps completed successfully.

## Artifacts

The execution artifact's `screenshots`, `traces`, and `videos` fields are all empty lists — no artifact file paths were recorded for this execution run to inspect.
