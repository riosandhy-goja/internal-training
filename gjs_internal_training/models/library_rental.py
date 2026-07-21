from odoo import models, fields, api


class gjs_library_rental(models.Model):
    _name = 'gjs.library.rental'
    _description = 'GJS Library Rental'

    name = fields.Char(string="Name")
    number_id = fields.Many2one('res.partner',string="Number ID")
    book_id = fields.Many2one('gjs.library.book',string="ISBN")
    borrow_date = fields.Date(string="Borrow Date")
    due_date = fields.Date(string="Due Date")
    return_date = fields.Date(string="Return Date")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('borrowed', 'Borrowed'),
        ('returned', 'Returned'),
        ('overdue', 'Overdue'),
    ],tracking=True, string='State')

