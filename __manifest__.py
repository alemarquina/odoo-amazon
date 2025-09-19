{
    'name': 'Odoo Amazon',
    'version': '1.0',
    'description': '',
    'author': 'Team_Padawans',
    'category': 'State',
    'depends': [
        'product',
        'vex_syncronizer',
    ],
    'data': [
        'data/ir_cron.xml',
        'security/security.xml',
        'views/menus.xml',
        'views/amazon_info.xml',  
        'views/vex_instance_inherit.xml',
    ],
    'demo': [
        ''
    ],
    'auto_install': True,
    'application': True,
    'web_icon': 'odoo-amazon/static/description/icon.png',
    'assets': {
    }
}