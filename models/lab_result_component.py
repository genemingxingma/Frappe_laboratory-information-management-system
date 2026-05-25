import math

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


QUALITATIVE_SELECTION = [
    ("positive", "Positive"),
    ("negative", "Negative"),
    ("detected", "Detected"),
    ("not_detected", "Not Detected"),
    ("equivocal", "Equivocal"),
    ("invalid", "Invalid"),
]


class LabResultComponentTemplate(models.Model):
    _name = "lab.result.component.template"
    _description = "Laboratory Result Component Template"
    _order = "service_id, sequence, id"

    service_id = fields.Many2one("lab.service", required=True, ondelete="cascade", index=True)
    company_id = fields.Many2one(related="service_id.company_id", store=True, readonly=True, index=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)
    name = fields.Char(required=True, translate=True)
    code = fields.Char(required=True)
    report_label = fields.Char(translate=True)
    value_type = fields.Selection(
        [
            ("numeric", "Numeric"),
            ("text", "Text"),
            ("qualitative", "Qualitative"),
        ],
        default="numeric",
        required=True,
    )
    semantic_role = fields.Selection(
        [
            ("primary", "Primary Result"),
            ("raw", "Raw Result"),
            ("ct", "Ct Value"),
            ("qualitative", "Qualitative Interpretation"),
            ("quantitative", "Quantitative Result"),
            ("control", "Control Result"),
            ("qc", "QC Result"),
            ("note", "Note"),
        ],
        default="primary",
        required=True,
    )
    source_type = fields.Selection(
        [
            ("manual", "Manual Entry"),
            ("instrument", "Instrument Raw"),
            ("calculated", "Calculated"),
            ("review", "Reviewer Entry"),
            ("external", "External System"),
        ],
        default="manual",
        required=True,
    )
    unit_id = fields.Many2one("lab.result.unit", string="Unit", ondelete="restrict")
    unit = fields.Char(related="unit_id.name", store=True, readonly=True)
    include_in_report = fields.Boolean(default=True)
    required_for_completion = fields.Boolean(default=False)
    use_as_legacy_result = fields.Boolean(
        string="Use as Main Result",
        default=False,
        help="Synchronize this component back to the legacy result value for old reports and integrations.",
    )
    calculation_method = fields.Selection(
        [
            ("none", "No Calculation"),
            ("binary_threshold", "Binary Threshold"),
            ("qpcr_standard_curve", "qPCR Standard Curve"),
        ],
        default="none",
        required=True,
    )
    input_component_template_id = fields.Many2one(
        "lab.result.component.template",
        string="Input Component",
        domain="[('service_id', '=', service_id), ('id', '!=', id)]",
        help="Input component used by calculated components, for example Ct value.",
    )
    threshold_float = fields.Float(default=0.0)
    negative_when_gte = fields.Boolean(
        string="Negative When Input >= Threshold",
        default=True,
    )
    positive_label = fields.Char(default="Positive", translate=True)
    negative_label = fields.Char(default="Negative", translate=True)
    standard_curve_slope = fields.Float(
        string="Standard Curve Slope",
        default=-3.3,
        help="qPCR formula uses 10 ** ((Ct - intercept) / slope) * dilution factor.",
    )
    standard_curve_intercept = fields.Float(string="Standard Curve Intercept", default=40.0)
    dilution_factor = fields.Float(default=1.0)
    output_precision = fields.Integer(default=2)
    note = fields.Text()

    _sql_constraints = [
        (
            "lab_result_component_template_code_service_uniq",
            "unique(service_id, code)",
            "Result component code must be unique per service.",
        ),
    ]

    @api.constrains("code")
    def _check_code(self):
        for rec in self:
            if rec.code and rec.code.strip() != rec.code:
                raise ValidationError(_("Result component code cannot start or end with spaces."))

    @api.constrains("calculation_method", "input_component_template_id", "standard_curve_slope", "dilution_factor")
    def _check_calculation_config(self):
        for rec in self:
            if rec.calculation_method != "none" and not rec.input_component_template_id:
                raise ValidationError(_("Calculated result components must select an input component."))
            if rec.calculation_method == "qpcr_standard_curve":
                if rec.standard_curve_slope == 0:
                    raise ValidationError(_("Standard curve slope cannot be zero."))
                if rec.dilution_factor <= 0:
                    raise ValidationError(_("Dilution factor must be greater than zero."))

    def display_name_for_report(self):
        self.ensure_one()
        return self.report_label or self.name


