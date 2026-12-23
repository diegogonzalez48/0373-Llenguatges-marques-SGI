#!/usr/bin/env bash
# Crea contrasenyes aleatòries i la configuració d'Odoo. No sobreescriu res.
set -euo pipefail
cd "$(dirname "$0")"

if [ -e config/odoo.conf ]; then
  echo "Ja hi ha config/odoo.conf: no toco res." >&2
  exit 1
fi

chmod 700 .                        # els altres usuaris de l'equip no hi entren
mkdir -p config secrets
clau_bd=$(openssl rand -hex 24)
printf '%s' "$clau_bd" > secrets/bd

cat > config/odoo.conf <<CONF
[options]
db_host = bd
db_user = odoo
db_password = $clau_bd
db_name = empresa
dbfilter = ^empresa$
list_db = False
admin_passwd = $(openssl rand -hex 24)
data_dir = /var/lib/odoo
CONF
chmod 644 secrets/bd config/odoo.conf   # els llegeixen els usuaris dels contenidors
echo "Fet. No pugis mai config/ ni secrets/ a un repositori."
