from __future__ import annotations

import argparse
import http.cookiejar
import json
import os
import re
import shlex
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

import paramiko


DEFAULT_HOST = "192.168.20.15"
DEFAULT_PORT = 22
DEFAULT_USER = "mamingxing"
DEFAULT_DB = "odoo-26-1-16"
DEFAULT_BASE_URL = "http://192.168.20.15:8069"
ODOO_BIN = "/opt/odoo/odoo19/odoo-bin"
ODOO_CONFIG = "/opt/odoo/config/odoo.conf"
ODOO_PYTHON = "/opt/odoo/venv/bin/python3"


def safe_print(value: object = "") -> None:
    text = str(value)
    try:
        print(text, flush=True)
    except UnicodeEncodeError:
        sys.stdout.buffer.write((text + "\n").encode("utf-8", errors="replace"))
        sys.stdout.flush()


def open_ssh(host: str, port: int, user: str, password: str) -> paramiko.SSHClient:
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, port=port, username=user, password=password, timeout=30)
    return ssh


def run_ssh(ssh: paramiko.SSHClient, command: str, timeout: int = 240) -> tuple[int, str, str]:
    stdin, stdout, stderr = ssh.exec_command(command, timeout=timeout)
    del stdin
    out = stdout.read().decode("utf-8", errors="replace")
    err = stderr.read().decode("utf-8", errors="replace")
    status = stdout.channel.recv_exit_status()
    return status, out, err


def run_remote_odoo_shell(ssh: paramiko.SSHClient, db: str, code: str, timeout: int = 300) -> str:
    remote_path = f"/tmp/lab_portal_smoke_{int(time.time() * 1000)}.py"
    sftp = ssh.open_sftp()
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False, suffix=".py") as tmp:
            tmp.write(code)
            local_path = tmp.name
        try:
            sftp.put(local_path, remote_path)
        finally:
            Path(local_path).unlink(missing_ok=True)
    finally:
        sftp.close()

    command = (
        f"{shlex.quote(ODOO_PYTHON)} {shlex.quote(ODOO_BIN)} shell "
        f"-c {shlex.quote(ODOO_CONFIG)} -d {shlex.quote(db)} --no-http "
        f"< {shlex.quote(remote_path)}; status=$?; rm -f {shlex.quote(remote_path)}; exit $status"
    )
    status, out, err = run_ssh(ssh, command, timeout=timeout)
    if status:
        raise RuntimeError(f"Remote Odoo shell failed ({status})\nSTDOUT:\n{out}\nSTDERR:\n{err}")
    if err.strip():
        safe_print(err.strip())
    return out


def parse_sentinel_json(output: str, marker: str) -> dict:
    for line in reversed(output.splitlines()):
        if line.startswith(marker):
            return json.loads(line[len(marker) :])
    raise RuntimeError(f"Missing sentinel {marker!r} in remote output:\n{output}")


def csrf_from_html(html: str) -> str:
    patterns = [
        r'name="csrf_token"\s+value="([^"]+)"',
        r'value="([^"]+)"\s+name="csrf_token"',
    ]
    for pattern in patterns:
        match = re.search(pattern, html)
        if match:
            return match.group(1)
    raise RuntimeError("CSRF token was not found in HTML response.")


def http_get(opener: urllib.request.OpenerDirector, url: str, timeout: int = 30):
    request = urllib.request.Request(url, headers={"User-Agent": "lab-portal-smoke/1.0"})
    return opener.open(request, timeout=timeout)


def http_post_form(opener: urllib.request.OpenerDirector, url: str, data: dict, timeout: int = 30):
    encoded = urllib.parse.urlencode(data).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=encoded,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "lab-portal-smoke/1.0",
        },
    )
    return opener.open(request, timeout=timeout)


def read_text(response) -> str:
    data = response.read()
    encoding = response.headers.get_content_charset() or "utf-8"
    return data.decode(encoding, errors="replace")


def login_portal(base_url: str, db: str, login: str, password: str):
    cookies = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookies))
    login_url = f"{base_url}/web/login?db={urllib.parse.quote(db)}"
    html = read_text(http_get(opener, login_url))
    csrf = csrf_from_html(html)
    response = http_post_form(
        opener,
        f"{base_url}/web/login",
        {
            "db": db,
            "login": login,
            "password": password,
            "csrf_token": csrf,
            "redirect": "/my",
        },
    )
    final_url = response.geturl()
    html = read_text(response)
    if "logout" not in html.lower():
        alert = re.search(r'<p class="alert alert-danger"[^>]*>(.*?)</p>', html, re.S)
        message = re.sub(r"\s+", " ", alert.group(1)).strip() if alert else "login failed"
        raise RuntimeError(f"Portal login failed: {message} ({final_url})")
    return opener


