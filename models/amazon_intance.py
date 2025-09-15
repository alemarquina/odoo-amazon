from odoo import models, fields, api, _

class AmazonInstace(models.Model):
    _name = 'amazon.instance'
    _rec_name = 'name'
    _description = 'Amazon Instance'
    
    name = fields.Char('Name', required=True)


