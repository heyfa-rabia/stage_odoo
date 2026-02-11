from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Car(models.Model):
    _name = 'car'
    _description = 'Car in Agency'

    registration_number = fields.Char(string='Registration Number', required=True)
    name= fields.Char(string='Car Model', required=True)
    mileage = fields.Float(string='Mileage')
    status = fields.Selection([
        ('available', 'Available'),
        ('rented', 'Rented'),
        ('damaged', 'Damaged')
    ], string='Status', required=True, default='available')
    start_date = fields.Date(string='Start Date')
    end_date = fields.Date(string='End Date')
    agency_id = fields.Many2one('car.agency', string='Agency')
    customer_id = fields.Many2one('res.partner', string='Customer')
    note = fields.Text(string='Damage Note')

    @api.onchange('status')
    def _onchange_status(self):
        if self.status != 'damaged':
            self.note = False

    @api.constrains('registration_number')
    def _check_registration_number(self):
        for record in self:
            reg_num = record.registration_number
            if not reg_num.isdigit():
                raise ValidationError("The registration number must contain only digits.")
            if len(reg_num) != 8:
                raise ValidationError("The registration number must be exactly 8 digits.")
            if int(reg_num) <= 0:
                raise ValidationError("The registration number must be positive.")

    _sql_constraints = [
        ('registration_number_unique', 'unique(registration_number)', 'Registration number must be unique.')
    ]

    def action_open_damage_wizard(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Report Damage',
            'res_model': 'car.damage.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_car_id': self.id,
            }
        }




