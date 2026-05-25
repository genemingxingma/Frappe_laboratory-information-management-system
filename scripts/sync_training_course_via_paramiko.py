from __future__ import annotations

import argparse
import shlex
import sys
from pathlib import Path

import paramiko


ROOT = Path(r"D:\Codex\laboratory_management")
PACKAGE_DIR = ROOT / "artifacts" / "manual_training_refresh_20260324"
SCREEN_DIR = ROOT / "artifacts" / "manual_training_screens_2026-03-24"
REMOTE_PAYLOAD = "/tmp/codex_manual_training_payload_detailed.json"
REMOTE_ASSET_META = "/tmp/codex_manual_training_assets.json"
REMOTE_ASSET_DIR = "/tmp/codex_manual_training_assets"
REMOTE_RUNNER = "/tmp/codex_sync_course_remote.py"
REMOTE_RESULT = "/tmp/codex_sync_course_result.json"


def safe_print(value: object = "") -> None:
    text = str(value)
    try:
        print(text)
    except UnicodeEncodeError:
        sys.stdout.buffer.write((text + "\n").encode("utf-8", errors="replace"))
        sys.stdout.flush()


REMOTE_SCRIPT = r"""
import base64
import json
import os
import tempfile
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
RESULT_PATH = str(TMP_DIR / "codex_sync_course_result.json")


odoo.tools.config.parse_config(["-c", CONFIG])
odoo.service.server.load_server_wide_modules()
registry = Registry(DB)
cr = registry.cursor()
env = api.Environment(cr, SUPERUSER_ID, {})


with open(PAYLOAD_PATH, "r", encoding="utf-8") as fh:
    payload = json.load(fh)
with open(ASSET_META_PATH, "r", encoding="utf-8") as fh:
    asset_meta = json.load(fh)


article_model = env["knowledge.article"].sudo()
attachment_model = env["ir.attachment"].sudo()
channel_model = env["slide.channel"].sudo()
slide_model = env["slide.slide"].sudo()
question_model = env["slide.question"].sudo()
answer_model = env["slide.answer"].sudo()
member_model = env["slide.channel.partner"].sudo()


user_manual_root = article_model.search([("name", "=", payload["user_manual_root_name"])], limit=1)
if not user_manual_root:
    user_manual_root = article_model.create({"name": payload["user_manual_root_name"]})
manual_root = article_model.search([("name", "=", payload["article_root_name"])], limit=1)
if not manual_root:
    manual_root = article_model.create({"name": payload["article_root_name"], "parent_id": user_manual_root.id})


def ensure_attachment(title, filename):
    existing = attachment_model.search(
        [
            ("res_model", "=", "knowledge.article"),
            ("res_id", "=", manual_root.id),
            ("name", "=", title),
        ],
        limit=1,
    )
    raw = Path(ASSET_DIR, filename).read_bytes()
    vals = {
        "name": title,
        "res_model": "knowledge.article",
        "res_id": manual_root.id,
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


author_login = payload.get("author_login") or "mingxingma@gmail.com"
author = env["res.users"].sudo().search([("login", "=", author_login)], limit=1)
channel = channel_model.search([("name", "=", payload["course_name"])], limit=1)
if not channel:
    channel = channel_model.create(
        {
            "name": payload["course_name"],
            "channel_type": "training",
            "visibility": "connected",
            "enroll": "public",
            "is_published": True,
            "website_published": True,
        }
    )
channel.write(
    {
        "description": "Detailed trilingual training for the iMyTest laboratory operating model on Odoo Enterprise and Laboratory Management.",
        "visibility": "connected",
        "enroll": "public",
        "is_published": True,
        "website_published": True,
        "user_id": author.id if author else channel.user_id.id,
    }
)


for user in env["res.users"].sudo().search([("active", "=", True), ("share", "=", False)]):
    partner = user.partner_id
    if not partner:
        continue
    if not partner.email and user.login and "@" in user.login:
        partner.write({"email": user.login})
    vals = {
        "channel_id": channel.id,
        "partner_id": partner.id,
        "member_status": "joined",
    }
    if partner.email:
        vals["partner_email"] = partner.email
    member = member_model.search([("channel_id", "=", channel.id), ("partner_id", "=", partner.id)], limit=1)
    if member:
        member.write(vals)
    else:
        member_model.create(vals)


token_map = {}
for token, meta in asset_meta.items():
    att = ensure_attachment(meta["title"], Path(meta["file"]).name)
    token_map[token] = f"/web/image/{att.id}"


slide_model.search([("channel_id", "=", channel.id)]).unlink()


section_records = []
created = []
for section in sorted(payload.get("sections", []), key=lambda item: item.get("sequence", 0)):
    rec = slide_model.create(
        {
            "channel_id": channel.id,
            "name": section["name"],
            "description": section.get("description") or False,
            "slide_category": "article",
            "html_content": "<p></p>",
            "sequence": section["sequence"],
            "is_category": True,
            "is_published": True,
            "website_published": True,
            "user_id": author.id if author else False,
        }
    )
    section_records.append((section["sequence"], rec))
    created.append(
        {
            "id": rec.id,
            "sequence": rec.sequence,
            "name": rec.name,
            "slide_category": "section",
        }
    )


def current_section(seq):
    candidates = [rec for marker, rec in section_records if marker < seq]
    return candidates[-1] if candidates else False


for item in sorted(payload.get("slides", []), key=lambda slide: slide.get("sequence", 0)):
    vals = {
        "channel_id": channel.id,
        "name": item["name"],
        "description": item.get("description") or False,
        "slide_category": item.get("slide_category", "article"),
        "sequence": item["sequence"],
        "completion_time": item.get("completion_time", 10),
        "is_published": True,
        "website_published": True,
        "user_id": author.id if author else False,
    }
    section = current_section(item["sequence"])
    if section:
        vals["category_id"] = section.id
    if vals["slide_category"] == "article":
        vals["html_content"] = replace_tokens(item["html_content"], token_map)
    elif vals["slide_category"] == "quiz":
        vals["quiz_first_attempt_reward"] = item.get("quiz_first_attempt_reward", 10)
    slide = slide_model.create(vals)
    if slide.slide_category == "quiz":
        for question_item in item.get("questions", []):
            question = question_model.create(
                {
                    "slide_id": slide.id,
                    "question": question_item["question"],
                    "sequence": question_item.get("sequence", 10),
                }
            )
            for answer_item in question_item.get("answers", []):
                answer_model.create(
                    {
                        "question_id": question.id,
                        "text_value": answer_item["text"],
                        "is_correct": answer_item.get("is_correct", False),
                        "sequence": answer_item.get("sequence", 10),
                        "comment": answer_item.get("comment", False),
                    }
                )
    created.append(
        {
            "id": slide.id,
            "sequence": slide.sequence,
            "name": slide.name,
            "slide_category": slide.slide_category,
            "category_id": slide.category_id.id if slide.category_id else False,
        }
    )


cr.commit()
result = {
    "course_id": channel.id,
    "course_name": channel.name,
    "author_login": channel.user_id.login if channel.user_id else False,
    "slide_count": len(created),
    "section_count": sum(1 for item in created if item["slide_category"] == "section"),
    "quiz_count": sum(1 for item in created if item["slide_category"] == "quiz"),
    "article_count": sum(1 for item in created if item["slide_category"] == "article"),
    "slides": created,
}
with open(RESULT_PATH, "w", encoding="utf-8") as fh:
    json.dump(result, fh, ensure_ascii=False, indent=2)
print(json.dumps(result, ensure_ascii=False))
cr.close()
"""


