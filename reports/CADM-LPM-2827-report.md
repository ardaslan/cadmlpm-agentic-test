# Test Execution Report

Test Case: CADM-LPM-2827
Title: User can zoom and navigate the BSA Finder map
Status: FAILED

## Parameter Results

This test case has no criteria-value parametrization (unlike CADM-LPM-2825's
wide_range/narrow_range) -- it's a map zoom/pan interaction test. Two
independent tests were generated:

| Test | Result |
|---|---|
| `test_map_displays_results_and_supports_zoom` | PASSED |
| `test_click_state_to_navigate_is_not_observed` | FAILED (intentional -- documents an unconfirmed/likely-unimplemented behavior; see below) |

## Discovery Summary

Source: `artifacts/discovery/CADM-LPM-2827-discovery.json`
(`scripts/discover_cadm_lpm_2827.py`).

- Login and navigation to the BSA Finder dashboard reuse the path already
  confirmed for CADM-LPM-2825 (Home -> dismiss "new look & feel" modal ->
  toggle nav -> Dashboards -> BSA Finder tile).
- The map is **MapLibre GL** (not Mapbox GL as first assumed), rendering
  raster XYZ tiles from `tile.openstreetmap.org`.
- Real, stable zoom control locators found:
  - Zoom in: `page.get_by_role("button", name="Zoom in")`
    (`button.maplibregl-ctrl-zoom-in`)
  - Zoom out: `page.get_by_role("button", name="Zoom out")`
    (`button.maplibregl-ctrl-zoom-out`)
  - A third control, `page.get_by_role("button", name="Reset bearing to
    north")`, only resets map rotation -- not zoom or pan -- and is not
    relevant to this test case.
- No DOM element or exposed JS map instance reports the numeric zoom level
  directly. The only reliable signal found: the `z` path segment of
  `tile.openstreetmap.org/{z}/{x}/{y}.png` network requests. This is what
  the generated test watches to confirm zoom level.
