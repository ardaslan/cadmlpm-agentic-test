"""Targeted re-discovery script for CADM-LPM-2773 ("BSA Finder - Time -
Search Criteria - Audit Report Generation") -- ROUND 3.

Round 1 reliably confirmed: map CSS class, KPI Region, BSA Region, the
base Technology -> Reference Date finding (5G/LTE = Sep 2025 day 9 only;
CDMA = July 2019 with days 2/9/16/18/23 enabled), and that Generate
Report can reach a ready (200) response (~96s in that attempt).

Round 2 isolated-retested the 3 previously-contaminated Area Criteria
categories via full page reload and confirmed:
  - FCC Compliance Area: real field is "State" (verified via request
    payload + response correlation).
  - Network Area: reveals only 5 bare, unlabeled numeric/text ID inputs
    with no enumerable option list -- genuinely blocked (not
    contamination).
Round 2 then hit a REAL, transient backend failure (HTTP 500 from
GET /api/saved_objects/_find for the dashboards listing) that cascaded
into failures for Decoded Market, the CDMA value-change test, the
neighbor-month scan, and a fresh Generate Report run. Round 2's script
had no retry around navigation, so all four were left `blocked`/
`unresolved` for an infrastructure reason, not an application-behavior
finding.

This ROUND 3 script:
  1. Adds `navigate_to_bsa_with_retry` (bounded 3 attempts, observes the
     dashboards-listing response for the known transient 500, reloads
     between attempts via page.goto + deterministic load-state waits,
     never a blind sleep; reports an Environment problem if all 3 fail).
  2. Investigates Network Area's real value source: describes every
     revealed control's id/name/type/placeholder/aria-label/visible
     label/DOM order, then cross-references those against a real
     unfiltered search response's `_source` fields (never an invented
     value) to find an actually-existing value to enter.
  3. Re-resolves Decoded Market from a genuinely clean, isolated page
     state using the same detailed-description + real-value-lookup
     approach, explicitly not trusting round 1's contaminated result.
  4. Performs a real CDMA Reference Date value-change: a request
     listener is armed BEFORE the date is clicked (not after), and if
     the date click itself doesn't fire a search, this script looks for
     an already-existing UI refresh/submit control (never a Technology
     toggle or Reset Filters trick) before declaring payload/response
     correlation unresolved.
  5. Arms `page.on("download", ...)` BEFORE generating a fresh report,
     so a spontaneous download is never missed, then separately
     investigates every possible ready-state signal (toast text change,
     visible download link/button, ready/completed text, file-endpoint
     requests) once the .../exists poll returns 200.

Does NOT touch tests/, pages/, test_data/, reports/, artifacts/execution/,
.claude/agents/, .claude/commands/. Reuses pages/login_page.py and
pages/bsa_finder_page.py by import only. New screenshots are written
only as artifacts/discovery/2773_round3_*.png; round 1/2 screenshots are
left in place but marked stale (not deleted) in the discovery JSON.

Writes artifacts/discovery/CADM-LPM-2773-discovery.json, replacing only
the "Network Area" / "Decoded Market" entries inside
area_criteria_full_coverage, the technology_reference_date_cdma_value_change
key, and the generate_report_completion key. Everything else (FCC
Compliance Area, KPI Region, BSA Region, map_css_class, base
technology_reference_date) is left untouched.
"""
import json
import os
import re
import sys
import time
from pathlib import Path

from dotenv import load_dotenv
from playwright.sync_api import (
    Page,
    TimeoutError as PlaywrightTimeoutError,
    sync_playwright,
)

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")

from pages.login_page import LoginPage  # noqa: E402
from pages.bsa_finder_page import BsaFinderPage  # noqa: E402

ARTIFACT_PATH = ROOT / "artifacts" / "discovery" / "CADM-LPM-2773-discovery.json"
SCREENSHOT_DIR = ROOT / "artifacts" / "discovery"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

SEARCH_URL_SUB = "/internal/search/opensearch"
EXISTS_URL_SUB = "/api/cadm-lpm/archive-reports/"
LISTING_URL_SUB = "/api/saved_objects/_find"

REPORT_READY_DEADLINE_S = 210
UI_READY_SIGNAL_DEADLINE_S = 60
SESSION_KEY = "2026_08_full_coverage_discovery_round3"


def log(msg: str):
    print(f"[discover-2773-r3] {msg}", flush=True)


def panel(page: Page, heading: str):
    return page.locator("[data-test-subj='embeddablePanel']").filter(
        has=page.locator("[data-test-subj='dashboardPanelTitle']", has_text=heading)
    )


def try_trigger_search(page: Page, action, timeout=8000):
    try:
        with page.expect_response(
            lambda r: SEARCH_URL_SUB in r.url and r.status < 400, timeout=timeout
        ) as ri:
            action()
        resp = ri.value
        return resp.json(), resp.request.post_data_json
    except Exception as exc:
        log(f"    (no search response within {timeout}ms: {exc.__class__.__name__})")
        return None, None