def mkdir_p(sftp: paramiko.SFTPClient, remote_path: str) -> None:
    parts = [p for p in remote_path.split("/") if p]
    current = ""
    for part in parts:
        current += "/" + part
        try:
            sftp.stat(current)
        except OSError:
            sftp.mkdir(current)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, default=22)
    parser.add_argument("--user", required=True)
    parser.add_argument("--password", required=True)
    parser.add_argument("--db", default="odoo-26-1-16")
    parser.add_argument("--sudo-password", required=True)
    parser.add_argument("--remote-python", default="/usr/bin/python3")
    parser.add_argument("--remote-pythonpath", default="/opt/odoo/odoo19")
    args = parser.parse_args()

    payload_path = PACKAGE_DIR / "codex_manual_training_payload_detailed.json"
    asset_meta_path = PACKAGE_DIR / "codex_manual_training_assets.json"
    local_runner = PACKAGE_DIR / "sync_training_course_remote_runner.py"
    local_runner.write_text(REMOTE_SCRIPT, encoding="utf-8")

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(args.host, port=args.port, username=args.user, password=args.password, timeout=30)

    try:
        sftp = ssh.open_sftp()
        mkdir_p(sftp, REMOTE_ASSET_DIR)
        for remote_file in [REMOTE_PAYLOAD, REMOTE_ASSET_META, REMOTE_RUNNER, REMOTE_RESULT]:
            try:
                sftp.remove(remote_file)
            except OSError:
                pass
        for filename in SCREEN_DIR.glob("*.png"):
            sftp.put(str(filename), f"{REMOTE_ASSET_DIR}/{filename.name}")
        sftp.put(str(payload_path), REMOTE_PAYLOAD)
        sftp.put(str(asset_meta_path), REMOTE_ASSET_META)
        sftp.put(str(local_runner), REMOTE_RUNNER)
        sftp.close()

        inner = f"export PYTHONPATH={args.remote_pythonpath}:$PYTHONPATH && DB_NAME='{args.db}' {args.remote_python} {REMOTE_RUNNER}"
        command = "echo {pwd} | sudo -S bash -lc {inner}".format(
            pwd=shlex.quote(args.sudo_password),
            inner=shlex.quote(inner),
        )
        stdin, stdout, stderr = ssh.exec_command(command, timeout=240)
        out = stdout.read().decode("utf-8", errors="replace")
        err = stderr.read().decode("utf-8", errors="replace")
        safe_print("REMOTE_STDERR_START")
        safe_print(err)
        safe_print("REMOTE_STDERR_END")
        safe_print("REMOTE_STDOUT_START")
        safe_print(out)
        safe_print("REMOTE_STDOUT_END")

        sftp = ssh.open_sftp()
        local_result = PACKAGE_DIR / f"sync_course_result_{args.host.replace('.', '_')}.json"
        sftp.get(REMOTE_RESULT, str(local_result))
        sftp.close()
        safe_print(local_result.read_text(encoding="utf-8"))
    finally:
        ssh.close()


if __name__ == "__main__":
    main()
