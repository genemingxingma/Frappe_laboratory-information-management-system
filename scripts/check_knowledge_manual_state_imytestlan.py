Article = env["knowledge.article"].sudo()
article = Article.search([("name", "=", "Laboratory Management System Manual (EN/ZH/TH)")], limit=1)
print("ARTICLE", article.id, article.name)
print("BODY_LEN", len(article.body or ""))
print("IMG_COUNT", (article.body or "").count("<img"))
attachments = env["ir.attachment"].sudo().search(
    [("res_model", "=", "knowledge.article"), ("res_id", "=", article.id)],
    limit=50,
)
print("ATT_COUNT", len(attachments))
for attachment in attachments:
    print("ATT", attachment.id, attachment.name)
