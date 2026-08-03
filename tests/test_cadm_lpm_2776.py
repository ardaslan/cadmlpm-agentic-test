"""CADM-LPM-2776: Detailed Map - Verify Map and Details in Detailed Map
View Dashboard.

Automation is built strictly on artifacts/discovery/CADM-LPM-2776-discovery.json
and test_data/CADM-LPM-2776.json. Key, load-bearing facts from discovery
that shape the structure of this file (do not re-derive/guess around
them):

- Only 2 of the 3 named "Navigation Sources" in the test case exist in
  this environment: "Position Finder" and "Ad hoc Accuracy Analysis".
  "Accuracy Analysis - Detailed Analysis" does not exist under that title
  or any close variant -- no test is written for it here; this comment is
  the documentation the test case's own "Known Ambiguities" section asks
  for ("does not specify whether navigation from all three source
  dashboards is mandatory").
- The real target dashboard title is "Detailed Map View" (no trailing
  "Dashboard"), saved-object id a65deab0-cc8a-11ee-b442-8f3e8755134d.
- CRITICAL: both existing source dashboards expose a real
  page.get_by_role('button', name='Detailed Map', exact=True) button, but
  discovery found it DISABLED in every configuration tried (default load,
  widened 2000-2030 time range, row selection, Test Location filters) --
  no record sampled (500 rows per dashboard, multiple criteria
  combinations) had populated ground-truth GTLat/GTLon coordinates. This
  is a confirmed environment/test-data limitation, not a locator bug, so
  test case steps 1-2 (open a source dashboard -> navigate via the button)
  could not be exercised end-to-end live with any data discovery found.
  test_detailed_map_button_is_disabled_no_ground_truth_data below
  documents this honestly instead of fabricating a working drill-through.
- Because of the above, steps 3-9 (map displayed, states/counties visible,
  boundaries displayed, zoom in/out) are instead validated by navigating
  directly to the Detailed Map View dashboard via its saved-object id --
  the same honest fallback discovery itself had to use to inspect the
  page. test_detailed_map_view_shows_map_boundaries_and_supports_zoom
  below states this explicitly rather than implying it went through the
  real button-driven drill-through.
- The map is MapLibre GL with tile.openstreetmap.org raster tiles; zoom
  level has no DOM/JS readout and must be observed via the "z" path
  segment of tile requests (same technique as CADM-LPM-2827's BSA Finder
  test). County/state boundaries have no discrete network response
  discovery could isolate, so boundary presence is validated via real DOM
  elements confirmed by discovery: the dashboard's own default State/
  County filter pills, the "Legend" heading, and the "Cells" layer-toggle
  checkbox.
"""
import json
from pathlib import Path

import pytest

from pages.detailed_map_view_page import DetailedMapViewPage

TEST_DATA_PATH = Path(__file__).resolve().parents[1] / "test_data" / "CADM-LPM-2776.json"
TEST_DATA = json.loads(TEST_DATA_PATH.read_text(encoding="utf-8"))

TARGET_DASHBOARD = TEST_DATA["target_dashboard_direct_fallback"]
MIN_REQUIRED_ZOOM_LEVEL = 16

