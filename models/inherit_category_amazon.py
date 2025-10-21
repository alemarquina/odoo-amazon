from odoo import models, fields
from .amz_marketplace_mixin import AmazonMarketplaceMixin

class AmazonCategories(models.Model, AmazonMarketplaceMixin):
    _inherit = 'product.category'
    _description = 'Amazon Categories' 