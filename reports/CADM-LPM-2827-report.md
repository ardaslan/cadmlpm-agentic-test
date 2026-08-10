# CADM-LPM-2827 — User can zoom and navigate the BSA Finder map

## Execution Summary

| Field | Value |
|---|---|
| Test Case | `CADM-LPM-2827` |
| Title | `User can zoom and navigate the BSA Finder map` |
| Execution Status | `FAILED` |
| Validation Coverage | `PARTIAL` |
| Automated Scenarios | `2/4` |
| Failed Scenarios | `2` |
| Scope Limitations | `1` |
| Automation Fix Applied | `Yes` |

## Failure Summary

| Field | Detail |
|---|---|
| Failed Scenarios | `2` |
| Primary Classification | `Test case ambiguity` |

## Failure Details

### Failure 1 — `test_click_state_to_navigate_is_not_observed`

| Field | Detail |
|---|---|
| Scenario | `test_click_state_to_navigate_is_not_observed` |
| Dataset | `not recorded` (single-dataset scenario, no parametrize id beyond browser) |
| Failed Step | Steps 8-9: click a visible state on the map, verify map zooms into that state |
| Expected Result | Clicking a visible state zooms into the selected state |
| Actual Result | No observable tile zoom-level change after click; click incidentally fired one `POST /internal/search/opensearch` request but produced no zoom-in behavior |
| Error Message | `not recorded` (assertion recorded as descriptive failure text, not a raw exception string) |
| Failure Classification | `Test case ambiguity` |
| Last Successful Step | Steps 1-7 (map display, zoom in/out via controls) — see execution artifact's `last_successful_step` |
| Primary Evidence | [Screenshot](../artifacts/screenshots/tests_test_cadm_lpm_2827_py_test_click_state_to_navigate_is_not_observed_chromium.png) / [Trace](../artifacts/traces/tests_test_cadm_lpm_2827_py_test_click_state_to_navigate_is_not_observed_chromium.zip) — both `AVAILABLE` |

### Failure 2 — `test_click_out_of_view_region_to_navigate_is_not_observed`

| Field | Detail |
|---|---|
| Scenario | `test_click_out_of_view_region_to_navigate_is_not_observed` |
| Dataset | `not recorded` (single-dataset scenario, no parametrize id beyond browser) |
| Failed Step | Steps 10-11: click a state/territory outside the default view (e.g. Alaska), verify map auto-navigates and zooms to it |
| Expected Result | Clicking an out-of-view state/territory auto-re-centers and zooms to that location |
| Actual Result | No observable tile zoom-level change and no auto-navigate/re-center behavior after click near the map's out-of-view region |
| Error Message | `not recorded` (assertion recorded as descriptive failure text, not a raw exception string) |
| Failure Classification | `Test case ambiguity` |
| Last Successful Step | Steps 1-7 (map display, zoom in/out via controls) — see execution artifact's `last_successful_step` |
| Primary Evidence | [Screenshot](../artifacts/screenshots/tests_test_cadm_lpm_2827_py_test_click_out_of_view_region_to_navigate_is_not_observed_chromium.png) / [Trace](../artifacts/traces/tests_test_cadm_lpm_2827_py_test_click_out_of_view_region_to_navigate_is_not_observed_chromium.zip) — both `AVAILABLE` |

**Technical note:** Both failures stem from the same root cause, confirmed independently in two separate live discovery runs (current and prior artifact): the BSA Finder map is a MapLibre GL raster-tile map with point markers only — no clickable state/choropleth layer was identified, so click-to-zoom-into-state and click-to-auto-navigate are not observed as implemented interactions. The test asserts the test case's stated expected behavior rather than inventing a pass; these are not automation defects.

## Scenario Results

| Scenario | Dataset | Execution Result | Coverage | Short Note |
|---|---|---|---|---|
| Map displays results and supports zoom | `wide_range` | PASSED | FULL | Full zoom range 5→22→out |
| Map displays results and supports zoom | `narrow_range` | PASSED | FULL | Reached required zoom ≥16 |
| Click state to navigate is not observed | `not recorded` | FAILED | FULL | No zoom-in on state click |
| Click out-of-view region to navigate is not observed | `not recorded` | FAILED | FULL | No auto-navigate on click |

## Validation Summary

| Validation Area | Expected | Observed | Result |
|---|---|---|---|
| Initial State | All BSA result locations displayed on map before interaction | Map visible; initial result total 2,900,080; sample result has parseable AntPoint location | PASSED |
| Zoom In (wide range) | Map reaches at least the platform's real max zoom | Zoom level reached 22 (max); Zoom in control becomes disabled at max | PASSED |
| Zoom In (narrow range, threshold) | Map supports zooming to at least zoom level 16 | Zoom level 16+ reached (levels 5→17 observed) | PASSED |
| Zoom Out | Zooming out displays a wider geographical area | Zoom level decreased from max toward default; scale control text widened accordingly on both datasets | PASSED |
| State Selection (click-to-zoom) | Clicking a visible state zooms into the selected state | Click on visible-state map area produced no tile zoom-level change; only an incidental search request fired | FAILED |
| Map Navigation (out-of-view auto-navigate) | Clicking an out-of-view state/territory auto-re-centers and zooms | Click near out-of-view region produced no zoom-level change and no re-centering | FAILED |

