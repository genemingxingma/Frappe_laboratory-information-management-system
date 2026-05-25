from datetime import timedelta

from odoo import fields


company = env.company
summary = []


def log(message):
    summary.append(message)


def ensure(model, domain, vals):
    rec = env[model].sudo().search(domain, limit=1)
    if rec:
        rec.write(vals)
    else:
        rec = env[model].sudo().create(vals)
    return rec


def ensure_user(login, name, password, group_xmlids):
    user_model = env["res.users"].sudo().with_context(no_reset_password=True)
    groups = []
    for xmlid in group_xmlids:
        rec = env.ref(xmlid, raise_if_not_found=False)
        if rec:
            groups.append(rec.id)
    user = user_model.search([("login", "=", login)], limit=1)
    vals = {
        "name": name,
        "login": login,
        "password": password,
        "active": True,
        "company_id": company.id,
        "company_ids": [(6, 0, [company.id])],
        "group_ids": [(6, 0, groups)],
    }
    if user:
        user.write(vals)
    else:
        user = user_model.create(vals)
    return user


def get_service(code):
    return env["lab.service"].sudo().search([("code", "=", code), ("company_id", "=", company.id)], limit=1)


today = fields.Date.today()
user = env.user

# 1) Safety seed + dedicated smoke users
env["lab.master.data.mixin"].seed_i18n_master_data()
internal_smoke = ensure_user(
    "lab-smoke-admin@imytest.local",
    "Lab Smoke Admin",
    "Smoke@12345",
    [
        "base.group_user",
        "laboratory_management.group_lab_manager",
        "laboratory_management.group_lab_quality_manager",
        "documents.group_documents_manager",
    ],
)
portal_group = env.ref("base.group_portal")
portal_smoke_partner = env["res.partner"].sudo().search([("email", "=", "portal-smoke@imytest.local")], limit=1)
if not portal_smoke_partner:
    portal_smoke_partner = env["res.partner"].sudo().create(
        {"name": "Portal Smoke", "email": "portal-smoke@imytest.local", "phone": "13900000099"}
    )
portal_smoke_user = env["res.users"].sudo().search([("login", "=", "portal-smoke@imytest.local")], limit=1)
portal_vals = {
    "name": "portal-smoke",
    "login": "portal-smoke@imytest.local",
    "partner_id": portal_smoke_partner.id,
    "password": "Portal@12345",
    "active": True,
    "group_ids": [(6, 0, [portal_group.id])],
}
if portal_smoke_user:
    portal_smoke_user.write(portal_vals)
else:
    portal_smoke_user = env["res.users"].sudo().with_context(no_reset_password=True).create(portal_vals)
log("Smoke users ensured")

# 2) Service/panel/report references
svc_glu = get_service("GLU-FAST")
svc_alt = get_service("ALT-SER")
svc_std = get_service("STD-CT-CT") or get_service("CT-PCR-CT")
svc_hpv = get_service("HPV-16-GV")
std7_panel = env["lab.profile"].sudo().search([("code", "in", ["STD7-PCR", "STD7"])], limit=1)
report_tpl = env["lab.report.template"].sudo().search([("code", "=", "classic")], limit=1)
validation = env["lab.method.validation"].sudo().search([("state", "=", "approved")], limit=1)
training = env["lab.quality.training"].sudo().search([("state", "=", "done")], limit=1)

for svc in (svc_glu | svc_alt | svc_std | svc_hpv):
    svc.write({"allow_referral": True})

# 2b) Personnel authorizations for smoke and ISO reviewer separation scenarios
auth_model = env["lab.service.authorization"].sudo()
auth_services = (svc_glu | svc_alt | svc_std | svc_hpv)
for auth_user, roles in [
    (user, ["analyst", "technical_reviewer", "medical_reviewer"]),
    (internal_smoke, ["analyst", "technical_reviewer", "medical_reviewer"]),
]:
    for svc in auth_services:
        for role in roles:
            auth = auth_model.search(
                [("user_id", "=", auth_user.id), ("service_id", "=", svc.id), ("role", "=", role)],
                order="id desc",
                limit=1,
            )
            vals = {
                "user_id": auth_user.id,
                "service_id": svc.id,
                "role": role,
                "effective_from": today,
                "effective_to": fields.Date.add(today, years=1),
                "assessment_date": today,
                "assessment_score": 98.0,
                "assessment_note": "Smoke and ISO workflow authorization baseline",
            }
            if auth:
                auth.write(vals)
            else:
                auth = auth_model.create(vals)
            if auth.state != "approved":
                auth.action_approve()
