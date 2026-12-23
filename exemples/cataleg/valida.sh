#!/usr/bin/env bash
# Valida tots els catàlegs que li passes: valida.sh FITXER…
# Codi de sortida: 0 si tots són vàlids; 1 si n'hi ha cap de dolent.
set -uo pipefail
aqui=$(dirname "$0")
dolents=0

for f in "$@"; do
  case "$f" in
    *.xml)  xmllint --nonet --noout --schema "$aqui/cataleg.xsd" "$f" ;;
    *.json) python3 "$aqui/valida-json.py" "$aqui/cataleg.schema.json" "$f" ;;
    *)      echo "$f: format desconegut"; false ;;
  esac || dolents=$((dolents + 1))
done

echo "$# fitxers, $dolents rebutjats"
[ "$dolents" -eq 0 ]
