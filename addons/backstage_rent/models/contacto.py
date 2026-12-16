from odoo import api, models, fields


class Contacto(models.Model):
    # Sin _name: no creamos un modelo nuevo, AMPLIAMOS el de contactos de Odoo
    _inherit = 'res.partner'

    tipo_cliente = fields.Selection([
        ('particular', 'Particular'),
        ('productora', 'Productora'),
        ('eventos', 'Bodas y eventos'),
        ('otro', 'Otro'),
    ], string='Tipo de cliente')

    # El otro lado del Many2one cliente_id de backstage.alquiler
    alquiler_ids = fields.One2many('backstage.alquiler', 'cliente_id', string='Alquileres')

    num_alquileres = fields.Integer(string='N.º de alquileres',
                                    compute='_compute_num_alquileres')

    @api.depends('alquiler_ids')
    def _compute_num_alquileres(self):
        for contacto in self:
            contacto.num_alquileres = len(contacto.alquiler_ids)
