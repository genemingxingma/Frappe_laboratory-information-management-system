import base64
import json
import os
import tempfile
from datetime import datetime
from pathlib import Path

import odoo
import odoo.service.server
from odoo import SUPERUSER_ID, api
from odoo.modules.registry import Registry


CONFIG = "/opt/odoo/config/odoo.conf"
DB = os.environ.get("DB_NAME", "odoo-26-1-16")
TMP_DIR = Path(tempfile.gettempdir())
PAYLOAD_PATH = str(TMP_DIR / "codex_manual_training_payload_detailed.json")
ASSET_META_PATH = str(TMP_DIR / "codex_manual_training_assets.json")
ASSET_DIR = str(TMP_DIR / "codex_manual_training_assets")
BACKUP_PATH = str(TMP_DIR / "codex_manual_training_backup_detailed.json")
RESULT_PATH = str(TMP_DIR / "codex_manual_training_result_detailed.json")


odoo.tools.config.parse_config(["-c", CONFIG])
odoo.service.server.load_server_wide_modules()
registry = Registry(DB)
cr = registry.cursor()
env = api.Environment(cr, SUPERUSER_ID, {})


def serialize_articles(records):
    return [
        {
            "id": rec.id,
            "name": rec.name,
            "parent_id": rec.parent_id.id if rec.parent_id else False,
            "body_length": len(rec.body or ""),
        }
        for rec in records
    ]


def serialize_channel(channel):
    if not channel:
        return {}
    return {
        "id": channel.id,
        "name": channel.name,
        "slide_count": len(channel.slide_ids),
        "slides": [
            {
                "id": s.id,
                "name": s.name,
                "sequence": s.sequence,
                "html_length": len(s.html_content or ""),
            }
            for s in channel.slide_ids.sorted("sequence")
        ],
    }


def ensure_article(parent, name):
    article = env["knowledge.article"].sudo().search(
        [("name", "=", name), ("parent_id", "=", parent.id if parent else False)],
        limit=1,
    )
    if article:
        return article
    vals = {"name": name}
    if parent:
        vals["parent_id"] = parent.id
    return env["knowledge.article"].sudo().create(vals)


def ensure_channel(name):
    channel = env["slide.channel"].sudo().search([("name", "=", name)], limit=1)
    if channel:
        return channel
    return env["slide.channel"].sudo().create(
        {
            "name": name,
            "channel_type": "training",
            "visibility": "connected",
            "enroll": "public",
            "is_published": True,
            "website_published": True,
        }
    )


def ensure_internal_employee_members(channel):
    membership_model = env["slide.channel.partner"].sudo()
    users = env["res.users"].sudo().search([("active", "=", True), ("share", "=", False)])
    for user in users:
        partner = user.partner_id
        if not partner:
            continue
        if not partner.email and user.login and "@" in user.login:
            partner.write({"email": user.login})
        partner_email = partner.email or (user.login if user.login and "@" in user.login else False)
        member = membership_model.search(
            [("channel_id", "=", channel.id), ("partner_id", "=", partner.id)],
            limit=1,
        )
        vals = {
            "channel_id": channel.id,
            "partner_id": partner.id,
            "member_status": "joined",
        }
        if partner_email:
            vals["partner_email"] = partner_email
        if member:
            member.write(vals)
        else:
            membership_model.create(vals)


def get_author_user(payload):
    author_login = payload.get("author_login") or "mingxingma@gmail.com"
    return env["res.users"].sudo().search([("login", "=", author_login)], limit=1)


def ensure_attachment(article, title, filename):
    attachment_model = env["ir.attachment"].sudo()
    existing = attachment_model.search(
        [
            ("res_model", "=", "knowledge.article"),
            ("res_id", "=", article.id),
            ("name", "=", title),
        ],
        limit=1,
    )
    raw = Path(ASSET_DIR, filename).read_bytes()
    vals = {
        "name": title,
        "res_model": "knowledge.article",
        "res_id": article.id,
        "type": "binary",
        "mimetype": "image/png",
    }
    if "raw" in attachment_model._fields:
        vals["raw"] = raw
    else:
        vals["datas"] = base64.b64encode(raw)
    if existing:
        existing.write(vals)
        return existing
    return attachment_model.create(vals)


def replace_tokens(content, token_map):
    updated = content
    for token, url in token_map.items():
        updated = updated.replace(token, url)
    return updated


with open(PAYLOAD_PATH, "r", encoding="utf-8") as fh:
    payload = json.load(fh)

with open(ASSET_META_PATH, "r", encoding="utf-8") as fh:
    asset_meta = json.load(fh)

article_model = env["knowledge.article"].sudo()
user_manual_root = article_model.search([("name", "=", payload["user_manual_root_name"])], limit=1)
if not user_manual_root:
    user_manual_root = article_model.create({"name": payload["user_manual_root_name"]})

