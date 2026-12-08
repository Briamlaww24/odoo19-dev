# models/equipo.py
from odoo import fields, models

class Equipo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Equipo disponile para prestamos'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True, size=100)
    codigo = fields.Char(string='Codigo de Inventario', required=True)
    categoria = fields.Selection([
        ('laptop', 'Laptop'),
        ('proyector', 'Proyector'),
        ('camara', 'Cámara'),
        ('otro', 'Otro')
    ],string='Categoría', default='otro')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'En mantenimiento')
    ], string='Estado', default='disponible')
