from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    amz_product_id = fields.Char(string='AMZ Product ID', help="The unique identifier for the product listing on Amazon.")
    amz_marketplace_id = fields.Char(string='Marketplace ID', help="The identifier for the marketplace where the item is listed (e.g., ATVPDKIKX0DER for US).")
    amz_site_id = fields.Char(string='AMZ Site ID', help="The site code for the marketplace (e.g., US, MX, ES).")
    amz_substatus = fields.Char(string='Substatus', help="A more detailed status provided by Amazon for the listing.")
    amz_listing_type = fields.Char(string='Listing Type', help="The classification of the listing which can affect visibility or fees.")
    amz_condition = fields.Char(string='Condition', help="The general condition of the item being sold (e.g., New, Used).")
    amz_title = fields.Char(string='AMZ Title', help="The official product title on the Amazon listing page.")
    amz_product_url = fields.Char(string='Product URL', help="Direct URL to the product page on Amazon.")
    amz_asin = fields.Char(string='ASIN', help="The Amazon Standard Identification Number, a unique 10-character code.")
    amz_product_type = fields.Char(string='Product Type', help="The specific product type as defined by Amazon (e.g., 'SHOES').")
    amz_condition_type = fields.Char(string='Condition Type', help="The specific condition of the listings item (e.g., New, Used - Like New).")
    amz_thumbnail_url = fields.Char(string='Thumbnail URL', help="URL of the small product image (thumbnail).")
    amz_domain_id = fields.Char(string='Domain ID', help="Amazon's internal classification for the product's domain or general category.")
    amz_catalog_product_id = fields.Char(string='Catalog Product ID', help="The identifier for the product within Amazon's global catalog.")
    amz_category_id = fields.Char(string='AMZ Category ID', help="The specific category ID where the product is listed.")
    amz_inventory_id = fields.Char(string='Inventory ID', help="Identifier related to the inventory of this specific item.")
    amz_tags = fields.Char(string='AMZ Tags', help="Descriptive tags from Amazon, separated by commas.")
    amz_channels = fields.Char(string='AMZ Channels', help="The sales channels on Amazon where this listing is active.")
    amz_health_score = fields.Float(string='Health Score', help="A score from Amazon indicating the quality and completeness of the listing information.")
    amz_status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('archived', 'Archived')
    ], string='Status', help="The current status of the listing.")
    amz_item_name = fields.Char(string='Item Name', help="The name or title associated with an Amazon catalog item.")
    amz_created_date = fields.Datetime(string='Created Date', help="The date this listing was first created on Amazon.")
    amz_last_updated_date = fields.Datetime(string='Last Updated Date', help="The last time this listing's data was updated on Amazon.")
    amz_main_image = fields.Char(string='Main Image', help="URL for the main, high-resolution product image.")

    # Offers 

    amz_offer_type = fields.Selection([
        ('b2c','B2C'),
        ('b2b','B2B')
    ], string='Offer Type', help="Type of offer for the listings item (B2C or B2B).")
    amz_price = fields.Float(string='Price', help="The standard selling price for your offer.")
    amz_audience= fields.Char(string='Audience', help="Buyer segment or program this offer is applicable to.")
    
    # Fulfillment Fields 

    amz_fulfillment_channel = fields.Selection([
        ('FBA', 'Fulfillment by Amazon (FBA)'),
        ('FBM', 'Fulfillment by Merchant (FBM)')
    ], string='Fulfillment Channel', help="The method used to ship orders: by Amazon (FBA) or by the seller (FBM).")
    amz_quantity = fields.Integer(string='Quantity', help="The current stock level available for sale.")

    # Issues Fields 
    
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
    ], string='Category', help="The category of the issue with the listing.")

    class AmazonOrders(models.Model):
        _name = 'amazon.orders'
        _description = 'Amazon Orders' 
        _order = 'name'
        name = fields.Char(
            string='Name',
            required=True,
            help='Name of amazon')

    class AmazonClients(models.Model):
        inherit ="res.partner"
        _name = 'amazon.clients'
        _description = 'Amazon Clients' 
        _order = 'name'
        name = fields.Char(
            string='Name',
            required=True,
            help='Name of amazon')

    class AmazonCategories(models.Model):
        _name = 'amazon.categories'
        _description = 'Amazon Categories' 
        _order = 'name'
        name = fields.Char(
            string='Name',
            required=True,
            help='Name of amazon')

    class AmazonProducts(models.Model):
        _name = 'amazon.products'
        _description = 'Amazon Products' 
        _order = 'name'
        name = fields.Char(
            string='Name',
            required=True,
            help='Name of amazon')
        