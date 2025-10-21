from odoo import models, fields

class AmazonProducts(models.Model):
    
    _name = 'amazon.products'
    _description = 'Amazon Products' 
    _order = 'name'
    name = fields.Char(
        string='Name',
        required=True,
        help='Name of amazon')