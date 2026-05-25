from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LabReleaseBlocker(models.Model):
    _name = "lab.release.blocker"
    _description = "Laboratory Release Gate Blocker"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "blocking desc, severity desc, detected_at desc, id desc"

    name = fields.Char(required=True, tracking=True)
    sample_id = fields.Many2one("lab.sample", required=True, ondelete="cascade", index=True)
    request_id = fields.Many2one(related="sample_id.request_id", store=True, readonly=True)
    patient_id = fields.Many2one(related="sample_id.patient_id", store=True, readonly=True)
    client_id = fields.Many2one(related="sample_id.client_id", store=True, readonly=True)
    company_id = fields.Many2one(related="sample_id.company_id", store=True, readonly=True)
    analysis_id = fields.Many2one("lab.sample.analysis", string="Analysis", ondelete="set null", index=True)
    service_id = fields.Many2one("lab.service", string="Service", ondelete="set null", index=True)
    code = fields.Char(required=True, index=True)
    category = fields.Selection(
        [
            ("workflow", "Workflow"),
            ("review", "Review"),
            ("personnel", "Personnel Authorization"),
            ("reagent", "Reagent / Kit"),
            ("qc", "Quality Control"),
            ("validation", "Method Validation"),
            ("nonconformance", "Nonconformance / CAPA"),
            ("change", "Change Control"),
            ("ai", "AI Review"),
            ("other", "Other"),
        ],
        required=True,
        default="other",
        index=True,
        tracking=True,
    )
    severity = fields.Selection(
        [
            ("info", "Info"),
            ("warning", "Warning"),
            ("blocking", "Blocking"),
            ("critical", "Critical"),
        ],
        required=True,
        default="blocking",
        index=True,
        tracking=True,
    )
    blocking = fields.Boolean(default=True, tracking=True)
    state = fields.Selection(
        [
            ("open", "Open"),
            ("resolved", "Resolved"),
            ("waived", "Waived"),
        ],
        default="open",
        required=True,
        index=True,
        tracking=True,
    )
    message = fields.Text(required=True)
    recommendation = fields.Text()
    responsible_user_id = fields.Many2one("res.users", string="Responsible User", tracking=True)
    detected_at = fields.Datetime(default=fields.Datetime.now, required=True, index=True)
    resolved_at = fields.Datetime(readonly=True)
    resolved_by_id = fields.Many2one("res.users", readonly=True)
    waiver_reason = fields.Text()
    source_model = fields.Char(readonly=True)
    source_res_id = fields.Integer(readonly=True)

    _sql_constraints = [
        (
            "lab_release_blocker_sample_code_source_uniq",
            "unique(sample_id, code, source_model, source_res_id, state)",
            "The same release blocker is already open for this sample and source.",
        ),
    ]

    def action_resolve(self):
        self.write({"state": "resolved", "resolved_at": fields.Datetime.now(), "resolved_by_id": self.env.user.id})

    def action_waive(self):
        for rec in self:
            if rec.blocking and not (rec.waiver_reason or "").strip():
                raise UserError(_("Waiver reason is required for blocking release gate items."))
        self.write({"state": "waived", "resolved_at": fields.Datetime.now(), "resolved_by_id": self.env.user.id})

    def action_reopen(self):
        self.write({"state": "open", "resolved_at": False, "resolved_by_id": False})

    def action_open_source(self):
        self.ensure_one()
        model = self.source_model or (self.analysis_id._name if self.analysis_id else self.sample_id._name)
        res_id = self.source_res_id or self.analysis_id.id or self.sample_id.id
        return {
            "type": "ir.actions.act_window",
            "name": _("Release Gate Source"),
            "res_model": model,
            "res_id": res_id,
            "view_mode": "form",
            "target": "current",
        }


