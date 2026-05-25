from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class LabSanitationAgent(models.Model):
    _name = "lab.sanitation.agent"
    _description = "Laboratory Sanitation Agent"
    _order = "name"

    name = fields.Char(required=True, translate=True)
    code = fields.Char(required=True)
    agent_kind = fields.Selection(
        [
            ("cleaner", "Cleaner"),
            ("disinfectant", "Disinfectant"),
            ("combined", "Cleaner / Disinfectant"),
            ("other", "Other"),
        ],
        default="disinfectant",
        required=True,
    )
    manufacturer = fields.Char()
    vendor_partner_id = fields.Many2one("res.partner", string="Vendor")
    default_dilution = fields.Char()
    default_contact_time_minutes = fields.Integer(default=10)
    active = fields.Boolean(default=True)
    note = fields.Text()
    lot_ids = fields.One2many("lab.sanitation.agent.lot", "agent_id", string="Lots")
    lot_count = fields.Integer(compute="_compute_lot_count")

    _sql_constraints = [
        ("lab_sanitation_agent_code_uniq", "unique(code)", "Sanitation agent code must be unique."),
    ]

    def _compute_lot_count(self):
        for rec in self:
            rec.lot_count = len(rec.lot_ids)

    def action_view_lots(self):
        self.ensure_one()
        action = self.env.ref("laboratory_management.action_lab_sanitation_agent_lot").sudo().read()[0]
        action["domain"] = [("agent_id", "=", self.id)]
        action["context"] = {"default_agent_id": self.id}
        return action


