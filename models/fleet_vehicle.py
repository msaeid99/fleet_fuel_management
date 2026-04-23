from odoo import models, fields, api

class FleetVehicle(models.Model):
    _inherit = 'fleet.vehicle'

    fuel_tank_capacity = fields.Float(string='Fuel Tank Capacity (L)')
    average_consumption = fields.Float(string='Average Consumption (L/100km)')
