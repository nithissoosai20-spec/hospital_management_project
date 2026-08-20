from odoo import models, fields


class HospitalDashboard(models.Model):
    _name = 'hospital.dashboard'
    _description = 'Hospital Dashboard'

    name = fields.Char(
        string='Name',
        default='Hospital Dashboard'
    )

    total_users = fields.Integer(
        string='Total Users',
        compute='_compute_statistics'
    )

    doctor_count = fields.Integer(
        string='Doctors',
        compute='_compute_statistics'
    )

    nurse_count = fields.Integer(
        string='Nurses',
        compute='_compute_statistics'
    )

    pharmacist_count = fields.Integer(
        string='Pharmacists',
        compute='_compute_statistics'
    )

    receptionist_count = fields.Integer(
        string='Receptionists',
        compute='_compute_statistics'
    )

    staff_count = fields.Integer(
        string='Staff',
        compute='_compute_statistics'
    )

    def _compute_statistics(self):
        HospitalUser = self.env['hospital.user']

        for dashboard in self:
            dashboard.total_users = HospitalUser.search_count([])

            dashboard.doctor_count = HospitalUser.search_count([
                ('department_id.name', '=', 'Doctor')
            ])

            dashboard.nurse_count = HospitalUser.search_count([
                ('department_id.name', '=', 'Nurse')
            ])

            dashboard.pharmacist_count = HospitalUser.search_count([
                ('department_id.name', '=', 'Pharmacist')
            ])

            dashboard.receptionist_count = HospitalUser.search_count([
                ('department_id.name', '=', 'Receptionist')
            ])

            dashboard.staff_count = HospitalUser.search_count([
                ('department_id.name', '=', 'Staff')
            ])