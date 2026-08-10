"""CADM-LPM-2773: BSA Finder - Time - Search Criteria - Audit Report Generation

FULL coverage implementation, built from artifacts/discovery/CADM-LPM-2773-
discovery.json rounds 1-3. Business rules baked in below (do not hand-guess
around them without re-running discovery):

1. Search Criteria panel Technology options are exactly 5G / LTE / CDMA.
   Report Generation panel Technology options are exactly 5G / LTE / LTE_5G
   (the confirmed live DOM inner text -- the business-rule wording
   "5G_LTE" does not match any discovery-confirmed string). These are two
   distinct DOM controls with independent option lists and defaults; never
   assume one drives the other.
2. Reference Date is a Technology-DEPENDENT field, not an independent
   filter: selecting a Search Criteria Technology loads whatever
   Reference Date the application dynamically assigns to that
   Technology, and the resulting search request/response carry both
   together. The exact date is NOT a fixed expectation -- it is read
   live from the UI on every run and cross-checked against that same
   run's request payload and response records. Different Technologies
   may show the same date or different dates; neither outcome is a
   failure, and no test asserts that two Technologies' dates are equal
   or unequal. (At discovery time, 5G and LTE both showed 09/09/2025 and
   CDMA showed 07/23/2019 -- kept in test_data purely as diagnostic
   `observed_discovery_date` context, never as an executable
   expectation.) A manual in-calendar day change (07/23/2019 ->
   07/02/2019) is a real, UI-confirmed capability but its
   payload/response correlation is a documented, non-blocking discovery
   limitation -- not required for FULL coverage, so no separate test
   exercises it here.
3. Five Area Criteria categories exist: FCC Compliance Area (real field
   State, select-based), Network Area (real field MCC, bare input, no
   enumerable options), Decoded Market (real field MarketId, bare input --
   this supersedes an earlier, incorrect "State/County" belief), KPI
   Region (KPIRegion, select-based), BSA Region (BSARegion, select-based).
   All five are discovery-verified end-to-end (request payload, response
   record match, AntPoint, map visibility). A 3-Technology x 5-Area-
   Criteria cross product is deliberately NOT built; each category is
   validated once, independently of Search Criteria Technology.
4. Report Name is an OPTIONAL field. It is left empty in every scenario
   below (including the full-completion one); no test asserts
   response.reportName == a submitted name, since none is submitted.
5. Audit Report full completion + download is exercised representatively
   with Report Generation Technology = LTE_5G only (the option unique to
   this panel). Discovery's own verified full-completion evidence was
   produced with Technology=LTE (ready ~100s, automatic .xlsx download,
   1704445 bytes) -- LTE_5G's real completion behavior has not yet been
   live-verified and will only be known once this test actually runs.
"""
import json
import os
import re
from pathlib import Path

import pytest

from pages.bsa_finder_page import BsaFinderPage

TEST_DATA_PATH = Path(__file__).resolve().parents[1] / "test_data" / "CADM-LPM-2773.json"
_TEST_DATA = json.loads(TEST_DATA_PATH.read_text(encoding="utf-8"))

DATASETS = _TEST_DATA["datasets"]
SEARCH_CRITERIA_TECHNOLOGIES = _TEST_DATA["search_criteria_technologies"]
AREA_CRITERIA_CASES = _TEST_DATA["area_criteria_cases"]
REPORT_GENERATION_CASES = _TEST_DATA["report_generation_cases"]
REPORT_COMPLETION_CASE = _TEST_DATA["report_completion_case"]

# area_criteria_cases also carries a "_source" documentation key (a plain
# string, not a case dict) -- filter it out so parametrize only picks up
# real category entries, never treating documentation metadata as a 6th
# test case.
AREA_CRITERIA_CATEGORY_NAMES = tuple(
    category
    for category, case in AREA_CRITERIA_CASES.items()
    if not category.startswith("_")
    and isinstance(case, dict)
    and "field" in case
    and "control_kind" in case
)
assert set(AREA_CRITERIA_CATEGORY_NAMES) == {
    "FCC Compliance Area",
    "Network Area",
    "Decoded Market",
    "KPI Region",
    "BSA Region",
}, (
    f"test_data/CADM-LPM-2773.json's area_criteria_cases no longer contains exactly the 5 "
    f"expected real categories; found: {AREA_CRITERIA_CATEGORY_NAMES!r}"
)

