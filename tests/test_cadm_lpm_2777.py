"""CADM-LPM-2777: Detailed Map - Verify Time Filter and Call Filter in
Detailed Map View.

Automation is built strictly on
artifacts/discovery/CADM-LPM-2777-discovery.json and
test_data/CADM-LPM-2777.json. Navigation reuses
pages/detailed_map_view_page.py's navigate_directly_to_dashboard, the same
honest saved-object-id fallback CADM-LPM-2776's tests use (the real
"Detailed Map" drill-through button was confirmed disabled in that
dashboard's discovery and was not re-litigated here).

Key, load-bearing facts from discovery that shape this file (do not
re-derive/guess around them):

- Test case criteria "HorzError > 50m" and "Horizontal Error Distances"
  are really TWO HALVES OF ONE combined UI mechanism: the
  "Horizontal Error Distances" checkbox (id=toggleHorizontalErrorDisatances,
  a real app typo preserved exactly) gates the "Horizontal Error Distance"
  <select>, whose "> 50m" option is the actual filter value. They are
  tested together in test_horizontal_error_distance_filter_select_and_unselect
  below, not as two independent filters.
- "Cell Points" (test case criterion) does NOT correspond to any real,
  interactive control anywhere on this dashboard -- it is only a static
  Legend text label. test_cell_points_is_a_static_legend_label_not_a_control
  documents this honestly instead of silently substituting the unrelated
  "Cells" checkbox for it.
- Changing the "Horizontal Error Distance" select (select or unselect)
  reliably fires POST /api/cadm-lpm/getViewCalls (200) with shape
  {features, horizontalErrorPointFeatures, horizontalErrorLineFeatures,
  horizontalErrorLabelFeatures, IMSI, MSISDN, IMEI}. All arrays are empty
  in this environment (no call/error data for the default State:TX/
  County:Austin scope) -- this is a confirmed Test data problem, not an
  automation defect, so assertions below validate the response actually
  fires with the right shape/keys rather than asserting non-empty data.
- The "Cells" checkbox fires NO network request -- only DOM
  (checked/aria-checked) state is assertable for it.
- Reference Date is a react-datepicker control (default 09/09/2025) with
  exactly ONE enabled day cell in its visible month grid (the current
  default) -- all other 34 visible days are disabled. This mirrors BSA
  Finder's Reference Date behavior (CADM-LPM-2825/2773). We document only
  what discovery actually observed, not an invented "pick another date"
  interaction.
"""
import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.detailed_map_view_page import DetailedMapViewPage

TEST_DATA_PATH = Path(__file__).resolve().parents[1] / "test_data" / "CADM-LPM-2777.json"
TEST_DATA = json.loads(TEST_DATA_PATH.read_text(encoding="utf-8"))
DATASETS = TEST_DATA["datasets"]

DASHBOARD_ID = "a65deab0-cc8a-11ee-b442-8f3e8755134d"

EXPECTED_RESPONSE_KEYS = {
    "features",
    "horizontalErrorPointFeatures",
    "horizontalErrorLineFeatures",
    "horizontalErrorLabelFeatures",
    "IMSI",
    "MSISDN",
    "IMEI",
}

