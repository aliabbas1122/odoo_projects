from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
from datetime import date


class HospitalAdmin(models.Model):
    _name = 'hospital.admin'
    _description = 'Hospital Admin'

    name = fields.Char(string="Name", required=True)
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    address = fields.Text(string="Address")
    date = fields.Date(string="Date" )
    hire_date = fields.Date(string="Hire Date")
    department = fields.Selection([
        ('management', 'Management'),
        ('finance', 'Finance'),
        ('hr', 'Human Resources'),
        ('it', 'IT Department'),
    ], string="Department", default='management')
    salary = fields.Float(string="Salary")
    bonus = fields.Float(string="Bonus", compute="_compute_total_bonus", store=True)
    total_salary = fields.Float(string="Total Salary", compute="_compute_total_salary", store=True)

    is_active = fields.Boolean(string="Active", default=True)
    notes = fields.Text(string="Notes")


    @api.onchange('department')
    def _compute_total_bonus(self):
        for record in self:
           if record.department == 'finance':
               record.bonus=50000
           if record.department == 'management':
               record.bonus=60000
           if record.department == 'hr':
                record.bonus = 70000
           if record.department == 'it':
                record.bonus = 30000


    @api.depends('salary', 'bonus')
    def _compute_total_salary(self):
        for record in self:
            record.total_salary = record.salary + record.bonus

    @api.constrains('salary')
    def _check_amount(self):
        for record in self:
            if record.salary <= 0:
                raise ValidationError("salary amount must be greater than zero")