log("Personnel service authorizations ensured")

# 3) Referral lab and complete referral scenario
ref_partner = ensure(
    "res.partner",
    [("name", "=", "Bangkok Partner Reference Lab"), ("is_company", "=", True)],
    {
        "name": "Bangkok Partner Reference Lab",
        "is_company": True,
        "company_type": "company",
        "email": "referral.lab@imytest.local",
        "phone": "+66-2000-1000",
    },
)
ref_lab = ensure(
    "lab.referral.lab",
    [("code", "=", "REF-BKK-CORE"), ("company_id", "=", company.id)],
    {
        "name": "Bangkok Partner Reference Lab",
        "code": "REF-BKK-CORE",
        "partner_id": ref_partner.id,
        "company_id": company.id,
        "accreditation_body": "ISO 15189 Demo Authority",
        "accreditation_number": "ISO15189-REF-2026-001",
        "accreditation_scope": "Chemistry and molecular referral support",
        "accreditation_valid_until": fields.Date.add(today, years=1),
        "contact_person": "Referral Coordinator",
        "contact_phone": "+66-2000-1000",
        "contact_email": "referral.lab@imytest.local",
        "expected_tat_hours": 48,
        "service_ids": [(6, 0, [svc_alt.id, svc_hpv.id] if svc_alt and svc_hpv else (svc_alt | svc_hpv).ids)],
        "panel_ids": [(6, 0, std7_panel.ids)],
    },
)
for svc in (svc_alt | svc_hpv):
    svc.write({"allow_referral": True, "default_referral_lab_id": ref_lab.id})

portal_partner = env["res.partner"].sudo().search([("email", "=", "portal-01@imytest.local")], limit=1)
portal_patient = env["lab.patient"].sudo().search([("partner_id", "=", portal_partner.id)], limit=1)
institution = env["res.partner"].sudo().search([("name", "=", "Demo Medical Center"), ("is_company", "=", True)], limit=1)
referral_service = svc_hpv or svc_alt or svc_glu
ref_req = env["lab.test.request"].sudo().search(
    [("clinical_note", "=", "Referral chemistry demo"), ("company_id", "=", company.id)],
    limit=1,
)
if not ref_req:
    ref_req = env["lab.test.request"].sudo().create(
        {
            "requester_partner_id": institution.id,
            "request_type": "institution",
            "client_partner_id": institution.id,
            "patient_id": portal_patient.id,
            "patient_name": portal_patient.name,
            "patient_identifier": portal_patient.identifier,
            "patient_phone": portal_patient.phone,
            "priority": "routine",
            "clinical_note": "Referral chemistry demo",
            "line_ids": [
                (
                    0,
                    0,
                    {
                        "line_type": "service",
                        "service_id": referral_service.id,
                        "specimen_ref": "REF-SVC-01",
                        "specimen_barcode": "REF-SVC-01",
                        "specimen_sample_type": referral_service.sample_type,
                        "note": "Referral chemistry demo",
                    },
                )
            ],
            "company_id": company.id,
        }
    )
    ref_req.action_submit()
    ref_req.action_start_triage()
    ref_req.action_prepare_quote()
    ref_req.action_approve_quote()
    ref_req.action_create_samples()
ref_sample = ref_req.sample_ids[:1]
if ref_sample and ref_sample.state == "draft":
    ref_sample.action_receive()
if ref_sample and ref_sample.state in ("received", "in_progress", "testing"):
    pass
elif ref_sample:
    ref_sample.action_start()
