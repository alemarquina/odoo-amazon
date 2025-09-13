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
        'views/amazon_info.xml',  
        'views/vex_instance_inherit.xml',
    ],
    'demo': [
        ''
    ],
    'auto_install': False,
    'application': False,
    'assets': {
    }
}