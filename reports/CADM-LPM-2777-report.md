# Test Execution Report

Test Case: CADM-LPM-2777
Title: Detailed Map - Verify Time Filter and Call Filter in Detailed Map View
Status: FAILED

## Parameter Results

| Test | Result |
|---|---|
| test_horizontal_error_distance_filter_select_and_unselect[wide_range] | PASSED |
| test_horizontal_error_distance_filter_select_and_unselect[narrow_range] | PASSED |
| test_cells_checkbox_select_and_unselect | PASSED |
| test_cell_points_is_a_static_legend_label_not_a_control | PASSED |
| test_reference_date_calendar_has_single_enabled_date | FAILED |

Overall: 4 of 5 scenarios passed. `overall_status` recorded in the execution artifact is `FAILED` because of the single Reference Date scenario failure.

## Discovery Summary

- Target page: "Detailed Map View" dashboard (real title has no trailing "Dashboard" — same naming gap already documented in CADM-LPM-2776's discovery).
- **Same target dashboard as CADM-LPM-2776**, reached via the same direct-navigation-to-saved-object-id fallback (saved-object id `a65deab0-cc8a-11ee-b442-8f3e8755134d`). The real in-app "Detailed Map" drill-through button on Position Finder / Ad hoc Accuracy Analysis was not re-verified live in this test case's discovery — it was already established in CADM-LPM-2776's discovery to be disabled in this environment (no ground-truth-coordinate records), so discovery navigated directly to the dashboard URL instead.
- Dashboard resolves to its own saved default state with `State: TX` / `County: Austin` filter pills pre-applied.
- Full control inventory captured in discovery, including several controls (Macro Cells checkbox, Cell Technology select, Cell Filter select) that are disabled in the DOM by default and out of scope for this test case's criteria.

### What the 3 "call filter" criteria really turned out to be

- **"HorzError > 50m" and "Horizontal Error Distances" are two halves of ONE combined control**, not two independent filters as the flat criteria list implies:
  - A gating checkbox, `id="toggleHorizontalErrorDisatances"` — note this is a real typo in the application itself ("Disatances"), not a typo introduced by discovery or testing — with visible label text "Horizontal Error Distances" (matches that criterion verbatim).
  - A dependent `<select>` (no stable id/test-id; its DOM id is a per-render-generated uuid-like value) that stays disabled until the checkbox above is checked. Its `> 50m` option (value `"50"`) is the real target of the "HorzError > 50m" criterion.
- **"Cell Points" does NOT exist as any interactive control at all.** It is a static, non-interactive Legend text label describing what colored map dots mean. No checkbox/button/select with the accessible name "Cell Points" exists anywhere on the dashboard. This is a genuine test-case/UI mismatch, not resolved by discovery or by picking a "closest" real control.
- The real, separate **"Cells" checkbox** (`#basicCheckboxId2`, sidebar filter panel, label "Cells") is a distinct control from "Cell Points" — different label, different location (sidebar vs Legend) — and toggling it produces no network signal (DOM/layer-visibility only). Discovery explicitly flagged that this should not be silently substituted for "Cell Points" without flagging the mismatch.

## Applied Test Data

From `test_data/CADM-LPM-2777.json`, all values sourced from live observation, none randomly generated:

- **wide_range**: Horizontal Error Distances checkbox must be checked first; select option `> 50m` (value `50`); wait signal `POST /api/cadm-lpm/getViewCalls` (200).
- **narrow_range**: same checkbox precondition; select option `> 150m` (value `150`); same wait signal.
- **unselect**: select reverted to `Select..` (value `""`); same wait signal confirmed to fire on unselect as well as select.
- **reference_date**: only enabled/selectable date in the calendar is `09/09/2025` (aria `day-9`), visible month "September 2025", 34 other dates in the visible grid disabled.
- **cells_checkbox_default**: `false` for both range datasets (Cells checkbox starts unchecked and is exercised independently of the Horizontal Error Distance datasets).

## Assertions

- Horizontal Error Distance select starts disabled — PASSED
- Checking "Horizontal Error Distances" checkbox enables the select — PASSED
- Selecting `> 50m` / `> 150m` fires `POST /api/cadm-lpm/getViewCalls` (200) with expected keys, all list-typed — PASSED (both scenarios)
- Select holds the selected option value — PASSED
- Reverting to `Select..` also fires `getViewCalls` with expected keys and resets select value — PASSED
- Unchecking the gate checkbox disables the select again — PASSED
- "Cells" checkbox starts unchecked, becomes checked, becomes unchecked again — PASSED
- Legend heading and "Cell Points" text label visible — PASSED
- No checkbox/button with accessible name "Cell Points" exists — PASSED
- Reference Date input shows default value `09/09/2025` — PASSED
- Clicking the Reference Date input opens the react-datepicker calendar — **FAILED**: input element is persistently disabled (`disabled=""` attribute present), so it never becomes clickable; the calendar never opens and the remaining single-enabled-date assertions were never reached.

## Result Validation

- `initial_result_count` and `filtered_result_count` are recorded as `null` in the execution artifact (not recorded — this test case does not produce a tabular result-count metric; validation is via network-response shape and DOM state, not row counts).
- The `getViewCalls` POST response body was confirmed by discovery to return empty arrays (`features`, `horizontalErrorPointFeatures`, `horizontalErrorLineFeatures`, `horizontalErrorLabelFeatures`, `IMSI`, `MSISDN`, `IMEI`) for the default `State:TX` / `County:Austin` scope, since there is no call data available for that scope in this environment. The executed test therefore asserts that the response fires deterministically and has the expected keys/shape (all list-typed), **not** that it returns non-empty data. This is consistent with discovery's finding and is not itself a defect — it is a documented test-data limitation of the current environment.

## Map or Visual Validation

- No pixel-level or map-tile visual assertions were part of this test case's executed scenarios; validation for map-affecting controls relied on DOM state (checkbox `checked`/`aria-checked`, select `disabled`/`enabled`) and network response shape, per discovery's explicit guidance (no discrete network call exists for the "Cells" checkbox or for the "Horizontal Error Distances" checkbox by itself).
- The underlying MapLibre GL map, tile layer, Legend, and boundary polygon were reused/discovered in CADM-LPM-2776 and not re-verified in depth here.

## Test Case Ambiguities

Cross-referencing the test case's own "Known Ambiguities" section against `discovery.ambiguities`:

- Test case: "does not define the expected map state for each individual call filter" — confirmed still unresolved by discovery; no expected-state definition was found live.
- Test case: "does not specify whether multiple call filters must be tested together" — confirmed still unresolved.
- Test case: "does not state how dates with no BSA data should appear or behave" — confirmed still unresolved; discovery could not exercise this since only one date is enabled at all.
- Test case: "expected dashboard behavior after selecting a Reference Date is not explicitly provided" — confirmed still unresolved; moot for this run since the input became disabled before any date-selection could occur (see Failure Classification).

Additional ambiguities/defects raised only in `discovery.ambiguities` (not present in the test case's own list):

- "Cell Points" criterion does not correspond to any real, distinctly-labeled interactive control — recommended by discovery to be treated as a **test case ambiguity/defect** against the actual control inventory, not silently mapped to the "Cells" checkbox.
- "HorzError > 50m" and "Horizontal Error Distances" are two parts of one combined mechanism rather than two independent, separately-testable filters as the flat criteria list implies.
- The Horizontal Error Distance select has no stable id/test-id — only a structural "select containing option text `> 50m`" locator was reliable across repeated navigations.
- `getViewCalls` always returning empty arrays in this environment flagged as a likely **Test data problem** if a future test asserts non-empty results.
- Reference Date calendar's single-enabled-date pattern mirrors the same pattern already seen for BSA Finder in CADM-LPM-2825/2773 — discovery treated this as an environment/data characteristic, not a defect, at discovery time (see Failure Classification for how this changed by execution time).
- "Macro Cells" checkbox is disabled in the DOM and cannot be toggled in this environment.

## Console and Network Errors

- Console: benign CSP warning ("Executing inline script violates the following Content Security Policy directive 'script-src 'unsafe-eval' 'self''") — same pattern seen in every prior discovery/execution for this app.
- Page errors: none recorded.
- Failed requests: none recorded.
- HTTP errors: recurring 401s on `/api/ism/accountInfo`, `/api/v1/restapiinfo`, `/api/v1/configuration/account*`, `/api/v1/auth/*`, `/api/role-base-button-settings` — same known-benign background bootstrap-call pattern documented in prior discoveries (CADM-LPM-2825/2776/2827) for this application; not tied to this dashboard's own functionality.
- No secrets, credentials, cookies, or tokens were observed in any artifact read for this report.

## Failure Classification

**Application defect** (carried over verbatim from the execution artifact).

This is the key finding of this test case. Discovery originally found that clicking the Reference Date input opens a react-datepicker calendar with exactly one enabled date (the `09/09/2025` default) — the same single-enabled-date pattern already documented for BSA Finder in CADM-LPM-2825/2773 — and discovery recorded `click_opens_calendar: true` with a locator confirmed to work. By the time test-runner-agent executed the test, the Reference Date input itself had become **persistently disabled** (`disabled=""` attribute present in the live DOM), so the calendar can no longer even be opened at all. This was verified over a 15-second observation window, ruling out a load-timing race or transient rendering delay. This is a genuine regression in the application between discovery time and test-run time — not a flaky automation issue, and not softened to any other classification.

## Last Successful Step

`test_reference_date_calendar_has_single_enabled_date`: navigated to the Detailed Map View dashboard and confirmed the Reference Date input's default value (`09/09/2025`) is displayed; the input's disabled state prevented any further interaction (calendar never opened; single-enabled-date assertions were never reached).

The other four scenarios (Horizontal Error Distance wide/narrow range, Cells checkbox, Cell Points static-label check) completed successfully in full, including all their internal assertions.

## Artifacts

- `test_cases/CADM-LPM-2777.md`
- `artifacts/discovery/CADM-LPM-2777-discovery.json`
- `test_data/CADM-LPM-2777.json`
- `artifacts/execution/CADM-LPM-2777-execution.json`
- Screenshot: `artifacts/screenshots/tests_test_cadm_lpm_2777_py_test_reference_date_calendar_has_single_enabled_date_chromium.png`
- Trace: `artifacts/traces/tests_test_cadm_lpm_2777_py_test_reference_date_calendar_has_single_enabled_date_chromium.zip`
- Videos: none recorded

### Automation-only fixes applied during test-running (not behavior changes)

- EUI checkboxes render their real native `<input>` visually hidden off-screen with a `<label>` acting as the actual click target; test automation was adjusted to click the label instead of the input. This is a locator-mechanics fix only and does not alter or weaken any assertion.
- A bounded 3-attempt retry was added around the direct-dashboard-navigation flow, addressing the intermittent navigation flakiness (`net::ERR_ABORTED` mid-navigation / redirect back to login) that discovery itself had already flagged as present in this environment (see discovery locators notes and CADM-LPM-2776's discovery). This is an automation-robustness fix, not a change to what is being verified, and did not affect or mask the Reference Date failure, which was reproduced consistently regardless of retry.
