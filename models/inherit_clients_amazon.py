from odoo import models, fields

class AmazonClients(models.Model):
    inherit ="res.partner"
    _name = 'amazon.clients'
    _description = 'Amazon Clients' 
    _order = 'name'
    name = fields.Char(
        string='Name',
        required=True,
        help='Name of amazon')