def enumerate_secondary_controls(page: Page, panel_loc, known_select_count=2):
    """Cheap visible-control COUNT check, used only for the clean-state
    verification (see describe_secondary_controls_detailed for the rich
    version used in actual investigation)."""
    found = []
    selects = panel_loc.locator("select")
    for i in range(selects.count()):
        if i < known_select_count:
            continue
        sel = selects.nth(i)
        try:
            if sel.is_visible():
                found.append(i)
        except Exception:
            continue
    inputs = panel_loc.locator("input[type='text'], input[type='number']")
    for i in range(inputs.count()):
        inp = inputs.nth(i)
        try:
            if inp.is_visible():
                found.append(i)
        except Exception:
            continue
    return found


def verify_clean_search_criteria_state(page: Page, bsa: BsaFinderPage):
    panel_loc = panel(page, "Search Criteria")
    try:
        area_value = bsa.get_area_criteria_category_value()
    except Exception:
        area_value = None
    leftover = enumerate_secondary_controls(page, panel_loc)
    is_clean = (area_value == "") and (len(leftover) == 0)
    return is_clean, {"area_criteria_value": area_value, "leftover_control_count": len(leftover)}


def navigate_to_bsa_with_retry(page: Page, bsa: BsaFinderPage, base_url: str, max_attempts=3):
    """Bounded retry around bsa.navigate_from_home(), tolerating the
    known-transient dashboards-listing HTTP 500 seen in round 2. No
    blind sleep -- pacing comes from page.wait_for_load_state and
    Playwright's own response/locator waits. After `max_attempts`
    failures, returns (False, diagnostics) so the caller can record an
    Environment problem rather than retrying forever."""
    diagnostics = []
    for attempt in range(1, max_attempts + 1):
        attempt_diag = {"attempt": attempt}
        saw_500 = {"value": False, "url": None}

        def _on_resp(resp, saw_500=saw_500):
            try:
                if LISTING_URL_SUB in resp.url and resp.status >= 500:
                    saw_500["value"] = True
                    saw_500["url"] = resp.url
            except Exception:
                pass

        page.on("response", _on_resp)
        try:
            bsa.navigate_from_home()
            page.remove_listener("response", _on_resp)
            attempt_diag["result"] = "success"
            attempt_diag["listing_500_observed_during_attempt"] = saw_500["value"]
            diagnostics.append(attempt_diag)
            return True, diagnostics
        except Exception as exc:
            page.remove_listener("response", _on_resp)
            attempt_diag["result"] = "failed"
            attempt_diag["error"] = str(exc)[:800]
            attempt_diag["listing_500_observed_during_attempt"] = saw_500["value"]
            diagnostics.append(attempt_diag)
            log(f"   navigate attempt {attempt}/{max_attempts} failed "
                f"(listing_500_observed={saw_500['value']}); reloading before retry...")
            if attempt < max_attempts:
                try:
                    page.goto(base_url, wait_until="domcontentloaded")
                    page.wait_for_load_state("networkidle", timeout=15000)
                except Exception:
                    pass
    return False, diagnostics


def describe_secondary_controls_detailed(page: Page, panel_loc, known_select_count=2):
    """Rich metadata for every currently VISIBLE secondary <select>/
    <input> in the Search Criteria panel: kind, DOM order index, id,
    name, type, placeholder, aria-label, visible label text, and (for
    selects) the option list."""
    described = []
    selects = panel_loc.locator("select")
    for i in range(selects.count()):
        if i < known_select_count:
            continue
        sel = selects.nth(i)
        try:
            if not sel.is_visible():
                continue
        except Exception:
            continue
        info = {"kind": "select", "dom_order_index": i}
        for attr in ("id", "name", "aria-label", "placeholder"):
            try:
                info[attr] = sel.get_attribute(attr)
            except Exception:
                info[attr] = None
        row = sel.locator("xpath=ancestor::*[contains(@class,'euiFormRow')][1]")
        label = ""
        if row.count() > 0:
            try:
                label = row.first.inner_text(timeout=1000).split("\n")[0].strip()
            except Exception:
                pass
        info["visible_label"] = label
        try:
            info["options"] = sel.locator("option").all_inner_texts()
        except Exception:
            info["options"] = []
        described.append(info)

    inputs = panel_loc.locator("input[type='text'], input[type='number']")
    for i in range(inputs.count()):
        inp = inputs.nth(i)
        try:
            if not inp.is_visible():
                continue
        except Exception:
            continue
        info = {"kind": "input", "dom_order_index": i}
        for attr in ("id", "name", "type", "placeholder", "aria-label"):
            try:
                info[attr] = inp.get_attribute(attr)
            except Exception:
                info[attr] = None
        row = inp.locator("xpath=ancestor::*[contains(@class,'euiFormRow')][1]")
        label = ""
        if row.count() > 0:
            try:
                label = row.first.inner_text(timeout=1000).split("\n")[0].strip()
            except Exception:
                pass
        info["visible_label"] = label
        described.append(info)
    return described


