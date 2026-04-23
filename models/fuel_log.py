from odoo import models, fields, api

class FuelLog(models.Model):
    _name = 'fuel.log'
    _description = 'Fuel Log'
    _order = 'date desc'

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    date = fields.Date(string='Date', default=fields.Date.today(), required=True)
    vehicle_id = fields.Many2one('fleet.vehicle', string='Vehicle', required=True)
    station_id = fields.Many2one('fuel.station', string='Station')
    liter_count = fields.Float(string='Liters')
    price_per_liter = fields.Float(string='Price per Liter')
    total_price = fields.Float(string='Total Price', compute='_compute_total_price', store=True)
    odometer = fields.Float(string='Odometer Value')

    @api.depends('liter_count', 'price_per_liter')
    def _compute_total_price(self):
        for reg in self:
            reg.total_price = reg.liter_count * reg.price_per_liter

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('fuel.log') or 'New'
        return super(FuelLog, self).create(vals)
