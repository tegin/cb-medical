# Copyright 2026 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class MedicalClinicalImpression(models.Model):
    _inherit = "medical.clinical.impression"

    def _get_diagnostic_report_vals(self, patient):
        vals = super()._get_diagnostic_report_vals(patient)
        department = self.env["medical.department"].search(
            [("user_ids", "=", self.env.user.id)], limit=1
        )
        category = department.report_category_ids[:1]
        if category:
            vals["report_category_id"] = category.id
            vals["with_department"] = True
            vals["medical_department_header"] = (
                department.diagnostic_report_header
                if department.with_department_report_header
                else False
            )
        return vals

    def action_create_external_request(self):
        self.ensure_one()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "medical_procedure_external."
            "medical_patient_create_procedure_external_act_window"
        )
        context = {
            "active_id": self.patient_id.id,
            "active_ids": self.patient_id.ids,
            "active_model": "medical.patient",
            "default_patient_id": self.patient_id.id,
        }
        if self.encounter_id:
            context["default_encounter_id"] = self.encounter_id.id
        action["context"] = context
        return action
