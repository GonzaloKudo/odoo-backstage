from odoo import models, fields    #trae de Odoo las herramientas que se van a usar
                                   #models: es ña nase para crear un modelo (una tabla)
                                   #fields: Tipos de campo (las columnas)


class Equipo(models.Model):                 #Creamos la clase Equipo, El models.Models indica que la clase Equipo hereda de Model, (un modelo con tablas en una base de datos)
    _name = 'backstage.equipo'              #Es el nombre técnico del modelo, Odoo crea en Postgre SQL la tabla llamada backstage.equipo
    _description = 'Equipo audiovisual'     #Un nombre legible para las personas

    name = fields.Char(string='Nombre', required=True)
    categoria = fields.Selection([          
        ('camara', 'Cámara'),
        ('luz', 'Iluminación'),
        ('sonido', 'Sonido'),
        ('dron', 'Dron'),
    ], string='Categoría', required=True)
    precio_dia = fields.Float(string='Precio por día')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('alquilado', 'Alquilado'),
        ('reparacion', 'En el taller'),
    ], string='Estado', default='disponible')
    fecha_compra = fields.Date(string='Fecha de compra')
    notas = fields.Text(string='Notas')
    
    active = fields.Boolean(string='Activo', default=True)

    imagen = fields.Image(string='Foto', max_width=1024, max_height=1024)

    alquiler_ids = fields.One2many('backstage.alquiler', 'equipo_id', string='Alquileres')
    # Esto se lee asi: los alquileres cuyo equipo_id es este equipo, Odoo simplemente los esta buscando