ref_order = env["lab.referral.order"].sudo().search([("sample_id", "=", ref_sample.id)], limit=1)
if not ref_order and ref_sample:
    analysis = ref_sample.analysis_ids.filtered(lambda x: x.service_id == referral_service)[:1]
    ref_order = env["lab.referral.order"].sudo().create(
        {
            "sample_id": ref_sample.id,
            "request_id": ref_sample.request_id.id,
            "patient_id": ref_sample.patient_id.id,
            "client_id": ref_sample.client_id.id,
            "referral_lab_id": ref_lab.id,
            "reason": "confirmatory",
            "reason_note": "Demo external chemistry confirmation",
            "company_id": company.id,
            "line_ids": [(0, 0, {"analysis_id": analysis.id, "external_result_value": "31.0", "external_result_note": "Confirmed externally"})],
        }
    )
if ref_order and ref_order.state == "draft":
    ref_order.action_submit()
if ref_order and ref_order.state == "submitted":
    ref_order.action_approve()
if ref_order and ref_order.state == "approved":
    ref_order.action_send()
if ref_order and ref_order.state == "sent":
    ref_order.action_mark_result_received()
if ref_order and ref_order.state == "result_received":
    ref_order.action_mark_reviewed()
if ref_order and ref_order.state in ("reviewed", "result_received"):
    ref_order.write({"conformity_checked": True, "conformity_note": "Demo external report reviewed against referral scope and patient identity."})
    ref_order.action_complete()
if ref_sample:
    for analysis in ref_sample.analysis_ids:
        if analysis.state == "done":
            analysis.action_verify_result()
    if ref_sample.state not in ("to_verify", "verified", "technical_review", "medical_review", "reported"):
        ref_sample.action_mark_to_verify()
    if ref_sample.state == "to_verify":
        ref_sample.action_verify()
    if ref_sample.state == "verified":
        ref_sample.action_approve_technical_review()
    if ref_sample.state == "technical_review":
        ref_sample.action_approve_medical_review()
    if ref_sample.state == "medical_review":
        ref_sample.action_release_report()
log("Referral lab and full referral scenario ensured")

# 4) Equipment, instrument, calibration records
equipment_model = env["maintenance.equipment"].sudo()
equipment = equipment_model.search([("name", "=", "PCR Thermocycler TC-96 Demo"), ("company_id", "=", company.id)], limit=1)
if not equipment:
    equipment = equipment_model.create(
        {
            "name": "PCR Thermocycler TC-96 Demo",
            "serial_no": "PCR96-DEMO-001",
            "company_id": company.id,
            "owner_user_id": internal_smoke.id,
        }
    )
instrument = env["lab.instrument"].sudo().search([("equipment_id", "=", equipment.id)], limit=1)
if not instrument:
    instrument = env["lab.instrument"].sudo().create(
        {
            "name": equipment.name,
            "code": equipment.serial_no or equipment.name,
            "department": "microbiology",
            "company_id": company.id,
            "equipment_id": equipment.id,
            "responsible_user_id": internal_smoke.id,
            "quality_owner_id": user.id,
            "calibration_policy": "external",
            "calibration_interval_days": 180,
            "calibration_warning_days": 14,
            "calibration_grace_days": 3,
            "block_run_if_calibration_overdue": True,
        }
    )
if svc_std:
    test_map = instrument.mapping_ids.filtered(lambda x: x.instrument_test_code == "STD-CT-CT" and x.service_id == svc_std)
    if not test_map:
        env["lab.instrument.test.map"].sudo().create(
            {
                "instrument_id": instrument.id,
                "instrument_test_code": "STD-CT-CT",
                "service_id": svc_std.id,
            }
        )
valid_cal = env["lab.instrument.calibration"].sudo().search(
    [("instrument_id", "=", instrument.id), ("certificate_reference", "=", "CAL-DEMO-VALID-2026")],
    limit=1,
)
if not valid_cal:
    valid_cal = env["lab.instrument.calibration"].sudo().create(
        {
            "instrument_id": instrument.id,
            "equipment_id": equipment.id,
            "company_id": company.id,
            "planned_date": fields.Date.add(today, days=-10),
            "performed_date": fields.Date.add(today, days=-10),
            "performed_by_id": internal_smoke.id,
            "certificate_reference": "CAL-DEMO-VALID-2026",
            "result": "pass",
            "state": "completed",
            "note": "Baseline successful external calibration.",
        }
    )
    instrument.write({"last_calibration_date": valid_cal.performed_date})

