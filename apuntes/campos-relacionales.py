# ── Many2one: N préstamos → 1 equipo. Crea una columna equipo_id ──
equipo_id = fields.Many2one(
    comodel_name='equipo.prestamos.equipo',
    string='Equipo',
    required=True,
    ondelete='restrict',   # restrict | cascade | set null
    index=True,            # siempre recomendado en una clave foránea
)

# ── One2many: 1 equipo → N préstamos. NO crea columna aquí ────────
# Vive en la tabla del otro modelo; necesita su Many2one de vuelta
prestamo_ids = fields.One2many(
    comodel_name='equipo.prestamos.prestamo',
    inverse_name='equipo_id',   # el campo Many2one del otro lado
    string='Préstamos',
)

# ── Many2many: N ↔ N. Crea una tabla intermedia ───────────────────
etiqueta_ids = fields.Many2many(
    comodel_name='equipo.prestamos.etiqueta',
    relation='equipo_etiqueta_rel',   # opcional: Odoo lo genera si falta
    column1='equipo_id',
    column2='etiqueta_id',
    string='Etiquetas',
)

# ── Related: atajo a un campo de un registro relacionado ──────────
prestatario_email = fields.Char(
    related='prestatario_id.email',
    string='Email del prestatario',
    store=False,   # False = se lee al vuelo; True = se copia a una columna
    readonly=True,
)