class LabServiceResultComponentMixin(models.Model):
    _inherit = "lab.service"

    result_component_template_ids = fields.One2many(
        "lab.result.component.template",
        "service_id",
        string="Result Components",
        copy=True,
    )
    result_component_count = fields.Integer(compute="_compute_result_component_count")

    def _compute_result_component_count(self):
        for rec in self:
            rec.result_component_count = len(rec.result_component_template_ids)

    def action_create_default_result_component(self):
        for rec in self:
            if rec.result_component_template_ids:
                continue
            self.env["lab.result.component.template"].create(
                {
                    "service_id": rec.id,
                    "sequence": 10,
                    "name": "Result",
                    "code": "RESULT",
                    "value_type": rec.result_type or "numeric",
                    "semantic_role": "primary",
                    "source_type": "manual",
                    "unit_id": rec.unit_id.id if rec.unit_id else False,
                    "include_in_report": True,
                    "required_for_completion": True,
                    "use_as_legacy_result": True,
                }
            )

    def action_create_qpcr_result_components(self):
        template_obj = self.env["lab.result.component.template"]
        for rec in self:
            existing_by_code = {x.code.upper(): x for x in rec.result_component_template_ids if x.code}
            ct_component = existing_by_code.get("CT")
            if not ct_component:
                ct_component = template_obj.create(
                    {
                        "service_id": rec.id,
                        "sequence": 10,
                        "name": "Ct Value",
                        "code": "CT",
                        "report_label": "Ct",
                        "value_type": "numeric",
                        "semantic_role": "ct",
                        "source_type": "instrument",
                        "unit_id": rec.unit_id.id if rec.unit_id else False,
                        "include_in_report": True,
                        "required_for_completion": True,
                        "use_as_legacy_result": True,
                    }
                )
            if "INTERPRETATION" not in existing_by_code:
                template_obj.create(
                    {
                        "service_id": rec.id,
                        "sequence": 20,
                        "name": "Qualitative Interpretation",
                        "code": "INTERPRETATION",
                        "report_label": "Interpretation",
                        "value_type": "qualitative",
                        "semantic_role": "qualitative",
                        "source_type": "calculated",
                        "include_in_report": True,
                        "required_for_completion": True,
                        "calculation_method": "binary_threshold",
                        "input_component_template_id": ct_component.id,
                        "threshold_float": rec.auto_binary_cutoff or 33.0,
                        "negative_when_gte": rec.auto_binary_negative_when_gte,
                        "positive_label": "Positive",
                        "negative_label": "Negative",
                    }
                )
            if "COPY_NUMBER" not in existing_by_code:
                template_obj.create(
                    {
                        "service_id": rec.id,
                        "sequence": 30,
                        "name": "Copy Number",
                        "code": "COPY_NUMBER",
                        "report_label": "Copy Number",
                        "value_type": "numeric",
                        "semantic_role": "quantitative",
                        "source_type": "calculated",
                        "include_in_report": False,
                        "required_for_completion": False,
                        "calculation_method": "qpcr_standard_curve",
                        "input_component_template_id": ct_component.id,
                        "standard_curve_slope": -3.3,
                        "standard_curve_intercept": 40.0,
                        "dilution_factor": 1.0,
                        "output_precision": 2,
                    }
                )


