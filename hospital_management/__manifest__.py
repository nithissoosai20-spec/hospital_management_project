{
    'name': 'Hospital Management',
    'version': '19.0.1.0.0',
    'category': 'Healthcare',
    'summary': 'Hospital Management System',
    'author': 'Hospital POC',
    'license': 'LGPL-3',

    'depends': [
        'base',
        'web',
    ],

    'data': [
        'security/hospital_security.xml',
        'security/ir.model.access.csv',

        'data/hospital_demo_data.xml',

        'views/hospital_dashboard_views.xml',
        'views/hospital_user_views.xml',
        'views/hospital_menu.xml',
        'views/login_page.xml',
    ],

    'installable': True,
    'application': True,
}