# Only the two Horizontal Error Distance scenarios carry
# horizontal_error_distance_select_option_label -- "reference_date" is
# consumed separately by the Reference Date test below.
HORIZONTAL_ERROR_SCENARIOS = [
    (name, scenario)
    for name, scenario in DATASETS.items()
    if "horizontal_error_distance_select_option_label" in scenario
    and scenario.get("horizontal_error_distances_checkbox_must_be_checked_first")
]


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2777")
@pytest.mark.parametrize(
    "scenario_name,scenario",
    HORIZONTAL_ERROR_SCENARIOS,
    ids=[name for name, _ in HORIZONTAL_ERROR_SCENARIOS],
)
def test_horizontal_error_distance_filter_select_and_unselect(logged_in_page, test_case, scenario_name, scenario):
    """Test case criteria 'HorzError > 50m' + 'Horizontal Error Distances'
    (one combined interaction, per discovery) and step 4's "select and
    unselect each supported call filter option".

    1. Confirm the 'Horizontal Error Distance' select starts disabled.
    2. Check 'Horizontal Error Distances' -> select becomes enabled.
    3. Select the scenario's option (> 50m / > 150m) -> assert the real
       POST /api/cadm-lpm/getViewCalls (200) response fires with the
       expected shape.
    4. Unselect back to 'Select..' -> assert the same network signal fires
       again (confirmed by discovery to also fire on unselect).
    5. Uncheck 'Horizontal Error Distances' -> assert the select becomes
       disabled again.
    """
    page = logged_in_page
    detailed_map = DetailedMapViewPage(page)
    base_url = test_case.resolved_base_url()

    detailed_map.navigate_directly_to_dashboard(base_url, DASHBOARD_ID)

    checkbox = detailed_map.horizontal_error_distances_checkbox()
    checkbox_label = detailed_map.horizontal_error_distances_checkbox_label()
    select = detailed_map.horizontal_error_distance_select()

    expect(checkbox.first).to_be_visible(timeout=15000)
    expect(checkbox.first).not_to_be_checked()
    expect(select.first).to_be_disabled()

    # Step: check the gating checkbox -- the select becomes usable. This is
    # a standard EUI checkbox whose native <input> is visually hidden
    # off-screen (position:absolute; left:-10000px), with a styled sibling
    # square + <label for=...> as the real visible/clickable target, so the
    # interaction is performed via the label (matching real user behavior)
    # while state is still asserted on the underlying input.
    checkbox_label.first.click()
    expect(checkbox.first).to_be_checked()
    expect(select.first).to_be_enabled()

    # Step: select the scenario's Horizontal Error Distance option and
    # capture the real network response it fires.
    option_label = scenario["horizontal_error_distance_select_option_label"]
    option_value = scenario["horizontal_error_distance_select_option_value"]
    response_body = detailed_map.set_horizontal_error_distance(option_label)

    assert EXPECTED_RESPONSE_KEYS.issubset(response_body.keys()), (
        f"getViewCalls response for scenario {scenario_name!r} is missing expected keys; "
        f"got keys: {sorted(response_body.keys())}"
    )
    for key in EXPECTED_RESPONSE_KEYS:
        assert isinstance(response_body[key], list), (
            f"Expected getViewCalls response field {key!r} to be a list, got {type(response_body[key])!r}"
        )
    assert select.first.input_value() == option_value, (
        f"Expected the Horizontal Error Distance select to hold value {option_value!r} "
        f"after selecting {option_label!r}"
    )

    # Step 4 (unselect half): revert to the blank 'Select..' option, which
    # discovery confirmed also fires the same deterministic network signal.
    unselect = DATASETS["unselect"]
    unselect_label = unselect["horizontal_error_distance_select_option_label"]
    unselect_value = unselect["horizontal_error_distance_select_option_value"]
    unselect_response_body = detailed_map.set_horizontal_error_distance(unselect_label)

    assert EXPECTED_RESPONSE_KEYS.issubset(unselect_response_body.keys()), (
        "getViewCalls response on 'unselect' is missing expected keys; "
        f"got keys: {sorted(unselect_response_body.keys())}"
    )
    assert select.first.input_value() == unselect_value, (
        "Expected the Horizontal Error Distance select to be back at its blank 'Select..' value "
        "after unselecting"
    )

    # Uncheck the gate -- select goes back to disabled.
    checkbox_label.first.click()
    expect(checkbox.first).not_to_be_checked()
    expect(select.first).to_be_disabled()


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2777")
def test_cells_checkbox_select_and_unselect(logged_in_page, test_case):
    """The one real, independent map-layer toggle related to call/point
    filtering ('Cells' checkbox, id=basicCheckboxId2). Discovery confirmed
    it fires NO network request by itself, so only DOM/checked-state is
    assertable here (per discovery's
    'cells_checkbox_and_horizontal_error_distances_checkbox' finding)."""
    page = logged_in_page
    detailed_map = DetailedMapViewPage(page)
    base_url = test_case.resolved_base_url()

    detailed_map.navigate_directly_to_dashboard(base_url, DASHBOARD_ID)

    checkbox = detailed_map.cells_checkbox_input()
    checkbox_label = detailed_map.cells_checkbox_label()
    expect(checkbox.first).to_be_visible(timeout=15000)
    expect(checkbox.first).not_to_be_checked()

    # Standard EUI checkbox: the native <input> is visually hidden
    # off-screen (position:absolute; left:-10000px), with a styled square +
    # <label for=...> as the real visible/clickable target. Interact via
    # the label (matching real user behavior); assert state on the input.
    checkbox_label.first.click()
    expect(checkbox.first).to_be_checked()

    checkbox_label.first.click()
    expect(checkbox.first).not_to_be_checked()


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2777")
def test_cell_points_is_a_static_legend_label_not_a_control(logged_in_page, test_case):
    """TEST CASE AMBIGUITY, documented honestly (not silently resolved):
    the test case's 'Cell Points' criterion does not correspond to any
    real, distinctly-labeled interactive control on this dashboard.
    Discovery confirmed it is only a static text label inside the Legend
    panel describing what colored dots mean -- there is no checkbox/toggle
    with this exact label anywhere in the DOM.

    This test asserts only what discovery actually observed: the label
    text is present and visible in the Legend. It deliberately does NOT
    attempt to click/toggle it (there is nothing clickable there), and it
    does NOT silently substitute the differently-labeled, differently
    -located 'Cells' checkbox for it -- that ambiguity is exercised
    separately in test_cells_checkbox_select_and_unselect above."""
    page = logged_in_page
    detailed_map = DetailedMapViewPage(page)
    base_url = test_case.resolved_base_url()

    detailed_map.navigate_directly_to_dashboard(base_url, DASHBOARD_ID)

    legend = detailed_map.legend_heading()
    expect(legend.first).to_be_visible(timeout=15000)

    cell_points_label = detailed_map.legend_cell_points_label()
    expect(cell_points_label.first).to_be_visible(timeout=15000)

    # Confirm it is genuinely static: no role-based interactive element
    # (button/checkbox/link) exposes this exact accessible name.
    interactive_candidates = page.get_by_role(
        "checkbox", name="Cell Points"
    ).count() + page.get_by_role("button", name="Cell Points").count()
    assert interactive_candidates == 0, (
        "UNEXPECTED: found an interactive control named 'Cell Points' -- this contradicts "
        "discovery's finding that it is a static Legend text label only. Re-run discovery: "
        "the test case's 'Cell Points' criterion may now be directly testable as a real control."
    )


