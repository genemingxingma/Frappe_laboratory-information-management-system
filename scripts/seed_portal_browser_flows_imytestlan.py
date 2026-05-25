from odoo import fields


def ensure_invoice_for_request(request):
    invoice_obj = env["lab.request.invoice"].sudo()
    invoice = invoice_obj.search([("request_id", "=", request.id)], limit=1)
    if not invoice:
        invoice = invoice_obj.create_from_test_request(request)
    if invoice.amount_total <= 0 and invoice.line_ids:
        fallback_price = 100.0
        for line in invoice.line_ids:
            line.write({"unit_price": line.unit_price or fallback_price})
        invoice._compute_amounts()
    if invoice.state == "draft":
        invoice.action_issue()
    return invoice


def ensure_custody_data(sample):
    batch_obj = env["lab.sample.custody.batch"].sudo()
    session_obj = env["lab.custody.receive.session"].sudo()
    exception_obj = env["lab.custody.exception.template"].sudo()

    batch = batch_obj.search(
        [("line_ids.sample_id", "=", sample.id), ("tracking_number", "=", "BROWSER-SMOKE-TRACK-001")],
        limit=1,
    )
    users = env["res.users"].sudo()
    from_user = sample.current_custodian_id or users.search([("share", "=", False)], order="id asc", limit=1)
    to_user = users.search([("share", "=", False), ("id", "!=", from_user.id)], order="id asc", limit=1) or from_user
    qa_user = users.search([("share", "=", False), ("id", "not in", [from_user.id, to_user.id])], order="id asc", limit=1) or to_user

    if not batch:
        batch = batch_obj.create(
            {
                "from_user_id": from_user.id,
                "to_user_id": to_user.id,
                "from_location": "Browser Portal Dispatch Desk",
                "to_location": "Browser Portal Receiving Bench",
                "tracking_number": "BROWSER-SMOKE-TRACK-001",
                "courier_name": "Smoke Courier",
                "package_count": 1,
                "package_condition": "normal",
            }
        )
        batch._add_samples([sample.id])
        batch.action_dispatch()
    elif batch.state == "draft":
        batch.write({"from_user_id": from_user.id, "to_user_id": to_user.id})
        if not batch.line_ids.filtered(lambda l: l.sample_id.id == sample.id):
            batch._add_samples([sample.id])
        batch.action_dispatch()

    line = batch.line_ids.filtered(lambda l: l.sample_id.id == sample.id)[:1]
    template = exception_obj.search([("code", "=", "BROWSER_PORTAL")], limit=1)
    if not template:
        template = exception_obj.create(
            {
                "name": "Browser Portal Exception",
                "code": "BROWSER_PORTAL",
                "description": "Created for portal browser smoke coverage.",
                "default_severity": "major",
            }
        )
    if line and line.state != "exception":
        line.write(
            {
                "exception_template_id": template.id,
                "exception_severity": "major",
                "exception_detail": "Browser smoke discrepancy for custody portal coverage.",
            }
        )
        line.action_mark_exception()

    session = session_obj.search([("batch_id", "=", batch.id)], limit=1)
    if not session:
        session = session_obj.create(
            {
                "batch_id": batch.id,
                "receiver_id": to_user.id,
                "witness_id": from_user.id,
                "qa_reviewer_id": qa_user.id,
                "receive_temp": 4.0,
                "package_condition": "normal",
            }
        )
        session.action_start()
        session.action_submit()

    investigation = env["lab.custody.investigation"].sudo().search([("batch_id", "=", batch.id), ("sample_id", "=", sample.id)], limit=1)
    if not investigation and line:
        line.action_open_or_create_investigation()
        investigation = env["lab.custody.investigation"].sudo().search([("batch_id", "=", batch.id), ("sample_id", "=", sample.id)], limit=1)
    if investigation:
        investigation.write(
            {
                "qa_reviewer_id": qa_user.id,
                "impact_assessment": investigation.impact_assessment or "Portal smoke impact assessment.",
                "immediate_containment": investigation.immediate_containment or "Portal smoke containment.",
                "root_cause": investigation.root_cause or "Portal smoke root cause.",
                "corrective_action_plan": investigation.corrective_action_plan or "Portal smoke corrective action.",
                "preventive_action_plan": investigation.preventive_action_plan or "Portal smoke preventive action.",
                "verification_plan": investigation.verification_plan or "Portal smoke verification plan.",
                "verification_result": investigation.verification_result or "Portal smoke verification result pending review.",
                "effectiveness_conclusion": investigation.effectiveness_conclusion or "Portal smoke effectiveness conclusion.",
            }
        )
    return batch, investigation


def ensure_professional_product(request):
    template_obj = env["product.template"].sudo()
    first_line = request.line_ids[:1]
    if not first_line:
        return env["product.product"]
    domain = [("is_lab_test_product", "=", True), ("lab_sale_target", "=", "professional")]
    if first_line.line_type == "profile" and first_line.profile_id:
        domain.append(("lab_profile_id", "=", first_line.profile_id.id))
    elif first_line.service_id:
        domain.append(("lab_service_id", "=", first_line.service_id.id))
    product_tmpl = template_obj.search(domain, limit=1)
    if not product_tmpl:
        vals = {
            "name": "Browser Professional Purchase Product",
            "type": "service",
            "sale_ok": True,
            "purchase_ok": False,
            "is_lab_test_product": True,
            "lab_sale_target": "professional",
            "list_price": 250.0,
            "company_id": request.company_id.id,
        }
        if first_line.line_type == "profile" and first_line.profile_id:
            vals["lab_profile_id"] = first_line.profile_id.id
            vals["name"] = "Browser Purchase - %s" % first_line.profile_id.name
            vals["list_price"] = getattr(first_line.profile_id, "sale_price", False) or 250.0
        elif first_line.service_id:
            vals["lab_service_id"] = first_line.service_id.id
            vals["name"] = "Browser Purchase - %s" % first_line.service_id.name
            vals["list_price"] = first_line.service_id.list_price or 250.0
        product_tmpl = template_obj.create(vals)
    return product_tmpl.product_variant_id


def main():
    user = env["res.users"].sudo().search([("login", "=", "portal-inst-01@imytest.local")], limit=1)
    if not user:
        raise Exception("portal-inst-01@imytest.local not found")
    partner = user.partner_id.commercial_partner_id

    request_obj = env["lab.test.request"].sudo()
    sample_obj = env["lab.sample"].sudo()
    request = request_obj.search(
        [
            "|",
            ("requester_partner_id", "child_of", partner.id),
            ("client_partner_id", "child_of", partner.id),
        ],
        order="id desc",
        limit=1,
    )
    if not request:
        raise Exception("No institution test request found for portal-inst-01 tree")

    sample = sample_obj.search(
        [
            "|",
            ("request_id.requester_partner_id", "child_of", partner.id),
            ("client_id", "child_of", partner.id),
        ],
        order="id desc",
        limit=1,
    )
    if not sample:
        raise Exception("No institution sample found for portal-inst-01 tree")

    invoice = ensure_invoice_for_request(request)
    batch, investigation = ensure_custody_data(sample)
    product = ensure_professional_product(request)

    print("INSTITUTION_PARTNER", partner.name)
    print("REQUEST", request.id, request.name)
    print("SAMPLE", sample.id, sample.name)
    print("INVOICE", invoice.id, invoice.name, invoice.state)
    print("BATCH", batch.id, batch.name, batch.state)
    print("INVESTIGATION", investigation.id if investigation else 0, investigation.name if investigation else "")
    print("PRO_PRODUCT", product.id if product else 0, product.display_name if product else "")
    env.cr.commit()


main()
