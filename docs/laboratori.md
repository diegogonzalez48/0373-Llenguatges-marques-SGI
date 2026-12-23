# Laboratori i normes

Fins a l'A6 n'hi ha prou amb un terminal, un editor i un navegador. Tot es pot fer des de casa.

## 1. Què necessites

| Element | Per a què | Activitats |
| --- | --- | --- |
| Ubuntu 26.04 LTS: equip, màquina virtual o WSL | Eines de línia d'ordres | A1–A7 |
| [Visual Studio Code](https://code.visualstudio.com/) o [VSCodium](https://vscodium.com/), amb l'extensió XML de Red Hat | Editar i validar | A1–A7 |
| Firefox i un navegador basat en Chromium | Veure i depurar | A2, A3 |
| PostgreSQL 18, el del [laboratori de 0372](https://diegogonzalez48.github.io/0372-Gestio-bases-dades/laboratori/) | JSON i XML a la base | A6 |
| Docker CE i 8 GB de RAM a l'equip | Odoo | A7 |

## 2. Instal·lació

```bash
$ sudo apt update
$ sudo apt install git libxml2-utils xsltproc jq yamllint python3-yaml python3-jsonschema basex postgresql-client nodejs npm default-jre-headless
$ git clone https://github.com/diegogonzalez48/0373-Llenguatges-marques-SGI.git
$ cd 0373-Llenguatges-marques-SGI/exemples/cataleg
```

El validador d'HTML i CSS no és a Ubuntu:

```bash
$ npm install --prefix ~/eines vnu-jar
$ echo 'export PATH="$HOME/eines/node_modules/.bin:$PATH"' >> ~/.bashrc && . ~/.bashrc
$ vnu --version
```

Per a l'A6, digues on és el teu PostgreSQL. La contrasenya es demana i no queda a l'historial:

```bash
$ export PGHOST=127.0.0.1 PGUSER=postgres
$ read -rsp "Contrasenya: " PGPASSWORD; export PGPASSWORD
$ psql -c 'SELECT version()'
```

El primer cop que facis servir `basex`, dirà que crea un fitxer de configuració. També pot avisar que no troba alguna biblioteca opcional (`[warning] … Unable to locate`). Les dues coses són normals.

## 3. Els fitxers

| Fitxer de `exemples/cataleg/` | Què és | Activitat |
| --- | --- | --- |
| `cataleg.xml`, `.json`, `.yaml` | El mateix catàleg en tres formats | A1 |
| `errors/` | Vuit documents mal formats | A1 |
| `web/` | Pàgines, estil, guió i canal Atom | A2, A3 |
| `maliciosos.json` | Noms amb codi i fórmules | A3, A5 |
| `cataleg.dtd`, `.xsd`, `.schema.json` | Les tres descripcions | A4 |
| `cataleg-dolent.xml`, `.json` | Ben formats i no vàlids | A4 |
| `valida.sh`, `valida-json.py` | Validació | A4–A6 |
| `a-html.xsl`, `a-odoo.xsl` | Conversions | A5 |
| `odoo/` | ERP en contenidors | A7 |

El fil és un de sol: el catàleg s'escriu, es publica, es valida, es converteix, es desa i s'importa. **Treballa en una còpia teva**, amb els teus productes, no en els fitxers d'exemple.

```bash
$ cp -r exemples/cataleg ~/0373 && cd ~/0373 && git init
```

Un `git commit` després de cada pas que funciona et permet tornar enrere.

## 4. Registre de canvis

A l'A7 es configura un sistema. Cada canvi s'anota, amb el mateix format de 0377, 0378 i C037:

| Data i hora | Què | Per què | Comprovació | Com es desfà |
| --- | --- | --- | --- | --- |
| 12/04 10:20 | Usuària `nuria`, *Vendes / Usuari* | Alta de comercial | No pot canviar preus | Desactivar l'usuari |

## 5. Normes

!!! danger "Dades i ètica"
    1. **Cap dada personal real**: ni als catàlegs, ni a l'ERP, ni a les captures. Correus `@example.org`.
    2. Cap contrasenya ni clau d'API en un fitxer que es lliura o es puja a un repositori.
    3. Els validadors en línia són de tercers: només hi van els fitxers de pràctiques.
    4. Els servidors (web, PostgreSQL, Odoo) escolten a `127.0.0.1`.
    5. Els atacs dels apartats de seguretat (XSS, XXE) es proven **només** amb els teus fitxers i al teu equip.

## 6. Plantilla de l'informe

Objectiu, entorn i versions, procediment (pas, ordre, comprovació), proves amb casos que **han de fallar**, incidències, documentació consultada i declaració d'ús d'IA. L'informe de l'A2 i el de l'A5 porten un resum en anglès de cinc a
deu línies.
