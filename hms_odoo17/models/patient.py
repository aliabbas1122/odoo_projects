from odoo import models, fields, api
from datetime import date


class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patient'

    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age", compute="_compute_age", store=True)
    dob = fields.Date(string="Date of Birth")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string="Gender")
    phone = fields.Char(string="Phone")
    email = fields.Char(string="Email")
    address = fields.Text(string="Address")
    doctor_id = fields.Many2one('hospital.doctor', string="Assigned Doctor")
    admission_date = fields.Date(string="Admission Date")
    discharge_date = fields.Date(string="Discharge Date")
    room_no = fields.Char(string="Room Number")
    status = fields.Selection([
        ('admitted', 'Admitted'),
        ('discharged', 'Discharged'),
        ('under_treatment', 'Under Treatment'),
        ('follow_up', 'Follow-up'),
    ], string="Status", default='discharged')
    blood_group = fields.Selection([
        ('a+', 'A+'), ('a-', 'A-'),
        ('b+', 'B+'), ('b-', 'B-'),
        ('ab+', 'AB+'), ('ab-', 'AB-'),
        ('o+', 'O+'), ('o-', 'O-'),
    ], string="Blood Group")
    medical_history = fields.Text(string="Medical History")
    critical = fields.Boolean(string="Critical Condition")
    receptionist_id = fields.Many2one('hospital.receptionist', string="Receptionist")


    bill_ids = fields.One2many('hospital.bill', 'patient_id', string="Bills")
    total_bill = fields.Monetary(string="Total Bill", compute="_compute_total_bill", store=True)
    currency_id = fields.Many2one("res.currency", string="Currency")
    is_paid = fields.Boolean(string="All Bills Paid", compute="_compute_is_paid", store=True)

    days_in_hospital = fields.Integer(string="Days in Hospital", compute="_compute_days_in_hospital", store=True)


    @api.depends('dob')
    def _compute_age(self):
        today = date.today()
        for record in self:
            if record.dob:
                record.age = today.year - record.dob.year

    def _inverse_age(self):
        today = date.today()
        for record in self:
            if record.age:
                record.dob = date(today.year - record.age, today.month, today.day)

    @api.depends('bill_ids.amount', 'bill_ids.is_paid')
    def _compute_total_bill(self):
        for record in self:
            record.total_bill = sum(record.bill_ids.mapped('amount'))

    @api.depends('bill_ids.is_paid')
    def _compute_is_paid(self):
        for record in self:
            record.is_paid = all(record.bill_ids.mapped('is_paid'))

    @api.depends('admission_date', 'discharge_date')
    def _compute_days_in_hospital(self):
        today = date.today()
        for record in self:
            if record.admission_date:
                end_date = record.discharge_date or today
                record.days_in_hospital = (end_date - record.admission_date).days
            else:
                record.days_in_hospital = 0
