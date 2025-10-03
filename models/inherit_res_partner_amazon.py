from odoo import models, fields

class AmazonClients(models.Model):
    _inherit ="res.partner"    
    _description = 'Amazon Clients' 
    _order = 'name'
    name = fields.Char(
        string='Name',
        required=True,
        help='Name of amazon')