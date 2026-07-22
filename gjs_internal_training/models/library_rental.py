from odoo import models, fields, api
from datetime import timedelta
from datetime import date

class gjs_library_rental(models.Model):
    _name = 'gjs.library.rental'
    _description = 'GJS Library Rental'

    name = fields.Char(string="Name")
    number_id = fields.Many2one('res.partner',string="Number ID")
    book_id = fields.Many2one('gjs.library.book',string="ISBN")
    borrow_date = fields.Date(string="Borrow Date", default=fields.Date.today)
    due_date = fields.Date(string="Due Date")
    return_date = fields.Date(string="Return Date",readonly=1)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('borrowed', 'Borrowed'),
        ('returned', 'Returned'),
        ('overdue', 'Overdue'),
    ],tracking=True, string='State')
    penalty = fields.Float(string='Total Cost Penalty', readonly=1)

    def rental_return(self):
        today = date.today()
        if self.due_date < today:
            diff = today - self.due_date
            get_penalty = self.env['gjs.library.config'].search([('name','=','Penalty')])
            self.penalty = get_penalty.value * diff.days
            self.state = 'returned'
        else:
            self.state = 'returned'
        self.return_date = today

    @api.onchange('borrow_date')
    def _borrow_date(self):
        print(self)
        due_date = self.borrow_date + timedelta(days=7)
        self.due_date = due_date