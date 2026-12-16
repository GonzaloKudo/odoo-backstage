from odoo import api, models, fields


class Alquiler(models.Model):
    _name = 'backstage.alquiler'
    _description = 'Alquiler de equipo'
    _rec_name = 'equipo_id'

    equipo_id = fields.Many2one('backstage.equipo', string='Equipo', required=True)
    cliente_id = fields.Many2one('res.partner', string='Cliente', required=True)
    fecha_inicio = fields.Date(string='Desde', required=True,
                               default=fields.Date.context_today)
    fecha_fin = fields.Date(string='Hasta', required=True)
    estado = fields.Selection([
        ('presupuesto', 'Presupuesto'),
        ('en_curso', 'En curso'),
        ('devuelto', 'Devuelto'),
    ], string='Estado', default='presupuesto')
    tipo_cliente = fields.Selection(related ='cliente_id.tipo_cliente', store=True)
    

    # ---- Clase 4: cálculos ----
    precio_dia = fields.Float(related='equipo_id.precio_dia', string='Precio por día')
    dias = fields.Integer(string='Días', compute='_compute_total', store=True)
    total = fields.Float(string='Total (€)', compute='_compute_total', store=True)

    @api.depends('fecha_inicio', 'fecha_fin', 'equipo_id.precio_dia')
    def _compute_total(self):
        for alquiler in self:
            if alquiler.fecha_inicio and alquiler.fecha_fin:
                alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
            else:
                alquiler.dias = 0
            alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia
