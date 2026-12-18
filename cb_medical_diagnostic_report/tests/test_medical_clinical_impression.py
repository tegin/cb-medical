# Copyright 2026 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase


class TestMedicalClinicalImpression(TransactionCase):
    def setUp(self):
        super().setUp()
        self.patient = self.env["medical.patient"].create({"name": "Patient 1"})
        self.specialty = self.env["medical.specialty"].create(
            {"name": "Cardiology", "description": "Cardiology"}
        )

    def test_create_clinical_impressions_report_department(self):
        department = self.env["medical.department"].create(
            {
                "name": "Department 1",
                "user_ids": [(4, self.env.user.id)],
                "diagnostic_report_header": "Report Header 1",
            }
        )
        category = self.env["medical.report.category"].create(
            {"name": "Category 1", "medical_department_id": department.id}
        )
        impression = self.env["medical.clinical.impression"].create(
            {
                "patient_id": self.patient.id,
                "specialty_id": self.specialty.id,
            }
        )
        action = impression.action_create_clinical_impressions_report()
        report = self.env[action.get("res_model")].browse(action.get("res_id"))
        self.assertEqual(report.medical_department_id, department)
        self.assertEqual(report.report_category_id, category)
        self.assertTrue(report.with_department)
        self.assertIn("Report Header 1", report.medical_department_header)

    def test_create_clinical_impressions_report_department_no_header(self):
        department = self.env["medical.department"].create(
            {
                "name": "Department 1",
                "user_ids": [(4, self.env.user.id)],
                "diagnostic_report_header": "Report Header 1",
                "with_department_report_header": False,
            }
        )
        self.env["medical.report.category"].create(
            {"name": "Category 1", "medical_department_id": department.id}
        )
        impression = self.env["medical.clinical.impression"].create(
            {
                "patient_id": self.patient.id,
                "specialty_id": self.specialty.id,
            }
        )
        action = impression.action_create_clinical_impressions_report()
        report = self.env[action.get("res_model")].browse(action.get("res_id"))
        self.assertTrue(report.with_department)
        self.assertFalse(report.medical_department_header)

    def test_create_clinical_impressions_report_no_department(self):
        impression = self.env["medical.clinical.impression"].create(
            {
                "patient_id": self.patient.id,
                "specialty_id": self.specialty.id,
            }
        )
        action = impression.action_create_clinical_impressions_report()
        report = self.env[action.get("res_model")].browse(action.get("res_id"))
        self.assertFalse(report.medical_department_id)
        self.assertFalse(report.report_category_id)

    def test_action_create_external_request(self):
        impression = self.env["medical.clinical.impression"].create(
            {
                "patient_id": self.patient.id,
                "specialty_id": self.specialty.id,
            }
        )
        action = impression.action_create_external_request()
        self.assertEqual(action["res_model"], "medical.patient.create.external.request")
        self.assertEqual(action["target"], "new")
        self.assertEqual(action["context"]["active_id"], self.patient.id)
        self.assertEqual(action["context"]["default_patient_id"], self.patient.id)
        self.assertNotIn("default_encounter_id", action["context"])

    def test_action_create_external_request_encounter(self):
        center = self.env["res.partner"].create(
            {
                "name": "Center 1",
                "is_center": True,
                "encounter_sequence_prefix": "C",
            }
        )
        encounter = self.env["medical.encounter"].create(
            {"patient_id": self.patient.id, "center_id": center.id}
        )
        impression = self.env["medical.clinical.impression"].create(
            {
                "patient_id": self.patient.id,
                "encounter_id": encounter.id,
                "specialty_id": self.specialty.id,
            }
        )
        action = impression.action_create_external_request()
        self.assertEqual(action["context"]["default_encounter_id"], encounter.id)
        defaults = (
            self.env[action["res_model"]]
            .with_context(**action["context"])
            .default_get(["encounter_id"])
        )
        self.assertEqual(defaults["encounter_id"], encounter.id)
