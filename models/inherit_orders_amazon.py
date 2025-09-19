from odoo import models, fields

class AmazonOrders(models.Model):
    _name = 'amazon.orders'
    _description = 'Amazon Orders' 
    _order = 'name'
    name = fields.Char(
        string='Name',
        required=True,
        help='Name of amazon')