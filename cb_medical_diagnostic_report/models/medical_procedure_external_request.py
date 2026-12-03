# Copyright 2026 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class MedicalProcedureExternalRequest(models.Model):
    _inherit = "medical.procedure.external.request"

    medical_department_id = fields.Many2one(
        "medical.department", compute="_compute_medical_department_id", store=True
    )

    @api.depends("template_ids.medical_department_id")
    def _compute_medical_department_id(self):
        for rec in self:
            rec.medical_department_id = rec.template_ids[:1].medical_department_id
