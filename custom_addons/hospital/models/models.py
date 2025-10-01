# -*- coding: utf-8 -*-

from odoo import models, fields, api


class hospital(models.Model):
    #اي موديل بيتعمل لازم يورث من كلاس الاب الي هو models.Model
     _name = 'hospital.hospital'
     _description = 'hospital.hospital'


class Doctor(models.Model):
     _name = 'hospital.doctor'
     _description = 'all doctors'

#     _order = 'salary desc'
#     _rec_name = 'name'
#     _table = "hospital.doctor"
#     _log_access = False
#     _auto = False
#     _inherit = " class name for inheritance"






     name = fields.Char(string='Doctor Name' , required=True)
     age =fields.Integer(string='Doctor Age')
     description = fields.Text(string='Doctor Description')
     salary = fields.Float(string='Doctor Salary')

     def _default_last_borrow_dara(self):
         return fields.Datetime.now()

     data_of_birth = fields.Datetime(string='Doctor Data of Birth' , default= _default_last_borrow_dara)
     is_active = fields.Boolean(string='Doctor Active' ,default=True)
     partner_ids = fields.Many2many(
        comodel_name='res.partner',
        relation='hospital_doctor_res_partner_rel',
        column1='doctor_id',
        column2='partner_id',
        string='Partners')

     specialist = fields.Selection([
    ('cardiology', 'Cardiology / أمراض قلب'),
    ('neurology', 'Neurology / مخ وأعصاب'),
    ('orthopedics', 'Orthopedics / عظام'),
    ('pediatrics', 'Pediatrics / أطفال'),
    ('dermatology', 'Dermatology / جلدية'),
    ('general', 'General Practitioner / طبيب عام'),
    ('gynecology', 'Gynecology / نساء وتوليد'),
    ('urology', 'Urology / مسالك بولية'),
    ('ent', 'ENT / أنف وأذن وحنجرة'),
    ('ophthalmology', 'Ophthalmology / عيون'),
    ('dentistry', 'Dentistry / أسنان'),
    ('psychiatry', 'Psychiatry / نفسي'),
    ('oncology', 'Oncology / أورام'),
    ('surgery', 'Surgery / جراحة عامة'),
    ('anesthesiology', 'Anesthesiology / تخدير'),
], string='Specialist')
     price = fields.Monetary(string='Price' , currency_field='currency_id' , help ="price here !!")
     currency_id = fields.Many2one("res.currency")
     pohto = fields.Binary(string='Pohto')


     patient_id = fields.Many2one('hospital.patient')

     @api.depends('partner_ids', 'specialist')
     def _compute_specialist(self):


     _sql_constraints = [('unique_name', 'unique (name)', 'name must be unique'),
                         ('positive_age' , 'check(age > 20) ' ,'doctor is age must be greater than 20'),
                         ('valid_salary ' , 'check(salery > 20 ' , 'salary must be greater than 20'),
                         ]


class Patient(models.Model):
     _name = 'hospital.patient'
     _description = 'hospital.patient'

     name = fields.Char(string='Patient Name' , required=True)
     age =fields.Integer(string='Patient Age')
     gender = fields.Selection([
         ('male', 'Male'),
         ('female', 'Female'),
         ('other', 'Other')
     ] , string='Patient Gender')
     birth_data = fields.Date (string='Patient Birth Date')
     phone_number = fields.Char(string='Patient Phone Number')
     email = fields.Char(string='Patient Email')
     #many to many
     doctor_id = fields.Many2one('hospital.doctor' ,string='Doctor ID')



#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

