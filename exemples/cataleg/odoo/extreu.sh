#!/usr/bin/env bash
# Extreu els productes d'Odoo amb l'API JSON-2 i en fa un CSV: extreu.sh > productes.csv
# Cal la clau d'API a ODOO_CLAU. L'adreça es pot canviar amb ODOO_URL.
set -euo pipefail
: "${ODOO_CLAU:?Falta la clau: read -rs ODOO_CLAU; export ODOO_CLAU}"

# La clau es passa per un fitxer de configuració: a la línia d'ordres la veuria qualsevol amb ps.
curl --fail-with-body --silent --show-error \
  --config <(printf 'header = "Authorization: bearer %s"\n' "$ODOO_CLAU") \
  --json '{"domain": [["default_code", "!=", false]],
           "fields": ["default_code", "name", "list_price", "qty_available"],
           "order": "default_code"}' \
  "${ODOO_URL:-http://127.0.0.1:8069}/json/2/product.template/search_read" |
  jq -r '["ref", "nom", "preu", "estoc"],
         (.[] | [.default_code, .name, .list_price, .qty_available]) | @csv'