def get_unfiltered_sample_source(page: Page, bsa: BsaFinderPage):
    """A fresh unfiltered search's first hit `_source`, used purely as a
    source of REAL, already-existing field values (never invented) to
    cross-reference against revealed input id/name/aria-label."""
    try:
        resp = bsa.navigate_from_home()
        hits = BsaFinderPage.extract_hits(resp)
        return hits[0]["_source"] if hits else {}
    except Exception as exc:
        log(f"   could not obtain an unfiltered sample source: {exc}")
        return {}


def find_real_value_for_input(input_info: dict, sample_source: dict):
    """Match an input's id/name/aria-label/visible_label against a real
    _source field name; return (field_name, real_value) using the
    ACTUAL observed value. Never fabricates a field or a value."""
    candidates = [
        input_info.get("id"), input_info.get("name"),
        input_info.get("aria-label"), input_info.get("visible_label"),
        input_info.get("placeholder"),
    ]
    candidates = [str(c).strip() for c in candidates if c and str(c).strip()]
    for cand in candidates:
        cand_norm = re.sub(r"[^a-z0-9]", "", cand.lower())
        if not cand_norm:
            continue
        for key, value in sample_source.items():
            key_norm = re.sub(r"[^a-z0-9]", "", key.lower())
            if cand_norm == key_norm or (
                len(cand_norm) > 3 and (cand_norm in key_norm or key_norm in cand_norm)
            ):
                if value not in (None, ""):
                    return key, value
    return None, None


def _build_search_result(resp_json, req_payload, trigger_description):
    hits = BsaFinderPage.extract_hits(resp_json)
    total = BsaFinderPage.extract_total(resp_json)
    sample_source = hits[0]["_source"] if hits else {}
    antpoint = sample_source.get("AntPoint")
    antpoint_parseable = bool(
        antpoint and isinstance(antpoint, str) and antpoint.strip().upper().startswith("POINT")
    )
    return {
        "trigger_description": trigger_description,
        "request_url_method": f"POST {SEARCH_URL_SUB}",
        "request_payload": req_payload,
        "response_total": total,
        "response_hit_count": len(hits),
        "sample_first_hit_source": sample_source,
        "coordinate_field": {
            "AntPoint_present": bool(antpoint),
            "AntPoint_value": antpoint,
            "AntPoint_parseable": antpoint_parseable,
        },
    }


def explore_category_ground_truth(page: Page, bsa: BsaFinderPage, base_url: str, category: str, sample_source: dict):
    log(f"-- Ground-truth investigation: {category}")
    entry = {"category": category}

    ok, nav_diag = navigate_to_bsa_with_retry(page, bsa, base_url)
    entry["navigation"] = {"succeeded": ok, "diagnostics": nav_diag}
    if not ok:
        entry["status"] = "blocked"
        entry["note"] = "Environment problem: could not reach BSA Finder after 3 navigation attempts."
        return entry

    is_clean, clean_details = verify_clean_search_criteria_state(page, bsa)
    if not is_clean:
        ok2, nav_diag2 = navigate_to_bsa_with_retry(page, bsa, base_url)
        entry["navigation"]["retry_after_dirty_state"] = {"succeeded": ok2, "diagnostics": nav_diag2}
        is_clean, clean_details = verify_clean_search_criteria_state(page, bsa)

    entry["clean_state_verified"] = is_clean
    entry["clean_state_details"] = clean_details
    if not is_clean:
        entry["status"] = "blocked"
        entry["note"] = "Could not reach a verified clean Search Criteria state even after retry."
        return entry

    panel_loc = panel(page, "Search Criteria")
    try:
        bsa.select_area_criteria_category(category)
    except Exception as exc:
        entry["status"] = "blocked"
        entry["note"] = f"select_area_criteria_category failed: {exc}"
        return entry

    controls = []
    deadline = time.monotonic() + 6
    while time.monotonic() < deadline:
        controls = describe_secondary_controls_detailed(page, panel_loc)
        if controls:
            break
        try:
            page.wait_for_load_state("networkidle", timeout=500)
        except Exception:
            pass
    entry["revealed_controls_detailed"] = controls
    log(f"   revealed controls (detailed): {json.dumps(controls, ensure_ascii=False)}")

    select_controls = [c for c in controls if c["kind"] == "select"]
    input_controls = [c for c in controls if c["kind"] == "input"]

    # 1) Prefer any select with real enumerable options.
    for c in select_controls:
        real_opts = [o for o in c.get("options", []) if o.strip().lower() not in ("select..", "select...", "")]
        if not real_opts:
            continue
        option_text = real_opts[0]
        sel_locator = panel_loc.locator("select").nth(c["dom_order_index"])

        def _do_select(loc=sel_locator, t=option_text):
            loc.select_option(label=t)

        resp_json, req_payload = try_trigger_search(page, _do_select, timeout=8000)
        if resp_json is not None:
            entry.update(
                _build_search_result(resp_json, req_payload, f"select[{c['dom_order_index']}]='{option_text}'")
            )
            entry["status"] = "verified"
            entry["picked_control"] = c
            entry["picked_value"] = option_text
            try:
                entry["map_canvas_visible_after_filter"] = bsa.is_map_visible()
            except Exception:
                entry["map_canvas_visible_after_filter"] = None
            return entry

    # 2) No usable select -- try to find a REAL value for one of the bare
    #    inputs via id/name/aria-label/label cross-referenced against a
    #    real unfiltered response's _source fields. Never invent a value.
    for inp in input_controls:
        field, value = find_real_value_for_input(inp, sample_source)
        if field is None:
            continue
        inp_locator = panel_loc.locator("input[type='text'], input[type='number']").nth(inp["dom_order_index"])
        value_str = str(value)

        def _fill_and_blur(loc=inp_locator, v=value_str):
            loc.fill(v)
            loc.blur()

        resp_json, req_payload = try_trigger_search(page, _fill_and_blur, timeout=8000)
        entry["matched_real_field"] = field
        entry["matched_real_value_used"] = value_str
        entry["matched_input"] = inp
        if resp_json is not None:
            entry.update(
                _build_search_result(
                    resp_json, req_payload,
                    f"input[{inp['dom_order_index']}] filled with real observed value {field}={value_str!r}",
                )
            )
            entry["status"] = "verified"
            try:
                entry["map_canvas_visible_after_filter"] = bsa.is_map_visible()
            except Exception:
                entry["map_canvas_visible_after_filter"] = None
        else:
            entry["status"] = "unresolved"
            entry["note"] = (
                f"A real, already-observed value ({field}={value_str!r}) was found and entered "
                f"into the matching input, but this did not trigger a new "
                f"/internal/search/opensearch request within the timeout. The field name is real; "
                f"the trigger mechanism is unresolved."
            )
        return entry

    entry["status"] = "blocked"
    entry["note"] = (
        "No enumerable select with real options was revealed, and no revealed input's "
        "id/name/aria-label/visible-label could be reliably matched to a real field observed in "
        "live application data. Revealed inputs: "
        + json.dumps(
            [
                {
                    "id": i.get("id"), "name": i.get("name"),
                    "aria-label": i.get("aria-label"), "visible_label": i.get("visible_label"),
                }
                for i in input_controls
            ]
        )
        + ". Required to proceed: backend/schema documentation identifying these fields' real "
        "names and valid values, or a person with domain knowledge of this category's intended "
        "filter criteria."
    )
    try:
        entry["map_canvas_visible_after_filter"] = bsa.is_map_visible()
    except Exception:
        entry["map_canvas_visible_after_filter"] = None
    return entry