@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2777")
def test_reference_date_calendar_has_single_enabled_date(logged_in_page, test_case):
    """Test case steps 6-9 / criterion 'Reference Date', documented
    honestly per discovery's confirmed finding (same pattern as BSA
    Finder's Reference Date in CADM-LPM-2825/2773): clicking the Reference
    Date input opens a real react-datepicker calendar, but exactly ONE day
    cell (the dashboard's own current default, 09/09/2025) is enabled in
    the visible month grid -- every other visible day is disabled. We
    document only this confirmed behavior; we do not invent an assertion
    about selecting a different date, since discovery found none exists to
    select."""
    page = logged_in_page
    detailed_map = DetailedMapViewPage(page)
    base_url = test_case.resolved_base_url()
    reference_date_data = DATASETS["reference_date"]

    detailed_map.navigate_directly_to_dashboard(base_url, DASHBOARD_ID)

    date_input = detailed_map.reference_date_input()
    expect(date_input.first).to_be_visible(timeout=15000)
    expect(date_input.first).to_have_value(reference_date_data["only_enabled_date"])

    # Step 6-7: click the Reference Date control and confirm a calendar
    # opens.
    detailed_map.open_reference_date_calendar()
    day_cells = detailed_map.reference_date_calendar_day_cells()
    expect(day_cells.first).to_be_visible(timeout=15000)

    month_header = detailed_map.reference_date_calendar_month_header()
    expect(month_header.first).to_be_visible(timeout=15000)
    expect(month_header.first).to_have_text(reference_date_data["visible_month_on_open"])

    # Step 8-9: inspect the available dates -- confirm exactly one enabled
    # day cell exists, and it matches the dashboard's own default date.
    total_cells = day_cells.count()
    assert total_cells > 0, "Expected at least one calendar day cell to be rendered"

    enabled_cells = day_cells.locator(
        ":not(.react-datepicker__day--disabled)"
    )
    disabled_cells = day_cells.locator(".react-datepicker__day--disabled")

    enabled_count = enabled_cells.count()
    disabled_count = disabled_cells.count()

    assert enabled_count == 1, (
        f"Expected exactly one enabled calendar day cell (the dashboard's default Reference "
        f"Date, {reference_date_data['only_enabled_date']!r}), per discovery; found "
        f"{enabled_count} enabled cells out of {total_cells} total"
    )
    assert disabled_count == reference_date_data["disabled_date_count_in_visible_month"], (
        f"Expected {reference_date_data['disabled_date_count_in_visible_month']} disabled "
        f"calendar day cells (per discovery), found {disabled_count}"
    )

    enabled_cell = enabled_cells.first
    expect(enabled_cell).to_have_attribute(
        "aria-label", reference_date_data["enabled_date_calendar_aria"]
    )
