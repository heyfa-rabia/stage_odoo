{
    'name': 'Car Agency',
    'version': '18.0',
    'summary': 'Gestion des agences, marques et voitures',
    'author': 'hayfa',
    'category': 'Fleet',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/car_damage_wizard_views.xml',
        'views/car_brand_views.xml',
        'views/car_agency_views.xml',
        'views/car_views.xml',
        'views/res_partner_views.xml',
        'views/car_agency_menu.xml',
        'views/car_reservation_views.xml',
    ],
    'installable': True,
    'application': True,
}

