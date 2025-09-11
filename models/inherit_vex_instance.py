from odoo import models, fields

class VexInstanceInherit(models.Model):
    _inherit = 'vex.instance'

    store_type = fields.Selection(
        selection_add=[('amazon', 'Amazon')],
        ondelete={'amazon': 'cascade'}
    )
    
    amazon_access_token = fields.Char(string='Access Token')
    amazon_refresh_token = fields.Char(string='Refresh Token')