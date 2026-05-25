from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class LabPhysicianDepartment(models.Model):
    _name = "lab.physician.department"
    _description = "Physician Department"
    _check_company_auto = True
    _order = "sequence, name, id"

    sequence = fields.Integer(default=10)
    name = fields.Char(required=True)
    code = fields.Char(required=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)

    _sql_constraints = [
        ("lab_physician_department_code_company_uniq", "unique(code, company_id)", "Department code must be unique per company."),
        ("lab_physician_department_name_company_uniq", "unique(name, company_id)", "Department name must be unique per company."),
    ]


class ResPartnerLabPhysician(models.Model):
    _inherit = "res.partner"

    is_lab_physician = fields.Boolean(string="Lab Physician", default=False, index=True)
    lab_physician_company_id = fields.Many2one(
        "res.company",
        string="Physician Company",
        default=lambda self: self.env.company,
        index=True,
    )
    lab_default_report_template_id = fields.Many2one(
        "lab.report.template",
        string="Default Lab Report Template",
        domain="[('company_id', '=', company_id), ('active', '=', True)]",
        help="When this partner is used as institution/client in a portal test request, the request uses this template by default.",
    )


class LabPhysician(models.Model):
    _name = "lab.physician"
    _description = "Laboratory Physician"
    _inherit = ["mail.thread", "lab.master.data.mixin"]
    _check_company_auto = True
    _order = "name, id"

    active = fields.Boolean(default=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    name = fields.Char(required=True, tracking=True)
    code = fields.Char(string="Physician Code", tracking=True, index=True)
    license_no = fields.Char(string="License Number", tracking=True)
    title = fields.Char(string="Professional Title")
    specialty = fields.Char(string="Specialty")
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    institution_partner_id = fields.Many2one(
        "res.partner",
        string="Default Institution",
        index=True,
        check_company=True,
        domain="[('is_company', '=', True), '|', ('company_id', '=', False), ('company_id', '=', company_id)]",
    )
    signature_image = fields.Binary(string="Signature")
    notify_by_email = fields.Boolean(string="Notify by Email", default=True)
    notify_by_sms = fields.Boolean(string="Notify by SMS", default=False)
    note = fields.Text(string="Notes")
    partner_id = fields.Many2one(
        "res.partner",
        string="Linked Contact",
        readonly=True,
        copy=False,
        index=True,
        check_company=True,
    )

    request_ids = fields.One2many("lab.test.request", "physician_partner_id", string="Test Requests", readonly=True)
    assignment_ids = fields.One2many(
        "lab.physician.assignment",
        "physician_id",
        string="Institution / Department Assignments",
    )
    department_ids = fields.Many2many(
        "lab.physician.department",
        compute="_compute_department_ids",
        string="Departments",
    )
    assignment_count = fields.Integer(compute="_compute_assignment_count", string="Assignments")

    _sql_constraints = [
        (
            "lab_physician_code_company_uniq",
            "unique(code, company_id)",
            "Physician code must be unique per company.",
        ),
        (
            "lab_physician_license_company_uniq",
            "unique(license_no, company_id)",
            "Physician license number must be unique per company.",
        ),
    ]

    @api.constrains("company_id", "institution_partner_id", "partner_id")
    def _check_company_consistency(self):
        for rec in self:
            if rec.institution_partner_id.company_id and rec.institution_partner_id.company_id != rec.company_id:
                raise ValidationError(_("Institution must belong to the same company as the physician."))
            if rec.partner_id.company_id and rec.partner_id.company_id != rec.company_id:
                raise ValidationError(_("Linked contact must belong to the same company as the physician."))

    @api.depends("assignment_ids.department_id", "assignment_ids.active")
    def _compute_department_ids(self):
        for rec in self:
            rec.department_ids = rec.assignment_ids.filtered("active").mapped("department_id")

    def _compute_assignment_count(self):
        for rec in self:
            rec.assignment_count = len(rec.assignment_ids)

    def _assignment_institution_domain(self, institution=False):
        self.ensure_one()
        if institution:
            commercial = institution.commercial_partner_id
            return [
                "|",
                ("institution_partner_id", "=", False),
                ("institution_partner_id", "child_of", commercial.id),
            ]
        if self.institution_partner_id:
            return [
                "|",
                ("institution_partner_id", "=", False),
                ("institution_partner_id", "child_of", self.institution_partner_id.commercial_partner_id.id),
            ]
        return []

    def _get_assignment(self, department=False, institution=False, create=False, default=False):
        self.ensure_one()
        assignment_obj = self.env["lab.physician.assignment"].sudo().with_company(self.company_id)
        domain = [
            ("physician_id", "=", self.id),
            ("company_id", "=", self.company_id.id),
            ("active", "=", True),
        ]
        if department:
            domain.append(("department_id", "=", department.id))
        domain += self._assignment_institution_domain(institution)
        assignment = assignment_obj.search(domain, order="is_default desc, id asc", limit=1)
        if assignment or not create or not department:
            return assignment
        institution = institution or self.institution_partner_id
        return assignment_obj.create(
            {
                "company_id": self.company_id.id,
                "physician_id": self.id,
                "institution_partner_id": institution.id if institution else False,
                "department_id": department.id,
                "is_default": bool(default or not self.assignment_ids.filtered("active")),
            }
        )

    def action_view_assignments(self):
        self.ensure_one()
        action = self.env.ref("laboratory_management.action_lab_physician_assignment").read()[0]
        action["domain"] = [("physician_id", "=", self.id)]
        action["context"] = {
            "default_physician_id": self.id,
            "default_company_id": self.company_id.id,
            "default_institution_partner_id": self.institution_partner_id.id,
        }
        return action


class LabPhysicianAssignment(models.Model):
    _name = "lab.physician.assignment"
    _description = "Physician Institution / Department Assignment"
    _inherit = ["mail.thread"]
    _check_company_auto = True
    _order = "institution_partner_id, department_id, physician_id, id"

    name = fields.Char(compute="_compute_name", store=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    physician_id = fields.Many2one(
        "lab.physician",
        required=True,
        ondelete="cascade",
        index=True,
        tracking=True,
        check_company=True,
        domain="[('company_id', '=', company_id)]",
    )
    institution_partner_id = fields.Many2one(
        "res.partner",
        string="Institution",
        index=True,
        tracking=True,
        check_company=True,
        domain="[('is_company', '=', True), '|', ('company_id', '=', False), ('company_id', '=', company_id)]",
    )
    department_id = fields.Many2one(
        "lab.physician.department",
        string="Department",
        required=True,
        index=True,
        tracking=True,
        check_company=True,
        domain="[('company_id', '=', company_id)]",
    )
    role = fields.Char(string="Role")
    is_default = fields.Boolean(string="Default Assignment", default=False)
    note = fields.Text(string="Notes")

    _sql_constraints = [
        (
            "lab_physician_assignment_exact_uniq",
            "unique(physician_id, institution_partner_id, department_id, company_id)",
            "The same physician assignment already exists.",
        ),
    ]

    @api.depends("physician_id.name", "department_id.name", "institution_partner_id.name")
    def _compute_name(self):
        for rec in self:
            parts = [rec.physician_id.name or _("Physician")]
            if rec.department_id:
                parts.append(rec.department_id.name)
            if rec.institution_partner_id:
                parts.append(rec.institution_partner_id.display_name)
            rec.name = " / ".join(parts)

    @api.onchange("physician_id")
    def _onchange_physician_id(self):
        for rec in self:
            if rec.physician_id:
                rec.company_id = rec.physician_id.company_id
                if not rec.institution_partner_id:
                    rec.institution_partner_id = rec.physician_id.institution_partner_id

    @api.constrains("company_id", "physician_id", "institution_partner_id", "department_id")
    def _check_company_consistency(self):
        for rec in self:
            if rec.physician_id and rec.physician_id.company_id != rec.company_id:
                raise ValidationError(_("Physician assignment must belong to the same company as the physician."))
            if rec.department_id and rec.department_id.company_id != rec.company_id:
                raise ValidationError(_("Physician assignment department must belong to the same company."))
            if rec.institution_partner_id.company_id and rec.institution_partner_id.company_id != rec.company_id:
                raise ValidationError(_("Physician assignment institution must belong to the same company."))

    @api.constrains("physician_id", "institution_partner_id", "department_id", "company_id")
    def _check_duplicate_assignment(self):
        for rec in self:
            if not rec.physician_id or not rec.department_id:
                continue
            duplicate = self.search_count(
                [
                    ("id", "!=", rec.id),
                    ("company_id", "=", rec.company_id.id),
                    ("physician_id", "=", rec.physician_id.id),
                    ("institution_partner_id", "=", rec.institution_partner_id.id or False),
                    ("department_id", "=", rec.department_id.id),
                ]
            )
            if duplicate:
                raise ValidationError(_("The same physician assignment already exists."))

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        if not self.env.context.get("skip_physician_assignment_sync"):
            records._normalize_default_flags()
            records._sync_physician_primary_fields()
        return records

    def write(self, vals):
        res = super().write(vals)
        if not self.env.context.get("skip_physician_assignment_sync"):
            self._normalize_default_flags()
            if set(vals).intersection({"active", "is_default", "department_id", "institution_partner_id", "physician_id"}):
                self._sync_physician_primary_fields()
        return res

    def unlink(self):
        physicians = self.mapped("physician_id")
        res = super().unlink()
        for physician in physicians:
            remaining = physician.assignment_ids.filtered("active")
            if remaining:
                remaining._sync_physician_primary_fields()
            else:
                physician.with_context(skip_physician_assignment_sync=True).sudo().write(
                    {
                        "institution_partner_id": False,
                    }
                )
        return res

    def _normalize_default_flags(self):
        for rec in self.filtered(lambda x: x.active):
            active_assignments = rec.physician_id.assignment_ids.filtered("active")
            if rec.is_default or len(active_assignments) == 1:
                others = active_assignments.filtered(lambda x: x.id != rec.id and x.is_default)
                if others:
                    others.with_context(skip_physician_assignment_sync=True).write({"is_default": False})
                if len(active_assignments) == 1 and not rec.is_default:
                    rec.with_context(skip_physician_assignment_sync=True).is_default = True

    def _sync_physician_primary_fields(self):
        physicians = self.mapped("physician_id")
        for physician in physicians:
            assignment = physician.assignment_ids.filtered(lambda x: x.active and x.is_default)[:1]
            if not assignment:
                assignment = physician.assignment_ids.filtered("active")[:1]
            vals = {
                "institution_partner_id": assignment.institution_partner_id.id if assignment else False,
            }
            physician.with_context(skip_physician_assignment_sync=True).sudo().write(vals)
