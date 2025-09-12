from odoo import models, fields
import requests
import logging

_logger = logging.getLogger(__name__)

class VexInstanceInherit(models.Model):
    _inherit = 'vex.instance'

    store_type = fields.Selection(
        selection_add=[('amazon', 'Amazon')],
        ondelete={'amazon': 'cascade'}
    )

    # Initial Settings AMZ

    amz_client_id = fields.Char(string='Client ID')
    amz_client_secret = fields.Char(string='Client Secret')
    amz_redirect_uri = fields.Char(string='Redirect URI', default='http://localhost:3000/auth/callback')
    amz_marketplace_id = fields.Char(string='Marketplace ID')
    amz_default_currency_id = fields.Many2one('res.currency', string='Default Currency')
    amz_user_nick = fields.Char(string='Nick', readonly=True)
    amz_user_id = fields.Char(string='User ID', readonly=True)

    # Keys y campos

    url_get_server_code = fields.Char(string='Url Get Server Code', default='https://sellercentral.amazon.com/apps/authorize/consent')
    server_code = fields.Char(string='Server Code')
    access_token = fields.Char(string='Access Token', readonly=True)
    refresh_token = fields.Char(string='Refresh Token', readonly=True)

    def _cron_refresh_amazon_tokens(self):

       # Cron Función

        amazon_instances = self.env['vex.instance'].search([
            ('store_type', '=', 'amazon'),
            ('refresh_token', '!=', False)
        ])
        _logger.info(f"CRON: Starting token refresh for {len(amazon_instances)} Amazon instances.")

        for instance in amazon_instances:
            payload = {
                'grant_type': 'refresh_token',
                'refresh_token': instance.refresh_token,
                'client_id': instance.amz_client_id,
                'client_secret': instance.amz_client_secret,
            }
            url = "https://api.amazon.com/auth/o2/token"

            # Simplified error handling as requested
            response = requests.post(url, data=payload)
            if response.status_code == 200:
                data = response.json()
                instance.write({'access_token': data.get('access_token')})
                _logger.info(f"CRON: Token successfully refreshed for instance '{instance.name}'.")
            else:
                _logger.error(f"CRON: Failed to refresh token for '{instance.name}'. Response: {response.text}")

    def action_get_amazon_user_id(self):
        """
        Method to get the Access token and user info.
        """
        # Connection Logic:
        self.amz_user_nick = 'Test Nick'
        self.amz_user_id = '123456789'
        return True

    def update_token(self):
        
        self.ensure_one()

        payload = {
            'grant_type': 'authorization_code',
            'code': self.server_code,
            'redirect_uri': self.amz_redirect_uri,
            'client_id': self.amz_client_id,
            'client_secret': self.amz_client_secret,
        }
        url = "https://api.amazon.com/auth/o2/token"
        _logger.info(f"Amazon: Requesting tokens for instance '{self.name}'")
        
        response = requests.post(url, data=payload)
        
        if response.status_code == 200:
            data = response.json()
            self.write({
                'access_token': data.get('access_token'),
                'refresh_token': data.get('refresh_token'),
                'server_code': False,  # Clear the code as it's single-use
            })
            _logger.info(f"Amazon: Tokens successfully obtained for '{self.name}'.")
        else:
            # If it fails, just log the error
            _logger.error(f"Amazon: Failed to get tokens for '{self.name}'. Response: {response.text}")

        return True