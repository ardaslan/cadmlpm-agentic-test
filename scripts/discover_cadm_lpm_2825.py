"""Agentic discovery script for CADM-LPM-2825.

Logs into the OpenSearch Dashboards app, navigates to the BSA Finder
dashboard, and inspects the live DOM / network traffic to record:
  - the login flow
  - how the BSA Finder dashboard is reached
  - the Custom Criteria panel structure (real labels, control types,
    select options, numeric bounds)
  - the results table/list structure and how to read the result count
  - the map component structure and any map-related network responses
  - whether a Reference Date component exists, and how it behaves

Output: artifacts/CADM-LPM-2825-discovery.json

This script is exploratory only -- it is not part of the pytest suite.
"""
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

load_dotenv(ROOT / ".env")

ARTIFACT_PATH = ROOT / "artifacts" / "discovery" / "CADM-LPM-2825-discovery.json"
SCREENSHOT_DIR = ROOT / "artifacts" / "discovery"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


def log(msg: str):
    print(f"[discover] {msg}")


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
        log("Fill them into .env (see .env.example) and re-run this script.")
        sys.exit(2)

    base_url = base_url.rstrip("/") + "/"

    findings = {
        "test_case": "CADM-LPM-2825",
        "base_url": base_url,
        "login_flow": {},
        "bsa_finder_navigation": {},
        "custom_criteria": {"fields": []},
        "results_area": {},
        "map_component": {},
        "reference_date": {},
        "network_responses_of_interest": [],
        "console_errors": [],
        "notes": [],
    }

    network_log = []

    with sync_playwright() as p:
        # OpenSearch Dashboards (EUI) uses data-test-subj instead of data-testid.
        p.selectors.set_test_id_attribute("data-test-subj")

        browser = p.chromium.launch(headless=True)
        context = browser.new_context(ignore_https_errors=True, viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        page.on("console", lambda msg: findings["console_errors"].append(msg.text) if msg.type == "error" else None)

        def on_response(resp):
            try:
                if resp.request.resource_type in ("xhr", "fetch") and resp.status < 400:
                    entry = {"url": resp.url, "method": resp.request.method, "status": resp.status}
                    if any(kw in resp.url.lower() for kw in ("search", "bsa")):
                        try:
                            body = resp.text()
                            entry["body_len"] = len(body)
                            entry["body_snippet"] = body[:4000]
                            if "internal/search/opensearch" in resp.url:
                                (ARTIFACT_PATH.parent / "opensearch_response_sample.json").write_text(
                                    body, encoding="utf-8"
                                )
                        except Exception:
                            pass
                    network_log.append(entry)
            except Exception:
                pass

        page.on("response", on_response)

        log(f"Navigating to {base_url}")
        page.goto(base_url, wait_until="networkidle")
        page.screenshot(path=str(SCREENSHOT_DIR / "01_initial.png"))

        # ---- Login flow discovery ----
        log("Inspecting login page...")
        username_locator = page.get_by_test_id("user-name")
        password_locator = page.get_by_test_id("password")
        submit_locator = page.get_by_role("button", name="basicauth_login_button")

        try:
            username_locator.wait_for(state="visible", timeout=20000)
            login_found = True
        except Exception:
            login_found = username_locator.count() > 0 and password_locator.count() > 0
        findings["login_flow"] = {
            "url": page.url,
            "username_locator": "get_by_test_id('user-name')" if login_found else None,
            "password_locator": "get_by_test_id('password')" if login_found else None,
            "submit_locator": "get_by_test_id('submit')" if login_found else None,
            "found_via_test_id": login_found,
        }

        if not login_found:
            findings["notes"].append(
                "Login form not found via data-test-subj locators; dumping page HTML snippet for manual review."
            )
            findings["login_flow"]["page_title"] = page.title()
            findings["login_flow"]["body_snippet"] = page.locator("body").inner_html()[:3000]
        else:
            log("Logging in...")
            username_locator.fill(username)
            password_locator.fill(password)
            submit_locator.click()
            page.wait_for_load_state("networkidle", timeout=30000)
            findings["login_flow"]["post_login_url"] = page.url

        page.screenshot(path=str(SCREENSHOT_DIR / "02_post_login.png"))

        # Dismiss the "new look & feel" modal if present (scope to the dialog
        # to avoid ambiguity with unrelated "Dismiss"-labelled controls).
        modal = page.locator(".euiModal")
        try:
            modal.wait_for(state="visible", timeout=5000)
            modal.get_by_role("button", name="Dismiss").click()
            modal.wait_for(state="hidden", timeout=5000)
            log("Dismissed 'new look & feel' modal.")
        except Exception as exc:
            log(f"Modal dismiss step: {exc}")
        page.screenshot(path=str(SCREENSHOT_DIR / "02b_after_dismiss.png"))

        # ---- Navigate to BSA Finder dashboard ----
        log("Looking for BSA Finder navigation entry...")
        findings["bsa_finder_navigation"]["post_login_url"] = page.url

        # Open the collapsible side nav (hamburger menu) so nav links are in the DOM.
        menu_button = page.get_by_role("button", name="Toggle global navigation")
        if menu_button.count() == 0:
            menu_button = page.locator("[data-test-subj='toggleNavButton']")
        if menu_button.count() > 0:
            try:
                menu_button.first.click(timeout=5000)
                log("Clicked global nav toggle.")
            except Exception as exc:
                log(f"Nav toggle click failed: {exc}")
        else:
            log("No nav toggle button found.")
        page.screenshot(path=str(SCREENSHOT_DIR / "02c_after_nav_toggle.png"))
        findings["bsa_finder_navigation"]["nav_panel_text"] = page.locator("body").inner_text()[:4000]

        bsa_link = page.get_by_role("link", name="BSA Finder")
        if bsa_link.count() == 0:
            bsa_link = page.get_by_role("link", name="BSA Finder", exact=False)
        if bsa_link.count() == 0:
            bsa_link = page.get_by_text("BSA Finder", exact=False)

        if bsa_link.count() == 0:
            log("BSA Finder not in side nav; opening Dashboards listing...")
            dashboards_link = page.get_by_role("link", name="Dashboards", exact=True)
            if dashboards_link.count() > 0:
                dashboards_link.first.click()
                page.wait_for_load_state("networkidle", timeout=30000)
                try:
                    page.wait_for_selector(".euiBasicTable, [data-test-subj='itemsInMemTable'], .euiTableRow", timeout=15000)
                except Exception as exc:
                    log(f"Dashboards listing table wait: {exc}")
                page.screenshot(path=str(SCREENSHOT_DIR / "02d_dashboards_listing.png"))
                findings["bsa_finder_navigation"]["dashboards_listing_url"] = page.url
                findings["bsa_finder_navigation"]["dashboards_listing_text"] = page.locator("body").inner_text()[:4000]
                bsa_link = page.get_by_role("link", name="BSA Finder", exact=False)
                if bsa_link.count() == 0:
                    bsa_link = page.get_by_text("BSA Finder", exact=False)

        if bsa_link.count() > 0:
            log("Found BSA Finder link, clicking...")
            bsa_link.first.click()
            page.wait_for_load_state("networkidle", timeout=30000)
            try:
                page.wait_for_selector(
                    "[data-test-subj='embeddablePanel'], .embPanel, .dshLayout-withPanels",
                    timeout=20000,
                )
            except Exception as exc:
                log(f"Dashboard panel wait: {exc}")
            findings["bsa_finder_navigation"]["method"] = "clicked link/text 'BSA Finder'"
            findings["bsa_finder_navigation"]["resulting_url"] = page.url
        else:
            findings["bsa_finder_navigation"]["method"] = "NOT_FOUND"
            findings["notes"].append(
                "Could not find a 'BSA Finder' link via role or text search after login. "
                "Manual navigation info needed; check dashboard listing page."
            )
            # Try to record the dashboards listing so a human can see what's available
            findings["bsa_finder_navigation"]["visible_nav_text"] = page.locator("body").inner_text()[:3000]

        page.screenshot(path=str(SCREENSHOT_DIR / "03_bsa_finder_dashboard.png"))

        # ---- Reference Date panel discovery ----
        log("Inspecting Reference Date panel...")
        ref_date_heading = page.get_by_text("Reference Date", exact=True)
        findings["reference_date"]["heading_found"] = ref_date_heading.count() > 0
        ref_date_input = page.locator("input[data-test-subj*='eference'], .euiDatePicker input, input[placeholder*='DD/']")
        findings["reference_date"]["input_found"] = ref_date_input.count() > 0
        if ref_date_input.count() > 0:
            first = ref_date_input.first
            findings["reference_date"]["input_value"] = first.input_value()
            findings["reference_date"]["input_placeholder"] = first.get_attribute("placeholder")
            findings["reference_date"]["editable"] = first.is_editable()

        # ---- Custom Criteria panel discovery (structured DOM walk) ----
        log("Inspecting BSA Finder Custom Criteria panel...")
        criteria_heading = page.get_by_text("BSA Finder Custom Criteria", exact=False)
        findings["custom_criteria"]["container_found"] = criteria_heading.count() > 0

        if criteria_heading.count() > 0:
            criteria_heading.first.scroll_into_view_if_needed()

            # The criteria panel scrolls internally; force its scrollable
            # ancestor to the bottom so every field renders in the DOM
            # (EUI panels commonly use an inner div with overflow:auto).
            criteria_heading.first.evaluate(
                """(headingEl) => {
                    let node = headingEl.closest('.euiPanel') || headingEl.parentElement;
                    let scrollable = node;
                    while (scrollable && scrollable.scrollHeight <= scrollable.clientHeight) {
                        scrollable = scrollable.querySelector('[class*=scroll]') || null;
                    }
                    const candidates = node.querySelectorAll('*');
                    for (const el of candidates) {
                        if (el.scrollHeight > el.clientHeight + 10) {
                            el.scrollTop = el.scrollHeight;
                        }
                    }
                }"""
            )
            page.screenshot(path=str(SCREENSHOT_DIR / "04_custom_criteria.png"))
            page.screenshot(path=str(SCREENSHOT_DIR / "04b_custom_criteria_scrolled.png"), full_page=True)

            panel_data = criteria_heading.first.evaluate(
                """(headingEl) => {
                    // walk up to the nearest EUI panel ancestor
                    let panel = headingEl.closest('.euiPanel') || headingEl.parentElement;
                    if (!panel) return null;
                    const rows = Array.from(panel.querySelectorAll('.euiFormRow'));
                    return rows.map(row => {
                        const labelEl = row.querySelector('label, .euiFormRow__label');
                        const label = labelEl ? labelEl.innerText.trim() : null;
                        const select = row.querySelector('select');
                        const inputs = Array.from(row.querySelectorAll('input'));
                        const checkbox = row.querySelector('input[type=checkbox]');
                        let result = { label, tag: null, type: null, inputs: [], options: null };
                        if (select) {
                            result.tag = 'select';
                            result.options = Array.from(select.options).map(o => o.textContent.trim());
                        } else if (checkbox) {
                            result.tag = 'input';
                            result.type = 'checkbox';
                            result.checked = checkbox.checked;
                        } else if (inputs.length > 0) {
                            result.tag = 'input';
                            result.inputs = inputs.map(inp => ({
                                type: inp.type,
                                placeholder: inp.placeholder,
                                value: inp.value,
                                min: inp.min || null,
                                max: inp.max || null,
                                testSubj: inp.getAttribute('data-test-subj'),
                                ariaLabel: inp.getAttribute('aria-label'),
                            }));
                        }
                        return result;
                    });
                }"""
            )
            findings["custom_criteria"]["fields"] = panel_data
            findings["custom_criteria"]["panel_html_snippet"] = criteria_heading.first.evaluate(
                "el => (el.closest('.euiPanel') || el.parentElement).outerHTML"
            )[:8000]
        else:
            findings["notes"].append("Could not locate 'BSA Finder Custom Criteria' heading on the dashboard.")

        # ---- Results area discovery ----
        log("Inspecting results area...")
        page.screenshot(path=str(SCREENSHOT_DIR / "05_full_page.png"), full_page=True)
        findings["results_area"]["dashboard_panel_titles"] = page.locator(
            "[data-test-subj='dashboardPanelTitle']"
        ).all_inner_texts()
        table = page.get_by_role("table")
        findings["results_area"]["table_found"] = table.count() > 0

        grid = page.get_by_role("grid")
        findings["results_area"]["grid_found"] = grid.count() > 0
        if grid.count() > 0:
            g = grid.first
            findings["results_area"]["grid_test_subj"] = g.get_attribute("data-test-subj")
            col_headers = g.get_by_role("columnheader")
            findings["results_area"]["column_headers"] = [
                col_headers.nth(i).inner_text() for i in range(col_headers.count())
            ]
            item_count_text = page.get_by_text(__import__("re").compile(r"^\d+\s*items?$", __import__("re").IGNORECASE))
            findings["results_area"]["item_count_text"] = (
                item_count_text.first.inner_text() if item_count_text.count() > 0 else None
            )
            rows = g.get_by_role("row")
            findings["results_area"]["row_count_incl_header"] = rows.count()
            if rows.count() > 1:
                first_row_cells = rows.nth(1).get_by_role("gridcell")
                findings["results_area"]["sample_first_row"] = [
                    first_row_cells.nth(i).inner_text() for i in range(first_row_cells.count())
                ]
                second_row_cells = rows.nth(2).get_by_role("gridcell") if rows.count() > 2 else None
                if second_row_cells:
                    findings["results_area"]["sample_second_row"] = [
                        second_row_cells.nth(i).inner_text() for i in range(second_row_cells.count())
                    ]

        # ---- Map component discovery ----
        log("Inspecting map component...")
        map_candidates = page.locator("canvas, .mapboxgl-map, .leaflet-container, [class*='map']")
        findings["map_component"]["candidate_count"] = map_candidates.count()
        findings["map_component"]["is_leaflet"] = page.locator(".leaflet-container").count() > 0
        findings["map_component"]["is_mapboxgl"] = page.locator(".mapboxgl-map").count() > 0
        marker_candidates = page.locator(".leaflet-marker-icon, .mapboxgl-marker, [class*='marker']")
        findings["map_component"]["marker_candidate_count"] = marker_candidates.count()

        findings["network_responses_of_interest"] = [
            n for n in network_log
            if "tile.openstreetmap.org" not in n["url"]
            and any(kw in n["url"].lower() for kw in ("bsa", "search", "_msearch", "geo"))
        ][:80]

        context.close()
        browser.close()

    ARTIFACT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT_PATH.write_text(json.dumps(findings, indent=2), encoding="utf-8")
    log(f"Wrote discovery findings to {ARTIFACT_PATH}")


if __name__ == "__main__":
    main()