class LabSanitationAgentLot(models.Model):
    _name = "lab.sanitation.agent.lot"
    _description = "Laboratory Sanitation Agent Lot"
    _order = "expiry_date asc, id desc"

    name = fields.Char(required=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    agent_id = fields.Many2one("lab.sanitation.agent", required=True, ondelete="cascade")
    lot_number = fields.Char(required=True)
    vendor_partner_id = fields.Many2one("res.partner", string="Vendor")
    received_date = fields.Date()
    opened_date = fields.Date()
    expiry_date = fields.Date(required=True)
    dilution = fields.Char()
    concentration = fields.Char()
    active = fields.Boolean(default=True)
    note = fields.Text()
    is_expired = fields.Boolean(compute="_compute_expiry", search="_search_is_expired")
    is_expiring_soon = fields.Boolean(compute="_compute_expiry", search="_search_is_expiring_soon")
    days_to_expiry = fields.Integer(compute="_compute_expiry")

    _sql_constraints = [
        ("lab_sanitation_agent_lot_name_uniq", "unique(name)", "Sanitation agent lot name must be unique."),
    ]

    @api.depends("expiry_date")
    def _compute_expiry(self):
        today = fields.Date.today()
        for rec in self:
            if rec.expiry_date:
                rec.days_to_expiry = (rec.expiry_date - today).days
                rec.is_expired = rec.days_to_expiry < 0
                rec.is_expiring_soon = 0 <= rec.days_to_expiry <= 7
            else:
                rec.days_to_expiry = 0
                rec.is_expired = False
                rec.is_expiring_soon = False

    def _search_is_expired(self, operator, value):
        today = fields.Date.today()
        expired_domain = [("expiry_date", "!=", False), ("expiry_date", "<", today)]
        not_expired_domain = ["|", ("expiry_date", "=", False), ("expiry_date", ">=", today)]
        if operator in ("=", "=="):
            return expired_domain if value else not_expired_domain
        if operator == "!=":
            return not_expired_domain if value else expired_domain
        return expired_domain

    def _search_is_expiring_soon(self, operator, value):
        today = fields.Date.today()
        threshold = fields.Date.add(today, days=7)
        soon_domain = [("expiry_date", "!=", False), ("expiry_date", ">=", today), ("expiry_date", "<=", threshold)]
        not_soon_domain = ["|", ("expiry_date", "=", False), "|", ("expiry_date", "<", today), ("expiry_date", ">", threshold)]
        if operator in ("=", "=="):
            return soon_domain if value else not_soon_domain
        if operator == "!=":
            return not_soon_domain if value else soon_domain
        return soon_domain

    @api.onchange("agent_id")
    def _onchange_agent_id(self):
        for rec in self:
            if rec.agent_id:
                rec.vendor_partner_id = rec.vendor_partner_id or rec.agent_id.vendor_partner_id
                rec.dilution = rec.dilution or rec.agent_id.default_dilution


class LabSanitationReferenceMixin(models.AbstractModel):
    _name = "lab.sanitation.reference.mixin"
    _description = "Laboratory Sanitation Electronic Reference Mixin"

    @api.model
    def _selection_governance_reference_models(self):
        return self.env["lab.governance.evidence"]._selection_governance_reference_models()

    @api.model
    def _reference_to_value(self, record_ref):
        if not record_ref:
            return False
        return "%s,%s" % (record_ref._name, record_ref.id)


class LabSanitationArea(models.Model):
    _name = "lab.sanitation.area"
    _description = "Laboratory Sanitation Area"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(required=True, tracking=True, translate=True)
    code = fields.Char(tracking=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company",
        default=lambda self: self.env.company,
        required=True,
        index=True,
    )
    area_type_id = fields.Many2one(
        "lab.sanitation.area.type",
        string="Area Type",
        required=True,
        default=lambda self: self.env["lab.master.data.mixin"]._default_sanitation_area_type_id(),
        tracking=True,
    )
    scope = fields.Selection(related="area_type_id.scope", store=True, readonly=True)
    equipment_id = fields.Many2one("maintenance.equipment", string="Maintenance Equipment", tracking=True)
    department_id = fields.Many2one("lab.department.type", string="Department", tracking=True)
    location_note = fields.Char(tracking=True)
    cleaning_sop_reference = fields.Char(string="Cleaning SOP Reference")
    disinfection_sop_reference = fields.Char(string="Disinfection SOP Reference")
    environmental_monitoring_required = fields.Boolean(default=False, tracking=True)
    note = fields.Text()
    sanitation_plan_ids = fields.One2many("lab.sanitation.plan", "area_id", string="Sanitation Plans")
    sanitation_plan_count = fields.Integer(compute="_compute_sanitation_plan_count")
    sanitation_log_count = fields.Integer(compute="_compute_sanitation_log_count")

    _sql_constraints = [
        ("lab_sanitation_area_code_company_uniq", "unique(code, company_id)", "Area code must be unique per company."),
    ]

    @api.depends("sanitation_plan_ids")
    def _compute_sanitation_plan_count(self):
        for rec in self:
            rec.sanitation_plan_count = len(rec.sanitation_plan_ids)

    def _compute_sanitation_log_count(self):
        log_obj = self.env["lab.sanitation.log"]
        for rec in self:
            rec.sanitation_log_count = log_obj.search_count([("area_id", "=", rec.id)])

    @api.constrains("equipment_id", "scope")
    def _check_equipment_scope(self):
        for rec in self:
            if rec.equipment_id and rec.scope != "instrument":
                raise ValidationError(_("Maintenance Equipment can only be linked when scope is Instrument."))

    @api.onchange("equipment_id")
    def _onchange_equipment_id(self):
        instrument_area_type = self.env["lab.sanitation.area.type"].sudo().search([("code", "=", "instrument"), ("active", "=", True)], limit=1)
        for rec in self:
            if rec.equipment_id and instrument_area_type:
                rec.area_type_id = instrument_area_type
                rec.name = rec.equipment_id.name
                rec.code = rec.code or rec.equipment_id.serial_no or rec.equipment_id.name

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            equipment_id = vals.get("equipment_id")
            if equipment_id:
                equipment = self.env["maintenance.equipment"].browse(equipment_id)
                vals.setdefault("name", equipment.name)
                vals.setdefault("code", equipment.serial_no or equipment.name)
                vals.setdefault("company_id", equipment.company_id.id or self.env.company.id)
        return super().create(vals_list)

    def write(self, vals):
        if vals.get("equipment_id"):
            equipment = self.env["maintenance.equipment"].browse(vals["equipment_id"])
            vals.setdefault("name", equipment.name)
            vals.setdefault("code", equipment.serial_no or equipment.name)
            vals.setdefault("company_id", equipment.company_id.id or self.env.company.id)
        return super().write(vals)

    def action_view_plans(self):
        self.ensure_one()
        action = self.env.ref("laboratory_management.action_lab_sanitation_plan").sudo().read()[0]
        action["domain"] = [("area_id", "=", self.id)]
        action["context"] = {"default_area_id": self.id, "default_company_id": self.company_id.id}
        return action

    def action_view_logs(self):
        self.ensure_one()
        action = self.env.ref("laboratory_management.action_lab_sanitation_log").sudo().read()[0]
        action["domain"] = [("area_id", "=", self.id)]
        action["context"] = {"default_area_id": self.id, "default_company_id": self.company_id.id}
        return action


class LabSanitationPlan(models.Model):
    _name = "lab.sanitation.plan"
    _description = "Laboratory Sanitation Plan"
    _inherit = ["mail.thread", "mail.activity.mixin", "lab.governance.evidence.mixin", "lab.sanitation.reference.mixin"]
    _order = "is_overdue desc, next_due_datetime asc, name"

    name = fields.Char(required=True, tracking=True, translate=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company",
        default=lambda self: self.env.company,
        required=True,
        index=True,
    )
    area_id = fields.Many2one("lab.sanitation.area", required=True, tracking=True, ondelete="cascade")
    scope = fields.Selection(related="area_id.scope", store=True)
    equipment_id = fields.Many2one(related="area_id.equipment_id", store=True)
    sanitation_type_id = fields.Many2one(
        "lab.sanitation.type",
        string="Sanitation Type",
        required=True,
        default=lambda self: self.env["lab.master.data.mixin"]._default_sanitation_type_id(),
        tracking=True,
    )
    sanitation_type = fields.Char(compute="_compute_legacy_labels", string="Sanitation Type (Legacy)")
    interval_unit = fields.Selection(
        [
            ("shift", "Per Shift"),
            ("day", "Daily"),
            ("week", "Weekly"),
            ("month", "Monthly"),
            ("custom", "Custom Days"),
            ("adhoc", "Ad Hoc"),
        ],
        default="day",
        required=True,
        tracking=True,
    )
    interval_days = fields.Integer(default=1, tracking=True)
    responsible_user_id = fields.Many2one("res.users", string="Responsible", tracking=True)
    reviewer_id = fields.Many2one("res.users", string="Reviewer", tracking=True)
    start_datetime = fields.Datetime(default=fields.Datetime.now, tracking=True)
    next_due_datetime = fields.Datetime(compute="_compute_schedule", store=True)
    last_done_datetime = fields.Datetime(compute="_compute_schedule", store=True)
    is_overdue = fields.Boolean(compute="_compute_schedule", store=True)
    signoff_required = fields.Boolean(default=True)
    create_risk_if_failed = fields.Boolean(default=True)
    create_nonconformance_if_failed = fields.Boolean(default=False)
    create_activity_if_overdue = fields.Boolean(default=True)
    quality_owner_id = fields.Many2one("res.users", string="Quality Owner", tracking=True)
    sanitation_agent_id = fields.Many2one("lab.sanitation.agent", string="Default Agent", tracking=True)
    sanitation_agent_lot_id = fields.Many2one(
        "lab.sanitation.agent.lot",
        string="Default Agent Lot",
        tracking=True,
        domain="[('agent_id', '=', sanitation_agent_id), ('active', '=', True)]",
    )
    cleaning_agent_name = fields.Char(string="Default Cleaning Agent")
    cleaning_agent_lot = fields.Char(string="Default Agent Lot")
    contact_time_minutes = fields.Integer(default=10)
    dilution = fields.Char()
    note = fields.Text()
    controlled_document_reference = fields.Char(string="Controlled Document Reference")
    controlled_document_ref = fields.Reference(selection="_selection_governance_reference_models", string="Controlled Document Link")
    approval_reference = fields.Char(string="Approval Reference")
    approval_record_ref = fields.Reference(selection="_selection_governance_reference_models", string="Approval Record")
    electronic_signature_reference = fields.Char(string="Electronic Signature Reference")
    signature_record_ref = fields.Reference(selection="_selection_governance_reference_models", string="Signature Record")
    sanitation_log_ids = fields.One2many("lab.sanitation.log", "plan_id", string="Execution Logs")
    sanitation_log_count = fields.Integer(compute="_compute_sanitation_log_count")

    @api.depends("sanitation_type_id")
    def _compute_legacy_labels(self):
        for rec in self:
            rec.sanitation_type = rec.sanitation_type_id.display_name

    @api.depends(
        "interval_unit",
        "interval_days",
        "start_datetime",
        "sanitation_log_ids.state",
        "sanitation_log_ids.completed_datetime",
    )
    def _compute_schedule(self):
        now = fields.Datetime.now()
        for rec in self:
            done_logs = rec.sanitation_log_ids.filtered(lambda x: x.state == "done" and x.completed_datetime)
            latest_done = done_logs.sorted("completed_datetime")[-1:] if done_logs else self.env["lab.sanitation.log"]
            rec.last_done_datetime = latest_done.completed_datetime if latest_done else False
            if rec.interval_unit == "adhoc":
                rec.next_due_datetime = False
                rec.is_overdue = False
                continue
            base_dt = rec.last_done_datetime or rec.start_datetime or now
            if rec.interval_unit == "shift":
                next_due = fields.Datetime.add(base_dt, hours=8)
            elif rec.interval_unit == "day":
                next_due = fields.Datetime.add(base_dt, days=1)
            elif rec.interval_unit == "week":
                next_due = fields.Datetime.add(base_dt, days=7)
            elif rec.interval_unit == "month":
                next_due = fields.Datetime.add(base_dt, months=1)
            else:
                next_due = fields.Datetime.add(base_dt, days=max(rec.interval_days, 1))
            rec.next_due_datetime = next_due
            rec.is_overdue = bool(next_due and next_due < now)

    @api.depends("sanitation_log_ids")
    def _compute_sanitation_log_count(self):
        for rec in self:
            rec.sanitation_log_count = len(rec.sanitation_log_ids)

    @api.onchange("sanitation_type_id")
    def _onchange_sanitation_type_id(self):
        for rec in self:
            if not rec.sanitation_type_id:
                continue
            rec.contact_time_minutes = rec.sanitation_type_id.default_contact_time_minutes
            rec.create_risk_if_failed = rec.sanitation_type_id.default_create_risk_if_failed
            rec.create_nonconformance_if_failed = rec.sanitation_type_id.default_create_nonconformance_if_failed

    @api.onchange("sanitation_agent_id")
    def _onchange_sanitation_agent_id(self):
        for rec in self:
            if not rec.sanitation_agent_id:
                rec.sanitation_agent_lot_id = False
                return
            rec.cleaning_agent_name = rec.sanitation_agent_id.display_name
            rec.dilution = rec.dilution or rec.sanitation_agent_id.default_dilution
            if not rec.contact_time_minutes:
                rec.contact_time_minutes = rec.sanitation_agent_id.default_contact_time_minutes

    @api.onchange("sanitation_agent_lot_id")
    def _onchange_sanitation_agent_lot_id(self):
        for rec in self:
            if rec.sanitation_agent_lot_id:
                rec.cleaning_agent_lot = rec.sanitation_agent_lot_id.lot_number
                rec.dilution = rec.sanitation_agent_lot_id.dilution or rec.dilution

    @api.constrains("interval_days", "interval_unit")
    def _check_interval_days(self):
        for rec in self:
            if rec.interval_unit == "custom" and rec.interval_days <= 0:
                raise ValidationError(_("Custom day interval must be greater than zero."))

    @api.constrains("sanitation_agent_lot_id")
    def _check_agent_lot(self):
        for rec in self:
            if rec.sanitation_agent_lot_id and rec.sanitation_agent_id and rec.sanitation_agent_lot_id.agent_id != rec.sanitation_agent_id:
                raise ValidationError(_("Default agent lot must belong to the selected sanitation agent."))

    def action_generate_log(self):
        self.ensure_one()
        vals = {
            "plan_id": self.id,
            "area_id": self.area_id.id,
            "company_id": self.company_id.id,
            "responsible_user_id": self.responsible_user_id.id,
            "reviewer_id": self.reviewer_id.id,
            "sanitation_type_id": self.sanitation_type_id.id,
            "sanitation_agent_id": self.sanitation_agent_id.id,
            "sanitation_agent_lot_id": self.sanitation_agent_lot_id.id,
            "scheduled_datetime": self.next_due_datetime or fields.Datetime.now(),
            "agent_name": self.cleaning_agent_name,
            "agent_lot": self.cleaning_agent_lot,
            "contact_time_minutes": self.contact_time_minutes,
            "dilution": self.dilution,
            "controlled_document_reference": self.controlled_document_reference,
            "controlled_document_ref": self._reference_to_value(self.controlled_document_ref),
            "approval_reference": self.approval_reference,
            "approval_record_ref": self._reference_to_value(self.approval_record_ref),
            "electronic_signature_reference": self.electronic_signature_reference,
            "signature_record_ref": self._reference_to_value(self.signature_record_ref),
        }
        log = self.env["lab.sanitation.log"].create(vals)
        return {
            "name": _("Sanitation Execution"),
            "type": "ir.actions.act_window",
            "res_model": "lab.sanitation.log",
            "view_mode": "form",
            "res_id": log.id,
            "target": "current",
        }

    def action_view_logs(self):
        self.ensure_one()
        action = self.env.ref("laboratory_management.action_lab_sanitation_log").sudo().read()[0]
        action["domain"] = [("plan_id", "=", self.id)]
        action["context"] = {"default_plan_id": self.id, "default_area_id": self.area_id.id}
        return action

    def _cron_notify_overdue_sanitation(self):
        helper = self.env["lab.activity.helper.mixin"]
        entries = []
        for rec in self.search([("active", "=", True), ("is_overdue", "=", True), ("create_activity_if_overdue", "=", True)]):
            user = rec.responsible_user_id or rec.reviewer_id or rec.quality_owner_id
            if not user:
                continue
            entries.append(
                {
                    "res_id": rec.id,
                    "user_id": user.id,
                    "summary": _("Overdue sanitation plan"),
                    "note": _(
                        "Sanitation plan %(plan)s for %(area)s is overdue. Next due date: %(date)s."
                    )
                    % {
                        "plan": rec.display_name,
                        "area": rec.area_id.display_name,
                        "date": rec.next_due_datetime or "-",
                    },
                }
            )
        helper.create_unique_todo_activities(model_name=self._name, entries=entries)


class LabSanitationLog(models.Model):
    _name = "lab.sanitation.log"
    _description = "Laboratory Sanitation Log"
    _inherit = ["mail.thread", "mail.activity.mixin", "lab.governance.evidence.mixin", "lab.sanitation.reference.mixin"]
    _order = "scheduled_datetime desc, id desc"

    name = fields.Char(default=lambda self: _("New"), copy=False, tracking=True)
    company_id = fields.Many2one(
        "res.company",
        default=lambda self: self.env.company,
        required=True,
        index=True,
    )
    plan_id = fields.Many2one("lab.sanitation.plan", string="Sanitation Plan", tracking=True, ondelete="set null")
    area_id = fields.Many2one("lab.sanitation.area", required=True, tracking=True, ondelete="restrict")
    scope = fields.Selection(related="area_id.scope", store=True)
    equipment_id = fields.Many2one(related="area_id.equipment_id", store=True)
    sanitation_type_id = fields.Many2one(
        "lab.sanitation.type",
        string="Sanitation Type",
        required=True,
        default=lambda self: self.env["lab.master.data.mixin"]._default_sanitation_type_id(),
        tracking=True,
    )
    sanitation_type = fields.Char(compute="_compute_legacy_labels", string="Sanitation Type (Legacy)")
    scheduled_datetime = fields.Datetime(default=fields.Datetime.now, tracking=True)
    started_datetime = fields.Datetime(tracking=True)
    completed_datetime = fields.Datetime(tracking=True)
    responsible_user_id = fields.Many2one("res.users", string="Responsible", tracking=True)
    performer_id = fields.Many2one("res.users", string="Performed By", tracking=True)
    reviewer_id = fields.Many2one("res.users", string="Reviewed By", tracking=True)
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("in_progress", "In Progress"),
            ("done", "Done"),
            ("issue", "Issue Found"),
            ("cancel", "Cancelled"),
        ],
        default="draft",
        required=True,
        tracking=True,
    )
    result = fields.Selection(
        [
            ("pass", "Pass"),
            ("issue", "Issue Found"),
            ("fail", "Fail"),
        ],
        default="pass",
        tracking=True,
    )
    sanitation_agent_id = fields.Many2one("lab.sanitation.agent", string="Sanitation Agent", tracking=True)
    sanitation_agent_lot_id = fields.Many2one(
        "lab.sanitation.agent.lot",
        string="Agent Lot",
        tracking=True,
        domain="[('agent_id', '=', sanitation_agent_id), ('active', '=', True)]",
    )
    agent_name = fields.Char(string="Cleaning Agent", tracking=True)
    agent_lot = fields.Char(string="Agent Lot", tracking=True)
    dilution = fields.Char(tracking=True)
    contact_time_minutes = fields.Integer(default=10, tracking=True)
    temperature_c = fields.Float(string="Temperature (C)")
    note = fields.Text()
    anomaly_note = fields.Text(string="Issue / Observation")
    requires_followup = fields.Boolean(default=False, tracking=True)
    risk_register_id = fields.Many2one("lab.risk.register", string="Linked Risk Register", readonly=True)
    nonconformance_id = fields.Many2one("lab.nonconformance", string="Linked CAPA", readonly=True)
    controlled_document_reference = fields.Char(string="Controlled Document Reference")
    controlled_document_ref = fields.Reference(selection="_selection_governance_reference_models", string="Controlled Document Link")
    approval_reference = fields.Char(string="Approval Reference")
    approval_record_ref = fields.Reference(selection="_selection_governance_reference_models", string="Approval Record")
    electronic_signature_reference = fields.Char(string="Electronic Signature Reference")
    signature_record_ref = fields.Reference(selection="_selection_governance_reference_models", string="Signature Record")
    evidence_ready = fields.Boolean(compute="_compute_evidence_ready", store=True)
    evidence_block_reason = fields.Text(compute="_compute_evidence_ready", store=True)

    @api.depends("sanitation_type_id")
    def _compute_legacy_labels(self):
        for rec in self:
            rec.sanitation_type = rec.sanitation_type_id.display_name

    @api.depends(
        "state",
        "plan_id.signoff_required",
        "controlled_document_reference",
        "controlled_document_ref",
        "approval_reference",
        "approval_record_ref",
        "electronic_signature_reference",
        "signature_record_ref",
    )
    def _compute_evidence_ready(self):
        for rec in self:
            blockers = []
            if not ((rec.controlled_document_reference or "").strip() or rec.controlled_document_ref):
                blockers.append(_("Controlled document reference is missing."))
            if rec.state in ("done", "issue") and rec.plan_id and rec.plan_id.signoff_required:
                if not ((rec.electronic_signature_reference or "").strip() or rec.signature_record_ref):
                    blockers.append(_("Electronic signature reference is missing."))
            rec.evidence_ready = not blockers
            rec.evidence_block_reason = "\n".join("- %s" % item for item in blockers) if blockers else False

    @api.model_create_multi
    def create(self, vals_list):
        seq = self.env["ir.sequence"]
        for vals in vals_list:
            if not vals.get("name") or vals.get("name") == _("New"):
                vals["name"] = seq.next_by_code("lab.sanitation.log") or _("New")
            if vals.get("plan_id"):
                plan = self.env["lab.sanitation.plan"].browse(vals["plan_id"])
                vals.setdefault("area_id", plan.area_id.id)
                vals.setdefault("company_id", plan.company_id.id)
                vals.setdefault("responsible_user_id", plan.responsible_user_id.id)
                vals.setdefault("reviewer_id", plan.reviewer_id.id)
                vals.setdefault("sanitation_type_id", plan.sanitation_type_id.id)
                vals.setdefault("sanitation_agent_id", plan.sanitation_agent_id.id)
                vals.setdefault("sanitation_agent_lot_id", plan.sanitation_agent_lot_id.id)
                vals.setdefault("contact_time_minutes", plan.contact_time_minutes)
                vals.setdefault("dilution", plan.dilution)
                vals.setdefault("agent_name", plan.cleaning_agent_name)
                vals.setdefault("agent_lot", plan.cleaning_agent_lot)
                vals.setdefault("requires_followup", plan.sanitation_type_id.default_requires_followup)
                vals.setdefault("controlled_document_reference", plan.controlled_document_reference)
                vals.setdefault("controlled_document_ref", self._reference_to_value(plan.controlled_document_ref))
                vals.setdefault("approval_reference", plan.approval_reference)
                vals.setdefault("approval_record_ref", self._reference_to_value(plan.approval_record_ref))
                vals.setdefault("electronic_signature_reference", plan.electronic_signature_reference)
                vals.setdefault("signature_record_ref", self._reference_to_value(plan.signature_record_ref))
        return super().create(vals_list)

    @api.onchange("sanitation_agent_id")
    def _onchange_sanitation_agent_id(self):
        for rec in self:
            if not rec.sanitation_agent_id:
                rec.sanitation_agent_lot_id = False
                return
            rec.agent_name = rec.sanitation_agent_id.display_name
            rec.dilution = rec.dilution or rec.sanitation_agent_id.default_dilution
            if not rec.contact_time_minutes:
                rec.contact_time_minutes = rec.sanitation_agent_id.default_contact_time_minutes

    @api.onchange("sanitation_agent_lot_id")
    def _onchange_sanitation_agent_lot_id(self):
        for rec in self:
            if rec.sanitation_agent_lot_id:
                rec.agent_lot = rec.sanitation_agent_lot_id.lot_number
                rec.dilution = rec.sanitation_agent_lot_id.dilution or rec.dilution

    @api.constrains("sanitation_agent_lot_id")
    def _check_agent_lot(self):
        for rec in self:
            if rec.sanitation_agent_lot_id and rec.sanitation_agent_id and rec.sanitation_agent_lot_id.agent_id != rec.sanitation_agent_id:
                raise ValidationError(_("Agent lot must belong to the selected sanitation agent."))

    def write(self, vals):
        res = super().write(vals)
        if {"controlled_document_reference", "controlled_document_ref", "approval_reference", "approval_record_ref", "electronic_signature_reference", "signature_record_ref"}.intersection(vals):
            self._sync_governance_evidence()
        return res

    def action_start(self):
        for rec in self:
            rec.write(
                {
                    "state": "in_progress",
                    "started_datetime": rec.started_datetime or fields.Datetime.now(),
                    "performer_id": rec.performer_id.id or self.env.user.id,
                }
            )

    def _complete(self, result, state):
        helper = self.env["lab.activity.helper.mixin"]
        risk_entries = []
        capa_entries = []
        for rec in self:
            vals = {
                "state": state,
                "result": result,
                "completed_datetime": fields.Datetime.now(),
                "performer_id": rec.performer_id.id or self.env.user.id,
                "requires_followup": rec.requires_followup or result in ("issue", "fail"),
            }
            if rec.plan_id and rec.plan_id.signoff_required and not rec.reviewer_id:
                vals["reviewer_id"] = self.env.user.id
            rec.write(vals)
            rec._sync_governance_evidence()
            if result in ("issue", "fail") and rec.plan_id and rec.plan_id.create_risk_if_failed and not rec.risk_register_id:
                risk_type = self.env["lab.risk.type"].sudo().search([("code", "=", "biosafety"), ("active", "=", True)], limit=1)
                if not risk_type:
                    risk_type = self.env["lab.risk.type"].sudo().search([("active", "=", True)], order="sequence asc, id asc", limit=1)
                risk = self.env["lab.risk.register"].create(
                    {
                        "title": _("Sanitation issue for %s") % rec.area_id.name,
                        "company_id": rec.company_id.id,
                        "risk_owner_id": rec.responsible_user_id.id or rec.reviewer_id.id or self.env.user.id,
                        "quality_owner_id": rec.plan_id.quality_owner_id.id or rec.reviewer_id.id or False,
                        "risk_type_id": risk_type.id,
                        "summary": rec.anomaly_note or rec.note or _("Sanitation execution requires follow-up."),
                        "potential_impact": rec.anomaly_note or rec.note or _("Sanitation failure may affect environmental control or equipment readiness."),
                        "source": rec.name,
                        "state": "identified",
                        "instrument_ids": [(6, 0, [rec.equipment_id.id])] if rec.equipment_id else False,
                    }
                )
                rec.risk_register_id = risk.id
                user = rec.plan_id.quality_owner_id or rec.responsible_user_id or rec.reviewer_id or self.env.user
                risk_entries.append(
                    {
                        "res_id": risk.id,
                        "user_id": user.id,
                        "summary": _("Review sanitation issue"),
                        "note": _("Sanitation log %(log)s recorded an issue for %(area)s.") % {"log": rec.name, "area": rec.area_id.name},
                    }
                )
            if result in ("issue", "fail") and rec.plan_id and rec.plan_id.create_nonconformance_if_failed and not rec.nonconformance_id:
                ncr = self.env["lab.nonconformance"].create(
                    {
                        "title": _("Sanitation nonconformance for %s") % rec.area_id.name,
                        "description": rec.anomaly_note or rec.note or _("Sanitation execution requires corrective action."),
                        "source_type": "manual",
                        "owner_id": rec.plan_id.quality_owner_id.id or rec.reviewer_id.id or rec.responsible_user_id.id or False,
                        "severity": "critical" if result == "fail" else "major",
                        "state": "open",
                        "risk_register_id": rec.risk_register_id.id or False,
                    }
                )
                rec.nonconformance_id = ncr.id
                user = rec.plan_id.quality_owner_id or rec.reviewer_id or rec.responsible_user_id or self.env.user
                capa_entries.append(
                    {
                        "res_id": ncr.id,
                        "user_id": user.id,
                        "summary": _("Process sanitation CAPA"),
                        "note": _("Sanitation log %(log)s triggered CAPA follow-up for %(area)s.") % {"log": rec.name, "area": rec.area_id.name},
                    }
                )
        if risk_entries:
            helper.create_unique_todo_activities(model_name="lab.risk.register", entries=risk_entries)
        if capa_entries:
            helper.create_unique_todo_activities(model_name="lab.nonconformance", entries=capa_entries)

    def action_mark_done(self):
        self._complete("pass", "done")

    def action_mark_issue(self):
        self._complete("issue", "issue")

    def action_cancel(self):
        self.write({"state": "cancel"})

    def _sync_governance_evidence(self):
        for rec in self:
            if rec.controlled_document_reference or rec.controlled_document_ref:
                rec._ensure_governance_evidence(
                    evidence_type="document",
                    title=_("Sanitation controlled document"),
                    reference=rec.controlled_document_reference or (rec.controlled_document_ref.display_name if rec.controlled_document_ref else False),
                    summary=_("Controlled document linked to sanitation log %(log)s.") % {"log": rec.display_name},
                    controlled_document_ref=rec.controlled_document_ref or False,
                )
            if rec.approval_reference or rec.approval_record_ref:
                rec._ensure_governance_evidence(
                    evidence_type="approval",
                    title=_("Sanitation approval evidence"),
                    reference=rec.approval_reference or (rec.approval_record_ref.display_name if rec.approval_record_ref else False),
                    summary=_("Approval evidence linked to sanitation log %(log)s.") % {"log": rec.display_name},
                    approval_record_ref=rec.approval_record_ref or False,
                )
            if rec.electronic_signature_reference or rec.signature_record_ref:
                rec._ensure_governance_evidence(
                    evidence_type="signature",
                    title=_("Sanitation electronic signature"),
                    reference=rec.electronic_signature_reference or (rec.signature_record_ref.display_name if rec.signature_record_ref else False),
                    summary=_("Electronic signoff linked to sanitation log %(log)s.") % {"log": rec.display_name},
                    signature_record_ref=rec.signature_record_ref or False,
                )


