"""Diagnóstico del entorno de desarrollo de Odoo 19."""

import importlib
import os
import subprocess
import sys

ODOO_DIR = os.path.expanduser("~/Proyectos/odoo19-dev/odoo-19")
checks = []

# 1. Versión de Python
v = sys.version_info
checks.append(("Python 3.10+", v >= (3, 10), f"{v.major}.{v.minor}.{v.micro}"))

# 2. Dependencias Python de Odoo
for mod in ("psycopg2", "lxml", "PIL", "werkzeug", "passlib", "babel"):
    try:
        importlib.import_module(mod)
        checks.append((f"pip: {mod}", True, "OK"))
    except ImportError:
        checks.append((f"pip: {mod}", False, "NO INSTALADO"))

# 3. Odoo importable y en la versión correcta
try:
    sys.path.insert(0, ODOO_DIR)
    from odoo import release

    ok = release.version_info[0] == 19
    checks.append(("Odoo 19 importable", ok, release.version))
    checks.append(("MIN_PG_VERSION", True, str(release.MIN_PG_VERSION)))
except Exception as exc:  # noqa: BLE001
    checks.append(("Odoo 19 importable", False, str(exc)))

# 4. PostgreSQL
try:
    out = subprocess.run(["psql", "--version"], capture_output=True, text=True)
    checks.append(("psql", out.returncode == 0, out.stdout.strip()))
except FileNotFoundError:
    checks.append(("psql", False, "NO ENCONTRADO"))

# 5. wkhtmltopdf (necesario desde la página 15)
try:
    out = subprocess.run(["wkhtmltopdf", "--version"], capture_output=True, text=True)
    parcheado = "patched qt" in out.stdout.lower()
    detalle = out.stdout.strip() or "sin salida"
    checks.append(("wkhtmltopdf parcheado", parcheado, detalle))
except FileNotFoundError:
    checks.append(("wkhtmltopdf parcheado", False, "NO ENCONTRADO (pág. 15)"))

print("=" * 64)
print("DIAGNÓSTICO DEL ENTORNO — CURSO ODOO 19")
print("=" * 64)
for nombre, ok, detalle in checks:
    print(f"  {'✅' if ok else '❌'}  {nombre:<26} {detalle}")
print("=" * 64)
