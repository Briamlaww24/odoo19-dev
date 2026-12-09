{
    'name': "Gestion de Préstamos de Equipos",

    'summary': "Administra el prestamo de equipos a usuarios internos",

    'description': """
    Gestión de Préstamos de Equipos
    ================================
    Módulo educativo para administrar un catálogo de equipos (laptops,
    proyectores, cámaras) y registrar sus préstamos a usuarios internos
    (estudiantes, docentes, personal).

    Construido a lo largo del curso Odoo 19 — cada página añade una capa
    nueva: modelos, seguridad, vistas, lógica de negocio, reportes, API y
    despliegue.
    """,

    'author': "Curso Odoo 19",
    'website': "https://www.ute.edu.ec",
    'license': "LGPL-3",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Inventory',
    'version': '19.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'security/equipo_prestamos_groups.xml',
        'security/ir.model.access.csv',
        'views/equipo_views.xml',
    ],
    'installable': True,
    'application': True,
}