class LabSampleAnalysisResultLine(models.Model):
    _name = "lab.sample.analysis.result.line"
    _description = "Sample Analysis Result Component"
    _order = "analysis_id, sequence, id"

    analysis_id = fields.Many2one("lab.sample.analysis", required=True, ondelete="cascade", index=True)
    sample_id = fields.Many2one(related="analysis_id.sample_id", store=True, readonly=True, index=True)
    service_id = fields.Many2one(related="analysis_id.service_id", store=True, readonly=True, index=True)
    company_id = fields.Many2one(related="analysis_id.company_id", store=True, readonly=True, index=True)
    component_template_id = fields.Many2one("lab.result.component.template", required=True, ondelete="restrict")
    sequence = fields.Integer(related="component_template_id.sequence", store=True, readonly=True)
    code = fields.Char(related="component_template_id.code", store=True, readonly=True)
    name = fields.Char(related="component_template_id.name", store=True, readonly=True)
    report_label = fields.Char(related="component_template_id.report_label", store=True, readonly=True)
    value_type = fields.Selection(related="component_template_id.value_type", store=True, readonly=True)
    semantic_role = fields.Selection(related="component_template_id.semantic_role", store=True, readonly=True)
    source_type = fields.Selection(related="component_template_id.source_type", store=True, readonly=True)
    unit_id = fields.Many2one(related="component_template_id.unit_id", store=True, readonly=True)
    unit = fields.Char(related="component_template_id.unit", store=True, readonly=True)
    include_in_report = fields.Boolean(related="component_template_id.include_in_report", store=True, readonly=True)
    required_for_completion = fields.Boolean(related="component_template_id.required_for_completion", store=True, readonly=True)
    use_as_legacy_result = fields.Boolean(related="component_template_id.use_as_legacy_result", store=True, readonly=True)
    raw_value = fields.Char()
    has_numeric_value = fields.Boolean(default=False)
    numeric_value = fields.Float(digits=(16, 6))
    text_value = fields.Text()
    qualitative_value = fields.Selection(QUALITATIVE_SELECTION)
    display_value = fields.Char(compute="_compute_display_value", store=True)
    calculation_state = fields.Selection(
        [("pending", "Pending"), ("done", "Done"), ("error", "Error")],
        default="pending",
        readonly=True,
    )
    calculation_note = fields.Char(readonly=True)

    _sql_constraints = [
        (
            "lab_analysis_result_line_template_uniq",
            "unique(analysis_id, component_template_id)",
            "Each result component can appear only once per analysis.",
        ),
    ]

    @api.depends("value_type", "raw_value", "has_numeric_value", "numeric_value", "text_value", "qualitative_value")
    def _compute_display_value(self):
        selection_labels = dict(QUALITATIVE_SELECTION)
        for rec in self:
            if rec.value_type == "numeric":
                if rec.has_numeric_value:
                    precision = rec.component_template_id.output_precision
                    rec.display_value = ("%.*f" % (max(precision, 0), rec.numeric_value)).rstrip("0").rstrip(".")
                else:
                    rec.display_value = rec.raw_value or ""
            elif rec.value_type == "qualitative":
                rec.display_value = selection_labels.get(rec.qualitative_value, rec.text_value or rec.raw_value or "")
            else:
                rec.display_value = rec.text_value or rec.raw_value or ""

    def display_name_for_report(self):
        self.ensure_one()
        return self.report_label or self.name

    @api.constrains("value_type", "raw_value", "has_numeric_value", "numeric_value")
    def _check_numeric_component_value(self):
        for rec in self:
            if rec.value_type == "numeric" and rec.raw_value not in (False, "") and not rec.has_numeric_value:
                try:
                    float(rec.raw_value)
                except (TypeError, ValueError) as exc:
                    raise ValidationError(_("Numeric component %(component)s expects a numeric value.") % {"component": rec.name}) from exc

    @api.model_create_multi
    def create(self, vals_list):
        normalized = []
        for vals in vals_list:
            vals = dict(vals)
            if vals.get("raw_value") not in (None, False) and "numeric_value" not in vals and "text_value" not in vals:
                vals = self._normalized_value_vals(vals, vals.get("raw_value"))
            normalized.append(vals)
        return super().create(normalized)

    def write(self, vals):
        vals = dict(vals)
        if vals.get("raw_value") not in (None, False) and not self.env.context.get("skip_component_value_normalize"):
            vals = self._normalized_value_vals(vals, vals.get("raw_value"))
        result = super().write(vals)
        value_keys = {"raw_value", "numeric_value", "has_numeric_value", "text_value", "qualitative_value"}
        if value_keys.intersection(vals) and not self.env.context.get("skip_component_parent_sync"):
            self.mapped("analysis_id")._after_component_value_changed()
        return result

    def _normalized_value_vals(self, vals, value):
        template = False
        if vals.get("component_template_id"):
            template = self.env["lab.result.component.template"].browse(vals["component_template_id"])
        elif self:
            template = self[:1].component_template_id
        value_type = vals.get("value_type") or (template.value_type if template else False)
        raw = "" if value is None else str(value).strip()
        vals["raw_value"] = raw
        if value_type == "numeric":
            try:
                vals["numeric_value"] = float(raw)
                vals["has_numeric_value"] = True
            except (TypeError, ValueError):
                vals["has_numeric_value"] = False
        elif value_type == "qualitative":
            mapped = self._map_qualitative_value(raw)
            if mapped:
                vals["qualitative_value"] = mapped
                vals["text_value"] = False
            else:
                vals["text_value"] = raw
                vals["qualitative_value"] = False
        else:
            vals["text_value"] = raw
        return vals

    @staticmethod
    def _map_qualitative_value(value):
        normalized = (value or "").strip().lower().replace("-", "_").replace(" ", "_")
        aliases = {
            "+": "positive",
            "pos": "positive",
            "positive": "positive",
            "detected": "detected",
            "detect": "detected",
            "reactive": "positive",
            "-": "negative",
            "neg": "negative",
            "negative": "negative",
            "not_detected": "not_detected",
            "undetected": "not_detected",
            "non_detected": "not_detected",
            "nonreactive": "negative",
            "equivocal": "equivocal",
            "invalid": "invalid",
        }
        return aliases.get(normalized)

    def set_value_from_payload(self, value):
        for rec in self:
            vals = rec._normalized_value_vals({}, value)
            vals["calculation_state"] = "done"
            vals["calculation_note"] = False
            rec.with_context(skip_component_parent_sync=True).write(vals)


