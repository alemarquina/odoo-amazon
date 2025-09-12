from odoo import models, fields

class VexInstanceInherit(models.Model):
    _inherit = 'vex.instance'

    store_type = fields.Selection(
        selection_add=[('amazon', 'Amazon')],
        ondelete={'amazon': 'cascade'}
    )

    amz_client_id = fields.Char(string='Client ID')
    amz_client_secret = fields.Char(string='Client Secret')
    amz_redirect_uri = fields.Char(string='Redirect URI', default='http://localhost:3000/auth/callback')
    amz_marketplace_id = fields.Char(string='Marketplace ID')
    amz_default_currency_id = fields.Many2one('res.currency', string='Default Currency')

    amz_user_nick = fields.Char(string='Nick', readonly=True)
    amz_user_id = fields.Char(string='User ID', readonly=True)

    def action_get_amazon_user_id(self):

        """
        Método para obtener el Access token e info del usuario
        """

        # Lógica de Conexión: 

        self.amz_user_nick = 'Test Nick'
        self.amz_user_id = '123456789'
        return True