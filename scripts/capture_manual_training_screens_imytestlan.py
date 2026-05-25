from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright


BASE_URL = "http://192.168.20.15:8069"
OUT_DIR = Path(r"D:\Codex\laboratory_management\artifacts\manual_training_screens_2026-03-24")
OUT_DIR.mkdir(parents=True, exist_ok=True)

BACKEND_LOGIN = "lab-smoke-admin@imytest.local"
BACKEND_PASSWORD = "Smoke@12345"
PORTAL_LOGIN = "portal-smoke@imytest.local"
PORTAL_PASSWORD = "Portal@12345"
PORTAL_REPORT_LOGIN = "portal-01@imytest.local"
PORTAL_REPORT_PASSWORD = "Portal@12345"

ACTIONS = {
    "control_center": 3136,
    "request_type": 3140,
    "physician": 3144,
    "dynamic_form": 3146,
    "service": 3145,
    "panel": 3150,
    "report_template": 3151,
    "request": 3153,
    "sample": 3163,
    "instrument_run": 3293,
    "change_control": 3301,
    "risk_register": 3304,
    "calibration": 3307,
    "sanitation_plan": 3329,
}


def shot(page, name):
    path = OUT_DIR / f"{name}.png"
    page.screenshot(path=str(path), full_page=True)
    print(f"SHOT|{path}", flush=True)


def login(page, login_name, password):
    page.goto(f"{BASE_URL}/web/login", wait_until="domcontentloaded")
    page.locator('input[name="login"]').fill(login_name)
    page.locator('input[name="password"]').fill(password)
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(3500)


def open_laboratory(page):
    page.goto(f"{BASE_URL}/odoo", wait_until="domcontentloaded")
    page.wait_for_timeout(2500)
    try:
        page.get_by_text("Laboratory", exact=True).first.click(timeout=12000)
    except PlaywrightTimeoutError:
        page.goto(f"{BASE_URL}/odoo", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        page.get_by_text("Laboratory", exact=True).first.click(timeout=12000)
    page.wait_for_timeout(4000)


def open_top_menu(page, label, screenshot_name):
    page.get_by_text(label, exact=True).first.click(timeout=10000)
    page.wait_for_timeout(2500)
    shot(page, screenshot_name)


def open_action(page, action_id):
    page.goto(f"{BASE_URL}/odoo/action-{action_id}", wait_until="domcontentloaded")
    page.wait_for_timeout(3500)


def open_first_list_record(page):
    candidates = [
        ".o_list_table tbody tr.o_data_row",
        ".o_list_table tbody tr",
        "table tbody tr.o_data_row",
        "table tbody tr",
    ]
    for selector in candidates:
        rows = page.locator(selector)
        if rows.count():
            rows.first.click()
            page.wait_for_timeout(2500)
            return True
    return False


def capture_backend():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1600, "height": 1100}, locale="en-US")
        page = context.new_page()

        login(page, BACKEND_LOGIN, BACKEND_PASSWORD)
        open_laboratory(page)
        shot(page, "control_center")
        open_top_menu(page, "Operations", "menu_operations")
        open_top_menu(page, "Quality", "menu_quality")
        open_top_menu(page, "Configuration", "menu_configuration")

        action_targets = [
            ("request_type_form", ACTIONS["request_type"]),
            ("physician_form", ACTIONS["physician"]),
            ("dynamic_form_form", ACTIONS["dynamic_form"]),
            ("service_form", ACTIONS["service"]),
            ("panel_form", ACTIONS["panel"]),
            ("report_template_form", ACTIONS["report_template"]),
            ("request_form", ACTIONS["request"]),
            ("sample_form", ACTIONS["sample"]),
            ("instrument_run_form", ACTIONS["instrument_run"]),
            ("change_control_form", ACTIONS["change_control"]),
            ("risk_register_form", ACTIONS["risk_register"]),
            ("calibration_form", ACTIONS["calibration"]),
            ("sanitation_plan_form", ACTIONS["sanitation_plan"]),
        ]

        for screenshot_name, action_id in action_targets:
            open_action(page, action_id)
            open_first_list_record(page)
            shot(page, screenshot_name)

        browser.close()


def open_first_report_detail(page):
    page.goto(f"{BASE_URL}/my/lab/samples?filterby=reported", wait_until="domcontentloaded")
    page.wait_for_timeout(2500)
    h5_link = page.locator("a[href*='/report/h5']").first
    if h5_link.count():
        h5_link.click()
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2500)
        return True
    detail_link = page.locator("table tbody tr a").first
    if detail_link.count():
        detail_link.click()
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2000)
        report_button = page.get_by_role("link", name="View H5 Report")
        if report_button.count():
            report_button.click()
            page.wait_for_load_state("domcontentloaded")
            page.wait_for_timeout(2500)
            return True
    return False


def capture_portal():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        portal = browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US")
        page = portal.new_page()
        login(page, PORTAL_LOGIN, PORTAL_PASSWORD)
        page.goto(f"{BASE_URL}/my/lab/dashboard", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        shot(page, "portal_dashboard")

        page.goto(f"{BASE_URL}/my/lab/requests/new", wait_until="domcontentloaded")
        page.wait_for_timeout(2500)
        shot(page, "portal_request_wizard")

        report_ok = open_first_report_detail(page)
        if not report_ok:
            page.goto(f"{BASE_URL}/web/login", wait_until="domcontentloaded")
            login(page, PORTAL_REPORT_LOGIN, PORTAL_REPORT_PASSWORD)
            report_ok = open_first_report_detail(page)
        if report_ok:
            shot(page, "portal_report_h5")

        browser.close()


def main():
    capture_backend()
    capture_portal()
    print(f"DONE|{OUT_DIR}", flush=True)


if __name__ == "__main__":
    main()
