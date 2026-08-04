"""Generic Page Object base class.

New page objects written by test-writer-agent should extend this instead
of re-implementing the same deterministic-wait / locator-priority
boilerplate per application. Nothing here may reference a specific
application's URLs, labels, or locators -- those belong in the concrete
page object subclass, built from a discovery artifact.
"""
from __future__ import annotations

from typing import Callable

from playwright.sync_api import (
    Locator,
    Page,
    TimeoutError as PlaywrightTimeoutError,
    expect,
)


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # ---- Locator-priority helpers ---------------------------------------
    # Mirrors the project-wide locator priority: role > label > placeholder
    # > text > test id > stable CSS. Page objects should reach for these
    # before writing a raw CSS/XPath locator.

    def by_role(self, role: str, **kwargs) -> Locator:
        return self.page.get_by_role(role, **kwargs)

    def by_label(self, text: str, **kwargs) -> Locator:
        return self.page.get_by_label(text, **kwargs)

    def by_placeholder(self, text: str, **kwargs) -> Locator:
        return self.page.get_by_placeholder(text, **kwargs)

    def by_text(self, text: str, **kwargs) -> Locator:
        return self.page.get_by_text(text, **kwargs)

    def by_test_id(self, test_id: str) -> Locator:
        return self.page.get_by_test_id(test_id)

    def form_row_for_label(self, label: str, row_selector: str = ".euiFormRow") -> Locator:
        """Scopes to the nearest form-row-like container that contains the
        given visible label text, so a field's actual input(s) can be found
        relative to it without depending on a stable id/name attribute.
        `row_selector` defaults to EUI's convention; pass a different one
        for non-EUI apps."""
        return self.page.locator(row_selector, has=self.page.get_by_text(label, exact=True))

    # ---- Deterministic waits ---------------------------------------------
    # Never use time.sleep()/page.wait_for_timeout() in a page object;
    # always wait on a concrete signal instead.

    def wait_for_response(
        self,
        url_substring: str,
        action: Callable[[], None],
        timeout: int = 30_000,
    ) -> dict:
        """Trigger `action` and capture the resulting network response body
        as parsed JSON. This is the deterministic way to know a UI action
        (filter change, search, navigation) has actually reached the
        backend and produced a new result, instead of polling the DOM or
        sleeping a fixed duration."""
        with self.page.expect_response(
            lambda resp: url_substring in resp.url and resp.status < 400,
            timeout=timeout,
        ) as response_info:
            action()
        return response_info.value.json()

    def wait_visible(self, locator: Locator, timeout: int = 15_000) -> Locator:
        expect(locator).to_be_visible(timeout=timeout)
        return locator

    def wait_hidden(self, locator: Locator, timeout: int = 15_000) -> Locator:
        expect(locator).to_be_hidden(timeout=timeout)
        return locator

    # ---- Shared OpenSearch Dashboards home -> Dashboards listing nav -----
    # Common to every OpenSearch Dashboards saved-dashboard page object
    # (e.g. BsaFinderPage, CdrDashboardPage): Home -> dismiss the "new
    # look & feel" modal -> toggle the left nav open -> click "Dashboards".
    # Everything after this (picking a specific dashboard tile) is
    # app/dashboard-specific and stays in the concrete page object.

    def dismiss_new_look_modal(self) -> None:
        page = self.page

        modal_text = page.get_by_text(
            "Introducing new OpenSearch Dashboards look & feel",
            exact=False,
        ).first

        try:
            modal_text.wait_for(
                state="visible",
                timeout=10_000,
            )
        except PlaywrightTimeoutError:
            # The modal does not appear in every browser session.
            return

        dismiss_button = page.get_by_role(
            "button",
            name="Dismiss",
            exact=True,
        ).first

        close_button = page.get_by_role(
            "button",
            name="Closes this modal window",
            exact=True,
        ).first

        for button in (dismiss_button, close_button):
            try:
                button.wait_for(
                    state="visible",
                    timeout=3_000,
                )
                button.click(timeout=5_000)
                modal_text.wait_for(
                    state="hidden",
                    timeout=10_000,
                )
                return
            except PlaywrightTimeoutError:
                continue

        raise AssertionError(
            "OpenSearch new-look modal appeared but could not be dismissed."
        )

    def open_dashboards_listing(self) -> None:
        """Dismiss the new-look modal, open the left nav, and click
        'Dashboards' so the dashboards listing page is showing. Does not
        pick a specific dashboard tile -- callers do that afterward."""
        page = self.page
        self.dismiss_new_look_modal()

        menu_button = page.locator("[data-test-subj='toggleNavButton']")
        if menu_button.count() > 0:
            try:
                menu_button.first.click(timeout=5000)
            except Exception:
                pass

        dashboards_link = page.get_by_role("link", name="Dashboards", exact=True)
        expect(dashboards_link.first).to_be_visible(timeout=15000)
        dashboards_link.first.click()
        page.wait_for_load_state("networkidle", timeout=30000)
