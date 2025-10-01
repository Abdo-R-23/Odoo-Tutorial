#my code here
from openerp import models, fields .api
class Dietfacts_product_template(models.Model):
    _name = 'product.template'
    _inherit = 'product.template'

    lowcalories = fields.Integer("lowcalories")
    servingsize = fields.Float("servingsize")
    lastupdate = fields.Date("last update")
    dietitem = fields.Boolean("dietitem")
    nutrient_ids = fields.One2many('product.template.nutrient', 'product_id', u"nutrients")

class Dietfacts_res_users_meal(models.Model):
    _name = 'res.users.meal'
    name = fields.Char("meal name")
    meal_date = fields.Datetime("meal date")
    user_id = fields.Many2one("res.users", string="meal user")
    notes = fields.Text(" Meal notes")
    item_id = fields.One2many('res.users.mealitem' , 'meal_id')
    @api.one
    @api.depends('item_ids', 'item_ids.servings')
    def _calccalories(self):
       currentcalories = 0
       for mealitem in self.item_id:
           currentcalories = currentcalories +(mealitem.calories * mealitem.servings)
       self.totalcalories = currentcalories

    totalcalories = fields.Integer(string="total Meal calories" , store=True , compute='_calccalories')

class Ditefacts_res_users_mealitems(models.Model):
    _name = 'res.users.mealitem'
    meal_id = fields.Many2one("res.users.meal")
    item_id = fields.Many2one("product.template", string="meal item")
    servings = fields.Float("servings")
    notes = fields.Text(" Meal Item Notes")
    calories = fields.Integer(related  = 'item_id.calories' ,string ='calories per serving' ,store = True, readonly=True)

class Dietfacts_product_nutrient(models.Model):
    _name = 'product.nutrient'
    name = fields.char("nutrient name")
    Uom_id = fields.Many2one("product.Uom" , "Unite of measure")
    description = fields.Text("nutrient description")

class Ditefacts_product_template_nutrient(models.Model):
    _name = 'product.template.nutrient'
    nutrient_id = fields.Many2one("product.nutrient" , string="nutrient name")
    product_id = fields.Many2one("product.template" , string="Diet Item")
    value = fields.Float("nutrient value")
    dailypercentage = fields.Float("daily percentage")
    unitofmeasure = fields.char(related = 'nutrient_id.uom_id.name' , string= 'unitofmeasure' , store = True, readonly=True)



"""class Newmodel(models.Model):
    _name = 'newmod'
    _inherit = 'newmod'   """