import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")


@pytest.fixture(scope="session", autouse=True)
def _configure_test_id_attribute(playwright):
    # OpenSearch Dashboards (EUI) uses data-test-subj instead of data-testid.
    playwright.selectors.set_test_id_attribute("data-test-subj")

REQUIRED_ENV_VARS = ("OPENSEARCH_BASE_URL", "OPENSEARCH_USERNAME", "OPENSEARCH_PASSWORD")


@pytest.fixture(scope="session")
def opensearch_config():
    missing = [name for name in REQUIRED_ENV_VARS if not os.environ.get(name)]
    if missing:
        pytest.skip(f"Missing required environment variables: {', '.join(missing)}")
    return {
        "base_url": os.environ["OPENSEARCH_BASE_URL"].rstrip("/") + "/",
        "username": os.environ["OPENSEARCH_USERNAME"],
        "password": os.environ["OPENSEARCH_PASSWORD"],
    }


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "ignore_https_errors": True,
        "viewport": {"width": 1600, "height": 1000},
    }


@pytest.fixture
def logged_in_page(page, opensearch_config):
    from pages.login_page import LoginPage

    login_page = LoginPage(page, opensearch_config["base_url"])
    login_page.goto()
    login_page.login(opensearch_config["username"], opensearch_config["password"])
    return page
