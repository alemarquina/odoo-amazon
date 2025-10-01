from odoo import models, fields

class WizardActionAmazon(models.TransientModel):
    _name = "vex.import.wizard.amazon"
    _description = "Wizard to import data from Amazon into Odoo"

    def _get_default_instance(self):
        param = self.env['ir.config_parameter'].sudo().get_param('odoo_amazon.default_instance_id')        
        return int(param) if param else False

    instance = fields.Many2one(
        'vex.instance', 
        string='Instance', 
        required=True,
        default=_get_default_instance,
        readonly=True
    )

    vex_actions = fields.Selection([
        ('category', 'Categories'),
        ('product', 'Products'),
        ('customer', 'Customers'),
        ('order', 'Orders'),
    ], string='Action', required=True)

    import_unit = fields.Boolean(string='Import Unit')
    resource_id = fields.Char(string='Amazon Resource ID')
    date_start = fields.Date(string='Start Date')
    date_end = fields.Date(string='End Date')

    def action_synchronize(self):
        return True