def create_portal_request(
    *,
    opener,
    base_url: str,
    patient_identifier: str,
    service_id: int,
    sample_type: str,
) -> int:
    html = read_text(http_get(opener, f"{base_url}/my/lab/requests/new"))
    csrf = csrf_from_html(html)
    payload = [
        {
            "specimen_ref": "SMOKE-SP1",
            "specimen_barcode": f"{patient_identifier}-C01",
            "specimen_sample_type": sample_type,
            "line_type": "service",
            "service_ids": [service_id],
            "profile_ids": [],
            "line_note": "Automated portal full-flow smoke specimen.",
        }
    ]
    response = http_post_form(
        opener,
        f"{base_url}/my/lab/requests/new",
        {
            "csrf_token": csrf,
            "patient_name": "Portal Smoke Patient",
            "patient_identifier": patient_identifier,
            "patient_phone": "0000000042",
            "clinical_note": "Automated portal full-flow smoke test.",
            "priority": "routine",
            "specimen_payload_json": json.dumps(payload),
            "dynamic_form_payload_json": "{}",
            "submit_now": "on",
        },
        timeout=60,
    )
    final_url = response.geturl()
    html = read_text(response)
    if "error=" in final_url:
        raise RuntimeError(f"Portal request submission failed: {final_url}")
    match = re.search(r"/requests/(\d+)", final_url)
    if not match:
        raise RuntimeError(f"Portal request id was not found after submit: {final_url}\n{html[:500]}")
    return int(match.group(1))


def assert_page_contains(opener, url: str, markers: list[str]) -> tuple[int, int, str]:
    response = http_get(opener, url, timeout=60)
    html = read_text(response)
    missing = [marker for marker in markers if marker not in html]
    if missing:
        raise RuntimeError(f"Missing markers {missing!r} in {url}")
    return response.status, len(html), response.geturl()


def assert_pdf(opener, url: str) -> tuple[int, str, int]:
    response = http_get(opener, url, timeout=90)
    data = response.read()
    content_type = response.headers.get("Content-Type", "")
    if response.status != 200 or "application/pdf" not in content_type:
        raise RuntimeError(f"PDF response is invalid: status={response.status} content_type={content_type}")
    if not data.startswith(b"%PDF"):
        raise RuntimeError("PDF response does not start with %PDF.")
    return response.status, content_type, len(data)


def create_user_remote_code(login: str, password: str, service_code: str) -> str:
    return f"""
import json
LOGIN = {json.dumps(login)}
PASSWORD = {json.dumps(password)}
SERVICE_CODE = {json.dumps(service_code)}
User = env['res.users'].sudo()
Partner = env['res.partner'].sudo()
old_users = User.search([('login', '=', LOGIN)])
if old_users:
    old_partners = old_users.mapped('partner_id')
    old_users.unlink()
    for partner in old_partners:
        if partner.email == LOGIN and not User.search_count([('partner_id', '=', partner.id)]):
            partner.unlink()
partner = Partner.create({{
    'name': 'Portal Smoke User',
    'email': LOGIN,
    'phone': '0000000042',
    'company_type': 'person',
}})
portal_group = env.ref('base.group_portal')
user = User.with_context(no_reset_password=True).create({{
    'name': 'Portal Smoke User',
    'login': LOGIN,
    'email': LOGIN,
    'partner_id': partner.id,
    'group_ids': [(6, 0, [portal_group.id])],
}})
user._change_password(PASSWORD)
service = env['lab.service'].sudo().search([('code', '=', SERVICE_CODE), ('active', '=', True)], limit=1)
if not service:
    service = env['lab.service'].sudo().search([('active', '=', True), ('profile_only', '=', False)], limit=1)
if not service:
    raise Exception('No active lab service found for portal smoke test.')
env.cr.commit()
print('SMOKE_JSON:' + json.dumps({{
    'user_id': user.id,
    'partner_id': partner.id,
    'service_id': service.id,
    'service_code': service.code,
    'sample_type': service.sample_type,
}}, ensure_ascii=False))
"""


