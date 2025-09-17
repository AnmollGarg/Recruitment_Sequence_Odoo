from odoo import models, fields, api

class RecruitmentPosition(models.Model):
    _inherit = 'hr.job'

    position_sequence = fields.Char(string='Application Sequence', readonly=True, copy=False, default='New')

    @api.model
    def create(self, vals):
        if vals.get('position_sequence', 'New') == 'New':
            vals['position_sequence'] = self.env['ir.sequence'].next_by_code('recruitment.position') or 'New'
        return super(RecruitmentPosition, self).create(vals)