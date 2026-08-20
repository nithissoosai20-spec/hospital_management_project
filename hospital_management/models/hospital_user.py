from odoo import models, fields


class HospitalUser(models.Model):
    _name = 'hospital.user'
    _description = 'Hospital User'
    _order = 'name'

    name = fields.Char(
        string='Full Name',
        required=True
    )

    employee_id = fields.Char(
        string='Employee ID',
        required=True
    )

    login = fields.Char(
        string='Username',
        required=True
    )

    email = fields.Char(
        string='Email Address'
    )

    mobile = fields.Char(
        string='Mobile Number'
    )

    date_of_birth = fields.Date(
        string='Date of Birth'
    )

    gender = fields.Selection(
        [
            ('male', 'Male'),
            ('female', 'Female'),
            ('other', 'Other'),
        ],
        string='Gender'
    )

    department_id = fields.Many2one(
        'hospital.department',
        string='Department',
        required=True,
        ondelete='restrict'
    )

    designation_id = fields.Many2one(
        'hospital.designation',
        string='Designation',
        required=True,
        domain="[('department_id', '=', department_id)]",
        ondelete='restrict'
    )

    reporting_to_id = fields.Many2one(
        'hospital.reporting.person',
        string='Reporting To',
        domain="[('department_id', '=', department_id)]",
        ondelete='restrict'
    )

    address = fields.Text(
        string='Address'
    )

    active = fields.Boolean(
        string='Active',
        default=True
    )