# Kept for test_reset_filters_clears_search_criteria only (see that test);
# the combined Technology+Area-Criteria filter test this used to also
# support has been superseded by test_search_criteria_technology_and_reference_date
# and test_area_criteria_all_categories below.
AREA_CRITERIA_SOURCE_FIELD = {
    "KPI Region": "KPIRegion",
    "BSA Region": "BSARegion",
}


def _extract_query_filters(request_payload: dict | None) -> list:
    try:
        return request_payload["params"]["body"]["query"]["bool"]["filter"]
    except (KeyError, TypeError):
        return []


def _extract_reference_date_range(request_payload: dict | None):
    for f in _extract_query_filters(request_payload):
        if isinstance(f, dict) and "range" in f and "ReferenceDate" in f["range"]:
            return f["range"]["ReferenceDate"]
    return None


def _extract_technology_filter_value(request_payload: dict | None):
    """Scans the same params.body.query.bool.filter[] array used by
    Area Criteria's match_phrase filters (see _extract_query_filters) for
    a match_phrase on the 'Technology' field. Returns None if not
    present -- callers must assert explicitly rather than assume a
    fixed JSON path."""
    for f in _extract_query_filters(request_payload):
        if isinstance(f, dict) and "match_phrase" in f and "Technology" in f["match_phrase"]:
            return f["match_phrase"]["Technology"]
    return None


def _ui_date_to_iso(ui_date: str) -> str | None:
    """'MM/DD/YYYY' -> 'YYYY-MM-DD', or None if not parseable."""
    if not ui_date:
        return None
    parts = ui_date.strip().split("/")
    if len(parts) != 3:
        return None
    month, day, year = parts
    try:
        return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"
    except ValueError:
        return None


def _to_iso_calendar_date(timestamp: str | None) -> str | None:
    """First 10 characters ('YYYY-MM-DD') of an ISO-ish timestamp string
    (e.g. '2025-09-09T00:00:00.000Z' or '2025-09-09'), ignoring time/
    timezone/millisecond differences. Returns None if not a usable
    string."""
    if not timestamp or not isinstance(timestamp, str) or len(timestamp) < 10:
        return None
    return timestamp[:10]


def _assert_map_evidence(bsa: BsaFinderPage, response_json: dict, field: str, value, context: str):
    """The 4-part FULL map validation criterion for this test case:
    payload already checked by the caller; here we check response record
    match, AntPoint validity, and map canvas visibility. No marker count
    or pixel-level comparison, per the test case's own acceptance
    criteria."""
    hits = BsaFinderPage.extract_hits(response_json)
    assert len(hits) >= 1, f"Expected at least one result for {context}"
    for hit in hits:
        source = hit["_source"]
        assert str(source.get(field)) == str(value), (
            f"Result record {field} {source.get(field)!r} != applied filter {value!r} ({context})"
        )
    antpoint = hits[0]["_source"].get("AntPoint")
    assert antpoint, f"First hit had no AntPoint ({context})"
    assert antpoint.strip().upper().startswith("POINT"), (
        f"AntPoint is not a parseable POINT value: {antpoint!r} ({context})"
    )
    assert bsa.is_map_visible(), f"Map is not visible after applying filter ({context})"


# ---- Search Criteria Technology / Reference Date --------------------------

