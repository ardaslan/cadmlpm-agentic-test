"""Discovery script for CADM-LPM-2826 ("User can zoom and navigate the
BSA Finder map").

Reuses the login + BSA Finder navigation path already confirmed by
scripts/discover_cadm_lpm_2825.py, then focuses entirely on the map
component: zoom controls, zoom-level observability, and whether
click-to-navigate-to-a-state is actually implemented. Exploratory only --
writes no test/assertion code, does not run pytest.
"""
import json
import os
import re
import sys
from pathlib import Path

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")

ARTIFACT_PATH = ROOT / "artifacts" / "discovery" / "CADM-LPM-2826-discovery.json"
SCREENSHOT_DIR = ROOT / "artifacts" / "discovery"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

TILE_ZOOM_RE = re.compile(r"tile\.openstreetmap\.org/(\d+)/(\d+)/(\d+)\.png")


def log(msg: str):
    print(f"[discover-2826] {msg}")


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
    base_url = base_url.rstrip("/") + "/"

    findings = {
        "test_case_id": "CADM-LPM-2826",
        "application_url": base_url,
        "login_required": True,
        "target_page": "BSA Finder dashboard",
        "components": [],
        "locators": {},
        "initial_data": {},
        "generated_test_data": {},
        "map_or_visual_components": {},
        "console_errors": [],
        "page_errors": [],
        "failed_requests": [],
        "http_errors": [],
        "ambiguities": [],
        "blocking_issues": [],
    }

    tile_zoom_requests: list[int] = []

    with sync_playwright() as p:
        p.selectors.set_test_id_attribute("data-test-subj")
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(ignore_https_errors=True, viewport={"width": 1600, "height": 1000})
        page = context.new_page()

        page.on(
            "console",
            lambda msg: findings["console_errors"].append(msg.text) if msg.type == "error" else None,
        )
        page.on("pageerror", lambda exc: findings["page_errors"].append(str(exc)))

        def on_request(req):
            m = TILE_ZOOM_RE.search(req.url)
            if m:
                tile_zoom_requests.append(int(m.group(1)))

        def on_response(resp):
            try:
                if resp.status >= 400:
                    findings["http_errors"].append(
                        {"url": resp.url, "status": resp.status, "method": resp.request.method}
                    )
            except Exception:
                pass

        def on_request_failed(req):
            findings["failed_requests"].append({"url": req.url, "method": req.method, "failure": req.failure})

        page.on("request", on_request)
        page.on("response", on_response)
        page.on("requestfailed", on_request_failed)

        # ---- Login ----
        log("Logging in...")
        page.goto(base_url, wait_until="networkidle")
        username_locator = page.get_by_test_id("user-name")
        password_locator = page.get_by_test_id("password")
        submit_locator = page.get_by_role("button", name="basicauth_login_button")
        username_locator.wait_for(state="visible", timeout=20000)
        username_locator.fill(username)
        password_locator.fill(password)
        submit_locator.click()
        page.wait_for_load_state("networkidle", timeout=30000)

        modal = page.locator(".euiModal")
        try:
            modal.wait_for(state="visible", timeout=5000)
            modal.get_by_role("button", name="Dismiss").click()
            modal.wait_for(state="hidden", timeout=5000)
        except Exception:
            pass

        menu_button = page.locator("[data-test-subj='toggleNavButton']")
        if menu_button.count() > 0:
            try:
                menu_button.first.click(timeout=5000)
            except Exception:
                pass

        dashboards_link = page.get_by_role("link", name="Dashboards", exact=True)
        dashboards_link.first.wait_for(state="visible", timeout=15000)
        dashboards_link.first.click()
        page.wait_for_load_state("networkidle", timeout=30000)

        bsa_link = page.get_by_role("link", name="BSA Finder", exact=False)
        bsa_link.first.wait_for(state="visible", timeout=15000)
        with page.expect_response(
            lambda resp: "/internal/search/opensearch" in resp.url and resp.status < 400, timeout=30000
        ):
            bsa_link.first.click()
            page.wait_for_selector("[data-test-subj='embeddablePanel']", timeout=20000)
        page.get_by_text(re.compile(r"^\d+\s*items?$", re.IGNORECASE)).first.wait_for(
            state="visible", timeout=20000
        )
        page.wait_for_load_state("networkidle", timeout=30000)
        log("Reached BSA Finder dashboard with results loaded.")
        page.screenshot(path=str(SCREENSHOT_DIR / "2826_00_initial.png"))

        # ---- Map component + control discovery ----
        map_canvas = page.locator(".mapboxgl-map canvas").first
        findings["map_or_visual_components"]["map_found"] = map_canvas.count() > 0
        findings["map_or_visual_components"]["is_maplibregl"] = page.locator(".maplibregl-map").count() > 0
        findings["map_or_visual_components"]["tile_source"] = "tile.openstreetmap.org (raster XYZ tiles)"
        findings["map_or_visual_components"]["initial_tile_zoom_levels"] = sorted(set(tile_zoom_requests))

        zoom_in_btn = page.get_by_role("button", name="Zoom in")
        zoom_out_btn = page.get_by_role("button", name="Zoom out")
        compass_btn = page.get_by_role("button", name="Reset bearing to north")

        findings["locators"]["zoom_in_control"] = {
            "locator": "page.get_by_role('button', name='Zoom in')",
            "found": zoom_in_btn.count() > 0,
            "css_class": "maplibregl-ctrl-zoom-in mapboxgl-ctrl-zoom-in",
        }
        findings["locators"]["zoom_out_control"] = {
            "locator": "page.get_by_role('button', name='Zoom out')",
            "found": zoom_out_btn.count() > 0,
            "css_class": "maplibregl-ctrl-zoom-out mapboxgl-ctrl-zoom-out",
        }
        findings["locators"]["reset_bearing_control"] = {
            "locator": "page.get_by_role('button', name='Reset bearing to north')",
            "found": compass_btn.count() > 0,
            "css_class": "maplibregl-ctrl-compass mapboxgl-ctrl-compass",
            "note": "Resets map ROTATION to north only. Not a zoom or pan reset -- "
                    "since this map is never rotated by any documented user action, "
                    "clicking it is not expected to change zoom or center.",
        }

        # ---- Zoom-in: how far can it go, does it reach level 16+? ----
        log("Clicking zoom-in repeatedly to find the real max zoom / confirm level 16+ is reachable...")
        tile_zoom_requests.clear()
        clicks_done = 0
        for i in range(25):
            if zoom_in_btn.first.is_disabled():
                break
            try:
                zoom_in_btn.first.click(timeout=2000)
                clicks_done += 1
            except Exception:
                break
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Exception:
            pass
        page.screenshot(path=str(SCREENSHOT_DIR / "2826_01_max_zoom.png"))
        max_zoom_reached = max(tile_zoom_requests) if tile_zoom_requests else None
        findings["map_or_visual_components"]["zoom_in_clicks_until_disabled_or_25_cap"] = clicks_done
        findings["map_or_visual_components"]["tile_zoom_levels_seen_while_zooming_in"] = sorted(set(tile_zoom_requests))
        findings["map_or_visual_components"]["max_zoom_level_reached"] = max_zoom_reached
        findings["map_or_visual_components"]["zoom_level_16_reachable"] = (
            bool(max_zoom_reached is not None and max_zoom_reached >= 16)
        )
        findings["map_or_visual_components"]["zoom_level_observation_method"] = (
            "Parsed the zoom (z) path segment from tile.openstreetmap.org/{z}/{x}/{y}.png "
            "network requests. No DOM/UI element displays the numeric zoom level directly, "
            "and window.map/window._map/window.mapInstance/window.mapboxMap are not exposed "
            "globally, so this is the only reliable observation method found."
        )

        # ---- Zoom-out: does it widen the view? ----
        log("Clicking zoom-out to confirm it widens the view...")
        tile_zoom_requests.clear()
        for _ in range(6):
            if zoom_out_btn.first.is_disabled():
                break
            zoom_out_btn.first.click()
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Exception:
            pass
        page.screenshot(path=str(SCREENSHOT_DIR / "2826_02_after_zoom_out.png"))
        zoom_out_levels = sorted(set(tile_zoom_requests))
        findings["map_or_visual_components"]["tile_zoom_levels_seen_while_zooming_out"] = zoom_out_levels
        findings["map_or_visual_components"]["zoom_out_widens_view"] = bool(
            zoom_out_levels and max_zoom_reached is not None and min(zoom_out_levels) < max_zoom_reached
        )

        # ---- Click-to-navigate-to-a-state: is this actually implemented? ----
        # Re-open the dashboard (via the in-app "Dashboards" breadcrumb,
        # not a full page reload) to get back to the default US-wide view
        # before testing this, since the zoom loop above moved the
        # viewport far in.
        log("Re-opening BSA Finder to default view to test click-on-state behavior...")
        page.get_by_role("link", name="Dashboards", exact=True).first.click()
        page.wait_for_load_state("networkidle", timeout=30000)
        bsa_link = page.get_by_role("link", name="BSA Finder", exact=False)
        bsa_link.first.wait_for(state="visible", timeout=15000)
        with page.expect_response(
            lambda resp: "/internal/search/opensearch" in resp.url and resp.status < 400, timeout=30000
        ):
            bsa_link.first.click()
            page.wait_for_selector("[data-test-subj='embeddablePanel']", timeout=20000)
        page.get_by_text(re.compile(r"^\d+\s*items?$", re.IGNORECASE)).first.wait_for(
            state="visible", timeout=20000
        )
        page.wait_for_load_state("networkidle", timeout=30000)

        map_canvas = page.locator(".mapboxgl-map canvas").first
        box = map_canvas.bounding_box()
        scale_before = page.locator(".maplibregl-ctrl-scale").first.inner_text()
        tile_zoom_requests.clear()
        click_x = box["x"] + box["width"] * 0.11  # ~California/Nevada at the default US-wide view
        click_y = box["y"] + box["height"] * 0.55
        page.mouse.click(click_x, click_y)
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Exception:
            pass
        page.screenshot(path=str(SCREENSHOT_DIR / "2826_03_after_state_click.png"))
        scale_after = page.locator(".maplibregl-ctrl-scale").first.inner_text()
        state_click_result = {
            "click_coordinates_relative_to_canvas": {"x_fraction": 0.11, "y_fraction": 0.55},
            "tile_zoom_levels_seen_after_click": sorted(set(tile_zoom_requests)),
            "scale_control_text_before": scale_before,
            "scale_control_text_after": scale_after,
            "map_changed": scale_before != scale_after or bool(tile_zoom_requests),
        }
        findings["components"].append(
            {"name": "click_visible_state_to_zoom_interaction", "result": state_click_result}
        )
        log(f"click-on-state result: map_changed={state_click_result['map_changed']}")

        if not state_click_result["map_changed"]:
            findings["ambiguities"].append(
                "Test case steps 8-9 and Expected Results say clicking a visible state on the map "
                "zooms into that state. In live testing, a single click on a state-covered area of "
                "the map (California/Nevada region at the default US-wide view) produced no observable "
                "zoom-level change (tile requests) and no scale-control text change. The map is a "
                "MapLibre GL raster-tile map (OpenStreetMap tiles) with only point markers for BSA cell "
                "results; there is no separate clickable state/choropleth layer. Click-to-zoom-into-state "
                "does not appear to be implemented as an interaction in this app -- or it requires a "
                "different trigger than a plain click that was not identified during discovery."
            )
            findings["blocking_issues"].append(
                "Cannot automate test steps 8-11 (click a visible state / click an out-of-view "
                "territory like Alaska to auto-navigate) as literally specified: no observable "
                "state-click-to-zoom behavior was found. Automating an assertion for this would "
                "require inventing behavior that was not observed, which is against project rules. "
                "Steps 1-7 (map displays results, zoom in to >=16, zoom out to widen view) ARE "
                "confirmed working and can be automated independently."
            )

        findings["initial_data"]["results_visible_before_any_interaction"] = True
        findings["generated_test_data"] = {
            "_note": "This test case has no numeric/select filter criteria to derive wide_range/"
                     "narrow_range datasets from (unlike CADM-LPM-2825) -- it's a map "
                     "zoom/pan interaction test. The relevant 'data' here is the confirmed real "
                     "zoom-level range (see map_or_visual_components) rather than filter values.",
            "confirmed_max_zoom_level": max_zoom_reached,
            "confirmed_zoom_level_16_reachable": findings["map_or_visual_components"]["zoom_level_16_reachable"],
        }

        context.close()
        browser.close()

    ARTIFACT_PATH.write_text(json.dumps(findings, indent=2), encoding="utf-8")
    log(f"Wrote discovery findings to {ARTIFACT_PATH}")


if __name__ == "__main__":
    main()