def progress_request_remote_code(request_id: int) -> str:
    return f"""
import json
request_id = {request_id}
req = env['lab.test.request'].sudo().browse(request_id).exists()
if not req:
    raise Exception('Request not found: %s' % request_id)
if req.state == 'draft':
    req.action_submit()
if req.state == 'submitted':
    req.action_start_triage()
if req.state == 'triage':
    req.action_prepare_quote()
if req.state == 'quoted':
    req.action_approve_quote()
if not req.sample_ids:
    req.action_create_samples()
sample = req.sample_ids[:1]
if not sample:
    raise Exception('No sample generated for request %s' % req.name)
if sample.state == 'draft':
    sample.action_receive()
if sample.state == 'received':
    sample.action_start()
for index, analysis in enumerate(sample.analysis_ids, start=1):
    if analysis.state in ('pending', 'assigned', 'done'):
        analysis.result_value = str(6.0 + index)
        try:
            analysis.action_mark_done()
        except Exception:
            analysis.write({{'state': 'done'}})
if sample.state not in ('verified', 'reported'):
    try:
        sample.action_mark_to_verify()
    except Exception:
        pass
    if sample.state in ('to_verify', 'verified'):
        sample.action_verify()
reviewer_group = env.ref('laboratory_management.group_lab_reviewer', raise_if_not_found=False)
manager_group = env.ref('laboratory_management.group_lab_manager', raise_if_not_found=False)
tech_user = (reviewer_group.user_ids if reviewer_group else env['res.users']).filtered(lambda u: u.active)[:1]
med_user = (manager_group.user_ids if manager_group else env['res.users']).filtered(lambda u: u.active and u.id != tech_user.id)[:1]
if not med_user:
    med_user = env['res.users'].sudo().search([('active', '=', True), ('share', '=', False), ('id', '!=', tech_user.id)], limit=1)
if sample.review_required_for_release:
    if sample.technical_review_state != 'approved':
        sample.with_user(tech_user).action_approve_technical_review()
    if sample.medical_review_state != 'approved':
        sample.with_user(med_user).action_approve_medical_review()
if sample.state == 'verified':
    sample.action_release_report()
if req.state != 'completed':
    req.action_mark_completed()
ai_error = False
if hasattr(sample, 'action_generate_ai_interpretation'):
    try:
        sample.with_context(ai_silent=True, force_ai_regenerate=True, ai_trigger_source='manual').action_generate_ai_interpretation()
        if sample.ai_interpretation_state == 'done' and hasattr(sample, 'action_approve_ai_interpretation'):
            sample.action_approve_ai_interpretation()
    except Exception as exc:
        ai_error = str(exc)[:500]
pdf_attachment = sample._generate_report_pdf_attachment(force=True, suppress_error=False)
env.cr.commit()
print('SMOKE_JSON:' + json.dumps({{
    'request_id': req.id,
    'request_name': req.name,
    'request_state': req.state,
    'sample_id': sample.id,
    'sample_name': sample.name,
    'sample_state': sample.state,
    'report_publication_state': sample.report_publication_state,
    'analysis_count': len(sample.analysis_ids),
    'request_timeline_count': len(req.timeline_ids),
    'sample_timeline_count': len(sample.timeline_ids),
    'pdf_cached': bool(pdf_attachment),
    'ai_state': getattr(sample, 'ai_interpretation_state', 'na'),
    'ai_review_state': getattr(sample, 'ai_review_state', 'na'),
    'ai_error': ai_error,
}}, ensure_ascii=False))
"""


