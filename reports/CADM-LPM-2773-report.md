# Test Execution Report

Test Case: CADM-LPM-2773
Title: BSA Finder - Time - Search Criteria - Audit Report Generation
Status: PASSED

## Parameter Results

| Test | Result |
|---|---|
| test_technology_and_area_criteria_filters[wide_range] | PASSED |
| test_technology_and_area_criteria_filters[narrow_range] | PASSED |
| test_reset_filters_clears_search_criteria[wide_range] | PASSED |
| test_reset_filters_clears_search_criteria[narrow_range] | PASSED |
| test_reference_date_component_discovery_only | PASSED |
| test_generate_audit_report[wide_range] | PASSED |
| test_generate_audit_report[narrow_range] | PASSED |

Overall: 7/7 tests passed (per execution artifact). No automation fixes were needed during execution.

## Discovery Summary

- Application: opensearch-dashboard (BSA Finder dashboard), reached via login flow at `/app/login`, then navigating directly to the Dashboards listing URL and clicking the "BSA Finder" link (a generic Dashboards nav/hamburger sequence was flaky in the live discovery run).
- Dashboard panels discovered: Reference Date, Report Generation, Search Criteria, BSA Finder Custom Criteria, BSA Finder Results, Version.
- Two distinct Technology `<select>` controls were identified on the dashboard:
  - Search Criteria panel Technology select (options: Select../5G/CDMA/LTE, default `""`) — drives the results table/map filter and fires `POST /internal/search/opensearch` on change.
  - Report Generation panel Technology select (html id `technology`, options: LTE/5G/LTE_5G, default `LTE`) — feeds only the Generate Report call, no independent "apply"/search trigger.
- Area Criteria select (Search Criteria panel) offers exactly the 5 options named in the test case (FCC Compliance Area, Network Area, Decoded Market, KPI Region, BSA Region) — confirmed 1:1 verbatim match. Selecting a category alone does not trigger a search; a secondary, category-specific value select (e.g. KPI Region -> "Great Lakes KPI Region") must also be chosen before `/internal/search/opensearch` fires.
- Two separate "Reset Filters" buttons exist on the dashboard (Search Criteria scope and BSA Finder Custom Criteria scope); only the Search Criteria-scoped one is relevant to this test case's step 8, and this was confirmed empirically (Technology/Area Criteria selects revert to `""` after click).
- Reference Date picker default value is 09/09/2025; in the default-shown calendar month (September 2025) only day 9 is enabled/selectable — all other 34 visible days are disabled.
- Generate Report button: clicking it does not trigger a browser download or new tab. It fires `POST /api/cadm-lpm/generate-audit-report` (200, body containing `reportId` + `reportName`), shows a "Report Status" toast ("Your report is being generated..."), then the app polls `GET /api/cadm-lpm/archive-reports/{reportId}/exists` roughly every ~2s. In two separate ~60-second live discovery attempts, this polling endpoint stayed at HTTP 202 (not-yet-ready) for the entire window; a completed/downloadable report state was never observed.
- No blocking issues were recorded in discovery (`blocking_issues: []`).

## Applied Test Data

Source: `test_data/CADM-LPM-2773.json`, derived from real live DOM options/observed defaults (no randomly generated values).

**wide_range**
- Search Criteria Technology: `LTE`
- Area Criteria category / value: `KPI Region` / `Great Lakes KPI Region`
- Reference Date: `09/09/2025`
- Report Generation Technology: `LTE`
- Report Name: `AuditReportWide`

**narrow_range**
- Search Criteria Technology: `5G`
- Area Criteria category / value: `BSA Region` / `Atlanta`
- Reference Date: `09/09/2025`
- Report Generation Technology: `5G`
- Report Name: `AuditReportNarrow`

## Assertions

Per the execution artifact's `assertions` list:

- Initial raw record count > 0 and map visible before filtering.
- Technology filter result count <= initial count and every hit's Technology field matches the applied filter; map remains visible.
- Area Criteria (category+value) filter result count <= Technology-only count; every hit still matches Technology and matching Area Criteria source field; map remains visible; rendered item count >= 1.
- Search Criteria Technology and Area Criteria category values match applied filters before Reset Filters is clicked.
- Search Criteria Technology and Area Criteria category values revert to `''` after Reset Filters is clicked.
- "Reference Date" heading and date input control are present; default date value matches the discovery-observed default.
- `POST /api/cadm-lpm/generate-audit-report` response contains a non-empty `reportId` and `reportName` equal to the submitted Report Name.
- Request payload's `bsaAuditReportOptionsDto.technology` equals the previously selected Report Generation Technology filter.

## Result Validation

