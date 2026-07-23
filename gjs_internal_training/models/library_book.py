from odoo import models, fields, api


class gjs_library_book(models.Model):
    _name = 'gjs.library.book'
    _description = 'GJS Library Book'

    name = fields.Char(string="Name")
    author = fields.Char(string="Author")
    isbn = fields.Char(String="ISBN")
    description = fields.Text(string="Description")
    stock = fields.Integer(string="Stock")
