from odoo import models, fields

class VexInstanceInherit(models.Model):
    _inherit = 'vex.instance'

    store_type = fields.Selection(
        selection_add=[('amazon', 'Amazon')],
        ondelete={'amazon': 'cascade'}
    )