from odoo.tests.common import TransactionCase


class TestReleaseGateEngine(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["ir.config_parameter"].sudo().set_param("laboratory_management.require_dual_review", "0")
        cls.env["ir.config_parameter"].sudo().set_param("laboratory_management.iso15189_release_gate_enabled", "1")
        cls.patient = cls.env["lab.patient"].create({"name": "Release Gate Patient"})
        cls.service = cls.env["lab.service"].create({"name": "Release Gate Service", "code": "REL-GATE-SVC"})
        base_group = cls.env.ref("base.group_user")
        cls.analyst = cls.env["res.users"].create(
            {
                "name": "Release Gate Analyst",
                "login": "release_gate_analyst",
                "email": "release.gate.analyst@example.com",
                "group_ids": [(6, 0, [base_group.id])],
            }
        )

    def test_refresh_release_gate_creates_and_resolves_blockers(self):
        sample = self.env["lab.sample"].create({"patient_id": self.patient.id, "state": "verified"})
        analysis = self.env["lab.sample.analysis"].create(
            {
                "sample_id": sample.id,
                "service_id": self.service.id,
                "state": "done",
                "result_value": "12.3",
            }
        )

        sample.action_refresh_release_blockers()
        open_codes = set(sample.release_blocker_ids.filtered(lambda x: x.state == "open").mapped("code"))
        self.assertIn("analysis_not_verified", open_codes)
        self.assertIn("analyst_missing", open_codes)
        self.assertFalse(sample.release_gate_ready)

        analysis.write({"state": "verified", "analyst_id": self.analyst.id})
        sample.action_refresh_release_blockers()
        self.assertFalse(sample.release_blocker_ids.filtered(lambda x: x.state == "open" and x.blocking))
        self.assertTrue(sample.release_gate_ready)

    def test_iso_blocker_messages_use_release_gate_engine(self):
        sample = self.env["lab.sample"].create({"patient_id": self.patient.id, "state": "verified"})
        self.env["lab.sample.analysis"].create(
            {
                "sample_id": sample.id,
                "service_id": self.service.id,
                "state": "done",
                "result_value": "12.3",
            }
        )

        messages = sample._get_iso15189_release_blockers()
        self.assertTrue(any("not verified" in message for message in messages))