def cleanup_remote_code(login: str, patient_identifier: str) -> str:
    return f"""
import json
LOGIN = {json.dumps(login)}
IDENTIFIER = {json.dumps(patient_identifier)}
Req = env['lab.test.request'].sudo()
Sample = env['lab.sample'].sudo()
reqs = Req.search([('patient_identifier', '=', IDENTIFIER)])
samples = Sample.search(['|', ('request_id', 'in', reqs.ids), ('patient_id.identifier', '=', IDENTIFIER)])
for model_name, domain in [
    ('lab.report.dispatch', [('sample_id', 'in', samples.ids)]),
    ('lab.release.blocker', [('sample_id', 'in', samples.ids)]),
    ('lab.sample.review.log', [('sample_id', 'in', samples.ids)]),
    ('lab.sample.timeline', [('sample_id', 'in', samples.ids)]),
    ('lab.sample.signoff', [('sample_id', 'in', samples.ids)]),
    ('lab.sample.custody', [('sample_id', 'in', samples.ids)]),
    ('lab.sample.ai.interpretation', [('sample_id', 'in', samples.ids)]),
    ('lab.sample.ai.review.log', [('sample_id', 'in', samples.ids)]),
    ('lab.sample.analysis', [('sample_id', 'in', samples.ids)]),
    ('ir.attachment', ['|', '&', ('res_model', '=', 'lab.sample'), ('res_id', 'in', samples.ids), '&', ('res_model', '=', 'lab.test.request'), ('res_id', 'in', reqs.ids)]),
]:
    if model_name in env:
        records = env[model_name].sudo().search(domain)
        if records:
            records.unlink()
if samples:
    samples.unlink()
if reqs:
    if hasattr(reqs, 'line_ids'):
        reqs.mapped('line_ids').unlink()
    reqs.unlink()
if 'lab.patient' in env:
    patients = env['lab.patient'].sudo().search([('identifier', '=', IDENTIFIER)])
    if patients:
        patients.unlink()
users = env['res.users'].sudo().search([('login', '=', LOGIN)])
partners = users.mapped('partner_id')
if users:
    users.unlink()
for partner in partners:
    if partner.email == LOGIN and not env['res.users'].sudo().search_count([('partner_id', '=', partner.id)]):
        partner.unlink()
env.cr.commit()
print('SMOKE_JSON:' + json.dumps({{
    'remaining_requests': Req.search_count([('patient_identifier', '=', IDENTIFIER)]),
    'remaining_samples': Sample.search_count([('patient_id.identifier', '=', IDENTIFIER)]),
    'remaining_users': env['res.users'].sudo().search_count([('login', '=', LOGIN)]),
}}, ensure_ascii=False))
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a real portal request-to-report smoke test on imytestlan.")
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--user", default=DEFAULT_USER)
    parser.add_argument("--password", default=os.environ.get("LAB_ODOO_SSH_PASSWORD"))
    parser.add_argument("--db", default=DEFAULT_DB)
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--service-code", default="GLU-FAST")
    parser.add_argument("--keep-data", action="store_true")
    args = parser.parse_args()

    if not args.password:
        raise SystemExit("Missing SSH password. Pass --password or set LAB_ODOO_SSH_PASSWORD.")

    stamp = time.strftime("%Y%m%d%H%M%S")
    login = f"portal-smoke-{stamp}@imytest.local"
    portal_password = f"PortalSmoke{stamp}!"
    patient_identifier = f"PORTAL-SMOKE-{stamp}"
    ssh = open_ssh(args.host, args.port, args.user, args.password)

    request_id = None
    sample_id = None
    try:
        created = parse_sentinel_json(
            run_remote_odoo_shell(ssh, args.db, create_user_remote_code(login, portal_password, args.service_code)),
            "SMOKE_JSON:",
        )
        safe_print(f"USER|{created['user_id']}|SERVICE|{created['service_code']}|{created['service_id']}")

        opener = login_portal(args.base_url, args.db, login, portal_password)
        request_id = create_portal_request(
            opener=opener,
            base_url=args.base_url,
            patient_identifier=patient_identifier,
            service_id=created["service_id"],
            sample_type=created["sample_type"],
        )
        safe_print(f"REQUEST|{request_id}")

        progressed = parse_sentinel_json(
            run_remote_odoo_shell(ssh, args.db, progress_request_remote_code(request_id), timeout=420),
            "SMOKE_JSON:",
        )
        sample_id = progressed["sample_id"]
        safe_print("PROGRESS|" + json.dumps(progressed, ensure_ascii=False, sort_keys=True))

        request_status, request_bytes, request_url = assert_page_contains(
            opener,
            f"{args.base_url}/my/lab/requests/{request_id}",
            ["Request Progress", "Request Timeline", "Generated Samples"],
        )
        sample_status, sample_bytes, sample_url = assert_page_contains(
            opener,
            f"{args.base_url}/my/lab/samples/{sample_id}",
            ["Sample Progress", "Sample Timeline", "Download PDF"],
        )
        h5_status, h5_bytes, h5_url = assert_page_contains(
            opener,
            f"{args.base_url}/my/lab/samples/{sample_id}/report/h5",
            ["Results", "Sample Progress"],
        )
        pdf_status, pdf_content_type, pdf_bytes = assert_pdf(
            opener,
            f"{args.base_url}/my/lab/samples/{sample_id}/report/pdf",
        )
        safe_print(
            "PORTAL|"
            + json.dumps(
                {
                    "request": [request_status, request_bytes, request_url],
                    "sample": [sample_status, sample_bytes, sample_url],
                    "h5": [h5_status, h5_bytes, h5_url],
                    "pdf": [pdf_status, pdf_content_type, pdf_bytes],
                },
                ensure_ascii=False,
                sort_keys=True,
            )
        )
        safe_print("OK|portal full-flow smoke passed")
        return 0
    finally:
        if not args.keep_data:
            try:
                cleanup = parse_sentinel_json(
                    run_remote_odoo_shell(ssh, args.db, cleanup_remote_code(login, patient_identifier), timeout=300),
                    "SMOKE_JSON:",
                )
                safe_print("CLEANUP|" + json.dumps(cleanup, ensure_ascii=False, sort_keys=True))
            finally:
                ssh.close()
        else:
            safe_print(f"KEEP_DATA|login={login}|request_id={request_id}|sample_id={sample_id}")
            ssh.close()


if __name__ == "__main__":
    raise SystemExit(main())