## Applied Test Data

| Parameter | wide_range | narrow_range | Source |
|---|---|---|---|
| Initial zoom level | 5 | 5 | `test_data/CADM-LPM-2827.json` |
| Target/max zoom level | 22 (max) | 16 (threshold) | `test_data/CADM-LPM-2827.json` |
| Zoom-in button disabled at max | true | not applicable | `test_data/CADM-LPM-2827.json` |
| Scale text at default | 500 mi | 500 mi | `test_data/CADM-LPM-2827.json` |
| Scale text after zoom-in | 300 ft (at max) | 500 ft (at 16+) | `test_data/CADM-LPM-2827.json` |
| Scale text after zoom-out | 100 mi | 300 ft (a few steps back) | `test_data/CADM-LPM-2827.json` |
| Visible-state click fraction | x=0.15, y=0.55 | — | `test_data/CADM-LPM-2827.json` |
| Out-of-view region click fraction | x=0.03, y=0.15 | — | `test_data/CADM-LPM-2827.json` |

## Scope Limitations

| Severity | Limitation | Impact |
|---|---|---|
| High | Click-to-zoom-into-state (steps 8-9) not observed as an implemented behavior in the live application during two independent discovery runs | Core acceptance criterion "State Selection" never verified as passing end-to-end; test correctly fails against the stated expected result |
| High | Click-to-auto-navigate for out-of-view states/territories (steps 10-11) not observed as an implemented behavior | Core acceptance criterion "Map Navigation" never verified as passing end-to-end; test correctly fails against the stated expected result |

## Execution Health

| Signal | Count | Result |
|---:|---:|---|
| Console Errors | `0` | `CLEAN` |
| Page Errors | `0` | `CLEAN` |
| Failed Requests | `0` | `CLEAN` |
| HTTP Errors | `0` | `CLEAN` |

**Technical Notes:**
- Discovery observed console/page errors and 401 HTTP errors during pre-login bootstrap and CORS-blocked OpenStreetMap tile fetches; none of this recurred during execution and it is not an execution-time signal.
- During this pipeline run, `test-runner-agent` applied two automation-only fixes unrelated to the reported failures: (1) `pages/login_page.py` username/password locators updated from `get_by_test_id` to `get_by_placeholder` to match the live login form (discovery had flagged the prior locators as stale/hanging); (2) `pages/bsa_finder_page.py`'s `click_zoom_in_until_level()` had its overly tight 2000ms click timeout removed in favor of Playwright's default, resolving intermittent flakiness at high zoom levels.

## Artifacts

| Artifact | Location | Availability |
|---|---|---|
| Screenshots | [state click](../artifacts/screenshots/tests_test_cadm_lpm_2827_py_test_click_state_to_navigate_is_not_observed_chromium.png), [out-of-view click](../artifacts/screenshots/tests_test_cadm_lpm_2827_py_test_click_out_of_view_region_to_navigate_is_not_observed_chromium.png) | AVAILABLE |
| Traces | [state click](../artifacts/traces/tests_test_cadm_lpm_2827_py_test_click_state_to_navigate_is_not_observed_chromium.zip), [out-of-view click](../artifacts/traces/tests_test_cadm_lpm_2827_py_test_click_out_of_view_region_to_navigate_is_not_observed_chromium.zip) | AVAILABLE |
| Videos | — | NOT CAPTURED |
| Execution JSON | [artifacts/execution/CADM-LPM-2827-execution.json](../artifacts/execution/CADM-LPM-2827-execution.json) | AVAILABLE |
| Discovery JSON | [artifacts/discovery/CADM-LPM-2827-discovery.json](../artifacts/discovery/CADM-LPM-2827-discovery.json) | AVAILABLE |
| Test Data JSON | [test_data/CADM-LPM-2827.json](../test_data/CADM-LPM-2827.json) | AVAILABLE |
| Manual Test Case | [test_cases/CADM-LPM-2827.md](../test_cases/CADM-LPM-2827.md) | AVAILABLE |

## Technical References

| Source | Purpose |
|---|---|
| `test_cases/CADM-LPM-2827.md` | Manual test case |
| `artifacts/discovery/CADM-LPM-2827-discovery.json` | Live discovery evidence |
| `test_data/CADM-LPM-2827.json` | Applied test data |
| `artifacts/execution/CADM-LPM-2827-execution.json` | Execution result |