@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2773")
@pytest.mark.parametrize("technology", ["5G", "LTE", "CDMA"])
def test_search_criteria_technology_and_reference_date(logged_in_page, technology):
    """Steps 2-4: selecting a Search Criteria Technology loads whatever
    Reference Date the application dynamically assigns to that
    Technology. The date is read live from the UI on every run -- it is
    NOT compared against a fixed expected value (different Technologies
    may legitimately share a date or differ; neither is asserted). What
    IS asserted is internal consistency for this run: the same UI date
    must appear in the triggering request's payload and in every
    returned response record, alongside the selected Technology."""
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    # Selecting a Technology can make the application fire more than one
    # search request in quick succession (an immediate one still carrying
    # the previous Reference Date, then a corrected one once the
    # Technology-dependent Reference Date has settled). This helper waits
    # for that request stream to settle (event-driven quiet period, no
    # fixed sleep), reads the UI's settled Reference Date exactly once,
    # and selects the request whose own Technology/ReferenceDate match
    # that settled value -- so a transient first request can't be
    # mistaken for the final application state, and the same settled date
    # is reused below rather than re-read at a different moment.
    response_json, request_payload, actual_date = bsa.wait_for_final_search_request_and_response(
        action=lambda: bsa.select_search_criteria_technology(technology),
        technology=technology,
        get_final_reference_date=bsa.get_reference_date_value,
    )

    assert actual_date, f"Reference Date was empty after selecting Technology={technology!r}"
    assert re.match(r"^\d{2}/\d{2}/\d{4}$", actual_date), (
        f"Reference Date {actual_date!r} is not in the expected MM/DD/YYYY format"
    )
    ui_iso_date = _ui_date_to_iso(actual_date)
    assert ui_iso_date is not None, (
        f"Could not parse Reference Date {actual_date!r} into a calendar date"
    )

    payload_technology = _extract_technology_filter_value(request_payload)
    assert payload_technology == technology, (
        f"Request payload did not filter on Technology={technology!r} (found "
        f"{payload_technology!r}); filters={_extract_query_filters(request_payload)!r}"
    )

    payload_range = _extract_reference_date_range(request_payload)
    assert payload_range is not None, (
        f"Request payload had no ReferenceDate range filter: {request_payload!r}"
    )
    payload_gte_date = _to_iso_calendar_date(payload_range.get("gte"))
    assert payload_gte_date is not None, (
        f"Could not parse request payload ReferenceDate.gte: {payload_range!r}"
    )
    assert payload_gte_date == ui_iso_date, (
        f"Request payload ReferenceDate.gte calendar date {payload_gte_date!r} does not match "
        f"the UI value {ui_iso_date!r} (raw UI value: {actual_date!r})"
    )
    payload_lte_date = _to_iso_calendar_date(payload_range.get("lte"))
    if payload_lte_date is not None:
        assert payload_lte_date == ui_iso_date, (
            f"Request payload ReferenceDate.lte calendar date {payload_lte_date!r} does not "
            f"match the UI value {ui_iso_date!r}"
        )

    hits = BsaFinderPage.extract_hits(response_json)
    assert len(hits) >= 1, f"Expected at least one result for Technology={technology!r}"
    for hit in hits:
        source = hit["_source"]
        assert source.get("Technology") == technology, (
            f"Result record Technology {source.get('Technology')!r} != applied filter {technology!r}"
        )
        hit_ref_date = source.get("ReferenceDate")
        assert hit_ref_date, f"Result record had no ReferenceDate (Technology={technology!r})"
        hit_iso_date = _to_iso_calendar_date(hit_ref_date)
        assert hit_iso_date is not None, (
            f"Could not parse result record ReferenceDate {hit_ref_date!r} (Technology={technology!r})"
        )
        assert hit_iso_date == ui_iso_date, (
            f"Result record ReferenceDate calendar date {hit_iso_date!r} != UI/payload date "
            f"{ui_iso_date!r} (Technology={technology!r})"
        )

    antpoint = hits[0]["_source"].get("AntPoint")
    assert antpoint, f"First hit had no AntPoint (Technology={technology!r})"
    assert antpoint.strip().upper().startswith("POINT"), f"AntPoint not parseable: {antpoint!r}"
    assert bsa.is_map_visible(), f"Map is not visible after selecting Technology={technology!r}"


# ---- Area Criteria ----------------------------------------------------------

