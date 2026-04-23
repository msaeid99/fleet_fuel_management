{
    'name': 'Fleet Fuel Management',
    'version': '1.0',
    'summary': 'Manage vehicle fuel logs and stations',
    'category': 'Human Resources/Fleet',
    'author': 'Your Name',
    'depends': ['base', 'fleet'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/fuel_station_views.xml',
        'views/fuel_log_views.xml',
        'views/fleet_vehicle_views.xml',
        'views/fleet_menu.xml',
    ],
    'installable': True,
    'application': True,
}
