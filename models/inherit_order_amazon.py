from odoo import models, fields

from .amz_marketplace_mixin import AmazonMarketplaceMixin

class AmazonOrders(models.Model, AmazonMarketplaceMixin):
    _inherit = ['sale.order']
    _description = 'Amazon Orders' 
    _order = 'name'

    amz_order_id = fields.Char(string='Amazon Order ID', readonly=True)
    purchase_date = fields.Datetime(string='Purchase Date', readonly=True)
    last_update_date = fields.Datetime(string='Last Update Date', readonly=True)
    order_status = fields.Selection([
        ('Pending', 'Pending'),
        ('Unshipped', 'Unshipped'),
        ('PartiallyShipped', 'Partially Shipped'),
        ('Shipped', 'Shipped'),
        ('Canceled', 'Canceled'),
        ('Unfulfillable', 'Unfulfillable'),
    ], string='Order Status', readonly=True)
    fulfillment_channel = fields.Selection([
        ('AFN', 'Amazon Fulfilled'),
        ('MFN', 'Merchant Fulfilled'),
    ], string='Fulfillment Channel', readonly=True)
    sales_channel = fields.Char(string='Sales Channel', readonly=True)
    buyer_name = fields.Char(string='Buyer Name', readonly=True)
    buyer_email = fields.Char(string='Buyer Email', readonly=True)
    shipment_service_level_category = fields.Char(string='Shipment Service', readonly=True)
    order_total = fields.Float(string='Order Total', readonly=True)
    currency_code = fields.Char(string='Currency', readonly=True)
