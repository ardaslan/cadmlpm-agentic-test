"""Shared pytest/Playwright fixtures for every generated test case.

Generic and application-agnostic on purpose: per-application behavior
(login flow, page objects) lives under pages/, per-test-case data lives
under test_data/ and test_cases/. Nothing test-case-specific belongs here.
"""
import re
from pathlib import Path

import pytest
from dotenv import load_dotenv

from scripts.test_case_utils import (
    ROOT,
    TestCase,
    load_test_case,
    require_env,  # noqa: F401  (re-exported for convenience in tests)
)

load_dotenv(ROOT / ".env")

SCREENSHOT_DIR = ROOT / "artifacts" / "screenshots"
TRACE_DIR = ROOT / "artifacts" / "traces"
VIDEO_DIR = ROOT / "artifacts" / "videos"


@pytest.fixture(scope="session", autouse=True)
def _configure_test_id_attribute(playwright):
    # OpenSearch Dashboards (EUI) and other apps under test here use
    # data-test-subj instead of Playwright's default data-testid.
    playwright.selectors.set_test_id_attribute("data-test-subj")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True,
        "viewport": {"width": 1600, "height": 1000},
    }


def _safe_node_name(nodeid: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", nodeid).strip("_")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


def _test_failed(request) -> bool:
    rep_call = getattr(request.node, "rep_call", None)
    return bool(rep_call and rep_call.failed)


@pytest.fixture(autouse=True)
def _trace_on_failure(request, context):
    """Always record a trace; only keep the artifact when the test fails,
    so successful runs don't accumulate unnecessary artifacts."""
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield
    TRACE_DIR.mkdir(parents=True, exist_ok=True)
    if _test_failed(request):
        path = TRACE_DIR / f"{_safe_node_name(request.node.nodeid)}.zip"
        context.tracing.stop(path=str(path))
    else:
        context.tracing.stop()


@pytest.fixture(autouse=True)
def _screenshot_on_failure(request, page):
    yield
    if _test_failed(request):
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        path = SCREENSHOT_DIR / f"{_safe_node_name(request.node.nodeid)}.png"
        try:
            page.screenshot(path=str(path), full_page=True)
        except Exception:
            pass


def _find_test_case_file(test_case_id: str) -> Path:
    for candidate in (ROOT / "test_cases").glob("*.md"):
        try:
            tc = load_test_case(candidate)
        except Exception:
            continue
        if tc.id == test_case_id:
            return candidate
    raise FileNotFoundError(
        f"No test_cases/*.md file has frontmatter id: {test_case_id!r}"
    )


@pytest.fixture
def test_case(request) -> TestCase:
    """Resolves the TestCase for a test function marked with
    @pytest.mark.manual_case('<TEST_CASE_ID>'), reading it from
    test_cases/<id>.md. Application-specific fixtures (login, page
    objects) build on top of this rather than hardcoding URLs/env var
    names per test."""
    marker = request.node.get_closest_marker("manual_case")
    if marker is None or not marker.args:
        pytest.fail(
            "Test is missing @pytest.mark.manual_case('<TEST_CASE_ID>'); "
            "the test_case fixture needs it to locate test_cases/<id>.md"
        )
    test_case_id = marker.args[0]
    return load_test_case(_find_test_case_file(test_case_id))
