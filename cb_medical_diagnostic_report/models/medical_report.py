# Copyright 2026 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class MedicalReport(models.Model):
    _inherit = "medical.report"

    medical_department_id = fields.Many2one("medical.department")
