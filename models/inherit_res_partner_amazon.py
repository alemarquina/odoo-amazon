from odoo import models, fields

class InheritResPartner(models.Model):
    _inherit = "res.partner"    
    _description = 'Amazon Clients' 
    _order = 'name' 