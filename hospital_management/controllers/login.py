from odoo import http
from odoo.http import request
from odoo.exceptions import AccessDenied


class HospitalLoginController(http.Controller):

    @http.route(
        '/login',
        type='http',
        auth='public',
        methods=['GET', 'POST'],
        website=False,
    )
    def login_page(self, **kwargs):

        # Already logged in
        if request.session.uid:
            return request.redirect('/web')

        error = None

        # Handle Login button
        if request.httprequest.method == 'POST':

            email = (kwargs.get('email') or '').strip()
            password = kwargs.get('password') or ''

            if not email or not password:
                error = 'Please enter email and password.'

            else:
                credential = {
                    'login': email,
                    'password': password,
                    'type': 'password',
                }

                try:
                    request.session.authenticate(
                        request.env,
                        credential
                    )

                    return request.redirect('/web')

                except AccessDenied:
                    error = 'Invalid email or password.'

        return request.render(
            'hospital_management.login_page',
            {
                'error': error,
            }
        )