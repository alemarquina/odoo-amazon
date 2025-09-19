from odoo import models, fields

class AmazonCategories(models.Model):
    _name = 'amazon.categories'
    _description = 'Amazon Categories' 
    _order = 'name'
    name = fields.Char(
        string='Name',
        required=True,
        help='Name of amazon')