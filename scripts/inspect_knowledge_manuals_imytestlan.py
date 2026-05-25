print("MODEL_KNOWLEDGE", "knowledge.article" in env)
if "knowledge.article" in env:
    Article = env["knowledge.article"].sudo()
    arts = Article.search([("name", "ilike", "manual")], limit=50)
    print("MANUAL_COUNT", len(arts))
    for a in arts:
        print("ARTICLE", a.id, a.name, "parent", a.parent_id.id if a.parent_id else 0, a.parent_id.name if a.parent_id else "")
        for field in ("body", "html_content", "description", "name"):
            if field in a._fields:
                val = a[field]
                if isinstance(val, str):
                    print("FIELD", field, len(val))
                else:
                    print("FIELD", field, bool(val))
