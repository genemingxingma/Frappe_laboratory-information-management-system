from pathlib import Path
import re

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright


BASE_URL = "http://192.168.20.15:8069"
OUT_DIR = Path(r"D:\Codex\laboratory_management\artifacts\browser_smoke_2026-03-15")
OUT_DIR.mkdir(parents=True, exist_ok=True)
DOWNLOAD_DIR = OUT_DIR / "downloads"
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)


def log(line):
    print(line, flush=True)


def shot(page, name):
    path = OUT_DIR / f"{name}.png"
    page.screenshot(path=str(path), full_page=True)
    log(f"SCREENSHOT|{path}")


def login_backend(page, login, password):
    page.goto(f"{BASE_URL}/web/login", wait_until="domcontentloaded")
    page.get_by_label("Email").fill(login)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(5000)
    shot(page, "backend_after_login")


def open_laboratory_app(page):
    try:
        page.get_by_text("Laboratory", exact=True).first.click(timeout=10000)
    except PlaywrightTimeoutError:
        page.goto(f"{BASE_URL}/odoo", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        page.get_by_text("Laboratory", exact=True).first.click(timeout=10000)
    page.wait_for_timeout(5000)
    shot(page, "backend_laboratory_home")


def open_menu(page, label, screenshot_name):
    page.get_by_text(label, exact=True).first.click(timeout=10000)
    page.wait_for_timeout(3000)
    shot(page, screenshot_name)


def login_portal(page, login, password):
    page.goto(f"{BASE_URL}/web/login", wait_until="domcontentloaded")
    page.get_by_label("Email").fill(login)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(4000)
    shot(page, "portal_after_login")


def open_portal_path(page, path, screenshot_name):
    page.goto(f"{BASE_URL}{path}", wait_until="domcontentloaded")
    page.wait_for_timeout(3000)
    shot(page, screenshot_name)


def create_portal_request(page):
    page.goto(f"{BASE_URL}/my/lab/requests/new", wait_until="domcontentloaded")
    page.wait_for_timeout(2500)
    shot(page, "portal_request_wizard_step1")

    page.locator('input[name="patient_name"]').fill("Browser Smoke Patient")
    page.locator('input[name="patient_identifier"]').fill("BROWSER-SMOKE-001")
    page.locator('input[name="patient_phone"]').fill("0899990001")
    page.get_by_role("button", name="Next").click()
    page.wait_for_timeout(1500)

    card = page.locator(".js-combo-card").first
    service_checks = card.locator(".js-service-check")
    count = service_checks.count()
    selected = False
    for idx in range(count):
        checkbox = service_checks.nth(idx)
        form_codes = checkbox.get_attribute("data-form-codes") or ""
        if not form_codes.strip():
            checkbox.check()
            selected = True
            break
    if not selected and count:
        service_checks.first.check()

    card.locator(".js-specimen-sample-type").first.select_option(index=1)
    card.locator(".js-specimen-barcode").first.fill("BROWSER-CODE-001")
    card.locator(".js-combo-line-note").fill("Created by browser smoke test")
    shot(page, "portal_request_wizard_step2")
    page.get_by_role("button", name="Next").click()
    page.wait_for_timeout(1500)

    dynamic_inputs = page.locator(".js-df-input")
    for idx in range(dynamic_inputs.count()):
        input_node = dynamic_inputs.nth(idx)
        input_type = (input_node.get_attribute("type") or "").strip()
        tag_name = input_node.evaluate("(node) => node.tagName")
        if input_type == "checkbox":
            input_node.check()
        elif tag_name == "SELECT":
            options = input_node.locator("option")
            if options.count() > 1:
                input_node.select_option(index=1)
        elif input_type == "date":
            input_node.fill("2026-03-15")
        elif input_type == "datetime-local":
            input_node.fill("2026-03-15T10:30")
        elif input_type == "number":
            input_node.fill("1")
        else:
            input_node.fill("Browser smoke value")

    attachment = OUT_DIR / "browser_request_attachment.txt"
    attachment.write_text("browser smoke attachment", encoding="utf-8")
    page.locator('input[name="request_attachments"]').set_input_files(str(attachment))
    shot(page, "portal_request_wizard_step3")
    page.get_by_role("button", name="Review Submit").click()
    page.wait_for_timeout(1200)
    shot(page, "portal_request_wizard_step4")
    page.get_by_role("button", name="Create Request").click()
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(3000)
    shot(page, "portal_request_created")
    return page.url


def open_first_report_detail(page):
    page.goto(f"{BASE_URL}/my/lab/samples?filterby=reported", wait_until="domcontentloaded")
    page.wait_for_timeout(2500)
    shot(page, "portal_samples_reported_list")

    h5_link = page.locator("a[href*='/report/h5']").first
    if h5_link.count():
        h5_link.click()
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2500)
        shot(page, "portal_report_h5_detail")
        return page.url

    detail_link = page.locator("table tbody tr a").first
    if detail_link.count():
        detail_link.click()
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2000)
        shot(page, "portal_sample_detail")
        report_button = page.get_by_role("link", name="View H5 Report")
        if report_button.count():
            report_button.click()
            page.wait_for_load_state("domcontentloaded")
            page.wait_for_timeout(2500)
            shot(page, "portal_report_h5_detail")
            return page.url
    return ""