@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2773")
@pytest.mark.parametrize("category", AREA_CRITERIA_CATEGORY_NAMES)
def test_area_criteria_all_categories(logged_in_page, category):
    """Steps 5-7: each of the 5 Area Criteria categories is validated
    independently (not crossed with Search Criteria Technology) using
    the real control kind, field, and value discovery confirmed for it.
    Input-based categories (Network Area, Decoded Market) never receive
    an invented value -- only the real, already-observed one from
    test_data."""
    case = AREA_CRITERIA_CASES[category]
    field = case["field"]
    value = case["value"]
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    if case["control_kind"] == "select":
        response_json, request_payload = bsa.wait_for_search_request_and_response(
            lambda: bsa.select_area_criteria_value(category, value)
        )
    else:
        bsa.select_area_criteria_category(category)
        response_json, request_payload = bsa.wait_for_search_request_and_response(
            lambda: bsa.fill_area_criteria_input(case["input_placeholder"], value)
        )

    payload_filters = _extract_query_filters(request_payload)
    assert any(f.get("match_phrase", {}).get(field) == value for f in payload_filters), (
        f"Request payload did not filter on {field}={value!r}: {payload_filters!r}"
    )

    _assert_map_evidence(bsa, response_json, field, value, context=f"Area Criteria={category!r}")


# ---- Reset Filters (unchanged; still uses the preserved wide_range/narrow_range datasets) --

@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2773")
@pytest.mark.parametrize("dataset_name", ["wide_range", "narrow_range"])
def test_reset_filters_clears_search_criteria(logged_in_page, dataset_name):
    data = DATASETS[dataset_name]
    page = logged_in_page
    bsa = BsaFinderPage(page)

    bsa.navigate_from_home()

    technology = data["search_criteria_technology"]
    category = data["area_criteria_category"]
    value = data["area_criteria_value"]

    bsa.wait_for_search_event(lambda: bsa.select_search_criteria_technology(technology))
    bsa.wait_for_search_event(lambda: bsa.select_area_criteria_value(category, value))

    technology_before_reset = bsa.get_search_criteria_technology_value()
    area_criteria_before_reset = bsa.get_area_criteria_category_value()
    assert technology_before_reset == technology, (
        f"Precondition failed: Search Criteria Technology value {technology_before_reset!r} "
        f"!= applied value {technology!r} before reset"
    )
    assert area_criteria_before_reset == category, (
        f"Precondition failed: Area Criteria category value {area_criteria_before_reset!r} "
        f"!= applied value {category!r} before reset"
    )

    # Step 8-9: click the Search-Criteria-scoped Reset Filters button and
    # verify the applied filters are actually cleared (real before/after
    # comparison of the two select values, per discovery's confirmed
    # reset behavior).
    bsa.reset_search_criteria_filters()

    technology_after_reset = bsa.get_search_criteria_technology_value()
    area_criteria_after_reset = bsa.get_area_criteria_category_value()

    assert technology_after_reset == "", (
        f"Expected Search Criteria Technology to revert to '' after Reset Filters, "
        f"got {technology_after_reset!r} (was {technology_before_reset!r})"
    )
    assert area_criteria_after_reset == "", (
        f"Expected Area Criteria category to revert to '' after Reset Filters, "
        f"got {area_criteria_after_reset!r} (was {area_criteria_before_reset!r})"
    )


# ---- Report Generation: POST-only (5G, LTE) --------------------------------

@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2773")
@pytest.mark.parametrize("technology", ["5G", "LTE"])
def test_generate_audit_report_post_only(logged_in_page, technology):
    """Steps 12-14 for the two Technologies that do NOT need full
    completion/download coverage in this plan. Report Name is
    intentionally left empty (optional field) -- no reportName assertion
    is made since none was submitted."""
    case = REPORT_GENERATION_CASES[technology]
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    bsa.select_report_generation_technology(technology)
    assert bsa.get_report_generation_technology_value() == technology, (
        f"Report Generation Technology select did not accept {technology!r}"
    )

    report_name = case.get("report_name", "")
    if report_name:
        bsa.fill_report_name(report_name)

    response_json, request_payload = bsa.click_generate_report_and_wait_for_response()

    assert response_json.get("reportId"), (
        f"Generate Report response did not include a non-empty reportId: {response_json!r}"
    )
    assert request_payload is not None, (
        "Generate Report request had no parseable JSON payload to validate the Technology filter against"
    )
    report_options = request_payload.get("bsaAuditReportOptionsDto") or {}
    assert report_options.get("technology") == technology, (
        f"Generate Report request payload bsaAuditReportOptionsDto.technology "
        f"{report_options.get('technology')!r} != selected Technology {technology!r}: {request_payload!r}"
    )
    if report_name:
        assert response_json.get("reportName") == report_name, (
            f"Generate Report response reportName {response_json.get('reportName')!r} "
            f"!= submitted Report Name {report_name!r}"
        )
    # Report Name was left empty for this scenario: no assertion is made
    # about response_json.get("reportName") -- it may be empty, null, or
    # system-generated, per the project rule against unconditional
    # reportName assertions when no name was actually submitted.


