# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class ditefacts(models.Model):
#     _name = 'ditefacts.ditefacts'
#     _description = 'ditefacts.ditefacts'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100
from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'   # تضيف على الموديل الأصلي

    # هنا تعريف الفيلد الجديد
    lowcalories = fields.Integer(string="lowcalories")
    servingsize = fields.Float(string="servingsize")
    lastupdate = fields.Date("last update")
    dietitem = fields.Boolean(string="dietitem")

"""class UserTemplate(models.Model):
    _inherit = 'user.template'
    name = fields.Char(string="name")
    meal_date = fields.Datetime("meal date")
    user_id = fields.Many2one("res.users", string="meal user")
    notes = fields.Text(" Meal notes")"""



