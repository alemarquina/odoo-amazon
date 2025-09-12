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

    # Keys tab fields (from image)
    url_get_server_code = fields.Char(string='Url Get Server Code', default='https://sellercentral.amazon.com/apps/authorize/consent')
    server_code = fields.Char(string='Server Code')
    access_token = fields.Char(string='Access Token')
    refresh_token = fields.Char(string='Refresh Token')

    def action_get_amazon_user_id(self):

        """
        Método para obtener el Access token e info del usuario
        """

        # Lógica de Conexión: 

        self.amz_user_nick = 'Test Nick'
        self.amz_user_id = '123456789'
        return True

    def update_token(self):
        """
        Method for UPDATE TOKEN button - currently does nothing as requested
        """
        pass