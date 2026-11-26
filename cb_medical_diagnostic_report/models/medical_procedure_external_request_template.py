# Copyright 2026 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class MedicalProcedureExternalRequestTemplate(models.Model):
    _inherit = "medical.procedure.external.request.template"

    report_category_id = fields.Many2one("medical.report.category")
    medical_department_id = fields.Many2one(
        "medical.department",
        related="report_category_id.medical_department_id",
        store=True,
    )