overdue_equipment = equipment_model.search([("name", "=", "ELISA Reader Overdue Demo"), ("company_id", "=", company.id)], limit=1)
if not overdue_equipment:
    overdue_equipment = equipment_model.create(
        {
            "name": "ELISA Reader Overdue Demo",
            "serial_no": "ELISA-DEMO-OVD-001",
            "company_id": company.id,
            "owner_user_id": internal_smoke.id,
        }
    )
overdue_instrument = env["lab.instrument"].sudo().search([("equipment_id", "=", overdue_equipment.id)], limit=1)
if not overdue_instrument:
    overdue_instrument = env["lab.instrument"].sudo().create(
        {
            "name": overdue_equipment.name,
            "code": overdue_equipment.serial_no or overdue_equipment.name,
            "department": "chemistry",
            "company_id": company.id,
            "equipment_id": overdue_equipment.id,
            "responsible_user_id": internal_smoke.id,
            "quality_owner_id": user.id,
            "calibration_policy": "internal",
            "calibration_interval_days": 30,
            "calibration_warning_days": 7,
            "calibration_grace_days": 0,
            "block_run_if_calibration_overdue": True,
            "last_calibration_date": fields.Date.add(today, days=-60),
        }
    )
planned_recal = env["lab.instrument.calibration"].sudo().search(
    [("instrument_id", "=", overdue_instrument.id), ("certificate_reference", "=", "CAL-DEMO-OVERDUE-2026")],
    limit=1,
)
if not planned_recal:
    env["lab.instrument.calibration"].sudo().create(
        {
            "instrument_id": overdue_instrument.id,
            "equipment_id": overdue_equipment.id,
            "company_id": company.id,
            "planned_date": fields.Date.add(today, days=-20),
            "performed_by_id": internal_smoke.id,
            "certificate_reference": "CAL-DEMO-OVERDUE-2026",
            "result": "pass",
            "state": "planned",
            "note": "Open overdue calibration record for release-gate testing.",
        }
    )
log("Equipment, instruments, and calibration scenarios ensured")

# 5) Maintenance request that requires recalibration
done_stage = env["maintenance.stage"].sudo().search([("done", "=", True)], order="sequence asc, id asc", limit=1)
if done_stage:
    maint_request = env["maintenance.request"].sudo().search(
        [("name", "=", "Recalibration Trigger Demo"), ("equipment_id", "=", equipment.id)],
        limit=1,
    )
    if not maint_request:
        maint_request = env["maintenance.request"].sudo().create(
            {
                "name": "Recalibration Trigger Demo",
                "equipment_id": equipment.id,
                "owner_user_id": internal_smoke.id,
                "maintenance_type": "corrective",
                "requires_recalibration": True,
                "recalibration_type_id": env["lab.calibration.type"].sudo().search([("code", "=", "post_maintenance")], limit=1).id,
                "recalibration_note": "Thermal block replaced; full recalibration required before routine release.",
            }
        )
    if not maint_request.calibration_record_id:
        maint_request.write({"stage_id": done_stage.id})
        maint_request._trigger_recalibration_if_needed()
log("Maintenance recalibration reminder scenario ensured")

