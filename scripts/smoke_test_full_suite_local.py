from odoo import fields
from odoo.exceptions import UserError


company = env.company
results = []


def ok(name, detail=""):
    results.append(("OK", name, detail))


def fail(name, detail):
    results.append(("FAIL", name, detail))


def count(model, domain=None):
    return env[model].sudo().search_count(domain or [])


def require(name, condition, detail):
    if condition:
        ok(name, detail)
    else:
        fail(name, detail)


def run_test(name, fn):
    try:
        detail = fn() or ""
        ok(name, detail)
    except Exception as exc:
        fail(name, repr(exc))


def find_service(*codes):
    for code in codes:
        rec = env["lab.service"].sudo().search([("code", "=", code), ("company_id", "=", company.id)], limit=1)
        if rec:
            return rec
    return env["lab.service"]


def test_request_to_report():
    partner = env["res.partner"].sudo().search([("email", "=", "portal-smoke@imytest.local")], limit=1)
    patient = env["lab.patient"].sudo().search([("partner_id", "=", partner.id)], limit=1)
    tech_user = env["res.users"].sudo().search([("login", "=", "lab-smoke-admin@imytest.local")], limit=1)
    if not patient:
        patient = env["lab.patient"].sudo().create(
            {
                "name": partner.name,
                "identifier": "PORTAL-SMOKE-PAT",
                "partner_id": partner.id,
                "company_id": company.id,
            }
        )
    service = find_service("GLU-FAST", "ALT-SER")
    request = env["lab.test.request"].sudo().create(
        {
            "requester_partner_id": partner.id,
            "request_type": "individual",
            "patient_id": patient.id,
            "patient_name": patient.name,
            "patient_identifier": patient.identifier,
            "priority": "routine",
            "clinical_note": "Smoke request to report",
            "line_ids": [
                (
                    0,
                    0,
                    {
                        "line_type": "service",
                        "service_id": service.id,
                        "specimen_ref": "SMK1",
                        "specimen_barcode": "SMOKE-REQ-001",
                        "specimen_sample_type": "serum",
                    },
                )
            ],
            "company_id": company.id,
        }
    )
    request.action_submit()
    request.action_start_triage()
    request.action_prepare_quote()
    request.action_approve_quote()
    request.action_create_samples()
    sample = request.sample_ids[:1]
    sample.action_receive()
    sample.action_start()
    for analysis in sample.analysis_ids:
        analysis.write({"result_value": "5.4"})
        analysis.action_mark_done()
        if analysis.state != "verified":
            analysis.action_verify_result()
    sample.action_mark_to_verify()
    sample.action_verify()
    sample.with_user(tech_user).action_approve_technical_review()
    sample.action_approve_medical_review()
    sample.action_release_report()
    return f"{request.name}|{sample.name}|state={sample.state}"


def test_change_control_workflow():
    service = find_service("STD-CT-CT", "CT-PCR-CT", "HPV-16-GV")
    training = env["lab.quality.training"].sudo().search([("state", "=", "done")], limit=1)
    validation = env["lab.method.validation"].sudo().search([("state", "=", "approved")], limit=1)
    cc = env["lab.change.control"].sudo().create(
        {
            "title": "Smoke change control",
            "reason": "Smoke validation of electronic governance path",
            "scope_summary": "Transient smoke workflow.",
            "impact_assessment": "Moderate",
            "implementation_plan": "Execute smoke path",
            "validation_plan": "Validate workflow transitions",
            "rollback_plan": "Delete smoke records",
            "change_type": "quality_rule",
            "risk_level": "medium",
            "owner_user_id": env.user.id,
            "approver_user_id": env.user.id,
            "quality_user_id": env.user.id,
            "requested_date": fields.Date.today(),
            "target_effective_date": fields.Date.add(fields.Date.today(), days=3),
            "digital_record_only": True,
            "block_release": True,
            "document_review_required": True,
            "training_required": bool(training),
            "validation_required": bool(validation),
            "document_review_complete": True,
            "training_ack_complete": bool(training),
            "validation_evidence_complete": bool(validation),
            "approval_reference": "APR-SMOKE-001",
            "controlled_document_reference": "SOP-SMOKE-001",
            "electronic_signature_reference": "SIGN-SMOKE-001",
            "service_ids": [(6, 0, service.ids)],
            "method_validation_ids": [(6, 0, validation.ids)],
            "training_session_ids": [(6, 0, training.ids)],
            "company_id": company.id,
        }
    )
    cc.action_submit_impact()
    cc.action_request_approval()
    cc.action_approve()
    cc.action_start_implementation()
    cc.write({"implementation_complete": True})
    cc.action_mark_implemented()
    cc.write({"validation_evidence_complete": True, "training_ack_complete": True, "document_review_complete": True})
    cc.action_mark_validated()
    cc.action_mark_effective()
    cc.action_create_linked_risk()
    cc.action_create_linked_nonconformance()
    return f"{cc.name}|evidence={cc.evidence_count}|risk={len(cc.risk_register_ids)}|capa={len(cc.nonconformance_ids)}"


