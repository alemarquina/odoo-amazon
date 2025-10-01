from odoo import models, fields

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    amz_default_instance_id = fields.Many2one(
        'vex.instance',
        string="Instance",
        help="This is the instance that will be used by default in the import wizards.",
        config_parameter="odoo_amazon.default_instance_id"
    )