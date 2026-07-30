"""CADM-LPM-2827: User can zoom and navigate the BSA Finder map

Automation of the manual test case's steps 1-7 (map displays result
locations, zoom in reaches at least level 16, zoom out widens the view),
which discovery (scripts/discover_cadm_lpm_2827.py,
artifacts/discovery/CADM-LPM-2827-discovery.json) confirmed are real,
working behaviors of the BSA Finder dashboard's MapLibre GL map.

Test case ambiguity/gap (reported, not silently resolved): steps 8-11 and
their matching Expected Results claim that clicking a visible state (or an
out-of-view territory like Alaska) zooms/navigates the map to that
location. Live discovery testing found no such behavior: clicking the map
at a state-covered position produced no change in tile zoom level or in
the scale control's displayed distance. The map is a plain raster-tile
(OpenStreetMap) MapLibre GL map with only point markers for BSA cell
results -- there is no separate clickable state/choropleth layer, and no
alternate trigger for this interaction was found during discovery. We do
not invent the missing behavior to make an assertion pass; see
test_click_state_to_navigate_is_not_observed below, which fails loudly
with a clear explanation instead.
"""
import re

import pytest

from pages.bsa_finder_page import BsaFinderPage

MIN_REQUIRED_ZOOM_LEVEL = 16


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2827")
def test_map_displays_results_and_supports_zoom(logged_in_page):
    page = logged_in_page
    bsa = BsaFinderPage(page)

    initial_response = bsa.navigate_from_home()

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

    # Steps 3-5: zoom in using the map's own controls until at least level
    # MIN_REQUIRED_ZOOM_LEVEL is reached. Zoom level is observed via the
    # real tile.openstreetmap.org/{z}/{x}/{y}.png requests (see
    # BsaFinderPage docstring) since no DOM element exposes it directly.
    levels_seen_zooming_in = bsa.click_zoom_in_until_level(MIN_REQUIRED_ZOOM_LEVEL)
    assert max(levels_seen_zooming_in) >= MIN_REQUIRED_ZOOM_LEVEL, (
        f"Expected to reach zoom level >= {MIN_REQUIRED_ZOOM_LEVEL}, "
        f"observed levels: {levels_seen_zooming_in}"
    )

    scale_after_zoom_in = bsa.scale_control_text()
    assert scale_after_zoom_in != scale_before_zoom, (
        "Scale control did not change after zooming in -- the map may not have actually zoomed"
    )

    # Steps 6-7: zoom out and confirm the view widens (a lower max tile
    # zoom level is requested than the closest-in level we just reached).
    max_zoom_reached = max(levels_seen_zooming_in)
    levels_seen_zooming_out = bsa.click_zoom_out(times=6)
    assert levels_seen_zooming_out, "Zooming out did not trigger any new tile requests"
    assert min(levels_seen_zooming_out) < max_zoom_reached, (
        f"Expected zooming out to reach a lower zoom level than the max reached while zooming in "
        f"({max_zoom_reached}); observed while zooming out: {levels_seen_zooming_out}"
    )

    assert bsa.is_map_visible(), "Map is not visible after zoom interactions"


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2827")
def test_click_state_to_navigate_is_not_observed(logged_in_page):
    """Documents the real (negative) result of testing test case steps
    8-11 without inventing the expected "zooms into the selected state"
    behavior. See module docstring for the full explanation. This test is
    expected to fail until either the application implements this
    interaction, or the test case is corrected/clarified with the actual
    supported interaction model."""
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    scale_before = bsa.scale_control_text()
    # Click roughly where California/Nevada renders at the default
    # US-wide view (confirmed coordinates from discovery).
    levels_seen = bsa.click_map_at_fraction(0.11, 0.55)
    scale_after = bsa.scale_control_text()

    map_changed = bool(levels_seen) or (scale_after != scale_before)

    if not map_changed:
        pytest.fail(
            "TEST CASE AMBIGUITY / possible Application defect: clicking a visible state on the "
            "BSA Finder map (test case steps 8-9, Expected Results 'Clicking a visible state zooms "
            "into the selected state') produced no observable change -- no new tile zoom-level "
            "requests and no change in the scale control text. The map has no separate clickable "
            "state/choropleth layer (see artifacts/discovery/CADM-LPM-2827-discovery.json). "
            "Steps 10-11 (out-of-view territory auto-navigation, e.g. Alaska) were not attempted "
            "since the prerequisite plain-state-click behavior already does not work. This needs "
            "either an application fix or a corrected test case describing the real interaction."
        )
