"""CADM-LPM-2825: User can filter date with "Reference Date" component [Version: 1]

Automation of the manual test case's actual documented steps: applying the
BSA Finder "Custom Criteria" filters (TX Power, Network Band, Contains
Repeater, PRS Bandwidth, Antenna Latitude/Longitude/Range min-max) and
verifying matching BSA cell records are returned and their locations reach
the map.

Test case ambiguity (reported, not silently resolved): the test case TITLE
references a "Reference Date" filtering behavior, but the documented
preconditions/steps never mention a date criterion, and the Custom Criteria
field list given to us does not include one either. Discovery
(scripts/discover_cadm_lpm_2825.py) confirms a "Reference Date" component
DOES exist on the dashboard (see artifacts/discovery/CADM-LPM-2825-discovery.json ->
reference_date), but as an undocumented, separate dashboard panel. We do
not invent an expected date value/behavior for it; see
test_reference_date_component_discovery_only below, which only documents
what exists without asserting unspecified filtering semantics.
"""
import json
import re
from pathlib import Path

import pytest

from pages.bsa_finder_page import BsaFinderPage

TEST_DATA_PATH = Path(__file__).resolve().parents[1] / "test_data" / "CADM-LPM-2825.json"
DATASETS = json.loads(TEST_DATA_PATH.read_text(encoding="utf-8"))["datasets"]

ANT_POINT_RE = re.compile(r"POINT \(([-\d.]+) ([-\d.]+)\)")


def _assert_hit_matches_criteria(source: dict, criteria: dict):
    assert criteria["tx_power_min"] <= float(source["TxPower"]) <= criteria["tx_power_max"], (
        f"TxPower {source['TxPower']} outside [{criteria['tx_power_min']}, {criteria['tx_power_max']}]"
    )
    assert str(source["NetworkBand"]) == criteria["network_band"], (
        f"NetworkBand {source['NetworkBand']!r} != {criteria['network_band']!r}"
    )
    assert str(source["ContainsRepeaters"]) == criteria["contains_repeaters"], (
        f"ContainsRepeaters {source['ContainsRepeaters']!r} != {criteria['contains_repeaters']!r}"
    )
    assert source.get("PRSBandwidth") == criteria["prs_bandwidth"], (
        f"PRSBandwidth {source.get('PRSBandwidth')!r} != {criteria['prs_bandwidth']!r}"
    )
    ant_lat = float(source["AntLat"])
    ant_long = float(source["AntLong"])
    assert criteria["antenna_latitude_min"] <= ant_lat <= criteria["antenna_latitude_max"], (
        f"AntLat {ant_lat} outside [{criteria['antenna_latitude_min']}, {criteria['antenna_latitude_max']}]"
    )
    assert criteria["antenna_longitude_min"] <= ant_long <= criteria["antenna_longitude_max"], (
        f"AntLong {ant_long} outside [{criteria['antenna_longitude_min']}, {criteria['antenna_longitude_max']}]"
    )
    ant_range = float(source["AntHorizontalRange"])
    assert criteria["antenna_range_min"] <= ant_range <= criteria["antenna_range_max"], (
        f"AntHorizontalRange {ant_range} outside "
        f"[{criteria['antenna_range_min']}, {criteria['antenna_range_max']}]"
    )


