#!/bin/bash

set -e

ODOO_DIR="$HOME/Proyectos/odoo19-dev/odoo-19"
CONF="$HOME/Proyectos/odoo19-dev/odoo-curso/odoo.conf"
DB="odoo19-dev"
MOD="equipo_prestamos"
BIN="$ODOO_DIR/.venv/bin/python $ODOO_DIR/odoo-bin"

case "$1" in
  start)    $BIN -c "$CONF" --dev=xml ;;
  install)  $BIN -c "$CONF" -d "$DB" -i "${2:-$MOD}" --stop-after-init ;;
  update)   $BIN -c "$CONF" -d "${2:-$DB}" -u "${3:-$MOD}" --stop-after-init ;;
  shell)    $BIN -c "$CONF" shell -d "$DB" ;;
  scaffold) $BIN -c "$CONF" scaffold "$2" "$HOME/Proyectos/odoo19-dev/odoo-curso/addons" ;;
  test)     $BIN -c "$CONF" -d "$DB" -u "${2:-$MOD}" \
                  --test-enable --stop-after-init ;;
  *) echo "Uso: ./dev.sh {start|install|update|shell|scaffold|test} [modulo]" ;;
esac
