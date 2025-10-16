{
    'name': 'Odoo Amazon',
    'version': '1.0',
    'description': '',
    'author': 'Team_Padawans',
    'category': 'State',
    'depends': [
        'base',
        'product',
        'sale',        
        'stock',
        'contacts',
        'vex_syncronizer',        
    ],
    'data': [
        'data/ir_cron.xml',
        'security/security.xml',
        'wizard/wizard_action.xml',        
        'wizard/wizard_res_config_settings.xml',
        'views/inherit_products_template.xml',  
        'views/inherit_vex_instance.xml',
        'views/products_views.xml',
        'views/category_views.xml',
        'views/sale_order_views.xml',
        'views/menus.xml',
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