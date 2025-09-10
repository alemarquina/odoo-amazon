from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    amz_sku = fields.Char(string='Amazon SKU', help="A selling partner provided identifier for an Amazon listing.")
    amz_marketplace_id = fields.Char(string='Marketplace ID', help="The identifier for the marketplace in which the listings item is available.")
    amz_asin = fields.Char(string='ASIN', help="The Amazon Standard Identification Number (ASIN) for the listings item.")
    amz_product_type = fields.Char(string='Product Type', help="The Amazon product type of the listings item.")
    amz_condition_type = fields.Char(string='Condition Type', help="Identifies the condition of the listings item.")
    amz_status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('archived', 'Archived')
    ], string='Status', help="Statuses that apply to the listings item.")
    amz_item_name = fields.Char(string='Item Name', help="The name or title associated with an Amazon catalog item.")
    amz_created_date = fields.Datetime(string='Created Date', help="The date the listings item was created in ISO 8601 format.")
    amz_last_updated_date = fields.Datetime(string='Last Updated Date', help="The date the listings item was last updated in ISO 8601 format")
    amz_main_image = fields.Char(string='main Image', help="The image for the listings item.")
    amz_offer_type = fields.Selection([
        ('b2c','B2C'),
        ('b2b','B2B')
    ], string='Offer Type', help="Type of offer for the listings item.")
    amz_price = fields.Float(string='Price', help="The currency type and amount.")
    amz_audience= fields.Char(string='Audience', help="Buyer segment or program this offer is applicable to.")
    amz_fulfillment_channel = fields.Char(string='Fulfillment Channel', help="The fulfillment channel for the listings item.")
    amz_quantity = fields.Integer(string='Quantity', help="The quantity of the item you are making available for sale.")
    amz_code = fields.Char(string='Code', help="An issue code that identifies the type of issue.")
    amz_message = fields.Char(string='Message', help="A message that describes the issue.")
    amz_severity = fields.Char(string='Severity', help="The severity of the issue.")
    amz_category = fields.Selection([
        ('INVALID_ATTRIBUTE','Invalid Attribute'),
        ('MISSING_ATTRIBUTE','Missing Attribute'),
        ('INVALID_IMAGE','Inventory image'),
        ('MISSING_IMAGE','Missing Image'),
        ('INVALID_PRICE','Invalid Price'),
        ('MISSING_PRICE','Missing Price'),
        ('DUPLICATE','Duplicate'),
        ('QUALIFICATION_REQUIRED','Qualification Required'),
    ], string='Category', help="List of issue categories.")
    