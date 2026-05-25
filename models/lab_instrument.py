from odoo import fields, models


class LabInstrument(models.Model):
    _name = "lab.instrument"
    _description = "Lab Instrument"
    _order = "name"

    name = fields.Char(required=True)
    code = fields.Char(required=True)
    department = fields.Selection(
        [
            ("chemistry", "Clinical Chemistry"),
            ("hematology", "Hematology"),
            ("microbiology", "Microbiology"),
            ("immunology", "Immunology"),
            ("other", "Other"),
        ],
        default="chemistry",
        required=True,
    )
    lab_location = fields.Char(string="Lab Location")
    label_status = fields.Selection(
        [
            ("not_printed", "Not Printed"),
            ("printed", "Printed"),
            ("attached", "Attached"),
            ("replaced", "Replaced"),
        ],
        default="not_printed",
        string="Label Status",
    )
    qr_payload = fields.Char(string="QR Payload", compute="_compute_qr_payload")
    active = fields.Boolean(default=True)
    mapping_ids = fields.One2many("lab.instrument.test.map", "instrument_id", string="Test Mapping")

    def _compute_qr_payload(self):
        for rec in self:
            rec.qr_payload = "LAB-INSTRUMENT:%s:%s" % (rec.code or rec.id or "", rec.name or "")


class LabInstrumentTestMap(models.Model):
    _name = "lab.instrument.test.map"
    _description = "Instrument Test Mapping"

    instrument_id = fields.Many2one("lab.instrument", required=True, ondelete="cascade")
    instrument_test_code = fields.Char(required=True)
    service_id = fields.Many2one("lab.service", required=True)
