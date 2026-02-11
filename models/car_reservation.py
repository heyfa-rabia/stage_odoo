from odoo import models, fields, api
from odoo.exceptions import ValidationError

class CarReservation(models.Model):
    _name = 'car.reservation'
    _description = 'Car Reservation'

    car_id = fields.Many2one('car', string='Car', required=True)
    agency_id = fields.Many2one('car.agency', string='Agency', required=True)
    customer_id = fields.Many2one('res.partner', string='Customer', required=True)
    start_date = fields.Date(string='Start Date', required=True)
    end_date = fields.Date(string='End Date', required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed')
    ], default='draft', string='Status')

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for rec in self:
            if rec.end_date < rec.start_date:
                raise ValidationError("End date must be after start date.")

    def action_confirm(self):
        for rec in self:
            if rec.car_id.status in ['rented', 'damaged']:
                raise ValidationError("This car is no longer available.")
            rec.car_id.status = 'rented'
            rec.state = 'confirmed'