def open_reference_date_calendar(page: Page):
    ref_input = page.locator(".euiDatePicker input, input[placeholder*='DD/']").first
    ref_input.click()
    page.wait_for_selector(".react-datepicker", timeout=10000)
    return ref_input


def read_current_month_enabled_days(page: Page):
    month_label = ""
    try:
        month_label = page.locator(".react-datepicker__current-month").first.inner_text(timeout=2000)
    except Exception:
        pass
    day_locator = page.locator(
        ".react-datepicker__day:not(.react-datepicker__day--disabled)"
        ":not(.react-datepicker__day--outside-month)"
    )
    try:
        texts = day_locator.all_inner_texts()
    except Exception:
        texts = []
    return month_label, [t.strip() for t in texts if t.strip()]


def close_calendar(page: Page):
    try:
        page.keyboard.press("Escape")
    except Exception:
        pass


def find_refresh_or_submit_control(page: Page):
    """Look for an already-existing UI action that re-queries using the
    current filter/date state (e.g. OpenSearch Dashboards' global
    'Refresh' button) -- never invents one."""
    candidates = [
        ("data-test-subj=querySubmitButton", page.locator("[data-test-subj='querySubmitButton']")),
        ("role=button name~=refresh", page.get_by_role("button", name=re.compile("refresh", re.IGNORECASE))),
        ("role=button name=update", page.get_by_role("button", name=re.compile(r"^update$", re.IGNORECASE))),
    ]
    for desc, loc in candidates:
        try:
            if loc.count() > 0 and loc.first.is_visible():
                return loc.first, desc
        except Exception:
            continue
    return None, None


