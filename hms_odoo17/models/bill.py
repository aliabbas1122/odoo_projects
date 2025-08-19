from odoo import api, models, fields, _
from odoo.exceptions import ValidationError
from datetime import date


class HospitalBill(models.Model):
    _name = 'hospital.bill'
    _description = 'Hospital Bill'

    patient_id = fields.Many2one('hospital.patient', string="Patient", required=True)
    currency = fields.Many2one("res.currency", "currency")
    amount = fields.Monetary(string="Doctor fee", currency_field='currency')
    medicine = fields.Monetary(string="Medicine fee", currency_field='currency')
    date = fields.Date(string="Date")
    is_paid = fields.Boolean(default=False)

    due_date = fields.Date(string="Due Date", default=lambda self: date.today())
    late_fee = fields.Monetary(string="Late Fee", currency_field='currency', compute="_compute_late_fee", store=True)
    total_amount = fields.Monetary(string="Total Amount", currency_field='currency', compute="_compute_total_amount",
                                   store=True)


    @api.depends('amount','late_fee','medicine')
    def _compute_total_amount(self):
        for record in self:
            record.total_amount = record.amount + record.late_fee +record.medicine

    @api.depends('due_date', 'is_paid')
    def _compute_late_fee(self):
        for record in self:
            if not record.is_paid and record.due_date <= date.today():
                record.late_fee = 1008  # flat late fee
            else:
                record.late_fee = 0.0


    @api.constrains('amount')
    def _check_amount(self):
        for record in self:
            if record.amount <= 0:
                raise ValidationError("Bill amount must be greater than zero")
