from odoo import models, fields, api
from datetime import date


class HospitalEmployee(models.Model):
    _name = 'hospital.employee'
    _description = 'Hospital Employee'


    name = fields.Char(string="Name", required=True)
    role = fields.Selection([
        ('doctor', 'Doctor'),
        ('receptionist', 'Receptionist'),
        ('admin', 'Admin'),
        ('nurse', 'Nurse'),
        ('cleaner', 'Cleaner'),
    ], string="Role", default='receptionist')

    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    hire_date = fields.Date(string="Hire Date",)

    salary_ids = fields.One2many('hospital.salary', 'employee_id', string="Salaries")

    total_salary = fields.Float(string="Total Salary", compute="_compute_total_salary", store=True)
    years_of_service = fields.Integer(string="Years of Service", compute="_compute_years_of_service", store=True)
    average_salary = fields.Float(string="Average Salary", compute="_compute_average_salary", store=True)
    is_doctor = fields.Boolean(string="Is Doctor?", compute="_compute_is_doctor")
    bonus = fields.Float(string="Bonus", compute="_compute_bonus")


    @api.depends('salary_ids.amount')
    def _compute_total_salary(self):
        for record in self:
            record.total_salary = sum(record.salary_ids.mapped('amount'))

    @api.depends('hire_date')
    def _compute_years_of_service(self):
        today = date.today()
        for record in self:
            if record.hire_date:
                delta = today.year - record.hire_date.year
                record.years_of_service = delta
            else:
                record.years_of_service = 0

    @api.depends('salary_ids.amount')
    def _compute_average_salary(self):
        for record in self:
            if record.salary_ids:
                record.average_salary = sum(record.salary_ids.mapped('amount')) / len(record.salary_ids)
            else:
                record.average_salary = 0

    @api.depends('role')
    def _compute_is_doctor(self):
        for record in self:
            record.is_doctor = (record.role == 'doctor')

    @api.depends('role')
    def _compute_bonus(self):
        for record in self:
            if record.role == 'admin':
                record.bonus = 40000
            elif record.role == 'doctor':
                record.bonus = 30000
            elif record.role == 'nurse':
                record.bonus = 15000
            else:
                record.bonus = 5000
