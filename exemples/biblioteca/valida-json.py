#!/usr/bin/env python3
"""Valida un document JSON amb un JSON Schema: valida-json.py ESQUEMA DOCUMENT"""
import json
import sys

from jsonschema import Draft202012Validator, FormatChecker

esquema, document = (json.load(open(f, encoding="utf-8")) for f in sys.argv[1:3])
validador = Draft202012Validator(esquema, format_checker=FormatChecker())

errors = list(validador.iter_errors(document))
for e in errors:
    print(f"{e.json_path}: {e.message}")
print(f"{sys.argv[2]}: {'NO és vàlid' if errors else 'vàlid'}")
sys.exit(1 if errors else 0)