`initial_result_count` and `filtered_result_count` are recorded as `null` in the execution artifact — not recorded as concrete numbers. Validation of filtering was instead performed structurally per the assertions above (result count decreasing or staying equal across filter stages, and every returned hit matching the applied Technology/Area Criteria values), all of which passed.

## Map or Visual Validation

The map component (MapLibre GL) was asserted only for continued visibility after each filter stage (per the assertions list: "map remains visible"), consistent with discovery's finding that there are no DOM marker elements to assert on directly and that the `/internal/search/opensearch` response's `AntPoint` field is the strongest available signal for map content. No pixel-level or marker-count visual validation was performed or recorded.

## Test Case Ambiguities

Cross-referencing the test case's "Known Ambiguities" section with discovery's `ambiguities` array:

1. **Exact Technology and Area Criteria values not specified** (test case) — resolved for test execution by deriving real values from live DOM options (see Applied Test Data), per discovery.
2. **Whether Area Criteria options must be tested independently or in combination** (test case) — not resolved by discovery; execution exercised one category+value combination per parameter set (KPI Region/Great Lakes KPI Region for wide_range, BSA Region/Atlanta for narrow_range), not multiple simultaneous Area Criteria selections.
3. **Two distinct Technology controls** (discovery-only finding, not stated in the test case) — discovery found the Search Criteria panel Technology select and the Report Generation panel Technology select are different DOM controls with different option lists and defaults. The test case's Criteria section lists only one "Technology" criterion and does not distinguish these; discovery mapped test steps 2-3 to the Search Criteria select and step 12 to the Report Generation select based on which panel each step is adjacent to.
4. **Area Criteria's two-step category+value selection** (discovery-only finding) — the test case's Criteria section lists the 5 category names as if they were themselves selectable end values, but live behavior requires selecting a category first and then a category-specific secondary value before any results-table-affecting network call fires. Only the KPI Region and (per test data) BSA Region paths were exercised.
5. **Reference Date has only one currently-selectable value** (test case + discovery) — in this environment the default-shown calendar month has exactly one enabled day (day 9, matching the existing default 09/09/2025); all other days are disabled. Test step 10 ("Select an available date") could not exercise an actual value change; the corresponding test (`test_reference_date_component_discovery_only`) was scoped to discovery-only verification (presence of the control and default value) rather than a real date-change assertion, and passed on that reduced scope.
6. **Report format, filename, download behavior, and required fields not specified** (test case), sharpened by discovery: **Generate Report completion/download behavior could not be confirmed within normal timeouts** — the `archive-reports/{reportId}/exists` polling endpoint stayed at HTTP 202 (pending) for the full ~60-second observation window in two separate live discovery attempts, with no completed/downloadable report state ever observed. Per discovery's guidance, execution asserted only on the deterministic `POST /api/cadm-lpm/generate-audit-report` response (200 + reportId/reportName) and payload contents, not on report completion or a downloaded file. This means test case step 14 ("Verify that an Audit Report is generated") was validated only as far as "report generation was initiated," not confirmed end-to-end completion.
7. **"Previously filtered values" wording is unclear** given that Reset Filters clears filters before the later Technology re-selection (test case) — not resolved by discovery or execution; the `test_generate_audit_report` assertions validate the payload's technology value against "the previously selected Report Generation Technology filter" (i.e., the value selected in step 12, after reset), not any filter value from before the reset in step 8.

## Console and Network Errors

Execution artifact: `console_errors: []`, `page_errors: []`, `failed_requests: []`, `http_errors: []` — no errors recorded during test execution.

Note for context (not from execution, but from discovery, which observed some transient errors during its own login/pre-auth exploration): discovery recorded CSP inline-script violation warnings and several 401 Unauthorized responses (e.g. `/api/ism/accountInfo`, `/api/v1/restapiinfo`, `/api/v1/configuration/account`, `/api/role-base-button-settings`, `/api/v1/auth/*`) occurring during the brief pre-login/redirect window before authentication completed. These were not observed/recorded in the actual test execution run.

## Failure Classification

`failure_classification` in the execution artifact is an empty string. Not applicable — the test run overall status is PASSED (7/7), so no failure classification was assigned.

## Last Successful Step

Per execution artifact: `test_generate_audit_report[narrow_range] completed: Generate Report POST response and request payload validated`.

## Artifacts

The execution artifact lists the following artifact arrays, all empty: `screenshots: []`, `traces: []`, `videos: []`. No screenshot, trace, or video artifact paths were recorded for this execution run.

Artifact files read to produce this report:
- `test_cases/CADM-LPM-2773.md`
- `artifacts/discovery/CADM-LPM-2773-discovery.json`
- `test_data/CADM-LPM-2773.json`
- `artifacts/execution/CADM-LPM-2773-execution.json`

No credentials, cookies, or tokens were observed in any of the above artifacts; nothing was redacted.