class MaintenanceEquipmentSanitation(models.Model):
    _inherit = "maintenance.equipment"

    sanitation_area_ids = fields.One2many("lab.sanitation.area", "equipment_id", string="Sanitation Areas")
    sanitation_area_count = fields.Integer(compute="_compute_sanitation_area_count")

    def _compute_sanitation_area_count(self):
        for rec in self:
            rec.sanitation_area_count = len(rec.sanitation_area_ids)

    def action_view_sanitation_areas(self):
        self.ensure_one()
        action = self.env.ref("laboratory_management.action_lab_sanitation_area").sudo().read()[0]
        action["domain"] = [("equipment_id", "=", self.id)]
        action["context"] = {
            "default_equipment_id": self.id,
            "default_name": self.name,
            "default_code": self.serial_no or self.name,
            "default_company_id": self.company_id.id,
        }
        if len(self.sanitation_area_ids) == 1:
            action["view_mode"] = "form"
            action["res_id"] = self.sanitation_area_ids.id
        return action

    def action_create_sanitation_area(self):
        self.ensure_one()
        existing = self.sanitation_area_ids[:1]
        if existing:
            return {
                "type": "ir.actions.act_window",
                "name": _("Sanitation Area"),
                "res_model": "lab.sanitation.area",
                "res_id": existing.id,
                "view_mode": "form",
                "target": "current",
            }
        area_type = self.env["lab.sanitation.area.type"].sudo().search([("code", "=", "instrument"), ("active", "=", True)], limit=1)
        area = self.env["lab.sanitation.area"].create(
            {
                "name": self.name,
                "code": self.serial_no or self.name,
                "company_id": self.company_id.id,
                "equipment_id": self.id,
                "area_type_id": area_type.id or self.env["lab.master.data.mixin"]._default_sanitation_area_type_id(),
                "location_note": getattr(self, "location", False) or False,
            }
        )
        return {
            "type": "ir.actions.act_window",
            "name": _("Sanitation Area"),
            "res_model": "lab.sanitation.area",
            "res_id": area.id,
            "view_mode": "form",
            "target": "current",
        }

    def write(self, vals):
        res = super().write(vals)
        sync_fields = {"name", "serial_no", "company_id", "location"}
        if sync_fields.intersection(vals):
            for equipment in self:
                linked = equipment.sanitation_area_ids.filtered(lambda x: x.scope == "instrument")
                if not linked:
                    continue
                updates = {
                    "name": equipment.name,
                    "code": equipment.serial_no or equipment.name,
                    "company_id": equipment.company_id.id,
                }
                if hasattr(equipment, "location"):
                    updates["location_note"] = equipment.location
                linked.write(updates)
        return res
