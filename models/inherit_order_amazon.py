from odoo import models, fields

class AmazonOrders(models.Model):
    _inherit = 'sale.order'
    _description = 'Amazon Orders' 
    _order = 'name'
    name = fields.Char(
        string='Name',
        required=True,
        help='Name of amazon')