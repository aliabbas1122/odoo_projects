from odoo import models, fields, api
from datetime import date


class HospitalSalary(models.Model):
    _name = 'hospital.salary'
    _description = 'Hospital Salary'

    employee_id = fields.Many2one(
        'hospital.employee',
        string="Employee",
        required=True
    )
    amount = fields.Float(string="Salary Amount", required=True)
    date = fields.Date(string="Date", default=fields.Date.today)
    status = fields.Selection([
        ('paid', 'Paid'),
        ('unpaid', 'Unpaid')
    ], default='unpaid', string="Payment Status")
    month = fields.Char(
        string="Month"
    )
    is_late_payment = fields.Boolean(
        string="Late Payment"
    )
    bonus = fields.Float(
        string="Bonus",
        compute="_compute_bonus",
        store=True
    )
    total_salary = fields.Float(
        string="Total Salary (with Bonus)",
        compute="_compute_total_salary",
        store=True
    )


    @api.depends('employee_id', 'amount')
    def _compute_bonus(self):
        for rec in self:
            if rec.employee_id.role == 'doctor':
                rec.bonus = rec.amount * 0.20  # Doctors get 20% bonus
            elif rec.employee_id.role == 'receptionist':
                rec.bonus = 5000  # Fixed bonus for receptionists
            else:
                rec.bonus = 0

    @api.depends('amount', 'bonus')
    def _compute_total_salary(self):
        for rec in self:
            rec.total_salary = rec.amount + rec.bonus

