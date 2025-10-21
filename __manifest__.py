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
        'vex_syncronizer',
        'sale_management',    
        'stock',
        'contacts',  
    ],
    'data': [
        'data/ir_cron.xml',
        'security/security.xml',
        'wizard/wizard_action.xml',        
        'wizard/wizard_res_config_settings.xml',        
        'views/vex_instance_inherit.xml',
        'views/amz_sale_order.xml',
        'views/amz_product_category.xml',   
        'views/amz_product_product.xml',
        'views/amz_product_template.xml',        
        'views/amz_res_partner.xml',        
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