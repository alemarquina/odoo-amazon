from odoo import models, fields

class AmazonClients(models.Model):
    _inherit ="res.partner"    
    _description = 'Amazon Clients' 
    _order = 'name' 
        