def login_with_credentials(page, login, password):
    page.goto(f"{BASE_URL}/web/login", wait_until="domcontentloaded")
    page.locator('input[name="login"]').fill(login)
    page.locator('input[name="password"]').fill(password)
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(3000)


def download_report_zip(page):
    page.goto(f"{BASE_URL}/my/lab/samples?filterby=reported", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)
    button = page.locator('button[name="download_scope"][value="current_filter"]')
    if not button.count():
        return None
    with page.expect_download() as download_info:
        button.click()
    download = download_info.value
    target = DOWNLOAD_DIR / "reported_samples.zip"
    download.save_as(str(target))
    shot(page, "portal_report_zip_triggered")
    return target


def exercise_invoice_flow(page):
    page.goto(f"{BASE_URL}/my/lab/invoices", wait_until="domcontentloaded")
    page.wait_for_timeout(1500)
    shot(page, "portal_invoices_list")
    first_invoice = page.locator("table tbody tr a").first
    if not first_invoice.count():
        return ""
    first_invoice.click()
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(1500)
    shot(page, "portal_invoice_detail")
    payment_button = page.get_by_role("button", name="Submit Payment")
    if payment_button.count():
        amount_input = page.locator('input[name="amount"]')
        current_amount = amount_input.input_value().strip() if amount_input.count() else "1"
        try:
            amount_value = min(float(current_amount or "1"), 1.0)
        except ValueError:
            amount_value = 1.0
        amount_input.fill(f"{amount_value:.2f}")
        page.locator('select[name="channel"]').select_option("bank")
        page.locator('input[name="reference"]').fill("BROWSER-PAY-001")
        page.locator('textarea[name="note"]').fill("Browser smoke payment submission.")
        payment_button.click()
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2000)
        shot(page, "portal_invoice_after_payment")
    return page.url


def exercise_professional_purchase(page):
    page.goto(f"{BASE_URL}/my/lab/professional/purchase", wait_until="domcontentloaded")
    page.wait_for_timeout(1500)
    shot(page, "portal_professional_purchase")
    reuse_button = page.get_by_role("button", name="Reuse as Quote").first
    if reuse_button.count():
        reuse_button.click()
    else:
        product_select = page.locator('select[name="product_id_1"]')
        options = product_select.locator("option")
        if options.count() <= 1:
            return page.url
        product_select.select_option(index=1)
        page.locator('input[name="quantity_1"]').fill("1")
        page.locator('select[name="submit_mode"]').select_option("quote")
        page.locator('textarea[name="note"]').fill("Browser smoke professional purchase.")
        page.get_by_role("button", name="Create Purchase Order").click()
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(2000)
    shot(page, "portal_professional_purchase_created")
    return page.url