# 6) Change control + linked risk/CAPA + evidence
cc = env["lab.change.control"].sudo().search([("title", "=", "STD7 release gate and referral governance update"), ("company_id", "=", company.id)], limit=1)
if not cc:
    cc = env["lab.change.control"].sudo().create(
        {
            "title": "STD7 release gate and referral governance update",
            "reason": "Align molecular STD release, referral handling, and electronic evidence with ISO 15189 governance expectations.",
            "scope_summary": "Affects STD7 panel release controls, referral oversight, and evidence collection.",
            "impact_assessment": "Medium implementation risk with patient safety and compliance impact if left uncontrolled.",
            "implementation_plan": "Deploy revised rules, verify training completion, and validate report release blocking.",
            "validation_plan": "Execute end-to-end smoke test on test server before effectiveness.",
            "training_plan": "Review updated workflow in quality training session.",
            "rollback_plan": "Disable new release gate extensions and revert to previous SOP revision if blocking defect appears.",
            "effectiveness_note": "Effective once validation, training, and controlled document evidence are complete.",
            "change_type": "quality_rule",
            "risk_level": "high",
            "owner_user_id": internal_smoke.id,
            "approver_user_id": user.id,
            "quality_user_id": user.id,
            "requested_date": today,
            "target_effective_date": fields.Date.add(today, days=7),
            "digital_record_only": True,
            "block_release": True,
            "document_review_required": True,
            "training_required": bool(training),
            "validation_required": bool(validation),
            "document_review_complete": True,
            "training_ack_complete": bool(training),
            "validation_evidence_complete": bool(validation),
            "implementation_complete": False,
            "approval_reference": "APR-ISO-STD7-2026-01",
            "controlled_document_reference": "SOP-MOL-STD7-REV2",
            "electronic_signature_reference": "SIGN-ISO-STD7-2026-01",
            "service_ids": [(6, 0, (svc_std | svc_hpv).ids)],
            "profile_ids": [(6, 0, std7_panel.ids)],
            "report_template_ids": [(6, 0, report_tpl.ids)],
            "method_validation_ids": [(6, 0, validation.ids)],
            "training_session_ids": [(6, 0, training.ids)],
            "company_id": company.id,
        }
    )
if cc.state == "draft":
    cc.action_submit_impact()
if cc.state == "impact":
    cc.action_request_approval()
if cc.state == "approval":
    cc.action_approve()
if cc.state == "approved":
    cc.action_start_implementation()
if cc.state == "implementation":
    cc.write({"implementation_complete": True})
    cc.action_mark_implemented()
if cc.state == "validation":
    cc.write({"validation_evidence_complete": True, "training_ack_complete": True, "document_review_complete": True})
    cc.action_mark_validated()
if cc.state == "approved":
    cc.action_mark_effective()
if cc.state == "effective":
    cc.action_create_linked_risk()
    cc.action_create_linked_nonconformance()
log("Change control, evidence, and linked risk/CAPA ensured")

# 7) Additional risk records and medical waste batches
risk = env["lab.risk.register"].sudo().search([("title", "=", "Overdue molecular waste pickup"), ("company_id", "=", company.id)], limit=1)
if not risk:
    risk = env["lab.risk.register"].sudo().create(
        {
            "title": "Overdue molecular waste pickup",
            "company_id": company.id,
            "risk_type_id": env["lab.risk.type"].sudo().search([("code", "=", "waste")], limit=1).id,
            "risk_owner_id": internal_smoke.id,
            "quality_owner_id": user.id,
            "identified_date": today,
            "target_date": fields.Date.add(today, days=3),
            "review_date": fields.Date.add(today, days=14),
            "severity": "4",
            "likelihood": "3",
            "detectability": "3",
            "summary": "Temporary storage of infectious molecular waste exceeded planned pickup cadence.",
            "source": "Medical waste holding area review",
            "potential_impact": "Biosafety and regulatory exposure if pickup delay continues.",
            "current_controls": "Segregated containers, refrigerated interim storage, restricted access area.",
            "mitigation_plan": "Escalate vendor pickup and verify manifest closure.",
            "residual_risk_note": "Residual risk acceptable once vendor schedule stabilizes.",
            "change_control_id": cc.id,
            "service_ids": [(6, 0, (svc_std | svc_hpv).ids)],
            "instrument_ids": [(6, 0, instrument.ids)],
        }
    )
    risk.action_start_assessment()
    risk.action_start_mitigation()
    risk.action_start_monitoring()
    risk.action_create_linked_nonconformance()