def _assert_hit_has_map_location(source: dict):
    """Strongest available validation that a result's location reached the
    map: the map is rendered by Mapbox GL (WebGL canvas, no DOM markers), so
    we validate the coordinate payload that the app's map layer consumes
    directly, rather than trying to introspect canvas pixels."""
    match = ANT_POINT_RE.match(source["AntPoint"])
    assert match, f"AntPoint {source['AntPoint']!r} is not a parseable 'POINT (lon lat)' value"
    point_lon, point_lat = float(match.group(1)), float(match.group(2))
    assert point_lon == pytest.approx(float(source["AntLong"]), abs=1e-6)
    assert point_lat == pytest.approx(float(source["AntLat"]), abs=1e-6)


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2825")
@pytest.mark.parametrize("dataset_name", ["wide_range", "narrow_range"])
def test_custom_criteria_filters_bsa_cells(logged_in_page, dataset_name):
    criteria = DATASETS[dataset_name]
    page = logged_in_page
    bsa = BsaFinderPage(page)

    initial_response = bsa.navigate_from_home()

    assert bsa.is_custom_criteria_visible(), "Custom Criteria panel is not visible on the BSA Finder dashboard"

    initial_total = bsa.extract_total(initial_response)
    assert initial_total > 0, "Expected raw data records to be present before applying any filters"

    assert bsa.is_map_visible(), "Map is not visible before filtering"

    # Apply each Custom Criteria field one at a time and prove the result
    # count actually responds to each change, instead of only inspecting
    # the final combined state. Each filter is an additional AND condition,
    # so the total can only stay the same or shrink at every step -- it can
    # never grow. This catches a filter silently not reaching the backend
    # (which the final-state-only check could miss if other filters already
    # narrowed the set to the same records).
    filter_steps = [
        ("TxPower", lambda: bsa.set_dual_range("TxPower", criteria["tx_power_min"], criteria["tx_power_max"])),
        (
            "Antenna Latitude",
            lambda: bsa.set_dual_range(
                "Antenna Latitude", criteria["antenna_latitude_min"], criteria["antenna_latitude_max"]
            ),
        ),
        (
            "Antenna Longitude",
            lambda: bsa.set_dual_range(
                "Antenna Longitude", criteria["antenna_longitude_min"], criteria["antenna_longitude_max"]
            ),
        ),
        (
            "Antenna Range",
            lambda: bsa.set_dual_range(
                "Antenna Range", criteria["antenna_range_min"], criteria["antenna_range_max"]
            ),
        ),
        ("Network Band", lambda: bsa.select_option("Network Band", criteria["network_band"])),
        ("Contains Repeaters", lambda: bsa.select_option("Contains Repeaters", criteria["contains_repeaters"])),
        ("PRS Bandwidth", lambda: bsa.select_option("PRS Bandwidth", criteria["prs_bandwidth"])),
    ]

    totals_by_step = [("(unfiltered)", initial_total)]
    prev_total = initial_total
    filtered_response = initial_response
    for field_label, apply_step in filter_steps:
        filtered_response = bsa.wait_for_search_response(apply_step)
        step_total = bsa.extract_total(filtered_response)
        assert step_total <= prev_total, (
            f"Applying {field_label!r} increased the result count from {prev_total} to {step_total}; "
            "an additional filter should never widen the result set"
        )
        totals_by_step.append((field_label, step_total))
        prev_total = step_total

    print(f"\n[{dataset_name}] result count after each filter step: {totals_by_step}")

    filtered_total = bsa.extract_total(filtered_response)
    assert filtered_total >= 1, f"Expected at least one matching BSA cell record for dataset {dataset_name!r}"
    assert filtered_total < initial_total, (
        f"Filtered total ({filtered_total}) did not shrink from the unfiltered total ({initial_total}) "
        f"for dataset {dataset_name!r}; filters may not be reaching the backend. Step-by-step totals: "
        f"{totals_by_step}"
    )

    hits = bsa.extract_hits(filtered_response)
    assert len(hits) >= 1

    for hit in hits:
        source = hit["_source"]
        _assert_hit_matches_criteria(source, criteria)
        _assert_hit_has_map_location(source)

    assert bsa.is_map_visible(), "Map is not visible after filtering"

    rendered_item_count = bsa.get_item_count()
    assert rendered_item_count >= 1


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2825")
def test_reference_date_component_discovery_only(logged_in_page):
    """Documents the Reference Date component's real behavior without
    inventing an expected filtering result, since the test case's steps
    never specify a date criterion or expected date-filter outcome (see
    module docstring). This test only asserts what discovery observed."""
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    ref_date_heading = page.get_by_text("Reference Date", exact=True)
    assert ref_date_heading.count() > 0, (
        "BLOCKED: 'Reference Date' component referenced in the test case title "
        "was not found on the BSA Finder dashboard at all."
    )

    date_input = bsa.reference_date_input()
    assert date_input.count() > 0, (
        "BLOCKED: 'Reference Date' heading exists but no date input control was found near it."
    )
    value = bsa.get_reference_date_value()
    assert value, "Reference Date input is present but has no value"
