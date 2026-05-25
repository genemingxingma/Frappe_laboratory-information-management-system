from pathlib import Path
import base64


ARTICLE_NAME = "Laboratory Management System Manual (EN/ZH/TH)"
HTML_PATH = "/tmp/knowledge_manual_body.html"


def ensure_attachment(article, title, filename, binary_path):
    attachment_model = env["ir.attachment"].sudo()
    existing = attachment_model.search(
        [
            ("res_model", "=", "knowledge.article"),
            ("res_id", "=", article.id),
            ("name", "=", title),
        ],
        limit=1,
    )
    data = Path(binary_path).read_bytes()
    vals = {
        "name": title,
        "datas": base64.b64encode(data),
        "res_model": "knowledge.article",
        "res_id": article.id,
        "type": "binary",
        "mimetype": "image/png",
    }
    if "raw" in attachment_model._fields:
        vals["raw"] = data
        vals.pop("datas", None)
    if existing:
        existing.write(vals)
        return existing
    return attachment_model.create(vals)


article_model = env["knowledge.article"].sudo()
article = article_model.search([("name", "=", ARTICLE_NAME)], limit=1)
if not article:
    root = article_model.search([("name", "=", "User Manual")], limit=1)
    vals = {"name": ARTICLE_NAME}
    if root:
        vals["parent_id"] = root.id
    article = article_model.create(vals)

assets = {
    "__IMG_CONTROL_CENTER__": ensure_attachment(article, "Manual Screenshot - Control Center", "backend_laboratory_home.png", "/tmp/knowledge_manual_assets/backend_laboratory_home.png"),
    "__IMG_OPERATIONS_MENU__": ensure_attachment(article, "Manual Screenshot - Operations Menu", "backend_operations_menu.png", "/tmp/knowledge_manual_assets/backend_operations_menu.png"),
    "__IMG_PORTAL_DASHBOARD__": ensure_attachment(article, "Manual Screenshot - Portal Dashboard", "portal_dashboard_desktop.png", "/tmp/knowledge_manual_assets/portal_dashboard_desktop.png"),
    "__IMG_REQUEST_WIZARD__": ensure_attachment(article, "Manual Screenshot - Request Wizard", "portal_request_wizard_step2.png", "/tmp/knowledge_manual_assets/portal_request_wizard_step2.png"),
    "__IMG_REPORT_H5__": ensure_attachment(article, "Manual Screenshot - Report H5", "portal_report_h5_detail.png", "/tmp/knowledge_manual_assets/portal_report_h5_detail.png"),
    "__IMG_INVOICE_DETAIL__": ensure_attachment(article, "Manual Screenshot - Invoice Detail", "portal_invoice_detail.png", "/tmp/knowledge_manual_assets/portal_invoice_detail.png"),
    "__IMG_CUSTODY_DETAIL__": ensure_attachment(article, "Manual Screenshot - Custody Detail", "portal_custody_batch_detail.png", "/tmp/knowledge_manual_assets/portal_custody_batch_detail.png"),
    "__IMG_MOBILE_DASHBOARD__": ensure_attachment(article, "Manual Screenshot - Portal Mobile", "portal_dashboard_mobile.png", "/tmp/knowledge_manual_assets/portal_dashboard_mobile.png"),
}

body = Path(HTML_PATH).read_text(encoding="utf-8")
for token, attachment in assets.items():
    body = body.replace(token, f"/web/image/{attachment.id}")

article.write({"body": body})
env.cr.commit()

print("UPDATED_ARTICLE", article.id, article.name)
for token, attachment in assets.items():
    print("ASSET", token, attachment.id, attachment.name)
