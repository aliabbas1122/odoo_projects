from odoo import models, fields, api
from datetime import date, datetime


class HospitalReceptionist(models.Model):
    _name = 'hospital.receptionist'
    _description = 'Hospital Receptionist'

    name = fields.Char(string="Name", required=True)
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")

    shift = fields.Selection([
        ('morning', 'Morning'),
        ('evening', 'Evening'),
        ('night', 'Night')
    ], string="Shift", default='morning')

    doctor_ids = fields.Many2many('hospital.doctor', string="Assigned Doctors")
    patient_ids = fields.One2many('hospital.patient', 'receptionist_id', string="Patients Assigned")
    total_patients = fields.Integer(string="Total Patients", compute="_compute_total_patients", store=True)
    working_years = fields.Integer(string="Years of Service", compute="_compute_working_years")

    join_date = fields.Date(string="Join Date", default=date.today())


    @api.depends('patient_ids')
    def _compute_total_patients(self):
        for rec in self:
            rec.total_patients = len(rec.patient_ids)

    @api.depends('join_date')
    def _compute_working_years(self):
        today = date.today()
        for rec in self:
            if rec.join_date:
                rec.working_years = today.year - rec.join_date.year
            else:
                rec.working_years = 0