# ---- Report Generation: full completion + download (LTE_5G) ---------------

@pytest.mark.ui
@pytest.mark.manual_case("CADM-LPM-2773")
def test_generate_audit_report_full_completion_and_download(logged_in_page):
    """Steps 12-15, exercised to full completion for the one
    representative Technology (LTE_5G -- the option unique to the Report
    Generation panel). Report Name is left empty, so no exact reportName
    or filename assertion is made; only reportId, payload technology,
    ready-state, and download artifact properties (extension, size) are
    verified. Discovery's own full-completion evidence was produced with
    Technology=LTE, not LTE_5G -- this scenario's real outcome is
    established only when this test actually runs."""
    case = REPORT_GENERATION_CASES[REPORT_COMPLETION_CASE["technology_key"]]
    page = logged_in_page
    bsa = BsaFinderPage(page)
    bsa.navigate_from_home()

    # Must be armed BEFORE Generate Report is clicked -- the file can
    # download automatically once ready, with no explicit control click.
    downloads = bsa.start_download_capture()

    bsa.select_report_generation_technology(case["option_value"])
    assert bsa.get_report_generation_technology_value() == case["display_label"], (
        f"Report Generation Technology select did not accept {case['option_value']!r} "
        f"(display label {case['display_label']!r})"
    )

    report_name = case.get("report_name", "")
    if report_name:
        bsa.fill_report_name(report_name)

    response_json, request_payload = bsa.click_generate_report_and_wait_for_response()

    report_id = response_json.get("reportId")
    assert report_id, f"Generate Report response did not include a non-empty reportId: {response_json!r}"
    assert request_payload is not None, "Generate Report request had no parseable JSON payload"
    report_options = request_payload.get("bsaAuditReportOptionsDto") or {}
    assert report_options.get("technology") == case["option_value"], (
        f"Generate Report request payload bsaAuditReportOptionsDto.technology "
        f"{report_options.get('technology')!r} != selected Technology {case['option_value']!r}"
    )
    if report_name:
        assert response_json.get("reportName") == report_name

    ready_body = bsa.wait_for_report_ready(
        report_id, deadline_ms=REPORT_COMPLETION_CASE["poll_deadline_seconds"] * 1000
    )
    assert ready_body is not None, (
        f"Report {report_id} did not reach a ready (200) state within "
        f"{REPORT_COMPLETION_CASE['poll_deadline_seconds']}s"
    )

    download = bsa.wait_for_download(
        downloads, deadline_s=REPORT_COMPLETION_CASE["download_deadline_seconds"]
    )
    if download is None:
        control = bsa.find_visible_download_control()
        if control is not None:
            with page.expect_download(timeout=15000) as download_info:
                control.click()
            download = download_info.value

    assert download is not None, (
        f"Report {report_id} became ready but no download event was observed within "
        f"{REPORT_COMPLETION_CASE['download_deadline_seconds']}s afterward"
    )
    assert download.suggested_filename, "Download had no suggested filename"
    extension = Path(download.suggested_filename).suffix
    assert extension == REPORT_COMPLETION_CASE["expected_extension"], (
        f"Expected file extension {REPORT_COMPLETION_CASE['expected_extension']!r}, got {extension!r} "
        f"(suggested_filename={download.suggested_filename!r})"
    )
    download_path = download.path()
    assert download_path is not None, "Download path was not available"
    assert os.path.getsize(download_path) > 0, "Downloaded file was empty"
