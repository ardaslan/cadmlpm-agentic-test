## Execution Summary

| Field | Value |
|---|---|
| Test Case | `CADM-LPM-2773` |
| Title | `BSA Finder:: Time - Search Criteria-Audit report generation` |
| Execution Status | `PASSED` |
| Validation Coverage | `FULL` |
| Non-Report Coverage | `PASSED` |
| Report Coverage | `PASSED` |
| Automated Scenarios | `13/13` |
| Failed Scenarios | `0` |
| Scope Limitations | `0` |
| Automation Fix Applied | `No` |

## Scenario Results

| Scenario | Dataset | Execution Result | Coverage | Short Note |
|---|---|---|---|---|
| Search Criteria Technology & Reference Date | 5G | PASSED | FULL | Settled Technology + Reference Date confirmed end-to-end |
| Area Criteria | FCC Compliance Area | PASSED | FULL | State=AK filter confirmed end-to-end |
| Reset Filters | wide_range | PASSED | FULL | Filters applied then cleared, confirmed |
| Generate Report (POST only) | 5G | PASSED | FULL | POST + payload + non-empty reportId confirmed; full coverage for the intended POST-only scope |
| Generate Report (full completion & download) | LTE_5G | PASSED | FULL | POST, ready state, real `.xlsx` download confirmed |
| Search Criteria Technology & Reference Date | LTE | PASSED | FULL | Settled Technology + Reference Date confirmed end-to-end |
| Area Criteria | Network Area | PASSED | FULL | MCC=311 filter confirmed end-to-end |
| Reset Filters | narrow_range | PASSED | FULL | Filters applied then cleared, confirmed |
| Generate Report (POST only) | LTE | PASSED | FULL | POST + payload + non-empty reportId confirmed; full coverage for the intended POST-only scope |
| Search Criteria Technology & Reference Date | CDMA | PASSED | FULL | Final settled transaction correctly selected over a transient earlier one |
| Area Criteria | Decoded Market | PASSED | FULL | MarketId=291 filter confirmed end-to-end |
| Area Criteria | KPI Region | PASSED | FULL | KPIRegion filter confirmed end-to-end |
| Area Criteria | BSA Region | PASSED | FULL | BSARegion filter confirmed end-to-end |

## Validation Summary

| Validation Area | Expected | Observed | Result |
|---|---|---|---|
| Technology Filter (Search Criteria) | Selecting a Technology (5G/LTE/CDMA) filters the results table/map | For each Technology: the application's settled Technology-dependent Reference Date was read dynamically from the UI (non-empty, MM/DD/YYYY format) after the search-request stream for that Technology s... | PASSED |
| Reference Date | Reference Date is Technology-dependent and loaded dynamically; the result table/map reflect it | For each Technology: the application's settled Technology-dependent Reference Date was read dynamically from the UI (non-empty, MM/DD/YYYY format) after the search-request stream for that Technology s... | PASSED |
| Area Criteria | Selecting any of the 5 named categories filters the results table/map | For each category: request payload carried a match_phrase filter on the real field/value; every returned response hit's field matched; AntPoint present and parseable; map canvas visible. | PASSED |
| Reset Filters | Clicking "reset filters" clears applied filters | Both datasets: Technology and Area Criteria selects matched the applied values before Reset Filters; both selects reverted to '' after clicking Reset Filters. | PASSED |
| Map | Map reflects the filtered results (canvas visibility + AntPoint presence only; marker count not validated) | For each Technology: the application's settled Technology-dependent Reference Date was read dynamically from the UI (non-empty, MM/DD/YYYY format) after the search-request stream for that Technology s... / For each category: request payload carried a match_phrase filter on the real field/value; every returned response hit's field matched; AntPoint present and parseable; map canvas visible. | PASSED |
| Audit Report Generation | Generate Report produces the Audit Report reflecting applied filters | For both: Report Name left empty (optional field); Generate Report POST succeeded; request payload bsaAuditReportOptionsDto.technology matched the selected Technology; response reportId non-empty. / Report Name left empty; POST succeeded; request payload technology == 'LTE_5G'; response reportId non-empty; polling reached a ready (200) state within the deadline; a real Download event was captured... | PASSED |

