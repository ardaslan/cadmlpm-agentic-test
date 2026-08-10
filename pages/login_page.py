"""Login page object for the OpenSearch Dashboards security login screen.

Locators for the username/password inputs use placeholder text
(get_by_placeholder('Username') / get_by_placeholder('Password')); the live
form no longer exposes a data-test-subj attribute on these inputs (the
previous get_by_test_id('user-name')/get_by_test_id('password') locators are
stale and were confirmed not to match the live app during discovery for
CADM-LPM-2827). The submit button locator remains unchanged/verified.
"""
from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def goto(self):
        self.page.goto(self.base_url, wait_until="domcontentloaded")

    def _username_input(self):
        return self.page.get_by_placeholder("Username")

    def _password_input(self):
        return self.page.get_by_placeholder("Password")

    def _submit_button(self):
        # Two elements share data-test-subj="submit" (basic auth button + SSO
        # link); scope to the basic-auth button explicitly.
        return self.page.get_by_role("button", name="basicauth_login_button")

    def is_on_login_page(self) -> bool:
        return self._username_input().count() > 0

    def login(self, username: str, password: str):
        username_input = self._username_input()
        expect(username_input).to_be_visible(timeout=15000)
        username_input.fill(username)
        self._password_input().fill(password)
        self._submit_button().click()
        # Login redirects into the OpenSearch Dashboards app shell.
        self.page.wait_for_load_state("networkidle")
