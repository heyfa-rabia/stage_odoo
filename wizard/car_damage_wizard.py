from odoo import models, fields

class CarDamageWizard(models.TransientModel):
    _name = 'car.damage.wizard'
    _description = 'Car Damage Wizard'

    car_id = fields.Many2one('car', string='Car', required=True)
    note = fields.Text(string='Damage Description', required=True)

    def apply_damage(self):
        self.car_id.write({
            'status': 'damaged',
            'note': self.note,
        })