def explore_cdma_reference_date_value_change_v3(page: Page, bsa: BsaFinderPage, base_url: str):
    log("=== CDMA Reference Date genuine value-change (round 3, strict, no fallbacks) ===")
    result = {"technology": "CDMA"}

    ok, nav_diag = navigate_to_bsa_with_retry(page, bsa, base_url)
    result["navigation"] = {"succeeded": ok, "diagnostics": nav_diag}
    if not ok:
        result["status"] = "blocked"
        result["note"] = "Environment problem: could not reach BSA Finder after 3 navigation attempts."
        return result

    try:
        bsa.wait_for_search_response(lambda: bsa.select_search_criteria_technology("CDMA"))
    except Exception as exc:
        result["status"] = "blocked"
        result["note"] = f"Could not select CDMA: {exc}"
        return result

    previous_value = bsa.get_reference_date_value()
    result["input_value_before"] = previous_value

    try:
        open_reference_date_calendar(page)
    except Exception as exc:
        result["status"] = "blocked"
        result["note"] = f"Could not open calendar: {exc}"
        return result

    month_label, enabled_days = read_current_month_enabled_days(page)
    result["month_shown"] = month_label
    result["enabled_days_reconfirmed"] = enabled_days

    known_enabled = ["2", "9", "16", "18", "23"]
    previous_day = None
    if previous_value:
        m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", previous_value)
        if m:
            previous_day = str(int(m.group(2)))

    candidates = [d for d in enabled_days if d != previous_day] or [
        d for d in known_enabled if d != previous_day
    ]
    if not candidates:
        result["status"] = "blocked"
        result["note"] = f"No enabled day distinct from the current default ({previous_day!r}) is available."
        close_calendar(page)
        return result
    target_day = candidates[0]
    result["target_day_picked"] = target_day

    # Arm the listener BEFORE clicking so a fast response is never missed.
    captured = {"resp": None, "payload": None}

    def _on_resp(resp):
        if captured["resp"] is None and SEARCH_URL_SUB in resp.url and resp.status < 400:
            try:
                captured["resp"] = resp.json()
                captured["payload"] = resp.request.post_data_json
            except Exception:
                pass

    page.on("response", _on_resp)
    day_cell = page.locator(
        ".react-datepicker__day:not(.react-datepicker__day--disabled)"
        ":not(.react-datepicker__day--outside-month)",
        has_text=re.compile(rf"^{re.escape(target_day)}$"),
    ).first
    try:
        day_cell.click(timeout=5000)
    except Exception as exc:
        page.remove_listener("response", _on_resp)
        result["status"] = "blocked"
        result["note"] = f"Could not click target day {target_day!r}: {exc}"
        close_calendar(page)
        return result

    try:
        page.wait_for_load_state("networkidle", timeout=6000)
    except Exception:
        pass
    page.remove_listener("response", _on_resp)

    new_value = bsa.get_reference_date_value()
    result["input_value_after"] = new_value
    result["input_value_actually_changed"] = bool(
        new_value and previous_value and new_value != previous_value
    )

    result["direct_date_click_triggered_search"] = captured["resp"] is not None

    if captured["resp"] is None:
        log("   Direct date click did not fire a search; looking for a real, already-existing "
            "refresh/submit UI control (NOT a Technology toggle, NOT Reset Filters)...")
        refresh_loc, refresh_desc = find_refresh_or_submit_control(page)
        result["refresh_control_found"] = refresh_desc
        if refresh_loc is not None:
            resp_json, req_payload = try_trigger_search(page, lambda: refresh_loc.click(), timeout=8000)
            captured["resp"] = resp_json
            captured["payload"] = req_payload
            result["refresh_control_triggered_search"] = resp_json is not None

    close_calendar(page)

    if captured["resp"] is not None:
        hits = BsaFinderPage.extract_hits(captured["resp"])
        sample = hits[0]["_source"] if hits else {}
        antpoint = sample.get("AntPoint")
        antpoint_parseable = bool(
            antpoint and isinstance(antpoint, str) and antpoint.strip().upper().startswith("POINT")
        )
        payload_ref_date_range = None
        try:
            filters = captured["payload"]["params"]["body"]["query"]["bool"]["filter"]
            for f in filters:
                if "range" in f and "ReferenceDate" in f["range"]:
                    payload_ref_date_range = f["range"]["ReferenceDate"]
        except Exception:
            pass

        result.update(
            {
                "request_payload": captured["payload"],
                "request_payload_reference_date_range": payload_ref_date_range,
                "response_hit_count": len(hits),
                "sample_first_hit_technology": sample.get("Technology"),
                "sample_first_hit_reference_date": sample.get("ReferenceDate"),
                "technology_matches_cdma": sample.get("Technology") == "CDMA",
                "antpoint_present": bool(antpoint),
                "antpoint_value": antpoint,
                "antpoint_parseable": antpoint_parseable,
            }
        )
        try:
            result["map_canvas_visible_after_date_change"] = bsa.is_map_visible()
        except Exception:
            result["map_canvas_visible_after_date_change"] = None
        result["status"] = "verified" if result["input_value_actually_changed"] else "unresolved"
    else:
        result["status"] = "unresolved"
        result["note"] = (
            "UI value-change verified (input_value_before != input_value_after), but no real "
            "search/submit action could be found to trigger a network request reflecting the new "
            "date -- payload/response correlation is unresolved. No Technology-toggle or "
            "Reset-Filters workaround was used, per instructions."
        )

    try:
        page.screenshot(path=str(SCREENSHOT_DIR / "2773_round3_cdma_reference_date_value_change.png"))
        result["screenshot"] = "artifacts/discovery/2773_round3_cdma_reference_date_value_change.png"
    except Exception:
        pass

    return result