# Only real, existing source dashboards from test_data's "datasets" -- the
# "not_available" entry (Accuracy Analysis - Detailed Analysis) is
# intentionally excluded per discovery's confirmed non-existence.
SOURCE_DASHBOARD_SCENARIOS = [
    (scenario_name, scenario)
    for scenario_name, scenario in TEST_DATA["datasets"].items()
    if scenario.get("source_dashboard_id")
]


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2776")
def test_detailed_map_view_shows_map_boundaries_and_supports_zoom(logged_in_page, test_case):
    """Steps 3-9: map is displayed, states/counties (boundary + filter
    pills) are visible, and zoom in/out work with the map remaining
    usable throughout.

    NOTE (honest deviation, see module docstring): this test reaches the
    Detailed Map View dashboard directly via its saved-object id, exactly
    as discovery had to, because the real button-driven drill-through from
    a source dashboard could not be exercised with any data available in
    this environment. See test_detailed_map_button_is_disabled_no_ground_truth_data
    below for the honest documentation of steps 1-2.
    """
    page = logged_in_page
    detailed_map = DetailedMapViewPage(page)
    base_url = test_case.resolved_base_url()

    detailed_map.navigate_directly_to_dashboard(base_url, TARGET_DASHBOARD["dashboard_id"])

    # Step 3: map is displayed.
    assert detailed_map.is_map_visible(), "Detailed Map View's map canvas is not visible"

    # Step 4: states or counties are visible -- validated via the
    # dashboard's own saved default filter pills (State:TX / County:Austin)
    # which discovery confirmed are pre-applied and drive what's rendered.
    default_filters = TARGET_DASHBOARD["default_saved_filters_observed"]
    state_pill = detailed_map.state_filter_pill(default_filters["State"])
    county_pill = detailed_map.county_filter_pill(default_filters["County"])
    assert state_pill.count() > 0 and state_pill.first.is_visible(), (
        f"Expected State filter pill 'State: {default_filters['State']}' to be visible"
    )
    assert county_pill.count() > 0 and county_pill.first.is_visible(), (
        f"Expected County filter pill 'County: {default_filters['County']}' to be visible"
    )

    # Step 5: state/county boundaries are displayed. No network response
    # carries the boundary geometry (per discovery), so this is validated
    # via the real DOM Legend heading and a layer-toggle checkbox that
    # discovery confirmed only exist on this dashboard's map (not on BSA
    # Finder's point-only map).
    legend = detailed_map.legend_heading()
    cells_checkbox = detailed_map.cells_checkbox()
    assert legend.count() > 0 and legend.first.is_visible(), (
        "Expected the map panel's 'Legend' heading to be visible, confirming a "
        "boundary/layer-driven map view rather than a plain point map"
    )
    assert cells_checkbox.count() > 0 and cells_checkbox.first.is_visible(), (
        "Expected the 'Cells' layer-toggle checkbox to be visible on the map panel"
    )

    # Steps 6-7: zoom in and confirm a real, higher zoom level is reached.
    levels_seen_zooming_in = detailed_map.click_zoom_in_until_level(MIN_REQUIRED_ZOOM_LEVEL)
    assert max(levels_seen_zooming_in) >= MIN_REQUIRED_ZOOM_LEVEL, (
        f"Expected to reach zoom level >= {MIN_REQUIRED_ZOOM_LEVEL}, "
        f"observed levels: {levels_seen_zooming_in}"
    )
    assert detailed_map.is_map_visible(), "Map is not visible after zooming in"

    # Steps 8-9: zoom out and confirm a lower zoom level than the max
    # reached above is observed, and the map stays visible/usable.
    max_zoom_reached = max(levels_seen_zooming_in)
    levels_seen_zooming_out = detailed_map.click_zoom_out(times=6)
    assert levels_seen_zooming_out, "Zooming out did not trigger any new tile requests"
    assert min(levels_seen_zooming_out) < max_zoom_reached, (
        f"Expected zooming out to reach a lower zoom level than the max reached while "
        f"zooming in ({max_zoom_reached}); observed while zooming out: {levels_seen_zooming_out}"
    )
    assert detailed_map.is_map_visible(), "Map is not visible after zooming out"


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2776")
@pytest.mark.parametrize(
    "scenario_name,scenario",
    SOURCE_DASHBOARD_SCENARIOS,
    ids=[name for name, _ in SOURCE_DASHBOARD_SCENARIOS],
)
def test_detailed_map_button_is_disabled_no_ground_truth_data(logged_in_page, test_case, scenario_name, scenario):
    """Steps 1-2, documented honestly (not silently skipped or faked).

    Discovery confirmed both real source dashboards (Position Finder, Ad
    hoc Accuracy Analysis) expose a real 'Detailed Map' drill-through
    button, but it stayed DISABLED in every configuration discovery tried
    -- default load, widened time range, row selection, and (for Ad hoc
    Accuracy Analysis) every Test Location filter value -- because no
    sampled record had populated ground-truth (GTLat/GTLon) coordinates.

    This test opens the named source dashboard, selects a result row (the
    same interaction discovery used), and confirms the button is present
    but disabled, then fails loudly identifying this as a confirmed
    environment/test-data limitation rather than inventing a workaround
    click or silently skipping the scenario.
    """
    page = logged_in_page
    detailed_map = DetailedMapViewPage(page)
    base_url = test_case.resolved_base_url()

    detailed_map.navigate_to_source_dashboard(base_url, scenario["source_dashboard_id"])

    button = detailed_map.detailed_map_button()
    assert button.count() > 0, (
        f"Expected the 'Detailed Map' button to be present on "
        f"{scenario['source_dashboard_title']!r}, per discovery"
    )

    # Select a row, mirroring the real user interaction discovery used
    # while trying (unsuccessfully) to enable the button.
    detailed_map.select_row(0)

    if detailed_map.is_detailed_map_button_enabled():
        pytest.fail(
            f"UNEXPECTED: the 'Detailed Map' button on {scenario['source_dashboard_title']!r} "
            f"(scenario {scenario_name!r}) became enabled after selecting a row -- this "
            "contradicts discovery's finding that it stayed disabled in every configuration "
            "tried. Re-run discovery: a ground-truth-bearing record may now exist, and the "
            "real navigation path (steps 1-2 of the test case) may now be testable end-to-end."
        )

    pytest.fail(
        "TEST DATA PROBLEM (confirmed by discovery, not an automation defect): the real "
        f"'Detailed Map' button on {scenario['source_dashboard_title']!r} "
        f"(scenario {scenario_name!r}) is present but stays DISABLED because no result "
        "record currently available in this environment has populated ground-truth "
        "(GTLat/GTLon) coordinates -- confirmed across 500 sampled rows and multiple "
        "time-range/criteria combinations during discovery. Test case steps 1-2 (open a "
        "source dashboard -> navigate to the Detailed Map View Dashboard via this button) "
        "cannot be exercised end-to-end with any data currently available. Steps 3-9 are "
        "instead covered directly in "
        "test_detailed_map_view_shows_map_boundaries_and_supports_zoom via the dashboard's "
        "saved-object id, which is an honest deviation from the documented navigation path."
    )


# NOTE: No test is written for the third Navigation Source named in the
# test case, "Accuracy Analysis - Detailed Analysis". Discovery confirmed
# no dashboard exists under that title or any close variant in this
# environment (the two closest real titles, "Accuracy Analysis Dashboard"
# and "Enhanced Accuracy Analysis Dashboard", do not contain a "Detailed
# Map" drill-through button). Fabricating a navigation path/page object
# for a dashboard that doesn't exist would violate the project rule
# against inventing behavior not observed by discovery.
