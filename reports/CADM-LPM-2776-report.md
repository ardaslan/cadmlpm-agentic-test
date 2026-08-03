# Test Execution Report

Test Case: CADM-LPM-2776
Title: Detailed Map - Verify Map and Details in Detailed Map View Dashboard
Status: FAILED

## Parameter Results

- `test_detailed_map_view_shows_map_boundaries_and_supports_zoom`: PASSED
- `test_detailed_map_button_is_disabled_no_ground_truth_data[wide_range]`: FAILED
- `test_detailed_map_button_is_disabled_no_ground_truth_data[narrow_range]`: FAILED

## Discovery Summary

- **Source dashboards**: Only 2 of the 3 dashboards named in the test case's "Navigation Sources" actually exist in this environment:
  - "Position Finder" — EXISTS (id `6c46a4e0-5785-11ee-98f8-5bd69a7a85d4`)
  - "Ad hoc Accuracy Analysis" — EXISTS (id `c7d71a30-c0c4-11ee-a02f-413e60d893e5`)
  - "Accuracy Analysis - Detailed Analysis" — DOES NOT EXIST under that title or any close variant. The closest real titles ("Accuracy Analysis Dashboard", "Enhanced Accuracy Analysis Dashboard") do not contain a "Detailed Map" drill-through button.
- **Target dashboard**: real title is **"Detailed Map View"** (no trailing "Dashboard"), id `a65deab0-cc8a-11ee-b442-8f3e8755134d`. A separate "Detailed Map - LBS" variant also exists but was out of scope.
- **Critical finding**: The "Detailed Map" drill-through button is present on both real source dashboards (Position Finder and Ad hoc Accuracy Analysis) but was observed **disabled in every configuration tried**: default load, widened time range (2000-01-01 to 2030-01-01, 500 rows), row selection, and (on Ad hoc Accuracy Analysis) all available Test Location filter combinations. Across 500 sampled rows in every configuration, the GTLat/GTLon (ground truth) columns were empty ("-") and no raw hit `_source` contained a `GTLat` key, strongly indicating the button is gated on a selected row having populated ground-truth coordinates — no such record exists in this environment/dataset.
- Because the drill-through could not be exercised live, discovery instead navigated directly to the target dashboard's saved-object id to inspect its map/zoom/boundary behavior in isolation. This is an explicit, documented deviation from the real user navigation path (steps 1-2 of the test case), not a fabrication.
- Opening the target dashboard with no filters resolved to its own saved default state with `State: TX` / `County: Austin` filter pills already applied — indirect confirmation that the intended drill-through contract passes State/County (not lat/lon) into this dashboard.
- **Map component confirmed at target dashboard**: MapLibre GL map (1 canvas), tile source `tile.openstreetmap.org` (same base tiles as BSA Finder, CADM-LPM-2827). A genuine, visually distinct county/state boundary polygon (thick black outline, Austin County/TX at default state) is rendered — this is a real difference from BSA Finder's map, which has no boundary layer. A Legend (Cell Points / GT Points, 7-bucket color scale) and layer-toggle checkboxes (Cells, Macro Cells, Horizontal Error Distances, Drive Test Routes) plus a Fix Coloring Metric radio group are present. The boundary layer could not be tied to a discrete network GeoJSON/vector-tile response despite deliberate searching — it is DOM/visually confirmable but not network-provable.
- Zoom in/out confirmed functional using the same tile-request-based zoom verification technique used for BSA Finder (parsing `{z}` from `tile.openstreetmap.org/{z}/{x}/{y}.png` requests). Zoom levels 5 through 16 were observed after 5 zoom-in clicks; map content (road labels, scale control, attribution/compass) remained legible at all levels with no blank/broken tiles.
- Login/session behavior was noted as intermittently flaky during discovery (unexpected bounces back to the login page); documented as an environment characteristic requiring retry handling, not a locator defect.

## Applied Test Data

Two viable navigation-source datasets plus one documented "not available" entry and a direct target-dashboard fallback, per `test_data/CADM-LPM-2776.json`:

