from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
from datetime import date, timedelta


class HospitalDoctor(models.Model):
    _name = 'hospital.doctor'
    _description = 'Hospital Doctor'
    _inherit = ['mail.thread']


    name = fields.Char(string="Full Name", required=True, tracking=True)
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string="Gender", tracking=True)
    date_of_birth = fields.Date(string="Date of Birth")
    age = fields.Integer(string="Age", compute="_compute_age", store=True)
    specialty = fields.Char(string="Specialty", required=True, tracking=True)
    qualification = fields.Char(string="Qualification")
    experience_years = fields.Integer(string="Years of Experience")
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    address = fields.Text(string="Address")

    doctor_id_code = fields.Char(string="Doctor ID", required=True)
    consultation_fee = fields.Float(string="Consultation Fee", default=0.0)
    availability = fields.Selection([
        ('available', 'Available'),
        ('on_leave', 'On Leave'),
        ('busy', 'Busy'),
    ], string="Availability", default="available")

    patients = fields.One2many('hospital.patient', 'doctor_id', string="Patients")
    total_patients = fields.Integer(string="Total Patients", compute="_compute_total_patients")


    @api.depends('date_of_birth')
    def _compute_age(self):
        for record in self:
            if record.date_of_birth:
                today = date.today()
                record.age = today.year - record.date_of_birth.year

    @api.depends('patients')
    def _compute_total_patients(self):
        for record in self:
            record.total_patients = len(record.patients)

    @api.constrains('experience_years')
    def _check_experience(self):
        for record in self:
            if record.experience_years <= 0:
                raise ValidationError("experience_years amount must be greater than zero")
