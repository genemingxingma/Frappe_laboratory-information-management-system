from __future__ import annotations

import argparse
import json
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
REMOTE_RUNNER = "/tmp/codex_publish_manual_training_remote.py"
REMOTE_RESULT = "/tmp/codex_manual_training_result_detailed.json"


def safe_print(value: object = "") -> None:
    text = str(value)
    try:
        print(text)
    except UnicodeEncodeError:
        sys.stdout.buffer.write((text + "\n").encode("utf-8", errors="replace"))
        sys.stdout.flush()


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
    parser.add_argument("--remote-python", default="/usr/bin/python3")
    parser.add_argument("--remote-pythonpath", default="/opt/odoo/odoo19")
    parser.add_argument("--sudo-password")
    args = parser.parse_args()

    payload_path = PACKAGE_DIR / "codex_manual_training_payload_detailed.json"
    asset_meta_path = PACKAGE_DIR / "codex_manual_training_assets.json"
    remote_runner_local = ROOT / "scripts" / "publish_manual_training_remote.py"

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(args.host, port=args.port, username=args.user, password=args.password, timeout=30)

    try:
        sftp = ssh.open_sftp()
        mkdir_p(sftp, REMOTE_ASSET_DIR)
        for remote_file in [REMOTE_PAYLOAD, REMOTE_ASSET_META, REMOTE_RUNNER, REMOTE_RESULT, "/tmp/codex_manual_training_backup_detailed.json"]:
            try:
                sftp.remove(remote_file)
            except OSError:
                pass
        for filename in SCREEN_DIR.glob("*.png"):
            sftp.put(str(filename), f"{REMOTE_ASSET_DIR}/{filename.name}")
        sftp.put(str(payload_path), REMOTE_PAYLOAD)
        sftp.put(str(asset_meta_path), REMOTE_ASSET_META)
        sftp.put(str(remote_runner_local), REMOTE_RUNNER)
        sftp.close()

        inner_command = (
            f"export PYTHONPATH={args.remote_pythonpath}:$PYTHONPATH && "
            f"DB_NAME='{args.db}' {args.remote_python} {REMOTE_RUNNER}"
        )
        if args.sudo_password:
            command = "echo {pwd} | sudo -S bash -lc {inner}".format(
                pwd=shlex.quote(args.sudo_password),
                inner=shlex.quote(inner_command),
            )
        else:
            command = inner_command
        stdin, stdout, stderr = ssh.exec_command(command, timeout=180)
        out = stdout.read().decode("utf-8", errors="replace")
        err = stderr.read().decode("utf-8", errors="replace")
        if err.strip():
            safe_print("REMOTE_STDERR")
            safe_print(err)
        safe_print("REMOTE_STDOUT")
        safe_print(out)

        sftp = ssh.open_sftp()
        local_result = PACKAGE_DIR / f"result_{args.host.replace('.', '_')}.json"
        sftp.get(REMOTE_RESULT, str(local_result))
        safe_print(f"DOWNLOADED {local_result}")
        safe_print(local_result.read_text(encoding="utf-8"))
        sftp.close()
    finally:
        ssh.close()


if __name__ == "__main__":
    main()
