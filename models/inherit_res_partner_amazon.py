from odoo import models, fields

from .amz_marketplace_mixin import AmazonMarketplaceMixin

class InheritResPartner(models.Model, AmazonMarketplaceMixin):
    _inherit = "res.partner"    