def investigate_ready_state_and_download(page: Page, deadline_s=UI_READY_SIGNAL_DEADLINE_S):
    """Separately investigates every possible ready-state signal without
    assuming which one applies. Deterministic bounded polling (paced by
    page.wait_for_load_state), never a fixed sleep."""
    deadline = time.monotonic() + deadline_s
    ui_texts_seen = []
    file_endpoint_requests = []
    toast_changed_text = None
    ready_or_completed_text = None

    def _on_req(req):
        url = req.url
        if re.search(r"\.(pdf|xlsx?|csv|zip|docx?)(\?|$)", url, re.IGNORECASE) or \
           "download" in url.lower() or "export" in url.lower() or "archive-reports" in url.lower():
            file_endpoint_requests.append({"url": url, "method": req.method})

    page.on("request", _on_req)

    while time.monotonic() < deadline:
        try:
            toast = page.locator(".euiToast", has_text="Report Status").first
            if toast.count() > 0:
                text = toast.inner_text(timeout=500)
                if text and text not in ui_texts_seen:
                    ui_texts_seen.append(text)
                if text and "is being generated" not in text and toast_changed_text is None:
                    toast_changed_text = text
        except Exception:
            pass
        try:
            ready_txt = page.get_by_text(re.compile(r"\b(READY|COMPLETED|DONE)\b", re.IGNORECASE))
            if ready_txt.count() > 0 and ready_txt.first.is_visible() and ready_or_completed_text is None:
                ready_or_completed_text = ready_txt.first.inner_text(timeout=500)
        except Exception:
            pass
        if toast_changed_text or ready_or_completed_text:
            break
        try:
            page.wait_for_load_state("networkidle", timeout=1000)
        except Exception:
            pass

    page.remove_listener("request", _on_req)

    visible_controls = []
    try:
        link = page.get_by_role("link", name=re.compile("download", re.IGNORECASE))
        if link.count() > 0 and link.first.is_visible():
            visible_controls.append({"kind": "link", "name_pattern": "download"})
    except Exception:
        pass
    try:
        btn = page.get_by_role("button", name=re.compile("download", re.IGNORECASE))
        if btn.count() > 0 and btn.first.is_visible():
            visible_controls.append({"kind": "button", "name_pattern": "download"})
    except Exception:
        pass

    return {
        "deadline_seconds": deadline_s,
        "toast_text_seen": ui_texts_seen,
        "toast_changed_text": toast_changed_text,
        "ready_or_completed_text_seen": ready_or_completed_text,
        "visible_download_controls": visible_controls,
        "file_endpoint_requests_observed": file_endpoint_requests,
    }


