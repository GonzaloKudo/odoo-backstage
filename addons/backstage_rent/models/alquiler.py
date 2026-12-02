from odoo import models, fields


class Alquiler(models.Model):
    _name = 'backstage.alquiler'                    #Odoo crea un PostgreSQL, la tabla backstage_alquiler
    _description = 'Alquiler de equipo'
    _rec_name = 'equipo_id'

    equipo_id = fields.Many2one('backstage.equipo', string='Equipo', required=True)   #Un equipo puede tener muchos alquileres
    cliente_id = fields.Many2one('res.partner', string='Cliente', required=True)      #Un cliente puede tener muchos alquileres
    fecha_inicio = fields.Date(string='Desde', required=True,
                               default=fields.Date.context_today)
    fecha_fin = fields.Date(string='Hasta', required=True)
    estado = fields.Selection([
        ('presupuesto', 'Presupuesto'),
        ('en_curso', 'En curso'),
        ('devuelto', 'Devuelto'),
    ], string='Estado', default='presupuesto')
