from odoo import models, fields, api


class gjs_internal_training(models.Model):
    _name = 'gjs_internal_training.gjs_internal_training'
    _description = 'gjs_internal_training.gjs_internal_training'

    name = fields.Char()
    value = fields.Integer()
    value2 = fields.Float(compute="_value_pc", store=True)
    description = fields.Text()

    @api.depends('value')
    def _value_pc(self):
        for record in self:
            record.value2 = float(record.value) / 100