manual_root = article_model.search([("name", "=", payload["article_root_name"])], limit=1)
backup_articles = article_model.browse()
if manual_root:
    backup_articles |= manual_root
    backup_articles |= article_model.search([("parent_id", "=", manual_root.id)])

channel = env["slide.channel"].sudo().search([("name", "=", payload["course_name"])], limit=1)

try:
    with open(BACKUP_PATH, "w", encoding="utf-8") as fh:
        json.dump(
            {
                "created_at": datetime.utcnow().isoformat() + "Z",
                "articles": serialize_articles(backup_articles.sorted("id")),
                "course": serialize_channel(channel),
            },
            fh,
            ensure_ascii=False,
            indent=2,
        )
except OSError:
    pass

manual_root = ensure_article(user_manual_root, payload["article_root_name"])

token_map = {}
for token, meta in asset_meta.items():
    attachment = ensure_attachment(manual_root, meta["title"], Path(meta["file"]).name)
    token_map[token] = f"/web/image/{attachment.id}"

updated_articles = []
for item in payload["articles"]:
    if item["name"] == payload["article_root_name"]:
        article = manual_root
    else:
        article = ensure_article(manual_root, item["name"])
    article.write({"body": replace_tokens(item["body"], token_map)})
    updated_articles.append({"id": article.id, "name": article.name, "body_length": len(article.body or "")})

author_user = get_author_user(payload)
channel = ensure_channel(payload["course_name"])
channel.write(
    {
        "description": "Detailed trilingual training for the iMyTest laboratory operating model on Odoo Enterprise and Laboratory Management.",
        "is_published": True,
        "website_published": True,
        "visibility": "connected",
        "enroll": "public",
        "user_id": author_user.id if author_user else channel.user_id.id,
    }
)
ensure_internal_employee_members(channel)
if channel.slide_ids:
    channel.slide_ids.sudo().unlink()

slides = []
for section in sorted(payload.get("sections", []), key=lambda item: item.get("sequence", 0)):
    category_vals = {
        "channel_id": channel.id,
        "name": section["name"],
        "description": section.get("description", False),
        "slide_category": "article",
        "html_content": "<p></p>",
        "sequence": section["sequence"],
        "is_category": True,
        "is_published": True,
        "website_published": True,
        "user_id": author_user.id if author_user else False,
    }
    category_slide = env["slide.slide"].sudo().create(category_vals)
    slides.append(
        {
            "id": category_slide.id,
            "name": category_slide.name,
            "sequence": category_slide.sequence,
            "slide_category": "section",
            "html_length": len(category_slide.html_content or ""),
        }
    )

for item in sorted(payload["slides"], key=lambda slide: slide.get("sequence", 0)):
    slide_vals = {
        "channel_id": channel.id,
        "name": item["name"],
        "description": item["description"],
        "slide_category": item.get("slide_category", "article"),
        "sequence": item["sequence"],
        "completion_time": item["completion_time"],
        "is_published": True,
        "website_published": True,
        "user_id": author_user.id if author_user else False,
    }
    if slide_vals["slide_category"] == "article":
        slide_vals["html_content"] = replace_tokens(item["html_content"], token_map)
    if slide_vals["slide_category"] == "quiz":
        slide_vals["quiz_first_attempt_reward"] = item.get("quiz_first_attempt_reward", 10)

    slide = env["slide.slide"].sudo().create(slide_vals)

    if slide.slide_category == "quiz":
        for question_item in item.get("questions", []):
            question = env["slide.question"].sudo().create(
                {
                    "slide_id": slide.id,
                    "question": question_item["question"],
                    "sequence": question_item.get("sequence", 10),
                }
            )
            for answer_item in question_item.get("answers", []):
                env["slide.answer"].sudo().create(
                    {
                        "question_id": question.id,
                        "text_value": answer_item["text"],
                        "is_correct": answer_item.get("is_correct", False),
                        "sequence": answer_item.get("sequence", 10),
                        "comment": answer_item.get("comment", False),
                    }
                )

    slides.append(
        {
            "id": slide.id,
            "name": slide.name,
            "sequence": slide.sequence,
            "slide_category": slide.slide_category,
            "html_length": len(slide.html_content or ""),
        }
    )

cr.commit()
result = {
    "manual_root_id": manual_root.id,
    "manual_root_name": manual_root.name,
    "updated_articles": updated_articles,
    "course_id": channel.id,
    "course_name": channel.name,
    "slide_count": len(slides),
    "slides": slides,
    "attachments": [{"token": token, "url": url} for token, url in token_map.items()],
}

with open(RESULT_PATH, "w", encoding="utf-8") as fh:
    json.dump(result, fh, ensure_ascii=False, indent=2)

print(json.dumps(result, ensure_ascii=False))
cr.close()
