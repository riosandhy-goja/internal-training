from odoo import models, fields, api
from datetime import timedelta
from datetime import date

class gjs_library_rental(models.Model):
    _name = 'gjs.library.rental'
    _description = 'GJS Library Rental'

    name = fields.Char(string="Name")
    number_id = fields.Many2one('res.users',string="Member Name")
    book_id = fields.Many2one('gjs.library.book',string="Book")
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
    domain_isbn_stock = fields.Binary(string='ISBN Stock', compute='_get_isbn_stock')


    @api.depends('book_id')
    def _get_isbn_stock(self):
        for rec in self:
            if rec.book_id:

                book = rec.env['gjs.library.book'].search([('stock', '>',0)])
                if book:
                    domain = [('id', 'in', book.ids)]
                else:

                    domain = [('id', '=', False)]
                rec.domain_isbn_stock = domain
            else:
                domain = [('id', '=', False)]
                rec.domain_isbn_stock = domain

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
        stock_book = self.book_id.stock or 0
        self.book_id.stock = stock_book + 1

    @api.onchange('borrow_date')
    def _borrow_date(self):
        print(self)
        due_date = self.borrow_date + timedelta(days=7)
        self.due_date = due_date