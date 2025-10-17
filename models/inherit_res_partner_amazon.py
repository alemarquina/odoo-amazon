from odoo import models, fields

class AmazonClients(models.Model):
    _inherit ="amz.res.partner"    
    _description = 'Amazon Clients' 
    _order = 'name' 
        