## Applied Test Data

| Dataset | Parameter | Value | Source |
|---|---|---|---|
| Search Criteria Technology | Technology | `5G`, `LTE`, `CDMA` | `test_data/CADM-LPM-2773.json` -> `search_criteria_technologies` |
| Search Criteria Technology | Reference Date | read dynamically per Technology at run time, not asserted to a fixed value | `test_data/CADM-LPM-2773.json` (`assert_exact_date: false`) |
| Area Criteria -- FCC Compliance Area | State | `AK` | `test_data/CADM-LPM-2773.json` -> `area_criteria_cases` |
| Area Criteria -- Network Area | MCC | `311` | `test_data/CADM-LPM-2773.json` -> `area_criteria_cases` |
| Area Criteria -- Decoded Market | MarketId | `291` | `test_data/CADM-LPM-2773.json` -> `area_criteria_cases` |
| Area Criteria -- KPI Region | KPIRegion | `Great Lakes KPI Region` | `test_data/CADM-LPM-2773.json` -> `area_criteria_cases` |
| Area Criteria -- BSA Region | BSARegion | `Alaska` | `test_data/CADM-LPM-2773.json` -> `area_criteria_cases` |
| Reset Filters -- wide_range | Technology / Area Criteria | `LTE` / KPI Region = `Great Lakes KPI Region` | `test_data/CADM-LPM-2773.json` -> `datasets.wide_range` |
| Reset Filters -- narrow_range | Technology / Area Criteria | `5G` / BSA Region = `Atlanta` | `test_data/CADM-LPM-2773.json` -> `datasets.narrow_range` |
| Report Generation (POST only) -- 5G, LTE | Report Name | `` (left empty -- optional field) | `test_data/CADM-LPM-2773.json` -> `report_generation_cases` |
| Report Generation (full completion) -- LTE_5G | Report Name | `` (left empty -- optional field) | `test_data/CADM-LPM-2773.json` -> `report_generation_cases.LTE_5G` |

## Execution Health

| Signal | Count | Result |
|---:|---:|---|
| Console Errors | `not recorded` | `not recorded` |
| Page Errors | `not recorded` | `not recorded` |
| Failed Requests | `not recorded` | `not recorded` |
| HTTP Errors | `not recorded` | `not recorded` |

## Artifacts

| Artifact | Location | Availability |
|---|---|---|
| Screenshots | - | `NOT CAPTURED` |
| Traces | - | `NOT CAPTURED` |
| Videos | - | `NOT CAPTURED` |
| Execution JSON | [`artifacts/execution/CADM-LPM-2773-execution.json`](../artifacts/execution/CADM-LPM-2773-execution.json) | `AVAILABLE` |
| Discovery JSON | [`artifacts/discovery/CADM-LPM-2773-discovery.json`](../artifacts/discovery/CADM-LPM-2773-discovery.json) | `AVAILABLE` |
| Test Data JSON | [`test_data/CADM-LPM-2773.json`](../test_data/CADM-LPM-2773.json) | `AVAILABLE` |
| Manual Test Case | [`test_cases/CADM-LPM-2773.md`](../test_cases/CADM-LPM-2773.md) | `AVAILABLE` |

## Technical References

| Source | Purpose |
|---|---|
| `test_cases/CADM-LPM-2773.md` | Manual test case |
| `artifacts/discovery/CADM-LPM-2773-discovery.json` | Live discovery evidence |
| `test_data/CADM-LPM-2773.json` | Applied test data |
| `artifacts/execution/CADM-LPM-2773-execution.json` | Execution result (this run) |

### Technical Notes

- Console/page/network error signals are `not recorded`, not `CLEAN` -- conftest.py has no runtime instrumentation for these, so this mechanical runner cannot honestly claim they were checked. This is unrelated to Playwright's per-test trace/screenshot-on-failure capture, which still works normally.
- Report generated mechanically by `scripts/run_2773.py` from this run's JUnit XML -- no LLM was involved. Timestamp: 2026-08-07T10:20:16Z.
