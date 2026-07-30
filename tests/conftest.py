"""Fixtures shared by generated tests that reuse pages/login_page.py's
generic OpenSearch Dashboards basic-auth login flow.

Not application-agnostic in the way the root conftest.py is, but not
tied to any single test case either: any test case whose
`application: opensearch-dashboard` and that sets `username_env`/
`password_env` can use `logged_in_page` as-is via the `test_case` fixture
from the root conftest.
"""
import pytest

from pages.login_page import LoginPage


@pytest.fixture
def logged_in_page(page, test_case):
    base_url = test_case.resolved_base_url()
    login_page = LoginPage(page, base_url)
    login_page.goto()

    credentials = test_case.resolved_credentials()
    if credentials:
        username, password = credentials
        login_page.login(username, password)

    return page
