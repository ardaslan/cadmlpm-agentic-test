# Test Execution Report

Test Case: CADM-LPM-2774
Title: BSA Finder - Filtering by Map - Custom Criteria
Status: PASSED

## Parameter Results

| Test function | Result |
|---|---|
| test_custom_criteria_filters_bsa_cells_and_map[wide_range] | PASSED |
| test_custom_criteria_filters_bsa_cells_and_map[narrow_range] | PASSED |
| test_reset_filters_clears_custom_criteria_and_restores_baseline | PASSED |
| test_state_filter_via_decoded_market_area_criteria | PASSED |
| test_map_click_viewport_filter_is_not_deterministic_state_select | PASSED |

Overall: 5/5 test functions passed. `overall_status` in the execution artifact is `PASSED`.

## Discovery Summary

- Target page: BSA Finder dashboard (`opensearch-dashboard` application), reached via Dashboards listing → "BSA Finder" link.
- The "BSA Finder Custom Criteria" panel exposes the 7 fields named in the test case's Criteria section as EuiDualRange (Antenna Latitude, Antenna Longitude, Antenna Range, TxPower) and EuiSelect (Network Band, Contains Repeaters, PRS Bandwidth) controls, located structurally (no test-id/aria-label) by row label text. Live bounds/options for all fields were re-verified in this discovery run and found unchanged from prior CADM-LPM-2825 discovery.
- A "Reset Filters" button scoped to the Custom Criteria panel resets these fields and confirmed to also clear a map-viewport bounding-box filter if one was active, returning the results grid to the baseline "500 items" text.
- Results grid (BSA Finder Results panel) truncates its displayed item-count text at "500 items" when the true match count exceeds 500; the true count and full field values must be read from the underlying `POST /internal/search/opensearch` response body.
- **Map click vs. state/county filtering — key distinction surfaced by discovery:**
  - The literal test-case interaction ("select a specific state or county on the map") is **not** implemented as a discrete administrative-boundary click-select. There is no separate clickable state/choropleth layer.
  - What map clicks actually do: they sometimes (non-deterministically) trigger the app's `moveend`-style handler, issuing a new search filtered by a **lat/long bounding box matching the current map viewport** — not a State/County field match. This fired on only 2/5 and 3/5 clicks across two discovery runs, with no correlation to click position, and a firing click was observed to return hits spanning **two different states (IL and MI)** in one sample, not a single state or county.
  - The real, deterministic mechanism for filtering by state/county is the **Search Criteria panel's Area Criteria control**, using the "FCC Compliance Area" category (note: discovery's prose originally pointed at "Decoded Market", which was later corrected — see Applied Test Data / Failure Classification notes), which reveals real, working State and County dropdowns. Selecting a state here shrinks the result set and every returned hit's State field matches deterministically. This mechanism is confirmed unlinked from the map: after a map click, the Search Criteria panel's State select remained empty.

## Applied Test Data

Source: `test_data/CADM-LPM-2774.json` (after two rounds of correction — see below).

**wide_range**: antenna_latitude 20–64, antenna_longitude -159..-68, antenna_range 5–24000, tx_power 15–78, network_band "13", contains_repeaters "0", prs_bandwidth "bw50".

**narrow_range**: antenna_latitude 46–47, antenna_longitude -123..-122, antenna_range 7000–8000, tx_power 60–70, network_band "13", contains_repeaters "0", prs_bandwidth "bw50" (derived from a live-reverified real record: AntLat=46.452151, AntLong=-122.844793, AntHorizontalRange=7500, TxPower=64.48, NetworkBand=13, ContainsRepeaters=0, PRSBandwidth=bw50, State=WA, County=Lewis — 104 matching records confirmed live).

**state_county_selection**: area_criteria_category "FCC Compliance Area", state_option_text "Michigan (MI)" (county options are populated dynamically after state selection and were not enumerated in discovery).

**Test-data corrections applied (per execution artifact `notes.test_data_corrections_applied` — real live-data-verification fixes, not application defects, not glossed over):**

