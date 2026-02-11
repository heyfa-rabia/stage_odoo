from odoo import models, fields

class CarAgency(models.Model):
    _name = 'car.agency'
    _description = 'Car Agency'

    responsible_id = fields.Many2one('res.partner', string='Responsible Person', required=True)
    car_ids = fields.One2many('car', 'agency_id', string='Cars')

    def action_view_car_brands(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Car Brands',
            'res_model': 'car.brand',
            'view_mode': 'list,form',
            'domain': [('agency_id', '=', self.id)],
            'context': {'default_agency_id': self.id},
        }

