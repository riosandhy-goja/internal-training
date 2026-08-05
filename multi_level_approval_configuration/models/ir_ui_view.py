# # -*- coding: utf-8 -*-
# ##############################################################################
# #
# #    Copyright Domiup (<http://domiup.com>).
# #
# ##############################################################################
# import json
# from lxml import etree
# from odoo import api, fields, models, tools, _
#
#
# class View(models.Model):
#     _inherit = 'ir.ui.view'
#
#     @api.model
#     def set_modified_invisible(self, ele, invi_dm):
#         if ele.get("modifiers"):
#             modifiers = json.loads(ele.get("modifiers"))
#         else:
#             modifiers = {}
#         if modifiers.get('invisible') and isinstance(
#                 modifiers['invisible'], bool):
#             return
#         if modifiers.get('invisible') and isinstance(
#                 modifiers['invisible'], (list, tuple)):
#             modifiers['invisible'] = ['|', '&'] + invi_dm + modifiers['invisible']
#         else:
#             modifiers['invisible'] = invi_dm
#         ele.set("modifiers", json.dumps(modifiers))
#
#     @api.model
#     def postprocess_and_fields(self, node, model=None, validate=False):
#         '''
#         1. check if the view loads x_need_approval and x_review_result
#         2. check if the approval type is working
#         3. add/update the 'modifiers': invisible for the button
#         '''
#         arch, fs = super(View, self).postprocess_and_fields(
#             node, model, validate)
#         if node.tag not in ('kanban', 'list', 'form'):
#             return arch, fs
#         if not fs.get('x_need_approval') or not fs.get('x_review_result'):
#             return arch, fs
#
#         # Find the approval type
#         approval_types = self.env['multi.approval.type']._get_types(model)
#         if not approval_types or all(
#                 not x.hide_button for x in approval_types):
#             return arch, fs
#
#         doc = etree.XML(arch)
#
#         invi_dm = [('x_need_approval', '=', True),
#                    ('x_review_result', 'in', ('refused', False))]
#
#         for btn in doc.xpath("//button"):
#             if btn.get('approval_btn'):
#                 continue
#             self.set_modified_invisible(btn, invi_dm)
#
#         arch = etree.tostring(doc, encoding='unicode')
#         return arch, fs

# -*- coding: utf-8 -*-
##############################################################################
#
#    Copyright Domiup (<http://domiup.com>).
#
##############################################################################

from lxml import etree

from odoo import api, models


class View(models.Model):
    _inherit = "ir.ui.view"

    @api.model
    def _append_invisible(self, expr1, expr2):
        """Combine existing invisible expression with new one."""
        if not expr1:
            return expr2
        return f"({expr1}) or ({expr2})"

    @api.model
    def _get_view(self, view_id=None, view_type="form", **options):
        arch, view = super()._get_view(
            view_id=view_id,
            view_type=view_type,
            **options
        )

        if view_type not in ("form", "list", "kanban"):
            return arch, view

        model = options.get("model") or getattr(view, "model", False)
        if not model:
            return arch, view

        approval_types = self.env["multi.approval.type"]._get_types(model)
        if not approval_types or all(not t.hide_button for t in approval_types):
            return arch, view

        field_names = {
            field.get("name")
            for field in arch.xpath("//field[@name]")
        }

        if (
            "x_need_approval" not in field_names
            or "x_review_result" not in field_names
        ):
            return arch, view

        invisible_expr = (
            "x_need_approval and "
            "(x_review_result == False or x_review_result == 'refused')"
        )

        for button in arch.xpath("//button"):
            if button.get("approval_btn"):
                continue

            current = button.get("invisible")
            button.set(
                "invisible",
                self._append_invisible(current, invisible_expr),
            )

        return arch, view