class LabSample(models.Model):
    _inherit = "lab.sample"

    release_blocker_ids = fields.One2many(
        "lab.release.blocker",
        "sample_id",
        string="Release Gate Blockers",
        readonly=True,
    )
    open_release_blocker_count = fields.Integer(compute="_compute_release_gate_status", store=True)
    blocking_release_blocker_count = fields.Integer(compute="_compute_release_gate_status", store=True)
    release_gate_ready = fields.Boolean(compute="_compute_release_gate_status", string="Release Gate Ready", store=True)
    release_gate_summary = fields.Char(compute="_compute_release_gate_status")
    release_gate_last_checked_at = fields.Datetime(readonly=True)

    @api.depends("release_blocker_ids.state", "release_blocker_ids.blocking")
    def _compute_release_gate_status(self):
        for rec in self:
            open_items = rec.release_blocker_ids.filtered(lambda x: x.state == "open")
            blocking_items = open_items.filtered("blocking")
            rec.open_release_blocker_count = len(open_items)
            rec.blocking_release_blocker_count = len(blocking_items)
            rec.release_gate_ready = not blocking_items
            rec.release_gate_summary = (
                _("%(blocking)s blocking / %(open)s open release gate item(s).")
                % {"blocking": len(blocking_items), "open": len(open_items)}
                if open_items
                else _("No open release gate blockers.")
            )

    def _release_gate_enabled(self):
        value = (
            self.env["ir.config_parameter"]
            .sudo()
            .get_param("laboratory_management.iso15189_release_gate_enabled")
            or "0"
        ).strip()
        return value not in ("0", "false", "False")

    def _release_blocker_vals(
        self,
        *,
        code,
        category,
        message,
        severity="blocking",
        blocking=True,
        analysis=None,
        service=None,
        recommendation=None,
        responsible_user=None,
        source=None,
    ):
        self.ensure_one()
        source = source or analysis or self
        service = service or (analysis.service_id if analysis else False)
        return {
            "name": code.replace("_", " ").title(),
            "sample_id": self.id,
            "analysis_id": analysis.id if analysis else False,
            "service_id": service.id if service else False,
            "code": code,
            "category": category,
            "severity": severity,
            "blocking": blocking,
            "message": message,
            "recommendation": recommendation or False,
            "responsible_user_id": responsible_user.id if responsible_user else False,
            "source_model": source._name if source else self._name,
            "source_res_id": source.id if source else self.id,
        }

    def _collect_release_gate_blockers(self, include_review=True):
        self.ensure_one()
        blockers = []
        active_analyses = self.analysis_ids.filtered(lambda x: x.state != "rejected")

        if include_review and self.review_required_for_release and not self.review_release_ready:
            blockers.append(
                self._release_blocker_vals(
                    code="dual_review_not_ready",
                    category="review",
                    severity="blocking",
                    message=self.review_block_reason or _("Dual review is not complete."),
                    recommendation=_("Complete technical and medical review before report release."),
                    responsible_user=self.technical_reviewer_id or self.medical_reviewer_id,
                    source=self,
                )
            )

        if not self._release_gate_enabled():
            return blockers

        if not active_analyses:
            blockers.append(
                self._release_blocker_vals(
                    code="no_active_analyses",
                    category="workflow",
                    severity="critical",
                    message=_("No active analyses found for release."),
                    recommendation=_("Add or restore analysis records before report release."),
                    source=self,
                )
            )
            return blockers

        if self.state != "verified":
            blockers.append(
                self._release_blocker_vals(
                    code="sample_not_verified",
                    category="workflow",
                    message=_("Sample is not in verified state."),
                    recommendation=_("Complete sample verification before report release."),
                    source=self,
                )
            )

        unverified = active_analyses.filtered(lambda x: x.state != "verified")
        for analysis in unverified:
            blockers.append(
                self._release_blocker_vals(
                    code="analysis_not_verified",
                    category="workflow",
                    message=_("Analysis %(service)s is not verified.") % {"service": analysis.service_id.name},
                    recommendation=_("Verify the analysis result or reject it before releasing the report."),
                    analysis=analysis,
                )
            )

        for analysis in active_analyses.filtered(lambda x: not x.analyst_id):
            blockers.append(
                self._release_blocker_vals(
                    code="analyst_missing",
                    category="personnel",
                    message=_("Analyst assignment is missing for service %(service)s.")
                    % {"service": analysis.service_id.name},
                    recommendation=_("Assign the responsible analyst before release."),
                    analysis=analysis,
                )
            )

        if self._iso_personnel_authorization_enabled():
            for analysis in active_analyses.filtered(lambda x: x.analyst_id):
                authorized = self.env["lab.service.authorization"].search_count(
                    [
                        ("user_id", "=", analysis.analyst_id.id),
                        ("service_id", "=", analysis.service_id.id),
                        ("role", "=", "analyst"),
                        ("is_currently_authorized", "=", True),
                    ]
                )
                if not authorized:
                    blockers.append(
                        self._release_blocker_vals(
                            code="analyst_not_authorized",
                            category="personnel",
                            message=_("No active analyst authorization for %(user)s on service %(service)s.")
                            % {"user": analysis.analyst_id.name, "service": analysis.service_id.name},
                            recommendation=_("Update personnel authorization or assign an authorized analyst."),
                            analysis=analysis,
                            responsible_user=analysis.analyst_id,
                        )
                    )

            if self.technical_review_state == "approved" and self.technical_reviewer_id:
                conflict = active_analyses.filtered(lambda x: x.analyst_id.id == self.technical_reviewer_id.id)
                if conflict:
                    blockers.append(
                        self._release_blocker_vals(
                            code="technical_reviewer_analyst_conflict",
                            category="personnel",
                            message=_("Technical reviewer %(user)s also performed analysis on one or more released services.")
                            % {"user": self.technical_reviewer_id.name},
                            recommendation=_("Use a different authorized technical reviewer."),
                            responsible_user=self.technical_reviewer_id,
                            source=self,
                        )
                    )
            if self.medical_review_state == "approved" and self.medical_reviewer_id:
                conflict = active_analyses.filtered(lambda x: x.analyst_id.id == self.medical_reviewer_id.id)
                if conflict:
                    blockers.append(
                        self._release_blocker_vals(
                            code="medical_reviewer_analyst_conflict",
                            category="personnel",
                            message=_("Medical reviewer %(user)s also performed analysis on one or more released services.")
                            % {"user": self.medical_reviewer_id.name},
                            recommendation=_("Use a different authorized medical reviewer."),
                            responsible_user=self.medical_reviewer_id,
                            source=self,
                        )
                    )

            services = active_analyses.mapped("service_id")
            if self.technical_review_state == "approved" and self.technical_reviewer_id:
                for service in self._find_missing_service_authorizations(
                    user=self.technical_reviewer_id,
                    services=services,
                    role="technical_reviewer",
                ):
                    blockers.append(
                        self._release_blocker_vals(
                            code="technical_reviewer_not_authorized",
                            category="personnel",
                            message=_("No active technical reviewer authorization for %(user)s on service %(service)s.")
                            % {"user": self.technical_reviewer_id.name, "service": service.name},
                            recommendation=_("Update reviewer authorization before release."),
                            service=service,
                            responsible_user=self.technical_reviewer_id,
                            source=service,
                        )
                    )
            if self.medical_review_state == "approved" and self.medical_reviewer_id:
                for service in self._find_missing_service_authorizations(
                    user=self.medical_reviewer_id,
                    services=services,
                    role="medical_reviewer",
                ):
                    blockers.append(
                        self._release_blocker_vals(
                            code="medical_reviewer_not_authorized",
                            category="personnel",
                            message=_("No active medical reviewer authorization for %(user)s on service %(service)s.")
                            % {"user": self.medical_reviewer_id.name, "service": service.name},
                            recommendation=_("Update medical reviewer authorization before release."),
                            service=service,
                            responsible_user=self.medical_reviewer_id,
                            source=service,
                        )
                    )

        for analysis in active_analyses.filtered(lambda x: x.service_id.require_reagent_lot and not x.reagent_lot_id):
            blockers.append(
                self._release_blocker_vals(
                    code="reagent_lot_missing",
                    category="reagent",
                    message=_("Required reagent lot is missing for service %(service)s.")
                    % {"service": analysis.service_id.name},
                    recommendation=_("Select the reagent or assay kit lot used for this analysis."),
                    analysis=analysis,
                )
            )

        for analysis in active_analyses.filtered(lambda x: x.reagent_lot_id and x.reagent_lot_id.is_expired):
            blockers.append(
                self._release_blocker_vals(
                    code="reagent_lot_expired",
                    category="reagent",
                    severity="critical",
                    message=_("Expired reagent lot %(lot)s detected for service %(service)s.")
                    % {"lot": analysis.reagent_lot_id.display_name, "service": analysis.service_id.name},
                    recommendation=_("Investigate reagent validity and repeat testing if required."),
                    analysis=analysis,
                    source=analysis.reagent_lot_id,
                )
            )

        for service in active_analyses.filtered(lambda x: x.service_id.require_qc).mapped("service_id"):
            qc = self.env["lab.qc.run"].search(
                [("service_id", "=", service.id)],
                order="run_date desc, id desc",
                limit=1,
            )
            if not qc:
                blockers.append(
                    self._release_blocker_vals(
                        code="qc_missing",
                        category="qc",
                        message=_("QC required but no QC run found for service %(service)s.")
                        % {"service": service.name},
                        recommendation=_("Run and approve QC before releasing patient results."),
                        service=service,
                        source=service,
                    )
                )
                continue
            if qc.status != "pass":
                blockers.append(
                    self._release_blocker_vals(
                        code="qc_not_passed",
                        category="qc",
                        severity="critical" if qc.status == "reject" else "blocking",
                        message=_("Latest QC for service %(service)s is not pass (status: %(status)s).")
                        % {"service": service.name, "status": qc.status},
                        recommendation=_("Investigate QC failure and complete corrective action before release."),
                        service=service,
                        source=qc,
                    )
                )

        for analysis in active_analyses.filtered(lambda x: x.needs_manual_review):
            blockers.append(
                self._release_blocker_vals(
                    code="manual_review_pending",
                    category="review",
                    message=_("Manual review is still required for service %(service)s.")
                    % {"service": analysis.service_id.name},
                    recommendation=analysis.manual_review_recommendation or _("Complete manual result review."),
                    analysis=analysis,
                    responsible_user=analysis.review_assigned_user_id,
                )
            )

        required_services = active_analyses.mapped("service_id").filtered(lambda s: s.require_method_validation)
        if required_services:
            validations = self.env["lab.method.validation"].search(
                [
                    ("service_id", "in", required_services.ids),
                    ("is_active_for_release", "=", True),
                ]
            )
            validated_service_ids = set(validations.mapped("service_id").ids)
            for service in required_services.filtered(lambda s: s.id not in validated_service_ids):
                blockers.append(
                    self._release_blocker_vals(
                        code="method_validation_missing",
                        category="validation",
                        message=_("No active approved method validation found for service %(service)s.")
                        % {"service": service.name},
                        recommendation=_("Approve method validation or disable the validation requirement intentionally."),
                        service=service,
                        source=service,
                    )
                )
            for validation in validations.filtered(lambda v: v.next_review_date and v.next_review_date < fields.Date.today()):
                blockers.append(
                    self._release_blocker_vals(
                        code="method_validation_overdue",
                        category="validation",
                        message=_("Method validation %(validation)s for service %(service)s is overdue for review.")
                        % {"validation": validation.name, "service": validation.service_id.name},
                        recommendation=_("Complete method validation review before release."),
                        service=validation.service_id,
                        source=validation,
                    )
                )

        open_ncrs = self.env["lab.nonconformance"].search(
            [
                ("sample_id", "=", self.id),
                ("state", "not in", ("closed", "cancel")),
            ]
        )
        for ncr in open_ncrs:
            blockers.append(
                self._release_blocker_vals(
                    code="open_nonconformance",
                    category="nonconformance",
                    severity="critical" if ncr.severity in ("critical", "major") else "blocking",
                    message=_("Open nonconformance exists: %(name)s.") % {"name": ncr.display_name},
                    recommendation=_("Close or formally waive the nonconformance before report release."),
                    source=ncr,
                    responsible_user=ncr.owner_id,
                )
            )

        active_changes = self.env["lab.change.control"]._find_active_release_blocking_changes(
            company=self.company_id,
            services=active_analyses.mapped("service_id"),
            report_template=self.report_template_id,
        )
        for change in active_changes:
            blockers.append(
                self._release_blocker_vals(
                    code="active_release_blocking_change",
                    category="change",
                    message=_("Release is blocked by active change control %(change)s.")
                    % {"change": change.display_name},
                    recommendation=_("Complete or waive the change-control release hold."),
                    source=change,
                    responsible_user=change.owner_id if "owner_id" in change._fields else False,
                )
            )
        return blockers

    def _get_iso15189_release_blockers(self):
        self.ensure_one()
        if not self._release_gate_enabled():
            return []
        return [
            item["message"]
            for item in self._collect_release_gate_blockers(include_review=False)
            if item.get("blocking")
        ]

    def action_refresh_release_blockers(self):
        blocker_obj = self.env["lab.release.blocker"].sudo()
        now = fields.Datetime.now()
        for rec in self:
            current_vals = rec._collect_release_gate_blockers(include_review=True)
            current_keys = {
                (
                    vals["code"],
                    vals.get("source_model") or rec._name,
                    vals.get("source_res_id") or rec.id,
                )
                for vals in current_vals
            }
            open_existing = blocker_obj.search([("sample_id", "=", rec.id), ("state", "=", "open")])
            for existing in open_existing:
                key = (existing.code, existing.source_model or rec._name, existing.source_res_id or rec.id)
                if key not in current_keys:
                    existing.write({"state": "resolved", "resolved_at": now, "resolved_by_id": self.env.user.id})

            existing_keys = {
                (existing.code, existing.source_model or rec._name, existing.source_res_id or rec.id)
                for existing in blocker_obj.search([("sample_id", "=", rec.id), ("state", "=", "open")])
            }
            create_vals = []
            for vals in current_vals:
                key = (vals["code"], vals.get("source_model") or rec._name, vals.get("source_res_id") or rec.id)
                if key in existing_keys:
                    blocker = blocker_obj.search(
                        [
                            ("sample_id", "=", rec.id),
                            ("state", "=", "open"),
                            ("code", "=", key[0]),
                            ("source_model", "=", key[1]),
                            ("source_res_id", "=", key[2]),
                        ],
                        limit=1,
                    )
                    if blocker:
                        blocker.write(
                            {
                                "message": vals["message"],
                                "recommendation": vals.get("recommendation") or False,
                                "severity": vals["severity"],
                                "blocking": vals["blocking"],
                                "responsible_user_id": vals.get("responsible_user_id") or False,
                            }
                        )
                    continue
                create_vals.append(vals)
            if create_vals:
                blocker_obj.create(create_vals)
            rec.release_gate_last_checked_at = now
        return True

    def action_view_release_blockers(self):
        self.ensure_one()
        action = self.env.ref("laboratory_management.action_lab_release_blocker").sudo().read()[0]
        action["domain"] = [("sample_id", "=", self.id)]
        action["context"] = {
            "default_sample_id": self.id,
            "search_default_open": 1,
        }
        return action

    def action_release_report(self):
        self.action_refresh_release_blockers()
        for rec in self:
            blocking = rec.release_blocker_ids.filtered(lambda x: x.state == "open" and x.blocking)
            if blocking:
                raise UserError(
                    _("Release gate blocked:\n- %s")
                    % "\n- ".join(blocking.mapped("message"))
                )
        return super().action_release_report()