- **wide_range**: Position Finder (id `6c46a4e0-5785-11ee-98f8-5bd69a7a85d4`), time range widened to `2000-01-01T00:00:00.000Z`–`2030-01-01T00:00:00.000Z`, 500 expected result rows, row-selection locator `page.get_by_role('checkbox', name='Select row 0')`.
- **narrow_range**: Ad hoc Accuracy Analysis (id `c7d71a30-c0c4-11ee-a02f-413e60d893e5`), default "Last 1 year" time range, no criteria, 500 expected result rows; real Test Location filter values `elif_space` / `zzzz` available but not needed to reproduce the disabled-button finding.
- **not_available**: "Accuracy Analysis - Detailed Analysis" — documented as non-existent; no test data derived for this source, consistent with instructions not to fabricate a navigation path.
- **target_dashboard_direct_fallback**: direct navigation to Detailed Map View (id `a65deab0-cc8a-11ee-b442-8f3e8755134d`) with default saved filters `State: TX` / `County: Austin`, used to validate test case steps 3-9 (map display, boundaries, zoom) since the drill-through itself could not be exercised.

## Assertions

`test_detailed_map_view_shows_map_boundaries_and_supports_zoom` (all PASSED):
- Map canvas visible after direct navigation to Detailed Map View.
- `State: TX` filter pill visible (states/counties visible).
- `County: Austin` filter pill visible (states/counties visible).
- "Legend" heading visible (boundary/layer-driven map view).
- "Cells" layer-toggle checkbox visible.
- Zoom level >= 16 reachable via Zoom in control.
- Map remains visible after zooming in.
- Zooming out reaches a lower zoom level than the max reached zooming in.
- Map remains visible after zooming out.

`test_detailed_map_button_is_disabled_no_ground_truth_data[wide_range]`:
- "Detailed Map" button present on Position Finder — PASSED.
- "Detailed Map" button becomes enabled after selecting row 0 (step 1-2 drill-through exercisable) — **FAILED**. Detail: button remained disabled after row selection, confirming discovery's finding that no sampled record (500 rows, widened 2000-2030 range) has populated ground-truth GTLat/GTLon coordinates. Test intentionally fails via `pytest.fail` to document this as a real, honest finding.

`test_detailed_map_button_is_disabled_no_ground_truth_data[narrow_range]`:
- "Detailed Map" button present on Ad hoc Accuracy Analysis — PASSED.
- "Detailed Map" button becomes enabled after selecting row 0 (step 1-2 drill-through exercisable) — **FAILED**. Detail: button remained disabled after row selection, confirming discovery's finding that no sampled record (500 rows, default "Last 1 year" range) has populated ground-truth GTLat/GTLon coordinates.

## Result Validation

- `initial_result_count`: not recorded (null in execution artifact).
- `filtered_result_count`: not recorded (null in execution artifact).
- Discovery separately recorded: Position Finder returned 0 rows at default time filter, 500 rows once widened to 2000-2030; Ad hoc Accuracy Analysis returned 500 rows at its default "Last 1 year" window. In all cases, GTLat/GTLon were empty ("-") for every sampled row.

## Map or Visual Validation

- Map component: MapLibre GL, 1 canvas, confirmed visible via direct navigation to Detailed Map View.
- Boundary layer: real, visually/DOM-confirmed black county boundary polygon (Austin County, TX) — a genuine difference from BSA Finder's point-only map (no boundary layer there). Not confirmable via a discrete network GeoJSON/vector-tile response; validated instead via Legend heading and Cells/Macro Cells layer-toggle checkboxes, per discovery's explicit caveat.
- Zoom: zoom in reached level >= 16 (levels 5 through 16 observed across 5 zoom-in clicks); zoom out confirmed to reach a lower level than the max reached; map remained visible and usable (legible road labels, scale, attribution) throughout, both PASSED.
- Not validated: the drill-through-driven map view (i.e., navigating to Detailed Map View via a selected record's row, as the test case's steps 1-2 literally describe) — this could not be exercised because the "Detailed Map" button never became enabled. All map/zoom assertions above were performed by navigating directly to the target dashboard's saved-object id instead.

## Test Case Ambiguities

Cross-referencing the test case's own "Known Ambiguities" with discovery's `ambiguities` array:

