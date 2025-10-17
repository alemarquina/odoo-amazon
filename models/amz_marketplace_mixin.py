from odoo import models, fields, api

class AmazonMarketplaceMixin(models.AbstractModel):
    _name = 'amazon.marketplace.mixin'
    _description = 'Configuración automática del mercado de Amazon según la instancia'

    instance_id = fields.Many2one('vex.instance', string="Instance")
    marketplace_ids = fields.Many2many('vex.marketplace', string="Marketplaces")

    @api.onchange('instance_id')
    def _onchange_instance_id(self):        
        if self.instance_id and self.instance_id.store_type == 'amazon':
            amazon = self.env['vex.marketplace'].search([('name', '=', 'Amazon')], limit=1)            
            self.marketplace_ids = [(6, 0, [amazon.id])] if amazon else False
        else:
            self.marketplace_ids = False

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('instance_id') and not vals.get('marketplace_ids'):
                instance = self.env['vex.instance'].browse(vals['instance_id'])
                if instance.store_type == 'amazon':
                    amazon = self.env['vex.marketplace'].search([('name', '=', 'Amazon')], limit=1)
                    if amazon:
                        vals['marketplace_ids'] = [(6, 0, [amazon.id])]
        return super().create(vals_list) 

    def write(self, vals):
        if 'instance_id' in vals:
            for rec in self:
                if vals.get('instance_id') is not False:
                    instance_id = vals.get('instance_id') if vals.get('instance_id') is not None else rec.instance_id.id
                    instance = self.env['vex.instance'].browse(instance_id)
                else:
                    instance = False

                if instance and instance.store_type == 'amazon':
                    amazon = rec.env['vex.marketplace'].search([('name', '=', 'Amazon')], limit=1)
                    if amazon:
                        rec.with_context(tracking_disable=True).marketplace_ids = [(6, 0, [amazon.id])]
                elif rec.marketplace_ids:
                    rec.with_context(tracking_disable=True).marketplace_ids = False
        return super().write(vals) 