1. `wide_range.tx_power_max` was originally 80.68, exceeding the live TxPower field's actual max of 80 (a `<input type=number>` with step=1); the browser silently rejected the out-of-range value and no change/search event ever fired (would have caused a 30s timeout). Corrected to 15–78, the same margin already proven safe in CADM-LPM-2825/2827.
2. `wide_range.network_band/contains_repeaters/prs_bandwidth` were originally n261/0/bw50; n261 (5G/NR band) records frequently have null ContainsRepeaters/PRSBandwidth live, so this combination was corrected to 13/0/bw50 to target a live-confirmed record type where all three fields are populated together.
3. `wide_range.antenna_latitude/longitude/range` were originally set to the exact raw aggregated min/max bounds (e.g. 19.0368726/64.96707), which is a silent no-op because it equals the control's current default value — no change event fires. Corrected to an inset margin from the true bounds (lat 20–64, long -159..-68, range 5–24000).
4. `narrow_range`'s original numeric bounds were centered on a Michigan sample record whose ContainsRepeaters/PRSBandwidth were found to be null in current live data, so applying `ContainsRepeaters='0'` legitimately zeroed the result set — a genuine test-data problem, not an automation bug. Replaced with the live-reverified, fully-populated WA/Lewis record described above (104 matching records confirmed).
5. `state_county_selection.area_criteria_category` was corrected from "Decoded Market" to "FCC Compliance Area" after test-runner-agent found live that "Decoded Market" reveals unrelated Market Id/LRAMarket Id/Cell Id/Sector Id fields, not State/County.

All corrections were verified against live network responses and real record counts before being applied; none were guessed, per the execution artifact.

## Assertions

Per `artifacts/execution/CADM-LPM-2774-execution.json`:

- Custom Criteria panel visible, unfiltered raw record count > 0, map visible before filtering.
- Each of the 7 Custom Criteria filter fields never widens the result count when applied cumulatively.
- Filtered result count >= 1 and < unfiltered count; every returned hit's TxPower/NetworkBand/ContainsRepeaters/PRSBandwidth/AntLat/AntLong/AntHorizontalRange matches the applied criteria bounds, and AntPoint matches AntLat/AntLong; map and rendered item count remain valid — passed for both wide_range and narrow_range after the test-data corrections above.
- Reset Filters test: applying all 7 Custom Criteria fields (each awaited individually) shrinks the result count from baseline; clicking Reset Filters returns the total to the exact unfiltered baseline and reverts the TxPower/Network Band field values.
- State filter test: selecting State='Michigan (MI)' via the Search Criteria panel's Area Criteria secondary State select shrinks the result count from baseline, and every returned hit's State field equals 'MI'; map remains visible.
- Map-click test: at least one of 5 varied map-canvas clicks fired a new `POST /internal/search/opensearch` request; the test asserts only that a search fired and the map remained visible — deliberately not that the result set matches a single state/county, per the documented non-determinism.

## Result Validation

- Initial (unfiltered) result count: 2,900,080 (per execution artifact `initial_result_count`).
- `filtered_result_count` is recorded as `null` in the execution artifact — the per-scenario filtered counts are not separately captured there; per-field validation is described qualitatively in the assertions list above (filtered count >= 1 and < unfiltered baseline, per-hit field matching, and Reset Filters exactly restoring the baseline count).
- All 5 test functions/scenarios passed their result-count and field-matching assertions.

## Map or Visual Validation

- Map component: MapLibre GL canvas (`canvas.maplibregl-canvas, canvas.mapboxgl-canvas`), raster XYZ tiles from `tile.openstreetmap.org`.
- Map visibility was asserted before and after filtering in the Custom Criteria scenarios, and after the state-filter and map-click scenarios.
- The map-click scenario specifically validates the **non-deterministic viewport bounding-box behavior** described in Discovery Summary above: at least 1 of 5 clicks must fire a new search request; the test does not (and per discovery, correctly cannot) assert that the resulting data belongs to a single selected state or county, since a firing click was observed to return multiple states (IL and MI) in one bounding-box sample.
- No discrete state/county choropleth click-select layer exists in the application; this was confirmed by both discovery and reflected accurately in the test's design (a separate, deterministic test targets the Search Criteria panel's Area Criteria State/County dropdowns instead).

## Test Case Ambiguities

Cross-referencing the test case's own "Known Ambiguities" section against `discovery.json`'s `ambiguities` array:

