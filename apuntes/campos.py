# ── Texto ─────────────────────────────────────────────────────────
nombre = fields.Char(
    string='Nombre',        # etiqueta visible
    size=100,               # longitud máxima (validación Python, no SQL)
    required=True,          # NOT NULL en SQL + obligatorio en el formulario
    index=True,             # crea un índice SQL en la columna
    translate=True,         # el valor puede traducirse por idioma
)
descripcion = fields.Text(string='Descripción')         # texto multilínea
contenido = fields.Html(string='Contenido', sanitize=True)  # HTML enriquecido

# ── Numéricos ─────────────────────────────────────────────────────
cantidad = fields.Integer(string='Cantidad', default=0)
precio = fields.Float(string='Precio', digits=(12, 2))  # (total, decimales)
monto = fields.Monetary(string='Monto', currency_field='currency_id')
currency_id = fields.Many2one(
    'res.currency',
    default=lambda self: self.env.company.currency_id,
)

# ── Booleano ──────────────────────────────────────────────────────
activo = fields.Boolean(default=True)

# ── Fecha y hora ──────────────────────────────────────────────────
fecha = fields.Date(string='Fecha', default=fields.Date.today)
momento = fields.Datetime(string='Momento', default=fields.Datetime.now)

# ── Selección ─────────────────────────────────────────────────────
estado = fields.Selection(
    selection=[('borrador', 'Borrador'), ('hecho', 'Hecho')],
    string='Estado',
    default='borrador',
    required=True,
)

# ── Binarios ──────────────────────────────────────────────────────
imagen = fields.Image(string='Imagen', max_width=1024, max_height=1024)
adjunto = fields.Binary(string='Adjunto', attachment=True)

# ── Referencia genérica: puede apuntar a cualquier modelo ─────────
documento = fields.Reference(
    selection=[('res.partner', 'Contacto'), ('account.move', 'Factura')],
    string='Documento relacionado',
)
