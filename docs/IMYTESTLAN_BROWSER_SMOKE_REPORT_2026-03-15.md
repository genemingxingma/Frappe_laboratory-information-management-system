# iMyTest LAN Browser Smoke Report

Date: `2026-03-15`  
Target: `imytestlan` / `192.168.20.15`

## Scope

This run used a real headless browser against the live Odoo web UI on the LAN test server.

Covered paths:

- backend login
- app launcher
- Laboratory app
- Control Center
- top navigation menus
- portal login
- portal account page
- laboratory portal dashboard
- portal requests page
- portal samples page
- portal request wizard submission
- portal released report detail
- portal ZIP report download
- institution CSV bulk import
- institution invoice detail and payment submission
- institution professional purchase flow
- institution custody batch detail and investigation detail
- mobile viewport checks for portal

## Script

- `D:\Codex\laboratory_management\scripts\browser_smoke_imytestlan.py`

## Artifacts

Screenshots were stored in:

- `D:\Codex\laboratory_management\artifacts\browser_smoke_2026-03-15`

Important screenshots:

- `backend_after_login.png`
- `backend_laboratory_home.png`
- `backend_operations_menu.png`
- `backend_quality_menu.png`
- `backend_configuration_menu.png`
- `portal_my_account_desktop.png`
- `portal_dashboard_desktop.png`
- `portal_request_wizard_step1.png`
- `portal_request_wizard_step2.png`
- `portal_request_wizard_step3.png`
- `portal_request_wizard_step4.png`
- `portal_request_created.png`
- `portal_sample_detail.png`
- `portal_report_h5_detail.png`
- `portal_report_zip_triggered.png`
- `portal_bulk_import_result.png`
- `portal_invoice_detail.png`
- `portal_invoice_after_payment.png`
- `portal_professional_purchase_created.png`
- `portal_custody_batch_detail.png`
- `portal_custody_investigation_detail.png`
- `portal_dashboard_mobile.png`

## Result

Result: `PASS`

The browser successfully:

- logged into backend as `lab-smoke-admin@imytest.local`
- opened the Odoo app home
- entered `Laboratory`
- rendered `Control Center`
- opened `Operations`, `Quality`, and `Configuration`
- logged into portal as `portal-smoke@imytest.local`
- opened `/my`
- opened `/my/lab/dashboard`
- opened `/my/lab/requests`
- opened `/my/lab/samples`
- submitted a real request from the guided request wizard
- opened a released sample detail page
- opened a released H5 report page
- downloaded the current reported sample set as a ZIP package
- logged into institution portal as `portal-inst-01@imytest.local`
- uploaded a CSV file and reached the import result page
- opened invoice detail and submitted a payment reference
- created a professional purchase order and reached `/my/orders/7`
- opened custody batch detail and custody investigation detail
- downloaded custody manifest and investigation summary PDFs
- repeated the portal pages in mobile viewport

## Observations

### 1. Backend Control Center

The current Control Center is much clearer than earlier versions:

- the page explains workflow areas
- priority alerts are visible
- shortcut buttons are grouped by practical work area
- governance actions are visible in the same page

This makes it suitable as the real start page for laboratory users.

### 2. Backend Menu Structure

The top navigation is now understandable:

- `Control Center`
- `Operations`
- `Quality`
- `Configuration`

The submenu under `Operations` is still large, but it is already significantly better than a flat long list.

### 3. Portal Desktop

The portal dashboard renders correctly and is usable.

Observed cards:

- requests pending
- samples in progress
- reports released
- open invoices
- recent reports
- recent requests
- pending actions
- billing snapshot

### 4. Portal Mobile

The portal mobile layout is usable, but there are two UX issues worth refining:

1. the first screen is crowded by:
- top website header
- floating social buttons
- cookie consent strip

2. the dashboard cards stack correctly, but the first actionable content is pushed lower than ideal

### 5. Portal Request Wizard

The guided request wizard is now browser-validated end to end.

What was completed in a real browser session:

- basic patient information entry
- step transition from basic information to combinations
- specimen and test combination selection
- attachment upload
- final submission
- redirect to a real created request record

Created request URL from this smoke:

- `http://192.168.20.15:8069/en/my/lab/requests/32`

This gives us a stronger basis for the user manual because the documented path now matches a real browser submission.

### 6. Released Report Detail

Released report detail was also browser-validated.

Validated path:

- open reported sample list
- open sample detail
- open `View H5 Report`

Validated H5 report URL:

- `http://192.168.20.15:8069/en/my/lab/samples/39/report/h5`

### 7. Report ZIP Download

ZIP report packaging is now browser-validated.

Validated artifact:

- `D:\Codex\laboratory_management\artifacts\browser_smoke_2026-03-15\downloads\reported_samples.zip`

### 8. Institution Bulk Import

Institution CSV bulk import is now browser-validated.

Validated URL:

- `http://192.168.20.15:8069/en/my/lab/requests/import/result`

### 9. Institution Billing

Invoice detail and payment submission are now browser-validated.

Validated URL:

- `http://192.168.20.15:8069/en/my/lab/invoices/6`

### 10. Professional Purchase

Professional purchase is now browser-validated.

Validated result:

- created browser flow reached `http://192.168.20.15:8069/en/my/orders/7`

### 11. Custody Portal

Custody portal pages are now browser-validated.

Validated URLs:

- `http://192.168.20.15:8069/en/my/lab/custody/batches/3`
- `http://192.168.20.15:8069/en/my/lab/custody/investigations/2`

Downloaded artifacts:

- `D:\Codex\laboratory_management\artifacts\browser_smoke_2026-03-15\downloads\custody_manifest.pdf`
- `D:\Codex\laboratory_management\artifacts\browser_smoke_2026-03-15\downloads\custody_investigation_summary.pdf`

### 12. Dashboard Entry Logic

The dashboard entry logic was tightened and rechecked in browser.

Observed after update:

- dashboard shows `Open Requests`
- dashboard keeps `Browse Reports`
- the helper text explains that guided request creation and institution bulk upload live under the Requests page

This is better aligned with the goal of reducing duplicate entry points while still keeping the request flow easy to discover.

## Recommended Next UI Refinements

1. Keep `Control Center` as the backend landing page and refine visual hierarchy slightly
2. Reduce portal mobile header pressure
3. Tighten the mobile first-screen spacing a little more, especially around summary cards
4. Add browser regression checks for institution payment edge cases such as invalid amount and fully paid invoices
5. Add browser checks for custody empty-state and multiple-batch sorting scenarios
