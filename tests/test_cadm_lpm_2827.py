"""CADM-LPM-2827: User can zoom and navigate the BSA Finder map

Automation of the manual test case's steps 1-7 (map displays result
locations, zoom in reaches at least a target zoom level, zoom out widens
the view), which discovery
(artifacts/discovery/CADM-LPM-2827-discovery.json, freshly re-run) confirmed
are real, working behaviors of the BSA Finder dashboard's MapLibre GL map,
observed via:
  - the "z" path segment of tile.openstreetmap.org/{z}/{x}/{y}.png network
    requests (no DOM element exposes the numeric zoom level directly), and
  - the .maplibregl-ctrl-scale control's text, a secondary, human-readable
    UI-level signal that also changes with zoom (e.g. "500 mi" -> "500 ft").

Test data (test_data/CADM-LPM-2827.json) provides two real, live-confirmed
zoom scenarios instead of numeric filter ranges (this test case has no
filter criteria): "wide_range" exercises the full zoom range end to end
(default -> max zoom 22 -> back out), and "narrow_range" exercises the test
case's minimum required threshold (zoom level 16) before zooming out a few
steps.

Test case ambiguity/gap (reported, not silently resolved): steps 8-11 and
their matching Expected Results claim that clicking a visible state (or an
out-of-view territory like Alaska) zooms/navigates the map to that
location. Fresh live discovery testing again found no such behavior:
clicking the map at a state-covered position (fraction 0.15, 0.55) produced
no tile zoom-level change (it did incidentally fire one POST
/internal/search/opensearch request, which discovery attributes to
MapLibre's own click/inertia handling rather than a real click-to-zoom
feature), and clicking near an out-of-view region position (fraction 0.03,
0.15, approximating Alaska) also produced no observed zoom-level change.
The map is a plain raster-tile (OpenStreetMap) MapLibre GL map with only
point markers for BSA cell results -- there is no separate clickable
state/choropleth layer, and no alternate trigger for this interaction was
found during discovery. We do not invent the missing behavior to make an
assertion pass; see test_click_state_to_navigate_is_not_observed and
test_click_out_of_view_region_to_navigate_is_not_observed below, which fail
loudly with a clear explanation instead of silently skipping or fabricating
a pass.

Known automation-defect note (out of this file's scope to fix, per project
agent boundaries): discovery additionally found that pages/login_page.py's
LoginPage class uses page.get_by_test_id('user-name')/get_by_test_id(
'password') to locate the login form's inputs, which no longer match the
live login form (only reachable via get_by_placeholder('Username')/
get_by_placeholder('Password') now). This test still uses the standard
logged_in_page fixture (tests/conftest.py, which wraps pages/login_page.py)
as normal; if LoginPage itself has not yet been fixed, this test may fail/
hang at login for that unrelated reason, which is test-runner-agent's
automation-defect fix to make, not a defect in this test's own logic.
"""
import json
import re
from pathlib import Path

import pytest

from pages.bsa_finder_page import BsaFinderPage

TEST_DATA = json.loads(
    Path(__file__).resolve().parent.parent.joinpath(
        "test_data", "CADM-LPM-2827.json"
    ).read_text(encoding="utf-8")
)
DATASETS = TEST_DATA["datasets"]

ZOOM_SCENARIOS = [
    pytest.param("wide_range", DATASETS["wide_range"]["max_zoom_level"], id="wide_range"),
    pytest.param("narrow_range", DATASETS["narrow_range"]["target_zoom_level"], id="narrow_range"),
]