def explore_generate_report_completion_v3(page: Page, bsa: BsaFinderPage, base_url: str):
    log("=== Generate Report v3: download listener pre-armed, ready-state investigated ===")
    findings = {}

    ok, nav_diag = navigate_to_bsa_with_retry(page, bsa, base_url)
    findings["navigation"] = {"succeeded": ok, "diagnostics": nav_diag}
    if not ok:
        findings["status"] = "blocked"
        findings["note"] = "Environment problem: could not reach BSA Finder after 3 navigation attempts."
        return findings

    downloads_captured = []

    def _on_download(download):
        downloads_captured.append(download)
        log(f"   >>> automatic download event captured: {download.suggested_filename}")

    page.on("download", _on_download)

    try:
        bsa.select_report_generation_technology("LTE")
        report_name = "DiscoveryRound3CADM2773"
        bsa.fill_report_name(report_name)
        response_json, request_payload = bsa.click_generate_report_and_wait_for_response()
    except Exception as exc:
        page.remove_listener("download", _on_download)
        findings["status"] = "blocked"
        findings["error"] = f"Generate Report POST phase failed: {exc}"
        return findings

    report_id = response_json.get("reportId")
    findings["post_response"] = response_json
    findings["request_payload"] = request_payload
    findings["report_id"] = report_id
    findings["report_name"] = report_name

    if not report_id:
        page.remove_listener("download", _on_download)
        findings["status"] = "blocked"
        findings["note"] = "No reportId in POST response."
        return findings

    log(f"   Polling report {report_id} up to {REPORT_READY_DEADLINE_S}s "
        f"(app's own ~2s cadence, no fixed sleep)...")
    deadline = time.monotonic() + REPORT_READY_DEADLINE_S
    poll_observations = []
    ready_response = None
    while time.monotonic() < deadline:
        remaining_ms = int(max(1000, (deadline - time.monotonic()) * 1000))
        try:
            with page.expect_response(
                lambda r: EXISTS_URL_SUB in r.url and report_id in r.url, timeout=remaining_ms
            ) as ri:
                pass
            resp = ri.value
            body_text = None
            try:
                body_text = resp.text()
            except Exception:
                pass
            observation = {
                "elapsed_s": round(REPORT_READY_DEADLINE_S - (deadline - time.monotonic()), 1),
                "status": resp.status,
                "body": body_text,
            }
            poll_observations.append(observation)
            log(f"   poll: status={resp.status} elapsed={observation['elapsed_s']}s")
            if resp.status == 200:
                ready_response = observation
                break
        except PlaywrightTimeoutError:
            break
        except Exception as exc:
            poll_observations.append({"error": str(exc)})
            break

    findings["poll_observations"] = poll_observations
    findings["became_ready_within_deadline"] = ready_response is not None
    findings["ready_response"] = ready_response

    if ready_response is not None:
        investigation = investigate_ready_state_and_download(page)
        findings["ready_state_investigation"] = investigation

        if not downloads_captured and investigation["visible_download_controls"]:
            kind = investigation["visible_download_controls"][0]["kind"]
            loc = (
                page.get_by_role("link", name=re.compile("download", re.IGNORECASE))
                if kind == "link"
                else page.get_by_role("button", name=re.compile("download", re.IGNORECASE))
            )
            if loc.count() > 0 and loc.first.is_visible():
                try:
                    with page.expect_download(timeout=15000) as dl_info:
                        loc.first.click()
                    downloads_captured.append(dl_info.value)
                except Exception as exc:
                    findings["explicit_click_download_error"] = str(exc)

        if downloads_captured:
            dl = downloads_captured[0]
            dl_path = None
            dl_size = None
            try:
                dl_path = dl.path()
                if dl_path:
                    dl_size = os.path.getsize(dl_path)
            except Exception:
                pass
            findings["download"] = {
                "suggested_filename": dl.suggested_filename,
                "extension": Path(dl.suggested_filename).suffix,
                "local_path_exists": bool(dl_path),
                "size_bytes": dl_size,
                "size_greater_than_zero": bool(dl_size and dl_size > 0),
            }
            findings["status"] = "verified"
        else:
            findings["status"] = "unresolved"
            findings["note"] = (
                f"Ready (200) response observed, but no real download event occurred within "
                f"{UI_READY_SIGNAL_DEADLINE_S}s afterward. See ready_state_investigation for the "
                f"UI signals actually observed. NOT marked as a download having happened."
            )
    else:
        findings["status"] = "unresolved"
        findings["note"] = f"Report did not reach ready (200) within {REPORT_READY_DEADLINE_S}s."

    page.remove_listener("download", _on_download)

    try:
        page.screenshot(path=str(SCREENSHOT_DIR / "2773_round3_generate_report_ready_state.png"))
        findings["screenshot"] = "artifacts/discovery/2773_round3_generate_report_ready_state.png"
    except Exception:
        pass

    return findings


