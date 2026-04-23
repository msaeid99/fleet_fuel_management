from odoo import models, fields, api

class FuelStation(models.Model):
    _name = 'fuel.station'
    _description = 'Fuel Station'

    name = fields.Char(string='Station Name', required=True)
    location = fields.Char(string='Location')
    fuel_type = fields.Selection([
        ('gasoline', 'Gasoline'),
        ('diesel', 'Diesel'),
        ('electric', 'Electric')
    ], string='Fuel Type')
    contact_number = fields.Char(string='Contact Number')