def test_referral_flow():
    referral_lab = env["lab.referral.lab"].sudo().search([("company_id", "=", company.id)], limit=1)
    partner = env["res.partner"].sudo().search([("email", "=", "portal-smoke@imytest.local")], limit=1)
    patient = env["lab.patient"].sudo().search([("partner_id", "=", partner.id)], limit=1)
    institution = env["res.partner"].sudo().search([("name", "=", "Demo Medical Center"), ("is_company", "=", True)], limit=1)
    service = find_service("HPV-16-GV", "STD-CT-CT", "CT-PCR-CT")
    request = env["lab.test.request"].sudo().create(
        {
            "requester_partner_id": institution.id,
            "request_type": "institution",
            "client_partner_id": institution.id,
            "patient_id": patient.id,
            "patient_name": patient.name,
            "patient_identifier": patient.identifier,
            "priority": "routine",
            "clinical_note": "Smoke referral flow",
            "line_ids": [
                (
                    0,
                    0,
                    {
                        "line_type": "service",
                        "service_id": service.id,
                        "specimen_ref": "REF1",
                        "specimen_barcode": "SMOKE-REF-001",
                        "specimen_sample_type": service.sample_type,
                    },
                )
            ],
            "company_id": company.id,
        }
    )
    request.action_submit()
    request.action_start_triage()
    request.action_prepare_quote()
    request.action_approve_quote()
    request.action_create_samples()
    sample = request.sample_ids[:1]
    sample.action_receive()
    sample.action_start()
    order = env["lab.referral.order"].sudo().create(
        {
            "sample_id": sample.id,
            "request_id": sample.request_id.id,
            "patient_id": sample.patient_id.id,
            "client_id": sample.client_id.id,
            "referral_lab_id": referral_lab.id,
            "reason": "confirmatory",
            "company_id": company.id,
            "line_ids": [(0, 0, {"analysis_id": sample.analysis_ids[:1].id, "external_result_value": "12.0"})],
        }
    )
    order.action_submit()
    order.action_approve()
    order.action_send()
    order.action_mark_result_received()
    order.action_mark_reviewed()
    order.write({"conformity_checked": True, "conformity_note": "Smoke conformity review complete"})
    order.action_complete()
    return f"{order.name}|state={order.state}|sample={sample.name}"


def test_calibration_guard():
    instrument = env["lab.instrument"].sudo().search([("calibration_status", "=", "overdue"), ("company_id", "=", company.id)], limit=1)
    run = env["lab.instrument.run"].sudo().create(
        {
            "department": instrument.department,
            "service_id": env["lab.service"].sudo().search([("company_id", "=", company.id)], limit=1).id,
            "instrument_id": instrument.id,
            "company_id": company.id,
            "note": "Smoke run for calibration guard",
        }
    )
    try:
        run.action_start_run()
    except UserError as exc:
        return f"blocked:{exc.args[0]}"
    raise AssertionError("Expected overdue calibration guard to block run start.")


def test_risk_and_waste():
    risk_type = env["lab.risk.type"].sudo().search([("active", "=", True)], order="sequence asc, id asc", limit=1)
    risk = env["lab.risk.register"].sudo().create(
        {
            "title": "Smoke risk",
            "company_id": company.id,
            "risk_type_id": risk_type.id,
            "risk_owner_id": env.user.id,
            "quality_owner_id": env.user.id,
            "identified_date": fields.Date.today(),
            "target_date": fields.Date.add(fields.Date.today(), days=2),
            "severity": "3",
            "likelihood": "3",
            "detectability": "2",
            "summary": "Smoke risk record",
            "potential_impact": "Smoke impact",
            "mitigation_plan": "Smoke mitigation",
        }
    )
    risk.action_start_assessment()
    risk.action_start_mitigation()
    risk.action_start_monitoring()
    waste_type = env["lab.waste.type"].sudo().search([("active", "=", True)], order="sequence asc, id asc", limit=1)
    treatment = env["lab.waste.treatment.method"].sudo().search([("active", "=", True)], order="sequence asc, id asc", limit=1)
    batch = env["lab.medical.waste.batch"].sudo().create(
        {
            "company_id": company.id,
            "waste_type_id": waste_type.id,
            "responsible_user_id": env.user.id,
            "generated_date": fields.Datetime.now(),
            "collection_due_date": fields.Date.add(fields.Date.today(), days=1),
            "quantity": 1.5,
            "quantity_uom": "kg",
            "container_count": 1,
            "storage_location": "Smoke hold area",
            "manifest_reference": "SMOKE-WASTE-001",
            "treatment_method_id": treatment.id,
            "risk_register_id": risk.id,
        }
    )
    batch.action_mark_segregated()
    batch.action_mark_stored()
    batch.action_mark_ready()
    batch.action_mark_disposed()
    return f"{risk.name}|{risk.state};{batch.name}|{batch.state}"


require("core.catalog.seeded", count("lab.service") >= 10, f"services={count('lab.service')}")
require("quality.seeded", count("lab.qc.material") >= 1 and count("lab.eqa.round") >= 1, f"qc={count('lab.qc.material')},eqa={count('lab.eqa.round')}")
require("pathology.seeded", count("lab.pathology.case") >= 1, f"pathology={count('lab.pathology.case')}")
require("governance.seeded", count("lab.change.control") >= 1 and count("lab.risk.register") >= 1, f"cc={count('lab.change.control')},risk={count('lab.risk.register')}")
require("referral.seeded", count("lab.referral.lab") >= 1, f"referral_labs={count('lab.referral.lab')}")
require("calibration.seeded", count("lab.instrument.calibration") >= 1, f"calibrations={count('lab.instrument.calibration')}")

run_test("request.to.report", test_request_to_report)
run_test("change.control.workflow", test_change_control_workflow)
run_test("referral.flow", test_referral_flow)
run_test("calibration.guard", test_calibration_guard)
run_test("risk.and.waste", test_risk_and_waste)

print("=" * 80)
print("FULL SUITE SMOKE TEST")
for status, name, detail in results:
    print(f"{status}|{name}|{detail}")
print("=" * 80)

if any(status == "FAIL" for status, _name, _detail in results):
    raise SystemExit(1)
