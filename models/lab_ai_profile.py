import hashlib

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class LabAIInterpretationProfile(models.Model):
    _name = "lab.ai.interpretation.profile"
    _description = "Laboratory AI Interpretation Profile"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "sequence, code, version desc, id"

    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True, tracking=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    name = fields.Char(required=True, translate=True, tracking=True)
    code = fields.Char(required=True, tracking=True)
    version = fields.Integer(default=1, required=True, tracking=True)
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("approved", "Approved"),
            ("retired", "Retired"),
        ],
        default="draft",
        required=True,
        tracking=True,
    )
    report_template_ids = fields.Many2many("lab.report.template", string="Applicable Report Templates")
    service_ids = fields.Many2many("lab.service", string="Applicable Services")
    panel_ids = fields.Many2many("lab.profile", string="Applicable Panels")
    output_mode = fields.Selection(
        [
            ("text", "Narrative Text"),
            ("json_schema", "Structured JSON"),
        ],
        default="text",
        required=True,
        tracking=True,
    )
    system_prompt = fields.Text(
        required=True,
        default=(
            "You are a medical laboratory report interpretation assistant. "
            "Explain laboratory findings clearly, never diagnose, and always state relevant limitations."
        ),
    )
    user_prompt_template = fields.Text(
        required=True,
        default=(
            "Report context:\n"
            "{report_snapshot}\n\n"
            "Analysis results:\n{analysis_lines}\n\n"
            "Abnormal items:\n{abnormal_lines}\n\n"
            "Write the interpretation in {output_language}. "
            "Use factual language suitable for laboratory report support."
        ),
    )
    response_schema = fields.Text(
        string="Structured Response Schema",
        default=(
            "{\n"
            '  "summary": "short patient-friendly summary",\n'
            '  "abnormal_findings": ["important abnormal or positive findings"],\n'
            '  "clinical_significance": "general educational interpretation, not diagnosis",\n'
            '  "limitations": "assay/report limitations",\n'
            '  "recommended_follow_up": "recommended follow-up discussion or confirmatory action",\n'
            '  "risk_level": "low|medium|high|critical"\n'
            "}"
        ),
        help="Expected JSON shape when Structured JSON output is selected.",
    )
    temperature = fields.Float(default=0.2)
    require_human_review = fields.Boolean(
        default=True,
        help="If enabled, generated AI text must be reviewed before it becomes visible in the portal.",
    )
    external_ai_allowed = fields.Boolean(
        string="External AI Allowed",
        default=True,
        help="If disabled, this profile should only be used with local/internal AI providers.",
    )
    redact_patient_identifiers = fields.Boolean(
        default=True,
        help="If enabled, the prompt avoids direct patient identifiers where practical.",
    )
    approved_by_id = fields.Many2one("res.users", readonly=True, tracking=True)
    approved_at = fields.Datetime(readonly=True, tracking=True)
    prompt_fingerprint = fields.Char(compute="_compute_prompt_fingerprint", store=True, readonly=True)
    note = fields.Text()

    _sql_constraints = [
        (
            "lab_ai_interpretation_profile_code_version_company_uniq",
            "unique(code, version, company_id)",
            "AI interpretation profile code and version must be unique per company.",
        ),
    ]

    @api.depends("system_prompt", "user_prompt_template", "response_schema", "output_mode", "version")
    def _compute_prompt_fingerprint(self):
        for rec in self:
            payload = "\n\n".join(
                [
                    rec.output_mode or "",
                    str(rec.version or 0),
                    rec.system_prompt or "",
                    rec.user_prompt_template or "",
                    rec.response_schema or "",
                ]
            )
            rec.prompt_fingerprint = hashlib.sha256(payload.encode("utf-8")).hexdigest()

    @api.constrains("temperature", "version")
    def _check_ai_profile_values(self):
        for rec in self:
            if rec.temperature < 0 or rec.temperature > 2:
                raise ValidationError(_("AI temperature must be between 0 and 2."))
            if rec.version < 1:
                raise ValidationError(_("AI profile version must be at least 1."))

    def action_approve(self):
        self.write(
            {
                "state": "approved",
                "approved_by_id": self.env.user.id,
                "approved_at": fields.Datetime.now(),
            }
        )

    def action_set_draft(self):
        self.write({"state": "draft", "approved_by_id": False, "approved_at": False})

    def action_retire(self):
        self.write({"state": "retired", "active": False})