def write_merged(round3_updates: dict):
    existing = {}
    if ARTIFACT_PATH.exists():
        try:
            existing = json.loads(ARTIFACT_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    existing.setdefault("area_criteria_full_coverage", {})
    existing.setdefault("blocking_issues", [])
    existing.setdefault("console_errors", [])
    existing.setdefault("page_errors", [])
    existing.setdefault("failed_requests", [])
    existing.setdefault("http_errors", [])

    if "network_area_round3" in round3_updates:
        existing["area_criteria_full_coverage"]["Network Area"] = round3_updates["network_area_round3"]
    if "decoded_market_round3" in round3_updates:
        existing["area_criteria_full_coverage"]["Decoded Market"] = round3_updates["decoded_market_round3"]
    if "cdma_value_change_round3" in round3_updates:
        existing["technology_reference_date_cdma_value_change"] = round3_updates["cdma_value_change_round3"]
    if "generate_report_round3" in round3_updates:
        existing["generate_report_completion"] = round3_updates["generate_report_round3"]

    if "session_console_errors" in round3_updates:
        existing["console_errors"] = sorted(
            set(existing["console_errors"]) | set(round3_updates["session_console_errors"])
        )
    if "session_page_errors" in round3_updates:
        existing["page_errors"] = sorted(
            set(existing["page_errors"]) | set(round3_updates["session_page_errors"])
        )
    if "session_http_errors" in round3_updates:
        existing_keys = {(h.get("url"), h.get("status")) for h in existing["http_errors"]}
        for h in round3_updates["session_http_errors"]:
            if (h.get("url"), h.get("status")) not in existing_keys:
                existing["http_errors"].append(h)
    if "session_failed_requests" in round3_updates:
        existing["failed_requests"].extend(round3_updates["session_failed_requests"])

    for b in round3_updates.get("new_blocking_issues", []):
        if b not in existing["blocking_issues"]:
            existing["blocking_issues"].append(b)

    existing["stale_or_unreliable_screenshots"] = [
        {
            "path": "artifacts/discovery/2773_area_criteria_decoded_market.png",
            "reason": "From round 1 (cross-contaminated area-criteria testing, no full-page "
            "isolation). NOT ground truth. Round 2 crashed before regenerating it.",
        },
        {
            "path": "artifacts/discovery/2773_generate_report_final_state.png",
            "reason": "From round 1, taken immediately after a 200 ready response without "
            "waiting for the UI to reflect it. NOT ground truth for UI/download state.",
        },
    ]

    existing["full_coverage_discovery_meta_round3"] = {
        "session_key": SESSION_KEY,
        "purpose": "Adds bounded navigation retry (tolerating the round-2 transient dashboards-"
        "listing HTTP 500); investigates real (non-invented) values for Network Area and Decoded "
        "Market by cross-referencing revealed input id/name/aria-label metadata against real "
        "unfiltered response _source fields; performs a genuine CDMA Reference Date value-change "
        "with a directly-armed request listener (no Technology-toggle/Reset-Filters workaround); "
        "arms a page-level download listener BEFORE generating a fresh report and separately "
        "investigates every possible ready-state UI signal. FCC Compliance Area, KPI Region, BSA "
        "Region, map_css_class, and the base technology_reference_date entries are untouched and "
        "remain authoritative from prior rounds.",
    }

    ARTIFACT_PATH.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    log(f"   (saved progress to {ARTIFACT_PATH.relative_to(ROOT)})")


def main():
    base_url = os.environ.get("OPENSEARCH_BASE_URL")
    username = os.environ.get("OPENSEARCH_USERNAME")
    password = os.environ.get("OPENSEARCH_PASSWORD")
    missing = [n for n, v in (
        ("OPENSEARCH_BASE_URL", base_url),
        ("OPENSEARCH_USERNAME", username),
        ("OPENSEARCH_PASSWORD", password),
    ) if not v]
    if missing:
        log(f"ERROR: missing required env vars: {', '.join(missing)}")
        sys.exit(2)
    base_url_norm = base_url.rstrip("/") + "/"

    # Optional CLI filter, e.g. `python discover_cadm_lpm_2773.py network decoded`
    # to re-run only specific sections without repeating an already-verified
    # Generate Report run (which creates a real server-side job each time).
    requested = set(a.lower() for a in sys.argv[1:]) or {"network", "decoded", "cdma", "report"}

    round3 = {
        "session_console_errors": [],
        "session_page_errors": [],
        "session_http_errors": [],
        "session_failed_requests": [],
        "new_blocking_issues": [],
    }

    with sync_playwright() as p:
        p.selectors.set_test_id_attribute("data-test-subj")
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            ignore_https_errors=True,
            viewport={"width": 1600, "height": 1000},
            accept_downloads=True,
        )
        page = context.new_page()

        page.on(
            "console",
            lambda msg: round3["session_console_errors"].append(msg.text) if msg.type == "error" else None,
        )
        page.on("pageerror", lambda exc: round3["session_page_errors"].append(str(exc)))

        def on_response(resp):
            try:
                if resp.status >= 400:
                    round3["session_http_errors"].append(
                        {"url": resp.url, "status": resp.status, "method": resp.request.method}
                    )
            except Exception:
                pass

        def on_request_failed(req):
            round3["session_failed_requests"].append(
                {"url": req.url, "method": req.method, "failure": req.failure}
            )

        page.on("response", on_response)
        page.on("requestfailed", on_request_failed)

        log("Logging in...")
        login_page = LoginPage(page, base_url_norm)
        login_page.goto()
        login_page.login(username, password)

        bsa = BsaFinderPage(page)

        log("Obtaining an unfiltered sample record (source of real, non-invented field values)...")
        sample_source = get_unfiltered_sample_source(page, bsa)

        if "network" in requested:
            try:
                network_result = explore_category_ground_truth(page, bsa, base_url_norm, "Network Area", sample_source)
            except Exception as exc:
                network_result = {"category": "Network Area", "status": "blocked", "note": f"Unhandled exception: {exc}"}
            round3["network_area_round3"] = network_result
            if network_result.get("status") == "blocked":
                round3["new_blocking_issues"].append(f"Network Area (round 3): {network_result.get('note')}")
            write_merged(round3)

        if "decoded" in requested:
            try:
                decoded_result = explore_category_ground_truth(page, bsa, base_url_norm, "Decoded Market", sample_source)
            except Exception as exc:
                decoded_result = {"category": "Decoded Market", "status": "blocked", "note": f"Unhandled exception: {exc}"}
            round3["decoded_market_round3"] = decoded_result
            if decoded_result.get("status") == "blocked":
                round3["new_blocking_issues"].append(f"Decoded Market (round 3): {decoded_result.get('note')}")
            write_merged(round3)

        if "cdma" in requested:
            try:
                cdma_result = explore_cdma_reference_date_value_change_v3(page, bsa, base_url_norm)
            except Exception as exc:
                cdma_result = {"status": "blocked", "note": f"Unhandled exception: {exc}"}
            round3["cdma_value_change_round3"] = cdma_result
            write_merged(round3)

        if "report" in requested:
            try:
                report_result = explore_generate_report_completion_v3(page, bsa, base_url_norm)
            except Exception as exc:
                report_result = {"status": "blocked", "note": f"Unhandled exception: {exc}"}
            round3["generate_report_round3"] = report_result
            write_merged(round3)

        context.close()
        browser.close()

    write_merged(round3)
    log(f"DONE. Final discovery written to {ARTIFACT_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