def exercise_bulk_csv_import(page):
    page.goto(f"{BASE_URL}/my/lab/requests/new", wait_until="domcontentloaded")
    page.wait_for_timeout(2000)
    panel_select = page.locator("#lab_profile_options_template option")
    service_select = page.locator("#lab_service_options_template option")
    line_type = "profile"
    code = ""
    label = ""
    if panel_select.count():
        label = (panel_select.first.text_content() or "").strip()
        match = re.search(r"\(([^()]+)\)\s*$", label)
        code = (match.group(1).strip() if match else "").upper()
    if not code and service_select.count():
        label = (service_select.first.text_content() or "").strip()
        match = re.search(r"\(([^()]+)\)\s*$", label)
        code = (match.group(1).strip() if match else "").upper()
        line_type = "service"
    if not code:
        return ""

    csv_path = OUT_DIR / "portal_bulk_import.csv"
    csv_path.write_text(
        "patient_name,patient_identifier,patient_phone,specimen_ref,specimen_barcode,specimen_sample_type,line_type,service_codes,panel_codes,line_note,clinical_note,priority\n"
        + (
            f"Browser Bulk Patient,BULK-001,0811111111,SP-BULK-1,BC-BULK-1,swab,{line_type},"
            + (f"{code}," if line_type == "service" else ",")
            + (f"{code}," if line_type == "profile" else ",")
            + "Browser bulk line,Browser bulk note,normal\n"
        ),
        encoding="utf-8",
    )
    upload = page.locator('input[name="bulk_request_csv"]')
    if not upload.count():
        return ""
    upload.set_input_files(str(csv_path))
    page.get_by_role("button", name="Create Requests from CSV").click()
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(2000)
    shot(page, "portal_bulk_import_result")
    return page.url


