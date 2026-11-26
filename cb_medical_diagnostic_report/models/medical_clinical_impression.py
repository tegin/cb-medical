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