class LabSampleAnalysisResultComponentMixin(models.Model):
    _inherit = "lab.sample.analysis"

    result_component_ids = fields.One2many(
        "lab.sample.analysis.result.line",
        "analysis_id",
        string="Result Components",
        copy=True,
    )
    result_component_count = fields.Integer(compute="_compute_result_component_count")
    report_result_display = fields.Char(compute="_compute_report_result_display")
    report_interpretation_display = fields.Char(compute="_compute_report_result_display")

    @api.depends("result_component_ids", "result_component_ids.display_value")
    def _compute_result_component_count(self):
        for rec in self:
            rec.result_component_count = len(rec.result_component_ids)

    @api.depends(
        "result_value",
        "unit",
        "binary_interpretation",
        "result_flag",
        "result_component_ids.display_value",
        "result_component_ids.include_in_report",
        "result_component_ids.semantic_role",
    )
    def _compute_report_result_display(self):
        flag_labels = dict(self._fields["result_flag"].selection)
        binary_labels = dict(self._fields["binary_interpretation"].selection)
        for rec in self:
            components = rec._reportable_components()
            if components:
                rec.report_result_display = "; ".join(
                    "%s: %s%s"
                    % (
                        comp.display_name_for_report(),
                        comp.display_value or "-",
                        (" " + comp.unit) if comp.unit and comp.display_value else "",
                    )
                    for comp in components
                )
            else:
                rec.report_result_display = "%s%s" % (
                    rec.result_value or "-",
                    (" " + rec.unit) if rec.unit and rec.result_value else "",
                )
            qualitative = rec._qualitative_component()
            if qualitative and qualitative.display_value:
                rec.report_interpretation_display = qualitative.display_value
            elif rec.binary_interpretation:
                rec.report_interpretation_display = binary_labels.get(rec.binary_interpretation, rec.binary_interpretation)
            else:
                rec.report_interpretation_display = flag_labels.get(rec.result_flag, rec.result_flag or "")

    def _reportable_components(self):
        self.ensure_one()
        return self.result_component_ids.filtered(lambda x: x.include_in_report and x.display_value)

    def _qualitative_component(self):
        self.ensure_one()
        return self.result_component_ids.filtered(
            lambda x: x.semantic_role == "qualitative" and x.display_value
        )[:1]

    def _primary_component(self):
        self.ensure_one()
        candidates = self.result_component_ids.filtered(lambda x: x.use_as_legacy_result and x.display_value)
        if candidates:
            return candidates[:1]
        for role in ("primary", "qualitative", "quantitative", "ct", "raw"):
            candidates = self.result_component_ids.filtered(lambda x, role=role: x.semantic_role == role and x.display_value)
            if candidates:
                return candidates[:1]
        return self.result_component_ids.filtered("display_value")[:1]

    def _input_component_for_template(self, template):
        self.ensure_one()
        if template.input_component_template_id:
            return self.result_component_ids.filtered(lambda x: x.component_template_id == template.input_component_template_id)[:1]
        for role in ("ct", "raw", "primary"):
            candidate = self.result_component_ids.filtered(lambda x, role=role: x.semantic_role == role and x.has_numeric_value)[:1]
            if candidate:
                return candidate
        return self.result_component_ids.filtered("has_numeric_value")[:1]

    def _ensure_result_component_lines(self):
        line_obj = self.env["lab.sample.analysis.result.line"]
        for rec in self:
            templates = rec.service_id.result_component_template_ids.filtered("active")
            if not templates:
                continue
            existing_template_ids = set(rec.result_component_ids.mapped("component_template_id").ids)
            vals_list = []
            for template in templates:
                if template.id in existing_template_ids:
                    continue
                vals_list.append(
                    {
                        "analysis_id": rec.id,
                        "component_template_id": template.id,
                        "calculation_state": "pending" if template.calculation_method != "none" else "done",
                    }
                )
            if vals_list:
                line_obj.with_context(skip_component_parent_sync=True).create(vals_list)

    def _sync_components_from_legacy_result(self, value):
        for rec in self:
            rec._ensure_result_component_lines()
            target = rec.result_component_ids.filtered(
                lambda x: x.use_as_legacy_result and x.component_template_id.calculation_method == "none"
            )[:1]
            if not target:
                target = rec.result_component_ids.filtered(
                    lambda x: x.semantic_role in ("ct", "raw", "primary") and x.component_template_id.calculation_method == "none"
                )[:1]
            if target:
                target.set_value_from_payload(value)

    def _sync_legacy_result_from_components(self):
        for rec in self:
            primary = rec._primary_component()
            if primary and primary.display_value and rec.result_value != primary.display_value:
                rec.with_context(skip_component_sync=True).write({"result_value": primary.display_value})

    def _after_component_value_changed(self):
        self.action_recalculate_result_components()
        self._sync_legacy_result_from_components()

    def action_recalculate_result_components(self):
        for rec in self:
            rec._ensure_result_component_lines()
            for line in rec.result_component_ids.sorted(lambda x: (x.sequence, x.id)):
                template = line.component_template_id
                if template.calculation_method == "none":
                    continue
                input_line = rec._input_component_for_template(template)
                if not input_line or not input_line.has_numeric_value:
                    line.with_context(skip_component_parent_sync=True).write(
                        {
                            "calculation_state": "pending",
                            "calculation_note": _("Waiting for numeric input component."),
                        }
                    )
                    continue
                try:
                    if template.calculation_method == "binary_threshold":
                        value = input_line.numeric_value
                        if template.negative_when_gte:
                            qualitative = "negative" if value >= template.threshold_float else "positive"
                        else:
                            qualitative = "positive" if value >= template.threshold_float else "negative"
                        line.with_context(skip_component_parent_sync=True).write(
                            {
                                "raw_value": template.negative_label if qualitative == "negative" else template.positive_label,
                                "qualitative_value": qualitative,
                                "text_value": False,
                                "has_numeric_value": False,
                                "calculation_state": "done",
                                "calculation_note": False,
                            }
                        )
                    elif template.calculation_method == "qpcr_standard_curve":
                        ct_value = input_line.numeric_value
                        calculated = math.pow(
                            10.0,
                            (ct_value - template.standard_curve_intercept) / template.standard_curve_slope,
                        ) * template.dilution_factor
                        line.with_context(skip_component_parent_sync=True).write(
                            {
                                "raw_value": str(calculated),
                                "numeric_value": calculated,
                                "has_numeric_value": True,
                                "text_value": False,
                                "qualitative_value": False,
                                "calculation_state": "done",
                                "calculation_note": False,
                            }
                        )
                except Exception as exc:  # noqa: BLE001
                    line.with_context(skip_component_parent_sync=True).write(
                        {
                            "calculation_state": "error",
                            "calculation_note": str(exc),
                        }
                    )
            rec._sync_legacy_result_from_components()

    def apply_result_components_payload(self, components):
        for rec in self:
            rec._ensure_result_component_lines()
            for item in components or []:
                code = (item.get("code") or item.get("component_code") or "").strip()
                if not code:
                    continue
                line = rec.result_component_ids.filtered(lambda x: x.code == code)[:1]
                if not line:
                    continue
                value = item.get("value")
                if value is None:
                    value = item.get("raw_value")
                if value is None:
                    value = item.get("display_value")
                if value is None:
                    value = item.get("numeric_value")
                if value is None:
                    value = item.get("qualitative_value")
                line.set_value_from_payload(value)
            rec.action_recalculate_result_components()

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        records._ensure_result_component_lines()
        for rec in records.filtered(lambda x: x.result_value):
            rec._sync_components_from_legacy_result(rec.result_value)
            rec.action_recalculate_result_components()
        return records

    def write(self, vals):
        result_value = vals.get("result_value") if "result_value" in vals else None
        result = super().write(vals)
        if "service_id" in vals:
            self._ensure_result_component_lines()
        if result_value not in (None, False) and not self.env.context.get("skip_component_sync"):
            self._sync_components_from_legacy_result(result_value)
            self.action_recalculate_result_components()
        return result

    @api.depends(
        "result_value",
        "service_id.result_type",
        "service_id.auto_binary_enabled",
        "service_id.auto_binary_cutoff",
        "service_id.auto_binary_negative_when_gte",
        "ref_min",
        "ref_max",
        "result_component_ids.qualitative_value",
        "result_component_ids.semantic_role",
        "result_component_ids.display_value",
    )
    def _compute_result_flag(self):
        for rec in self:
            flag = "normal"
            out_of_range = False
            is_critical = False
            binary_interpretation = False
            qualitative = rec._qualitative_component()
            if qualitative and qualitative.qualitative_value in ("positive", "negative"):
                binary_interpretation = qualitative.qualitative_value
            if rec.service_id.result_type == "numeric" and rec.result_value not in (False, ""):
                try:
                    num = float(rec.result_value)
                    if num < rec.ref_min:
                        flag = "low"
                        out_of_range = True
                    elif num > rec.ref_max:
                        flag = "high"
                        out_of_range = True
                    if not binary_interpretation and rec.service_id.auto_binary_enabled:
                        cutoff = rec.service_id.auto_binary_cutoff
                        if rec.service_id.auto_binary_negative_when_gte:
                            binary_interpretation = "negative" if num >= cutoff else "positive"
                        else:
                            binary_interpretation = "positive" if num >= cutoff else "negative"
                    if rec.critical_min not in (False, None) and num < rec.critical_min:
                        is_critical = True
                    if rec.critical_max not in (False, None) and num > rec.critical_max:
                        is_critical = True
                except (TypeError, ValueError):
                    flag = "normal"
                    out_of_range = False
            rec.result_flag = flag
            rec.binary_interpretation = binary_interpretation
            rec.is_out_of_range = out_of_range
            rec.is_critical = is_critical

    @api.constrains("result_value", "service_id")
    def _check_numeric_result(self):
        for rec in self:
            if rec.service_id.result_component_template_ids:
                continue
            if rec.service_id.result_type == "numeric" and rec.result_value not in (False, ""):
                try:
                    float(rec.result_value)
                except ValueError as exc:
                    raise ValidationError(_("Numeric result expected for service %s") % rec.service_id.name) from exc

    def action_mark_done(self):
        for rec in self:
            rec._ensure_result_component_lines()
            rec.action_recalculate_result_components()
            missing = rec.result_component_ids.filtered(lambda x: x.required_for_completion and not x.display_value)
            if missing:
                raise ValidationError(
                    _("Required result components are missing: %s")
                    % ", ".join(missing.mapped("name"))
                )
            rec._sync_legacy_result_from_components()
        return super().action_mark_done()