accepted_risk = env["lab.risk.register"].sudo().search([("title", "=", "Short-term chemistry referral dependency"), ("company_id", "=", company.id)], limit=1)
if not accepted_risk:
    accepted_risk = env["lab.risk.register"].sudo().create(
        {
            "title": "Short-term chemistry referral dependency",
            "company_id": company.id,
            "risk_type_id": env["lab.risk.type"].sudo().search([("code", "=", "vendor")], limit=1).id,
            "risk_owner_id": internal_smoke.id,
            "quality_owner_id": user.id,
            "identified_date": today,
            "target_date": fields.Date.add(today, days=10),
            "severity": "2",
            "likelihood": "2",
            "detectability": "2",
            "summary": "Temporary dependence on referral lab for ALT confirmation while backup analyzer is pending.",
            "source": "Equipment availability review",
            "potential_impact": "Minor TAT extension for selected chemistry confirmatory work.",
            "current_controls": "Approved referral lab with SLA and reviewed results.",
            "mitigation_plan": "Continue procurement and maintain referral oversight until analyzer online.",
        }
    )
    accepted_risk.action_start_assessment()
    accepted_risk.action_accept()

waste_vendor = ensure(
    "res.partner",
    [("name", "=", "EcoWaste Licensed Disposal"), ("is_company", "=", True)],
    {
        "name": "EcoWaste Licensed Disposal",
        "is_company": True,
        "company_type": "company",
        "email": "waste.vendor@imytest.local",
        "phone": "+66-2888-2000",
    },
)
infectious_type = env["lab.waste.type"].sudo().search([("code", "=", "infectious")], limit=1)
vendor_method = env["lab.waste.treatment.method"].sudo().search([("code", "=", "vendor_disposal")], limit=1)
waste_ready = env["lab.medical.waste.batch"].sudo().search([("manifest_reference", "=", "MW-OVERDUE-2026-01")], limit=1)
if not waste_ready:
    waste_ready = env["lab.medical.waste.batch"].sudo().create(
        {
            "company_id": company.id,
            "waste_type_id": infectious_type.id,
            "responsible_user_id": internal_smoke.id,
            "vendor_partner_id": waste_vendor.id,
            "generated_date": fields.Datetime.now() - timedelta(days=3),
            "collection_due_date": fields.Date.add(today, days=-1),
            "quantity": 12.5,
            "quantity_uom": "kg",
            "container_count": 4,
            "storage_location": "PCR Waste Cold Room A",
            "manifest_reference": "MW-OVERDUE-2026-01",
            "treatment_method_id": vendor_method.id,
            "note": "Open overdue waste pickup scenario for control center.",
            "risk_register_id": risk.id,
        }
    )
    waste_ready.action_mark_segregated()
    waste_ready.action_mark_stored()
    waste_ready.action_mark_ready()
waste_disposed = env["lab.medical.waste.batch"].sudo().search([("manifest_reference", "=", "MW-DISPOSED-2026-01")], limit=1)
if not waste_disposed:
    waste_disposed = env["lab.medical.waste.batch"].sudo().create(
        {
            "company_id": company.id,
            "waste_type_id": infectious_type.id,
            "responsible_user_id": internal_smoke.id,
            "vendor_partner_id": waste_vendor.id,
            "generated_date": fields.Datetime.now() - timedelta(days=5),
            "collection_due_date": fields.Date.add(today, days=-2),
            "quantity": 8.0,
            "quantity_uom": "kg",
            "container_count": 2,
            "storage_location": "Biohazard Hold Area B",
            "manifest_reference": "MW-DISPOSED-2026-01",
            "treatment_method_id": vendor_method.id,
            "note": "Closed disposal baseline.",
        }
    )
    waste_disposed.action_mark_segregated()
    waste_disposed.action_mark_stored()
    waste_disposed.action_mark_ready()
    waste_disposed.action_mark_disposed()
log("Risk register and medical waste scenarios ensured")

print("=" * 80)
print("GOVERNANCE BASELINE CONFIGURATION COMPLETED")
print("Company:", company.name)
for line in summary:
    print("-", line)
print("Internal Smoke User: lab-smoke-admin@imytest.local / Smoke@12345")
print("Portal Smoke User: portal-smoke@imytest.local / Portal@12345")
print("=" * 80)
env.cr.commit()
