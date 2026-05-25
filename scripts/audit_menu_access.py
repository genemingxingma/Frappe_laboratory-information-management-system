#!/usr/bin/env python3
"""Static smoke audit for laboratory menu actions.

This script does not need an Odoo runtime. It catches the common upgrade
mistakes that previously caused broken menus: action models not imported by
the addon, and action models without any read access entry.
"""

import ast
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODEL_RE = re.compile(r"_name\s*=\s*['\"]([^'\"]+)['\"]")
ACCESS_MODEL_RE = re.compile(r"\('model'\s*,\s*'='\s*,\s*'([^']+)'\)")
EXTERNAL_ODOO_MODELS = {"res.config.settings", "product.template"}


def manifest_data_files():
    manifest = ast.literal_eval((ROOT / "__manifest__.py").read_text(encoding="utf-8"))
    return [ROOT / item for item in manifest.get("data", [])]


def collect_python_models():
    models = set()
    for path in list((ROOT / "models").glob("*.py")) + list((ROOT / "wizard").glob("*.py")):
        text = path.read_text(encoding="utf-8")
        models.update(MODEL_RE.findall(text))
    return models


def collect_action_models(data_files):
    action_models = {}
    for path in data_files:
        if not path.exists() or path.suffix != ".xml":
            continue
        tree = ET.parse(path)
        for record in tree.findall(".//record"):
            if record.attrib.get("model") != "ir.actions.act_window":
                continue
            action_id = record.attrib.get("id") or str(path)
            res_model = None
            for field in record.findall("./field"):
                if field.attrib.get("name") == "res_model":
                    res_model = (field.text or "").strip()
                    break
            if res_model:
                action_models[action_id] = res_model
    return action_models


def collect_read_access_models(data_files):
    access_models = set()
    for path in data_files:
        if not path.exists() or path.name != "ir_model_access.xml":
            continue
        tree = ET.parse(path)
        for record in tree.findall(".//record"):
            if record.attrib.get("model") != "ir.model.access":
                continue
            model_name = None
            can_read = False
            for field in record.findall("./field"):
                name = field.attrib.get("name")
                if name == "model_id":
                    search_expr = field.attrib.get("search") or ""
                    match = ACCESS_MODEL_RE.search(search_expr)
                    model_name = match.group(1) if match else None
                if name == "perm_read":
                    can_read = (field.text or "").strip() == "1"
            if model_name and can_read:
                access_models.add(model_name)
    return access_models


def main():
    data_files = manifest_data_files()
    python_models = collect_python_models()
    action_models = collect_action_models(data_files)
    access_models = collect_read_access_models(data_files)

    missing_python_model = sorted(
        "%s -> %s" % (action_id, model)
        for action_id, model in action_models.items()
        if model not in python_models and model not in EXTERNAL_ODOO_MODELS
    )
    missing_read_access = sorted(
        model for model in set(action_models.values()) if model not in access_models and model not in EXTERNAL_ODOO_MODELS
    )

    if missing_python_model:
        print("Missing model definitions for action models:")
        print("\n".join(missing_python_model))
    if missing_read_access:
        print("Action models without read access:")
        print("\n".join(missing_read_access))
    if missing_python_model or missing_read_access:
        return 1
    print("OK: %d action models have model definitions and read access." % len(set(action_models.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