def exercise_custody_flows(page):
    page.goto(f"{BASE_URL}/my/lab/custody/batches", wait_until="domcontentloaded")
    page.wait_for_timeout(1500)
    shot(page, "portal_custody_batches")
    batch_link = page.locator("table tbody tr a").first
    batch_url = ""
    investigation_url = ""
    if batch_link.count():
        batch_link.click()
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(1500)
        batch_url = page.url
        shot(page, "portal_custody_batch_detail")
        manifest_link = page.get_by_role("link", name="Download Manifest")
        if manifest_link.count():
            with page.expect_download() as download_info:
                manifest_link.click()
            download_info.value.save_as(str(DOWNLOAD_DIR / "custody_manifest.pdf"))
        investigation_link = page.locator("a[href*='/my/lab/custody/investigations/']").first
        if investigation_link.count():
            investigation_link.click()
            page.wait_for_load_state("domcontentloaded")
            page.wait_for_timeout(1500)
            investigation_url = page.url
            shot(page, "portal_custody_investigation_detail")
            summary_link = page.get_by_role("link", name="Download Summary")
            if summary_link.count():
                with page.expect_download() as download_info:
                    summary_link.click()
                download_info.value.save_as(str(DOWNLOAD_DIR / "custody_investigation_summary.pdf"))
    return batch_url, investigation_url


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # Backend desktop flow
        context = browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US")
        page = context.new_page()
        log("START|backend")
        login_backend(page, "lab-smoke-admin@imytest.local", "Smoke@12345")
        (OUT_DIR / "backend_after_login_meta.txt").write_text(
            f"URL: {page.url}\nTITLE: {page.title()}\nHTML_HEAD: {page.content()[:2000]}",
            encoding="utf-8",
        )
        open_laboratory_app(page)
        for label, name in [
            ("Operations", "backend_operations_menu"),
            ("Quality", "backend_quality_menu"),
            ("Configuration", "backend_configuration_menu"),
        ]:
            open_menu(page, label, name)

        # Go to a few direct pages to confirm they render after login
        direct_targets = [
            ("/odoo/action-", "backend_odoo_shell"),  # harmless load target; screenshot current page
            ("/web#menu_id=", "backend_hash_shell"),
        ]
        for target, name in direct_targets:
            try:
                page.goto(f"{BASE_URL}{target}", wait_until="domcontentloaded", timeout=10000)
                page.wait_for_timeout(1000)
                shot(page, name)
            except Exception:
                pass

        # Portal desktop flow
        portal = browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US", accept_downloads=True)
        portal_page = portal.new_page()
        log("START|portal_desktop")
        login_portal(portal_page, "portal-smoke@imytest.local", "Portal@12345")
        (OUT_DIR / "portal_after_login_meta.txt").write_text(
            f"URL: {portal_page.url}\nTITLE: {portal_page.title()}\nHTML_HEAD: {portal_page.content()[:2000]}",
            encoding="utf-8",
        )
        for path, name in [
            ("/my", "portal_my_account_desktop"),
            ("/my/lab/dashboard", "portal_dashboard_desktop"),
            ("/my/lab/requests", "portal_requests_desktop"),
            ("/my/lab/samples", "portal_samples_desktop"),
        ]:
            open_portal_path(portal_page, path, name)
        request_url = create_portal_request(portal_page)
        (OUT_DIR / "portal_request_created_url.txt").write_text(request_url, encoding="utf-8")
        report_url = open_first_report_detail(portal_page)
        if not report_url:
            portal_reports = browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US", accept_downloads=True)
            portal_reports_page = portal_reports.new_page()
            login_with_credentials(portal_reports_page, "portal-01@imytest.local", "Portal@12345")
            report_url = open_first_report_detail(portal_reports_page)
            portal_reports.close()
        (OUT_DIR / "portal_report_detail_url.txt").write_text(report_url, encoding="utf-8")
        report_zip = download_report_zip(portal_page)
        if report_zip is None:
            portal_reports = browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US", accept_downloads=True)
            portal_reports_page = portal_reports.new_page()
            login_with_credentials(portal_reports_page, "portal-01@imytest.local", "Portal@12345")
            report_zip = download_report_zip(portal_reports_page)
            portal_reports.close()
        (OUT_DIR / "portal_report_zip_path.txt").write_text(str(report_zip or ""), encoding="utf-8")

        # Portal mobile flow
        mobile = browser.new_context(
            viewport={"width": 390, "height": 844},
            user_agent=(
                "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
            ),
            is_mobile=True,
            has_touch=True,
            locale="en-US",
        )
        mobile_page = mobile.new_page()
        log("START|portal_mobile")
        login_portal(mobile_page, "portal-smoke@imytest.local", "Portal@12345")
        for path, name in [
            ("/my", "portal_my_account_mobile"),
            ("/my/lab/dashboard", "portal_dashboard_mobile"),
            ("/my/lab/requests", "portal_requests_mobile"),
            ("/my/lab/samples", "portal_samples_mobile"),
        ]:
            open_portal_path(mobile_page, path, name)

        # Institution portal flow
        institution = browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US", accept_downloads=True)
        institution_page = institution.new_page()
        log("START|portal_institution")
        login_with_credentials(institution_page, "portal-inst-01@imytest.local", "Portal@12345")
        bulk_url = exercise_bulk_csv_import(institution_page)
        (OUT_DIR / "portal_bulk_import_url.txt").write_text(bulk_url, encoding="utf-8")
        invoice_url = exercise_invoice_flow(institution_page)
        (OUT_DIR / "portal_invoice_detail_url.txt").write_text(invoice_url, encoding="utf-8")
        purchase_url = exercise_professional_purchase(institution_page)
        (OUT_DIR / "portal_professional_purchase_url.txt").write_text(purchase_url, encoding="utf-8")
        batch_url, investigation_url = exercise_custody_flows(institution_page)
        (OUT_DIR / "portal_custody_batch_url.txt").write_text(batch_url, encoding="utf-8")
        (OUT_DIR / "portal_custody_investigation_url.txt").write_text(investigation_url, encoding="utf-8")
        institution.close()

        # Save simple html markers
        for pg, name in [
            (page, "backend_final_title.txt"),
            (portal_page, "portal_desktop_final_title.txt"),
            (mobile_page, "portal_mobile_final_title.txt"),
        ]:
            (OUT_DIR / name).write_text(pg.title(), encoding="utf-8")

        browser.close()
        log(f"DONE|artifacts={OUT_DIR}")


if __name__ == "__main__":
    run()
