# from odoo import http


# class GjsInternalTraining(http.Controller):
#     @http.route('/gjs_internal_training/gjs_internal_training', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gjs_internal_training/gjs_internal_training/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gjs_internal_training.listing', {
#             'root': '/gjs_internal_training/gjs_internal_training',
#             'objects': http.request.env['gjs_internal_training.gjs_internal_training'].search([]),
#         })

#     @http.route('/gjs_internal_training/gjs_internal_training/objects/<model("gjs_internal_training.gjs_internal_training"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gjs_internal_training.object', {
#             'object': obj
#         })

