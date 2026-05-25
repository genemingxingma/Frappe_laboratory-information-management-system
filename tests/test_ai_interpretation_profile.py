from odoo.tests.common import TransactionCase


class TestAIInterpretationProfile(TransactionCase):
    def test_service_specific_ai_profile_controls_prompt_and_redaction(self):
        patient = self.env["lab.patient"].create({"name": "Alice Sensitive", "identifier": "AI-PAT-001"})
        client = self.env["res.partner"].create({"name": "AI Profile Clinic", "is_company": True})
        service = self.env["lab.service"].create({"name": "AI PCR Marker", "code": "AI-PCR-MARKER"})
        template = self.env["lab.report.template"].create(
            {
                "name": "AI Profile Test Template",
                "code": "ai_profile_test",
                "title": "AI Profile Test",
            }
        )
        profile = self.env["lab.ai.interpretation.profile"].create(
            {
                "name": "PCR Structured AI Profile",
                "code": "PCR_STRUCTURED_AI",
                "state": "approved",
                "output_mode": "json_schema",
                "redact_patient_identifiers": True,
                "system_prompt": "System profile prompt.",
                "user_prompt_template": "Patient={patient_name}\nResults:\n{analysis_lines}",
                "service_ids": [(6, 0, [service.id])],
            }
        )
        sample = self.env["lab.sample"].create(
            {
                "patient_id": patient.id,
                "client_id": client.id,
                "report_template_id": template.id,
                "state": "verified",
            }
        )
        self.env["lab.sample.analysis"].create(
            {
                "sample_id": sample.id,
                "service_id": service.id,
                "state": "verified",
                "result_value": "positive",
            }
        )

        self.assertEqual(sample._get_ai_profile(), profile)
        prompt, output_language = sample._build_ai_prompt()

        self.assertEqual(output_language, "English")
        self.assertIn("Return only valid JSON", prompt)
        self.assertIn("AI PCR Marker", prompt)
        self.assertNotIn("Alice Sensitive", prompt)
        selected_profile, system_prompt, temperature = sample._get_ai_system_prompt_temperature()
        self.assertEqual(selected_profile, profile)
        self.assertEqual(system_prompt, "System profile prompt.")
        self.assertEqual(temperature, 0.2)