- **Navigation source mandatory/optional** (test case ambiguity, unresolved): the test case does not say whether all three sources are mandatory. Discovery resolved this partially by confirming a third source ("Accuracy Analysis - Detailed Analysis") simply does not exist in this environment, so only 2 of 3 could ever be tested regardless of interpretation.
- **Target dashboard naming**: test case says "Detailed Map View Dashboard"; real title is "Detailed Map View" (no trailing "Dashboard") — same naming-convention gap pattern seen in CADM-LPM-2825 ("BSA Finder Custom Criteria").
- **New/critical ambiguity surfaced by discovery, not present in the test case's own list**: the "Detailed Map" drill-through button stays disabled with no available data having ground-truth coordinates, meaning the test case's own precondition "Map data is available" does not hold for the *drill-through* mechanism specifically in this environment. This directly caused steps 1-2 to be untestable via the documented UI path.
- **"Boundaries are accurate"** (test case ambiguity, unchanged/unresolved): no reference dataset or exact validation method is defined either in the test case or by discovery; discovery only confirms a boundary polygon is genuinely rendered, not that its shape is geometrically correct.
- **No minimum/maximum zoom level specified** (test case ambiguity, unchanged/unresolved): discovery observed real zoom levels 5-16, comparable to the 5-22 range seen on BSA Finder (CADM-LPM-2827), but no pass/fail threshold is defined by the test case.
- **"Map and Details" title vs. no details-panel assertions supplied** (test case ambiguity, unchanged/unresolved): not addressed by discovery or execution; no separate details-panel checks exist.
- Login/session flakiness noted by discovery as an environment characteristic requiring retry handling — not itself a test case ambiguity but relevant context for interpreting any transient failures.

## Console and Network Errors

Per the execution artifact: `console_errors: []`, `page_errors: []`, `failed_requests: []`, `http_errors: []` — none recorded during test execution.

(Note: discovery's own session separately recorded a benign recurring CSP inline-script warning and a known pattern of 401s on background bootstrap endpoints such as `/api/ism/accountInfo`, `/api/v1/restapiinfo`, `/api/v1/auth/*` — consistent with prior discoveries for this application and not tied to Detailed Map View specifically. These did not reappear in the execution artifact's error lists.)

## Failure Classification

**Test data problem** (carried verbatim from the execution artifact).

The map-display/zoom test (`test_detailed_map_view_shows_map_boundaries_and_supports_zoom`) PASSED in full. The button-based drill-through navigation tests intentionally FAILED for both real source dashboards (Position Finder and Ad hoc Accuracy Analysis) because discovery and execution both confirmed the "Detailed Map" button stays disabled in every configuration tried, with no available record in this environment having populated ground-truth (GTLat/GTLon) ​coordinates. No locator, wait-strategy, or navigation defect was found; this is a confirmed environment/test-data limitation, not an automation defect. Re-running discovery would be required to detect if ground-truth-bearing data becomes available.

## Last Successful Step

`test_detailed_map_view_shows_map_boundaries_and_supports_zoom` fully passed (map displayed, state/county boundaries visible via filter pills/Legend/Cells checkbox, zoom in reaches >=16, zoom out reaches a lower level — covering test case steps 3-9), reached via the same direct saved-object-id navigation discovery itself had to use. The two `test_detailed_map_button_is_disabled_no_ground_truth_data` scenarios (wide_range: Position Finder, narrow_range: Ad hoc Accuracy Analysis) failed as intentionally designed, confirming test case steps 1-2 (open source dashboard -> navigate to Detailed Map View Dashboard via the button) cannot be exercised end-to-end with live data in this environment.

## Artifacts

Screenshots:
- `artifacts/screenshots/tests_test_cadm_lpm_2776_py_test_detailed_map_button_is_disabled_no_ground_truth_data_chromium-wide_range.png`
- `artifacts/screenshots/tests_test_cadm_lpm_2776_py_test_detailed_map_button_is_disabled_no_ground_truth_data_chromium-narrow_range.png`

Traces:
- `artifacts/traces/tests_test_cadm_lpm_2776_py_test_detailed_map_button_is_disabled_no_ground_truth_data_chromium-wide_range.zip`
- `artifacts/traces/tests_test_cadm_lpm_2776_py_test_detailed_map_button_is_disabled_no_ground_truth_data_chromium-narrow_range.zip`

Videos: none recorded.

No credentials, cookies, or tokens were observed in any artifact reviewed for this report; nothing required redaction.
