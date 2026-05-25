from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class LabProfile(models.Model):
    _name = "lab.profile"
    _description = "Analysis Panel"
    _check_company_auto = True
    _order = "name"

    name = fields.Char(required=True, translate=True)
    code = fields.Char(required=True)
    active = fields.Boolean(default=True)
    line_ids = fields.One2many("lab.profile.line", "profile_id", string="Panel Services")


class LabProfileLine(models.Model):
    _name = "lab.profile.line"
    _description = "Analysis Panel Line"
    _check_company_auto = True

    profile_id = fields.Many2one("lab.profile", required=True, ondelete="cascade", check_company=True)
    service_id = fields.Many2one(
        "lab.service",
        required=True,
        check_company=True,
        domain="[('company_id', '=', company_id)]",
    )
    company_id = fields.Many2one(related="profile_id.company_id", store=True, readonly=True, index=True)

    @api.constrains("profile_id", "service_id")
    def _check_company_consistency(self):
        for rec in self:
            if rec.profile_id and rec.service_id and rec.profile_id.company_id != rec.service_id.company_id:
                raise ValidationError(_("Panel services must belong to the same company as the panel."))
