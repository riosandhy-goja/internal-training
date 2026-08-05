from odoo import models, fields, api


class gjs_internal_training_config(models.Model):
    _name = 'gjs.library.config'
    _description = 'GJS Library Config'

    name = fields.Char()
    value = fields.Float()
    description = fields.Text()
    state_active = fields.Boolean(default=False)

    @api.model
    def web_search_read(self, domain, specification, offset=0, limit=None, order=None, count_limit=None):
        config = self.env['gjs.library.config'].search([('name', '=', 'Penalty')])
        if config.id is False:
            config.create({
                'name': 'Penalty',
                'value':1000,
                'description':'Penalty for Rent Book more then Due Date',
                'state_active':True,
            })

        return super().web_search_read(domain, specification, offset=offset, limit=limit, order=order,
                                       count_limit=count_limit)