STATE_CLICK_FRACTION = DATASETS["state_click_interaction"]["visible_state_click_fraction"]
OUT_OF_VIEW_CLICK_FRACTION = DATASETS["state_click_interaction"]["out_of_view_region_click_fraction"]


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2827")
@pytest.mark.parametrize("scenario_name, target_zoom_level", ZOOM_SCENARIOS)
def test_map_displays_results_and_supports_zoom(logged_in_page, scenario_name, target_zoom_level):
    page = logged_in_page
    bsa = BsaFinderPage(page)

    initial_response = bsa.navigate_from_home()

    # Step 2 / Expected Result: all BSA cell finder result locations are
    # displayed on the map.
    assert bsa.is_map_visible(), "Map is not visible on the BSA Finder dashboard"

    initial_total = bsa.extract_total(initial_response)
    assert initial_total > 0, "Expected BSA cell result records to be present before any interaction"

    hits = bsa.extract_hits(initial_response)
    assert len(hits) >= 1, "Expected at least one result record to validate map location data against"
    ant_point_re = re.compile(r"POINT \(([-\d.]+) ([-\d.]+)\)")
    located_hits = 0
    for hit in hits:
        source = hit["_source"]
        match = ant_point_re.match(source.get("AntPoint", ""))
        if match:
            located_hits += 1
    assert located_hits > 0, (
        "None of the initial result records carried a parseable AntPoint location; "
        "the map would have nothing to display"
    )

    scale_before_zoom = bsa.scale_control_text()

    # Steps 3-5: zoom in using the map's own controls (per the test case's
    # Notes) until at least `target_zoom_level` is reached. Zoom level is
    # observed via the real tile.openstreetmap.org/{z}/{x}/{y}.png requests
    # (see BsaFinderPage docstring) since no DOM element exposes it
    # directly.
    levels_seen_zooming_in = bsa.click_zoom_in_until_level(target_zoom_level)
    assert max(levels_seen_zooming_in) >= target_zoom_level, (
        f"[{scenario_name}] Expected to reach zoom level >= {target_zoom_level}, "
        f"observed levels: {levels_seen_zooming_in}"
    )

    scale_after_zoom_in = bsa.scale_control_text()
    assert scale_after_zoom_in != scale_before_zoom, (
        f"[{scenario_name}] Scale control did not change after zooming in -- "
        "the map may not have actually zoomed"
    )

    # Steps 6-7: zoom out and confirm the view widens (a lower max tile
    # zoom level is requested than the closest-in level we just reached).
    max_zoom_reached = max(levels_seen_zooming_in)
    levels_seen_zooming_out = bsa.click_zoom_out(times=6)
    assert levels_seen_zooming_out, f"[{scenario_name}] Zooming out did not trigger any new tile requests"
    assert min(levels_seen_zooming_out) < max_zoom_reached, (
        f"[{scenario_name}] Expected zooming out to reach a lower zoom level than the max reached "
        f"while zooming in ({max_zoom_reached}); observed while zooming out: {levels_seen_zooming_out}"
    )

    scale_after_zoom_out = bsa.scale_control_text()
    assert scale_after_zoom_out != scale_after_zoom_in, (
        f"[{scenario_name}] Scale control did not change after zooming out -- "
        "the map may not have actually zoomed out"
    )

    assert bsa.is_map_visible(), f"[{scenario_name}] Map is not visible after zoom interactions"


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2827")
def test_click_state_to_navigate_is_not_observed(logged_in_page):
    """Documents the real (negative) result of testing test case steps 8-9
    (click a visible state) without inventing the "zooms into the selected
    state" behavior asserted by the test case's Expected Results. See
    module docstring for the full explanation. Fails with a clear
    test-case-ambiguity message rather than silently skipping or
    fabricating a pass; expected to keep failing until either the
    application implements this interaction or the test case is
    corrected/clarified with the actual supported interaction model."""
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    scale_before = bsa.scale_control_text()
    levels_seen = bsa.click_map_at_fraction(
        STATE_CLICK_FRACTION["x"], STATE_CLICK_FRACTION["y"]
    )
    scale_after = bsa.scale_control_text()

    map_changed = bool(levels_seen) or (scale_after != scale_before)

    if not map_changed:
        pytest.fail(
            "TEST CASE AMBIGUITY / possible Application defect: clicking a visible state on the "
            "BSA Finder map (test case steps 8-9, Expected Results 'Clicking a visible state zooms "
            "into the selected state') produced no observable change -- no new tile zoom-level "
            "requests and no change in the scale control text. The map has no separate clickable "
            "state/choropleth layer (see artifacts/discovery/CADM-LPM-2827-discovery.json). This "
            "needs either an application fix or a corrected test case describing the real "
            "interaction."
        )


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2827")
def test_click_out_of_view_region_to_navigate_is_not_observed(logged_in_page):
    """Documents the real (negative) result of testing test case steps
    10-11 (click a state/territory outside the default view, e.g. Alaska,
    and expect auto-navigate+zoom) without inventing the expected
    behavior. See module docstring for the full explanation. Fails with a
    clear test-case-ambiguity message rather than silently skipping or
    fabricating a pass."""
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    scale_before = bsa.scale_control_text()
    levels_seen = bsa.click_map_at_fraction(
        OUT_OF_VIEW_CLICK_FRACTION["x"], OUT_OF_VIEW_CLICK_FRACTION["y"]
    )
    scale_after = bsa.scale_control_text()

    map_changed = bool(levels_seen) or (scale_after != scale_before)

    if not map_changed:
        pytest.fail(
            "TEST CASE AMBIGUITY / possible Application defect: clicking a state/territory outside "
            "the default map view (test case steps 10-11, Expected Results 'automatically re-centers "
            "and zooms to the selected location') produced no observable change -- no new tile "
            "zoom-level requests and no change in the scale control text. No auto-navigate/re-center "
            "behavior was observed (see artifacts/discovery/CADM-LPM-2827-discovery.json). This needs "
            "either an application fix or a corrected test case describing the real interaction."
        )