- Confirmed by live interaction: repeatedly clicking "Zoom in" reaches tile
  zoom level **22** (well above the test case's required minimum of 16)
  before the button becomes disabled. "Zoom out" reliably reaches lower
  zoom levels, confirming the view widens.
- Clicking the map at a state-covered position (California/Nevada area, at
  the default US-wide view) produced **no observable change**: no new tile
  zoom-level request and no change in the scale control's displayed
  distance. The map has only a base raster tile layer and point markers
  for BSA cell results -- no separate clickable state/choropleth vector
  layer was found.

## Applied Test Data

`test_data/CADM-LPM-2827.json` -- no filter criteria apply to this test
case; the recorded data is the real, observed zoom bounds:

```json
{
  "min_required_zoom_level": 16,
  "confirmed_max_zoom_level_reached": 22
}
```

## Assertions

See `artifacts/execution/CADM-LPM-2827-execution.json` -> `assertions` for
the full list. Summary:

- Map visible on load: PASSED
- Initial result count > 0 (2,900,080): PASSED
- At least one initial result has a parseable map location (`AntPoint`):
  PASSED
- Zoom-in reaches level >= 16 (reached 22): PASSED
- Scale control changes after zooming in: PASSED
- Zoom-out reaches a lower level than the max reached zooming in: PASSED
- Map still visible after zoom interactions: PASSED
- Clicking a visible state changes the map (zoom level or scale text):
  **FAILED** -- no change observed

## Result Validation

Test steps 1-7 (map displays result locations; zoom in to at least level
16; zoom out to a wider view) are fully validated against live, real
network signals (tile request zoom levels) rather than assumptions about
DOM state. This is a genuine pass, not a relaxed assertion.

## Map or Visual Validation

The map is WebGL/canvas-rendered (MapLibre GL), so validation could not
rely on counting DOM marker elements. Two independent signals were used
instead:
1. The initial `POST /internal/search/opensearch` response's `AntPoint`
   field on returned records, confirming the map has real location data to
   render.
2. Live tile-request zoom levels as the ground truth for "did the map
   actually zoom", since no DOM zoom-level indicator exists.

## Test Case Ambiguities

From `artifacts/discovery/CADM-LPM-2827-discovery.json` -> `ambiguities`
(cross-referenced with the test case's own "Known Ambiguities" section,
which already flagged that zoom-level display and out-of-view region lists
were unspecified):

- **Steps 8-9 / Expected Results** ("Clicking a visible state zooms into
  the selected state"): live testing found no such behavior. A single
  click on a state-covered map area produced no tile zoom-level change and
  no scale-control change. The map has no separate clickable
  state/choropleth layer -- only a base tile layer and point markers.
- **Steps 10-11** (clicking an out-of-view territory like Alaska to
  auto-navigate): not attempted, since the prerequisite plain-state-click
  behavior (steps 8-9) already does not work.
- This does **not** block the rest of the test case: steps 1-7 are fully
  confirmed and automated independently, and did not depend on the
  state-click behavior.
- The generated test (`test_click_state_to_navigate_is_not_observed`)
  deliberately fails with a clear message rather than inventing the
  missing behavior to force a pass, or silently skipping it.

## Console and Network Errors

- Console: one recurring CSP `script-src` warning (also seen during
  CADM-LPM-2825 discovery, appears benign/pre-existing) and `401
  Unauthorized` console messages tied to the HTTP errors below.
- HTTP errors: several `401` responses from `/api/ism/accountInfo`,
  `/api/v1/restapiinfo`, `/api/v1/configuration/account` -- these occur
  during the login transition (before the session cookie is fully
  established) and were also observed during CADM-LPM-2825 discovery; they
  did not block reaching the BSA Finder dashboard or any assertion in this
  test case.
- No failed (network-error-level) requests were recorded.

## Failure Classification

**Test case ambiguity.**

The failing assertion is not caused by a bug in the automation (locators,
waits, fixtures all work correctly, as proven by the 7 passing assertions
in the sibling test) and is not confidently classifiable as an application
defect either, since the test case never specifies *how* a user is
expected to trigger "clicking a state" (a real polygon layer, a marker, a
different gesture?). It is reported as-is rather than forced into either
category.

## Last Successful Step

`test_map_displays_results_and_supports_zoom` passed in full (map display,
zoom-in to >=16, zoom-out widening). The failure occurred in the separate
test documenting the click-to-navigate-to-state gap (steps 8-11).

## Artifacts

- Discovery: `artifacts/discovery/CADM-LPM-2827-discovery.json`
- Discovery screenshots: `artifacts/discovery/2827_*.png`
- Test data: `test_data/CADM-LPM-2827.json`
- Test file: `tests/test_cadm_lpm_2827.py`
- Execution result: `artifacts/execution/CADM-LPM-2827-execution.json`
- Failure screenshot:
  `artifacts/screenshots/tests_test_cadm_lpm_2827_py_test_click_state_to_navigate_is_not_observed_chromium.png`
- Failure trace:
  `artifacts/traces/tests_test_cadm_lpm_2827_py_test_click_state_to_navigate_is_not_observed_chromium.zip`
  (open with `playwright show-trace <path>`)

## Automation defects found and fixed during this run

Two pre-existing automation bugs in the shared infrastructure (not
specific to this test case) were found and fixed while getting this test
case running:

1. `conftest.py` was missing the `data-test-subj` test-id-attribute
   configuration after the `agentic-test` infrastructure refactor, which
   broke `get_by_test_id("user-name")`/`get_by_test_id("password")` for
   **every** login-dependent test, including CADM-LPM-2825's. Fixed by
   restoring a session-scoped autouse fixture. CADM-LPM-2825's test suite
   was re-run after the fix and still passes (3/3).
2. The "new look & feel" modal dismiss logic in
   `pages/bsa_finder_page.py` used a wait that was occasionally too short
   under real latency. Increased the timeout and added one bounded retry.
