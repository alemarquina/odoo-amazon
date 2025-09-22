from odoo import models, fields
import requests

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
    amz_user_nick = fields.Char(string='Nick', readonly=True)
    amz_user_id = fields.Char(string='User ID', readonly=True)

    # Keys y campos

    url_get_server_code = fields.Char(string='Url Get Server Code', default='https://sellercentral.amazon.com/apps/authorize/consent')
    server_code = fields.Char(string='Server Code')
    access_token = fields.Char(string='Access Token', readonly=True)
    refresh_token = fields.Char(string='Refresh Token', readonly=True)

    def _cron_refresh_amazon_tokens(self):

        """
            Función para el cron que actualiza los access tokens de Amazon.
        """

        amazon_instances = self.env['vex.instance'].search([
            ('store_type', '=', 'amazon'),
            ('refresh_token', '!=', False)
        ])
        for instance in amazon_instances:
            payload = {
                'grant_type': 'refresh_token',
                'refresh_token': instance.refresh_token,
                'client_id': instance.amz_client_id,
                'client_secret': instance.amz_client_secret,
            }
            url = "https://api.amazon.com/auth/o2/token"
            response = requests.post(url, data=payload)
            if response.status_code == 200:
                data = response.json()
                instance.write({'access_token': data.get('access_token')})

    def action_get_amazon_user_id(self):

        """
            Pendiente por construir (user id)
        """

        self.ensure_one()
        url = "https://api.amazon.com/user/profile"
        headers = {
            'Authorization': f'Bearer {self.access_token}'
        }
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            self.write({
                'amz_user_nick': data.get('name'),
                'amz_user_id': data.get('user_id'),
            })
        return True

    def update_token(self):

        self.ensure_one()
        
        url = "https://api.amazon.com/auth/o2/token"
        payload = {}

        if self.refresh_token:
            payload = {
                'grant_type': 'refresh_token',
                'refresh_token': self.refresh_token,
                'client_id': self.amz_client_id,
                'client_secret': self.amz_client_secret,
            }
        elif self.server_code:
            payload = {
                'grant_type': 'authorization_code',
                'code': self.server_code,
                'redirect_uri': self.amz_redirect_uri,
                'client_id': self.amz_client_id,
                'client_secret': self.amz_client_secret,
            }
        else:
            return True

        response = requests.post(url, data=payload)
        
        if response.status_code == 200:
            data = response.json()
            self.write({
                'access_token': data.get('access_token'),
                'refresh_token': data.get('refresh_token', self.refresh_token),
            })
            
        return True