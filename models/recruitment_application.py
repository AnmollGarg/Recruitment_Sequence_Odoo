from odoo import models, fields, api

class RecruitmentApplication(models.Model):
    _inherit = 'hr.applicant'

    application_sequence = fields.Char(string='Application Sequence', readonly=True, copy=False, default='New')

    @api.model
    def create(self, vals):
        if vals.get('application_sequence', 'New') == 'New':
            vals['application_sequence'] = self.env['ir.sequence'].next_by_code('recruitment.application') or 'New'
        return super(RecruitmentApplication, self).create(vals)