1. **Test case: "The source test case does not specify which state or county must be selected."** → Discovery resolved this by deriving `state_option_text: "Michigan (MI)"` from a real sample record's State field, used in the "FCC Compliance Area" State/County selection path.
2. **Test case: "The expected map behavior after reset is not explicitly stated."** → Discovery confirmed Reset Filters clears both the 7 named Custom Criteria fields and any active map-viewport (AntLong/AntLat range) filter, restoring the baseline "500 items" count; this is documented and asserted by `test_reset_filters_clears_custom_criteria_and_restores_baseline`.
3. **Test case: "The source test case does not define exact filter values."** → Resolved via `test_data/CADM-LPM-2774.json`, itself corrected twice during execution (see Applied Test Data).
4. **Discovery-only ambiguity (not in test case, but material):** Step 7's literal wording ("select a specific state or county on the map") describes an interaction that discovery could **not** confirm exists as a discrete click-select. Discovery treated this as two distinct, separately-assertable behaviors: (a) the non-deterministic map-viewport bounding-box filter (real, but does not cleanly match "a specific state or county" — can span multiple states or none), and (b) the Search Criteria panel's Area Criteria → FCC Compliance Area → State/County dropdowns (real, deterministic, and very likely what the test-case prose imprecisely describes). Both were implemented as separate test functions rather than conflating them into one assertion.
5. **Discovery-only ambiguity:** Non-determinism of the map-viewport click filter (2/5 and 3/5 firing rates across two runs) makes it unsuitable for a deterministic pass/fail assertion keyed to a specific click coordinate or expected state; the test instead asserts only that a search fires at least once across 5 attempts, per discovery's explicit recommendation.
6. **Discovery-only ambiguity (cosmetic only, not functional):** Test case Criteria wording "Contains Repeater" (singular) and "TX Power" (spaced) do not exactly match live UI labels "Contains Repeaters" (plural) and "TxPower" (no space).
7. **Discovery-only ambiguity (out of scope):** The Reference Date panel exists on the same dashboard but is not one of the 7 listed Custom Criteria fields and is untouched by this test case.

## Console and Network Errors

Execution artifact (`artifacts/execution/CADM-LPM-2774-execution.json`) reports empty arrays for all of the following during test execution: `console_errors: []`, `page_errors: []`, `failed_requests: []`, `http_errors: []`.

For reference, discovery-phase browsing (a separate exploratory run, not part of the actual test execution) did observe some console/network noise, noted here for completeness only:
- A CSP inline-script violation warning.
- A brief window of 401 Unauthorized responses (`/api/ism/accountInfo`, `/api/v1/restapiinfo`, `/api/v1/configuration/account`, `/api/v1/auth/dashboardsinfo`, `/api/role-base-button-settings`, `/api/v1/auth/type`) occurring during the pre-login/redirect window — consistent with pre-authentication timing, not an execution-time failure.
- One aborted `POST /internal/search/opensearch` request (`net::ERR_ABORTED`), attributed by discovery to request-cancellation from rapid re-querying during a reload, not an application defect signal.

No credentials, cookies, or tokens were observed in any artifact read for this report.

## Failure Classification

`failure_classification` in the execution artifact is an empty string (`""`), consistent with `overall_status: PASSED` — no failure occurred, so no classification applies. Carried over verbatim, not inferred.

## Last Successful Step

Per the execution artifact's `last_successful_step` field:

"All 5 test functions (7 parametrized+standalone scenarios collapse to 5 pytest node ids) passed end to end: Custom Criteria filtering (wide_range and narrow_range), Reset Filters restoring baseline, state filtering via Area Criteria's FCC Compliance Area -> State select, and the map-click bounding-box filter firing at least once across 5 attempts."

## Artifacts

The execution artifact records empty arrays for `screenshots`, `traces`, and `videos` — no such files were captured/referenced for this run.

Referenced artifact files consulted for this report:
- `test_cases/CADM-LPM-2774.md`
- `artifacts/discovery/CADM-LPM-2774-discovery.json`
- `test_data/CADM-LPM-2774.json`
- `artifacts/execution/CADM-LPM-2774-execution.json`

Additional non-assertion notes recorded in the execution artifact (`notes.automation_fixes_applied`), included here for transparency though they are automation-only fixes, not application defects:
- `pages/bsa_finder_page.py select_decoded_market_state()`: corrected the Area Criteria category string from "Decoded Market" to "FCC Compliance Area" to match live-verified behavior.
- `tests/test_cadm_lpm_2774.py test_reset_filters_clears_custom_criteria_and_restores_baseline`: replaced a single batched `wait_for_search_response` call wrapping all 7 field mutations with one per-field call, fixing a race condition where only the first response was awaited; this did not change any assertion.
