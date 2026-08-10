"""Local, non-LLM execution-to-report runner for CADM-LPM-2773.

Run from the repo root:

    python scripts\\run_2773.py

What it does, all mechanically (no Claude/LLM/API call of any kind):

1. Runs the full CADM-LPM-2773 pytest suite as a subprocess, writing
   JUnit XML to a throwaway path under the gitignored test-results/ dir.
2. Parses that JUnit XML -- the machine-readable source of truth for
   what actually happened in THIS run.
3. Regenerates artifacts/execution/CADM-LPM-2773-execution.json from it.
4. Regenerates reports/CADM-LPM-2773-report.md from the SAME execution
   JSON, so the terminal result and the report can never describe two
   different runs.
5. Does this even if pytest fails, times out, or a collection error
   happens -- a report is always produced.
6. Exits with pytest's real return code (0 only when every test passed).

Never fabricates a result: signals this runner cannot actually observe
(console/page/network errors -- conftest.py has no such instrumentation)
are written as "not recorded", never guessed as clean. Failure
classification per project rule (CLAUDE.md) requires real diagnosis, which
a mechanical parser cannot perform -- failed scenarios are classified
"Unknown" here and flagged for manual/test-runner-agent review rather than
guessed.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEST_CASE_ID = "CADM-LPM-2773"
TEST_FILE = "tests/test_cadm_lpm_2773.py"

EXECUTION_JSON_PATH = ROOT / "artifacts" / "execution" / f"{TEST_CASE_ID}-execution.json"
REPORT_PATH = ROOT / "reports" / f"{TEST_CASE_ID}-report.md"
JUNIT_XML_PATH = ROOT / "test-results" / f"{TEST_CASE_ID}-junit.xml"
DISCOVERY_JSON_PATH = ROOT / "artifacts" / "discovery" / f"{TEST_CASE_ID}-discovery.json"
TEST_DATA_PATH = ROOT / "test_data" / f"{TEST_CASE_ID}.json"
TEST_CASE_MD_PATH = ROOT / "test_cases" / f"{TEST_CASE_ID}.md"
SCREENSHOT_DIR = ROOT / "artifacts" / "screenshots"
TRACE_DIR = ROOT / "artifacts" / "traces"
VIDEO_DIR = ROOT / "artifacts" / "videos"

DEFAULT_TIMEOUT_SECONDS = 1800  # safety net only; real deadlines live inside the test itself

# ---------------------------------------------------------------------------
# Scenario metadata: this maps the 13 fixed JUnit test names in this suite to
# human-readable report content. Hardcoded on purpose -- this script is
# specific to CADM-LPM-2773's fixed, known scenario set (matches the
# convention of scripts/discover_cadm_lpm_2773.py). If a test name isn't
# found here (suite changed), a generic fallback is used instead of crashing.
# ---------------------------------------------------------------------------

GROUP_OF_FUNC = {
    "test_search_criteria_technology_and_reference_date": "search_criteria_technology_reference_date",
    "test_area_criteria_all_categories": "area_criteria",
    "test_reset_filters_clears_search_criteria": "reset_filters",
    "test_generate_audit_report_post_only": "report_post_only",
    "test_generate_audit_report_full_completion_and_download": "report_full_completion_and_download",
}
REPORT_GROUPS = {"report_post_only", "report_full_completion_and_download"}

SCENARIO_META = {
    "test_search_criteria_technology_and_reference_date[chromium-5G]": {
        "scenario": "Search Criteria Technology & Reference Date", "dataset": "5G", "coverage": "FULL",
        "pass_note": "Settled Technology + Reference Date confirmed end-to-end",
    },
    "test_search_criteria_technology_and_reference_date[chromium-LTE]": {
        "scenario": "Search Criteria Technology & Reference Date", "dataset": "LTE", "coverage": "FULL",
        "pass_note": "Settled Technology + Reference Date confirmed end-to-end",
    },
    "test_search_criteria_technology_and_reference_date[chromium-CDMA]": {
        "scenario": "Search Criteria Technology & Reference Date", "dataset": "CDMA", "coverage": "FULL",
        "pass_note": "Final settled transaction correctly selected over a transient earlier one",
    },
    "test_area_criteria_all_categories[chromium-FCC Compliance Area]": {
        "scenario": "Area Criteria", "dataset": "FCC Compliance Area", "coverage": "FULL",
        "pass_note": "State=AK filter confirmed end-to-end",
    },
    "test_area_criteria_all_categories[chromium-Network Area]": {
        "scenario": "Area Criteria", "dataset": "Network Area", "coverage": "FULL",
        "pass_note": "MCC=311 filter confirmed end-to-end",
    },
    "test_area_criteria_all_categories[chromium-Decoded Market]": {
        "scenario": "Area Criteria", "dataset": "Decoded Market", "coverage": "FULL",
        "pass_note": "MarketId=291 filter confirmed end-to-end",
    },
    "test_area_criteria_all_categories[chromium-KPI Region]": {
        "scenario": "Area Criteria", "dataset": "KPI Region", "coverage": "FULL",
        "pass_note": "KPIRegion filter confirmed end-to-end",
    },
    "test_area_criteria_all_categories[chromium-BSA Region]": {
        "scenario": "Area Criteria", "dataset": "BSA Region", "coverage": "FULL",
        "pass_note": "BSARegion filter confirmed end-to-end",
    },
    "test_reset_filters_clears_search_criteria[chromium-wide_range]": {
        "scenario": "Reset Filters", "dataset": "wide_range", "coverage": "FULL",
        "pass_note": "Filters applied then cleared, confirmed",
    },
    "test_reset_filters_clears_search_criteria[chromium-narrow_range]": {
        "scenario": "Reset Filters", "dataset": "narrow_range", "coverage": "FULL",
        "pass_note": "Filters applied then cleared, confirmed",
    },
    "test_generate_audit_report_post_only[chromium-5G]": {
        "scenario": "Generate Report (POST only)", "dataset": "5G", "coverage": "FULL",
        "pass_note": "POST + payload + non-empty reportId confirmed; full coverage for the intended POST-only scope",
    },
    "test_generate_audit_report_post_only[chromium-LTE]": {
        "scenario": "Generate Report (POST only)", "dataset": "LTE", "coverage": "FULL",
        "pass_note": "POST + payload + non-empty reportId confirmed; full coverage for the intended POST-only scope",
    },
    "test_generate_audit_report_full_completion_and_download[chromium]": {
        "scenario": "Generate Report (full completion & download)", "dataset": "LTE_5G", "coverage": "FULL",
        "pass_note": "POST, ready state, real `.xlsx` download confirmed",
    },
}

GROUP_CONFIRMED_TEXT = {
    "search_criteria_technology_reference_date": (
        "For each Technology: the application's settled Technology-dependent Reference Date was "
        "read dynamically from the UI (non-empty, MM/DD/YYYY format) after the search-request stream "
        "for that Technology selection went quiet (event-driven settling, no fixed sleep); the FINAL "
        "settled search transaction's payload Technology matched the selected Technology and its "
        "ReferenceDate.gte/lte calendar dates both matched that settled UI date; every returned "
        "response hit's Technology and ReferenceDate matched the same settled values; AntPoint present "
        "and parseable; map canvas visible. No fixed/exact date was asserted in any scenario. Literal "
        "UI date and payload values were not printed to stdout and are not recorded here."
    ),
    "area_criteria": (
        "For each category: request payload carried a match_phrase filter on the real field/value; "
        "every returned response hit's field matched; AntPoint present and parseable; map canvas visible."
    ),
    "reset_filters": (
        "Both datasets: Technology and Area Criteria selects matched the applied values before Reset "
        "Filters; both selects reverted to '' after clicking Reset Filters."
    ),
    "report_post_only": (
        "For both: Report Name left empty (optional field); Generate Report POST succeeded; request "
        "payload bsaAuditReportOptionsDto.technology matched the selected Technology; response reportId "
        "non-empty. Completion was not exercised for these two by design (deliberate reduced scope, not "
        "a limitation)."
    ),
    "report_full_completion_and_download": (
        "Report Name left empty; POST succeeded; request payload technology == 'LTE_5G'; response "
        "reportId non-empty; polling reached a ready (200) state within the deadline; a real Download "
        "event was captured; file extension == '.xlsx'; downloaded file size > 0 bytes."
    ),
}

VALIDATION_AREAS = [
    ("Technology Filter (Search Criteria)", ["search_criteria_technology_reference_date"],
     "Selecting a Technology (5G/LTE/CDMA) filters the results table/map"),
    ("Reference Date", ["search_criteria_technology_reference_date"],
     "Reference Date is Technology-dependent and loaded dynamically; the result table/map reflect it"),
    ("Area Criteria", ["area_criteria"],
     "Selecting any of the 5 named categories filters the results table/map"),
    ("Reset Filters", ["reset_filters"],
     'Clicking "reset filters" clears applied filters'),
    ("Map", ["search_criteria_technology_reference_date", "area_criteria"],
     "Map reflects the filtered results (canvas visibility + AntPoint presence only; marker count not validated)"),
    ("Audit Report Generation", ["report_post_only", "report_full_completion_and_download"],
     "Generate Report produces the Audit Report reflecting applied filters"),
]


def _safe_node_name(nodeid: str) -> str:
    """Mirrors conftest.py::_safe_node_name so screenshot/trace file lookups match."""
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", nodeid).strip("_")


def run_pytest(headed: bool, timeout_seconds: int) -> tuple[int | None, bool]:
    """Runs the suite as a subprocess, streaming output straight to this
    terminal (never captured/hidden). Returns (returncode, timed_out).
    returncode is None only if pytest could not even be launched."""
    JUNIT_XML_PATH.parent.mkdir(parents=True, exist_ok=True)
    if JUNIT_XML_PATH.exists():
        JUNIT_XML_PATH.unlink()

    cmd = [sys.executable, "-m", "pytest", TEST_FILE, "-v", "-s"]
    if headed:
        cmd.append("--headed")
    cmd.append(f"--junitxml={JUNIT_XML_PATH.as_posix()}")

    print(f"[run_2773] Running: {' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, cwd=ROOT, timeout=timeout_seconds)
        return result.returncode, False
    except subprocess.TimeoutExpired:
        print(f"[run_2773] pytest did not finish within {timeout_seconds}s; treating as a hang.")
        return None, True


def parse_junit_xml(path: Path) -> dict | None:
    if not path.exists():
        return None
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError:
        return None

    suite = root.find("testsuite") if root.tag == "testsuites" else root
    if suite is None:
        return None

    cases = []
    for tc in suite.findall("testcase"):
        name = tc.get("name", "")
        case_time = float(tc.get("time") or 0)
        failure = tc.find("failure")
        error = tc.find("error")
        skipped = tc.find("skipped")
        if failure is not None:
            status, node = "FAILED", failure
        elif error is not None:
            status, node = "FAILED", error
        elif skipped is not None:
            status, node = "SKIPPED", skipped
        else:
            status, node = "PASSED", None

        message = (node.get("message") or "").strip() if node is not None else ""
        detail = (node.text or "").strip() if node is not None else ""
        cases.append({
            "name": name,
            "time": case_time,
            "status": status,
            "message": message,
            "detail": detail,
        })

    suite_time = suite.get("time")
    return {
        "duration_seconds": float(suite_time) if suite_time else sum(c["time"] for c in cases),
        "cases": cases,
    }


def _func_and_dataset(raw_name: str) -> tuple[str, str | None]:
    m = re.match(r"^(?P<func>[^\[]+)(\[(?P<param>.+)\])?$", raw_name)
    if not m:
        return raw_name, None
    func = m.group("func")
    param = m.group("param")
    if param is None:
        return func, None
    dataset = param[len("chromium-"):] if param.startswith("chromium-") else (None if param == "chromium" else param)
    return func, dataset


def _first_failure_line(detail: str, message: str) -> str:
    text = message or detail
    if not text:
        return "not recorded"
    first_line = text.strip().splitlines()[0].strip()
    return (first_line[:200] + "...") if len(first_line) > 200 else first_line


def build_execution_json(junit: dict | None, returncode: int | None, timed_out: bool,
                          wall_duration_seconds: float, headed: bool) -> dict:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    suite_command = f"pytest {TEST_FILE} -v -s" + (" --headed" if headed else "")

    if junit is None:
        # pytest never produced parseable JUnit XML: collection failure, a
        # runner-level timeout/hang, or the process crashed outright. No
        # per-scenario data exists to report -- BLOCKED, not a guessed FAIL.
        classification = "Environment problem" if timed_out else "Unknown"
        last_step = (
            f"pytest did not finish within the runner's {DEFAULT_TIMEOUT_SECONDS}s safety timeout"
            if timed_out else
            f"pytest exited (code={returncode}) without producing a parseable JUnit XML report"
        )
        return {
            "test_case_id": TEST_CASE_ID,
            "execution_status": "BLOCKED",
            "validation_coverage": "NOT EXECUTED",
            "execution_timestamp": timestamp,
            "execution_timestamp_note": "Captured immediately after scripts/run_2773.py's subprocess returned/timed out.",
            "browser": "chromium",
            "environment": (
                "opensearch-dashboard (BSA Finder dashboard) -- base URL and credentials are read from "
                "environment variables named in test_cases/CADM-LPM-2773.md; no value recorded here."
            ),
            "suite_command": suite_command,
            "total": 0, "passed": 0, "failed": 0, "skipped": 0,
            "duration_seconds": round(wall_duration_seconds, 2),
            "scenario_results": {},
            "validation_evidence": {},
            "console_errors": [], "page_errors": [], "failed_requests": [], "http_errors": [],
            "execution_health_measured": False,
            "failure_classification": classification,
            "last_successful_step": last_step,
            "screenshots": [], "traces": [], "videos": [],
            "failures": [{
                "scenario": "(suite did not report per-scenario results)",
                "dataset": "not recorded",
                "message": last_step,
                "classification": classification,
            }],
            "generated_by": "scripts/run_2773.py (mechanical, no LLM)",
        }

    cases = junit["cases"]
    total = len(cases)
    passed = sum(1 for c in cases if c["status"] == "PASSED")
    failed = sum(1 for c in cases if c["status"] == "FAILED")
    skipped = sum(1 for c in cases if c["status"] == "SKIPPED")

    scenario_results = {c["name"]: c["status"] for c in cases}

    # Per-group pass/fail, used for validation_evidence + Non-Report/Report coverage
    group_cases: dict[str, list[dict]] = {}
    for c in cases:
        func, _ = _func_and_dataset(c["name"])
        group = GROUP_OF_FUNC.get(func, func)
        group_cases.setdefault(group, []).append(c)

    validation_evidence = {}
    for group, group_case_list in group_cases.items():
        group_total = len(group_case_list)
        group_passed = sum(1 for c in group_case_list if c["status"] == "PASSED")
        if group_passed == group_total:
            confirmed = GROUP_CONFIRMED_TEXT.get(group, f"{group_passed}/{group_total} PASSED.")
            result = f"{group_passed}/{group_total} PASSED"
        else:
            failing = [c for c in group_case_list if c["status"] != "PASSED"]
            details = "; ".join(
                f"{c['name']}: {_first_failure_line(c['detail'], c['message'])}" for c in failing
            )
            confirmed = f"{group_passed}/{group_total} passed this run. Failing/skipped: {details}"
            result = f"{group_passed}/{group_total} PASSED"
        validation_evidence[group] = {
            "scenarios": [c["name"] for c in group_case_list],
            "result": result,
            "confirmed": confirmed,
        }

    failures = []
    for c in cases:
        if c["status"] == "PASSED":
            continue
        func, dataset = _func_and_dataset(c["name"])
        meta = SCENARIO_META.get(c["name"], {})
        failures.append({
            "scenario": meta.get("scenario", func),
            "dataset": meta.get("dataset", dataset or "not recorded"),
            "status": c["status"],
            "message": _first_failure_line(c["detail"], c["message"]),
            "classification": "Unknown",
            "classification_note": (
                "Automated runner does not diagnose root cause; classify manually or via "
                "test-runner-agent before treating this as an application defect."
            ),
        })

    if total == 0:
        execution_status = "BLOCKED"
        validation_coverage = "NOT EXECUTED"
    elif failed == 0 and skipped == 0:
        execution_status = "PASSED"
        validation_coverage = "FULL"
    elif passed == 0:
        execution_status = "FAILED"
        validation_coverage = "NOT EXECUTED"
    else:
        execution_status = "FAILED"
        validation_coverage = "PARTIAL"

    failure_classification = "" if execution_status == "PASSED" else "mixed" if failures else ""
    if len(failures) == 1:
        failure_classification = failures[0]["classification"]

    if cases:
        last_case = cases[-1]
        last_successful_step = (
            f"{last_case['name']} completed (last test executed in this run)"
            if last_case["status"] == "PASSED"
            else f"Last executed scenario {last_case['name']} did not pass ({last_case['status']})"
        )
    else:
        last_successful_step = "not recorded"

    # Screenshot/trace collection: conftest.py only writes these on failure.
    screenshots, traces = [], []
    for c in cases:
        if c["status"] != "FAILED":
            continue
        safe = _safe_node_name(f"tests/test_cadm_lpm_2773.py::{c['name']}")
        shot = SCREENSHOT_DIR / f"{safe}.png"
        trace = TRACE_DIR / f"{safe}.zip"
        if shot.exists():
            screenshots.append(str(shot.relative_to(ROOT)).replace("\\", "/"))
        if trace.exists():
            traces.append(str(trace.relative_to(ROOT)).replace("\\", "/"))

    return {
        "test_case_id": TEST_CASE_ID,
        "execution_status": execution_status,
        "validation_coverage": validation_coverage,
        "execution_timestamp": timestamp,
        "execution_timestamp_note": (
            "Captured when this artifact was written, immediately after the full-suite run finished "
            f"(duration {wall_duration_seconds:.2f}s), by scripts/run_2773.py from that run's JUnit XML."
        ),
        "browser": "chromium",
        "environment": (
            "opensearch-dashboard (BSA Finder dashboard) -- base URL and credentials are read from "
            "environment variables named in test_cases/CADM-LPM-2773.md; no value recorded here."
        ),
        "suite_command": suite_command,
        "total": total, "passed": passed, "failed": failed, "skipped": skipped,
        "duration_seconds": round(junit["duration_seconds"], 2),
        "scenario_results": scenario_results,
        "validation_evidence": validation_evidence,
        "console_errors": [], "page_errors": [], "failed_requests": [], "http_errors": [],
        "execution_health_measured": False,
        "failure_classification": failure_classification,
        "last_successful_step": last_successful_step,
        "screenshots": screenshots,
        "traces": traces,
        "videos": [],
        "failures": failures,
        "generated_by": "scripts/run_2773.py (mechanical, no LLM)",
    }


def _artifact_row(label: str, path: Path | None, repo_rel_path: str | None, empty_ok_reason: str | None = None) -> str:
    """repo_rel_path is relative to the repo root (e.g. 'artifacts/x.json');
    the Markdown link (relative to reports/) is derived from it, while the
    displayed label always shows the repo-root-relative path."""
    if path is None:
        return f"| {label} | - | `not recorded` |"
    if path.exists():
        href = f"../{repo_rel_path}"
        return f"| {label} | [`{repo_rel_path}`]({href}) | `AVAILABLE` |"
    if empty_ok_reason:
        return f"| {label} | - | `{empty_ok_reason}` |"
    return f"| {label} | `{repo_rel_path}` | `MISSING` |"


def _short(text: str, max_len: int = 200) -> str:
    """First sentence, or a hard truncation if even the first sentence is
    long -- keeps Validation Summary cells scannable. Never adds content,
    only cuts already-true text short."""
    if not text or len(text) <= max_len:
        return text
    first_sentence_end = text.find(". ")
    if 0 < first_sentence_end <= max_len:
        return text[: first_sentence_end + 1]
    return text[:max_len].rstrip() + "..."


def _combine_statuses(statuses: list[str]) -> str:
    if all(s == "PASSED" for s in statuses):
        return "PASSED"
    if all(s == "FAILED" for s in statuses):
        return "FAILED"
    return "PARTIAL"


def _group_status(validation_evidence: dict, group: str) -> str:
    entry = validation_evidence.get(group)
    if not entry:
        return "NOT EXECUTED"
    result = entry.get("result", "")
    m = re.match(r"^(\d+)/(\d+) PASSED$", result)
    if not m:
        return "NOT EXECUTED"
    p, t = int(m.group(1)), int(m.group(2))
    if t == 0:
        return "NOT EXECUTED"
    return "PASSED" if p == t else ("FAILED" if p == 0 else "PARTIAL")


def _load_test_data() -> dict:
    if not TEST_DATA_PATH.exists():
        return {}
    return json.loads(TEST_DATA_PATH.read_text(encoding="utf-8"))


def render_applied_test_data() -> str:
    data = _load_test_data()
    if not data:
        return "| Dataset | Parameter | Value | Source |\n|---|---|---|---|\n| not recorded | not recorded | not recorded | test_data file missing |"

    lines = ["| Dataset | Parameter | Value | Source |", "|---|---|---|---|"]
    src = f"`test_data/{TEST_CASE_ID}.json`"

    techs = data.get("search_criteria_technologies", {})
    tech_names = [k for k in techs if not k.startswith("_")]
    lines.append(f"| Search Criteria Technology | Technology | `{'`, `'.join(tech_names)}` | {src} -> `search_criteria_technologies` |")
    lines.append(f"| Search Criteria Technology | Reference Date | read dynamically per Technology at run time, not asserted to a fixed value | {src} (`assert_exact_date: false`) |")

    for category, case in data.get("area_criteria_cases", {}).items():
        if category.startswith("_") or not isinstance(case, dict):
            continue
        lines.append(f"| Area Criteria -- {category} | {case.get('field', 'not recorded')} | `{case.get('value', 'not recorded')}` | {src} -> `area_criteria_cases` |")

    for name, ds in data.get("datasets", {}).items():
        lines.append(
            f"| Reset Filters -- {name} | Technology / Area Criteria | "
            f"`{ds.get('search_criteria_technology', 'not recorded')}` / {ds.get('area_criteria_category', 'not recorded')} = "
            f"`{ds.get('area_criteria_value', 'not recorded')}` | {src} -> `datasets.{name}` |"
        )

    report_cases = {
        k: v for k, v in data.get("report_generation_cases", {}).items()
        if not k.startswith("_") and isinstance(v, dict)
    }
    post_only = [k for k, v in report_cases.items() if not v.get("full_completion_required")]
    if post_only:
        lines.append(f"| Report Generation (POST only) -- {', '.join(post_only)} | Report Name | `` (left empty -- optional field) | {src} -> `report_generation_cases` |")
    for k, case in report_cases.items():
        if case.get("full_completion_required"):
            lines.append(f"| Report Generation (full completion) -- {k} | Report Name | `` (left empty -- optional field) | {src} -> `report_generation_cases.{k}` |")

    return "\n".join(lines)


def render_report(execution: dict) -> str:
    status = execution["execution_status"]
    lines: list[str] = []

    if status == "BLOCKED":
        lines.append("## Execution Summary\n")
        lines.append("| Field | Value |")
        lines.append("|---|---|")
        lines.append(f"| Test Case | `{TEST_CASE_ID}` |")
        lines.append("| Title | `BSA Finder:: Time - Search Criteria-Audit report generation` |")
        lines.append(f"| Execution Status | `{status}` |")
        lines.append(f"| Validation Coverage | `{execution['validation_coverage']}` |")
        lines.append(f"| Automated Scenarios | `{execution['passed']}/{execution['total']}` |")
        lines.append("")
        lines.append("## Blocking Summary\n")
        lines.append("| Field | Detail |")
        lines.append("|---|---|")
        lines.append("| Blocking Stage | `execution` |")
        lines.append(f"| Blocking Issue | `{execution['last_successful_step']}` |")
        lines.append("| Execution Performed | `No` |")
        lines.append(f"| Required Action | `{execution['failure_classification']}: re-run scripts/run_2773.py; if it hangs again, investigate the backend/report-generation job directly` |")
        lines.append("")
        lines.append("## Technical References\n")
        lines.append("| Source | Purpose |")
        lines.append("|---|---|")
        lines.append(f"| `test_cases/{TEST_CASE_ID}.md` | Manual test case |")
        lines.append(f"| `artifacts/execution/{TEST_CASE_ID}-execution.json` | Execution result (this run) |")
        lines.append("")
        lines.append(f"_Report generated mechanically by `scripts/run_2773.py` -- no LLM was involved. Timestamp: {execution['execution_timestamp']}._")
        return "\n".join(lines) + "\n"

    total, passed, failed = execution["total"], execution["passed"], execution["failed"]
    skipped = execution["skipped"]
    ve = execution["validation_evidence"]
    non_report_groups = [g for g in GROUP_OF_FUNC.values() if g not in REPORT_GROUPS]
    non_report_status = _combine_statuses([_group_status(ve, g) for g in non_report_groups])
    report_status = _combine_statuses([_group_status(ve, g) for g in REPORT_GROUPS])

    lines.append("## Execution Summary\n")
    lines.append("| Field | Value |")
    lines.append("|---|---|")
    lines.append(f"| Test Case | `{TEST_CASE_ID}` |")
    lines.append("| Title | `BSA Finder:: Time - Search Criteria-Audit report generation` |")
    lines.append(f"| Execution Status | `{status}` |")
    lines.append(f"| Validation Coverage | `{execution['validation_coverage']}` |")
    lines.append(f"| Non-Report Coverage | `{non_report_status}` |")
    lines.append(f"| Report Coverage | `{report_status}` |")
    lines.append(f"| Automated Scenarios | `{passed}/{total}` |")
    lines.append(f"| Failed Scenarios | `{failed}` |")
    if skipped:
        lines.append(f"| Skipped Scenarios | `{skipped}` |")
    lines.append("| Scope Limitations | `0` |")
    lines.append("| Automation Fix Applied | `No` |")
    lines.append("")

    if status != "PASSED":
        lines.append("## Failure Summary\n")
        lines.append("| Field | Detail |")
        lines.append("|---|---|")
        lines.append(f"| Failed Scenarios | `{failed}` |")
        primary = execution["failure_classification"] or "not recorded"
        lines.append(f"| Primary Classification | `{primary}` |")
        lines.append("")

        lines.append("## Failure Details\n")
        for i, f in enumerate(execution["failures"], start=1):
            lines.append(f"### Failure {i} -- `{f['scenario']}`\n")
            lines.append("| Field | Detail |")
            lines.append("|---|---|")
            lines.append(f"| Scenario | `{f['scenario']}` |")
            lines.append(f"| Dataset | `{f['dataset']}` |")
            lines.append(f"| Status | `{f['status']}` |")
            lines.append(f"| Error Message | `{f['message']}` |")
            lines.append(f"| Failure Classification | `{f['classification']}` |")
            lines.append(f"| Classification Note | {f['classification_note']} |")
            lines.append("")

    lines.append("## Scenario Results\n")
    lines.append("| Scenario | Dataset | Execution Result | Coverage | Short Note |")
    lines.append("|---|---|---|---|---|")
    for name, result in execution["scenario_results"].items():
        meta = SCENARIO_META.get(name)
        if meta:
            scenario, dataset, coverage = meta["scenario"], meta["dataset"], meta["coverage"]
            note = meta["pass_note"] if result == "PASSED" else next(
                (f["message"] for f in execution["failures"] if f["scenario"] == scenario and f["dataset"] == dataset),
                "See Failure Details" if result == "FAILED" else "not recorded",
            )
        else:
            func, dataset = _func_and_dataset(name)
            scenario, coverage = func, "not recorded"
            note = "not recorded"
        lines.append(f"| {scenario} | {dataset} | {result} | {coverage} | {note} |")
    lines.append("")

    lines.append("## Validation Summary\n")
    lines.append("| Validation Area | Expected | Observed | Result |")
    lines.append("|---|---|---|---|")
    for area, groups, expected in VALIDATION_AREAS:
        statuses = [_group_status(ve, g) for g in groups]
        result = _combine_statuses(statuses)
        observed = " / ".join(_short(ve.get(g, {}).get("confirmed", "not recorded")) for g in groups)
        lines.append(f"| {area} | {expected} | {observed} | {result} |")
    lines.append("")

    lines.append("## Applied Test Data\n")
    lines.append(render_applied_test_data())
    lines.append("")

    lines.append("## Execution Health\n")
    lines.append("| Signal | Count | Result |")
    lines.append("|---:|---:|---|")
    lines.append("| Console Errors | `not recorded` | `not recorded` |")
    lines.append("| Page Errors | `not recorded` | `not recorded` |")
    lines.append("| Failed Requests | `not recorded` | `not recorded` |")
    lines.append("| HTTP Errors | `not recorded` | `not recorded` |")
    lines.append("")

    lines.append("## Artifacts\n")
    lines.append("| Artifact | Location | Availability |")
    lines.append("|---|---|---|")
    if execution["screenshots"]:
        for s in execution["screenshots"]:
            lines.append(f"| Screenshots | [`{s}`](../{s}) | `AVAILABLE` |")
    else:
        lines.append("| Screenshots | - | `NOT CAPTURED` |")
    if execution["traces"]:
        for t in execution["traces"]:
            lines.append(f"| Traces | [`{t}`](../{t}) | `AVAILABLE` |")
    else:
        lines.append("| Traces | - | `NOT CAPTURED` |")
    lines.append("| Videos | - | `NOT CAPTURED` |")
    exec_rel = f"artifacts/execution/{TEST_CASE_ID}-execution.json"
    lines.append(f"| Execution JSON | [`{exec_rel}`]({'../' + exec_rel}) | `AVAILABLE` |")
    lines.append(_artifact_row("Discovery JSON", DISCOVERY_JSON_PATH, f"artifacts/discovery/{TEST_CASE_ID}-discovery.json"))
    lines.append(_artifact_row("Test Data JSON", TEST_DATA_PATH, f"test_data/{TEST_CASE_ID}.json"))
    lines.append(_artifact_row("Manual Test Case", TEST_CASE_MD_PATH, f"test_cases/{TEST_CASE_ID}.md"))
    lines.append("")

    lines.append("## Technical References\n")
    lines.append("| Source | Purpose |")
    lines.append("|---|---|")
    lines.append(f"| `test_cases/{TEST_CASE_ID}.md` | Manual test case |")
    lines.append(f"| `artifacts/discovery/{TEST_CASE_ID}-discovery.json` | Live discovery evidence |")
    lines.append(f"| `test_data/{TEST_CASE_ID}.json` | Applied test data |")
    lines.append(f"| `artifacts/execution/{TEST_CASE_ID}-execution.json` | Execution result (this run) |")
    lines.append("")
    lines.append("### Technical Notes\n")
    lines.append(
        "- Console/page/network error signals are `not recorded`, not `CLEAN` -- conftest.py has no "
        "runtime instrumentation for these, so this mechanical runner cannot honestly claim they were "
        "checked. This is unrelated to Playwright's per-test trace/screenshot-on-failure capture, which "
        "still works normally."
    )
    if status != "PASSED":
        lines.append(
            "- Failure classification above is `Unknown` by default: this runner only observes pass/fail "
            "from JUnit XML, it does not diagnose root cause. Classify manually or via `test-runner-agent` "
            "before treating any failure as a confirmed application defect."
        )
    lines.append(
        f"- Report generated mechanically by `scripts/run_2773.py` from this run's JUnit XML -- no LLM "
        f"was involved. Timestamp: {execution['execution_timestamp']}."
    )

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-headed", action="store_true", help="Run headless instead of --headed")
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT_SECONDS,
                         help=f"Runner-level safety timeout in seconds (default {DEFAULT_TIMEOUT_SECONDS})")
    args = parser.parse_args()

    import time
    start = time.monotonic()
    returncode, timed_out = run_pytest(headed=not args.no_headed, timeout_seconds=args.timeout)
    wall_duration = time.monotonic() - start

    junit = parse_junit_xml(JUNIT_XML_PATH)
    execution = build_execution_json(junit, returncode, timed_out, wall_duration, headed=not args.no_headed)

    EXECUTION_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(EXECUTION_JSON_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(execution, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"[run_2773] Wrote {EXECUTION_JSON_PATH.relative_to(ROOT)}")

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    report_md = render_report(execution)
    with open(REPORT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(report_md)
    print(f"[run_2773] Wrote {REPORT_PATH.relative_to(ROOT)}")

    print(f"[run_2773] Execution Status: {execution['execution_status']} "
          f"({execution['passed']}/{execution['total']} passed)")

    if timed_out:
        return 1
    if returncode is None:
        return 1
    return returncode


if __name__ == "__main__":
    sys.exit(main())
