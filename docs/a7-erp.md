# A7 · ERP: Odoo

<!-- carpeta: cataleg -->

> **RA7.** Efectua operacions amb sistemes empresarials de gestió d'informació realitzant tasques d'importació, integració, assegurament i extracció de la informació.

!!! tip "Teoria general"
    La teoria completa, amb els títols del currículum, és a [7. Sistemes de gestió empresarial](teoria/7-sge.md).

!!! abstract "A7 · ERP: Odoo (10 h, setmanes 29–33)"
    - **Pt7** Odoo en marxa, amb rols comprovats, el catàleg importat, una venda completa, un informe, una extracció per API i un manual d'explotació.
    - **Q7** Qüestionari i prova **Pe3** (setmana 33), del RA6 i el RA7.

`empresa.lab` deixa els fulls de càlcul. Has d'instal·lar un ERP, carregar-hi el catàleg de l'A5 i donar a cada persona el que necessita, i res més.

## 1. Triar

En grups de tres, compareu Odoo, ERPNext i Dolibarr, i un producte propietari a escollir. Un punt per criteri, amb l'enllaç d'on surt la dada.

| Criteri | Odoo Community |
| --- | --- |
| Llicència | LGPL v3; l'edició *Enterprise* és de pagament i afegeix aplicacions |
| Versió i suport | 20.0, setembre de 2026. Suport estàndard previst fins al setembre de 2029 |
| Localització | Mòdul `l10n_es`: pla comptable i impostos d'Espanya |
| Idioma | Català, amb parts sense traduir |
| Integració | API JSON-2, importació i exportació CSV i de fulls de càlcul |
| Sortida | Còpia completa de la base i exportació de cada llista |

Atenció al que és *Enterprise*: molts vídeos ensenyen pantalles que a *Community* no hi són.

## 2. Instal·lar

Necessites Docker CE ([Docker CE segur](https://diegogonzalez48.github.io/Docker-CE-Segur/)) i uns 4 GB de RAM lliures. Els fitxers són a `exemples/cataleg/odoo/`.

<!-- exemple: odoo/compose.yaml -->
```yaml title="compose.yaml"
# Odoo 20 Community + PostgreSQL 18 per a l'A7. Abans del primer cop: ./prepara.sh
name: erp

services:
  bd:
    image: postgres:18
    environment:
      POSTGRES_USER: odoo
      POSTGRES_DB: postgres
      POSTGRES_PASSWORD_FILE: /run/secrets/bd
    secrets: [bd]
    volumes:
      - bd:/var/lib/postgresql
    networks: [interna]            # cap port publicat
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo -d postgres"]
      interval: 5s
      retries: 20
    restart: unless-stopped

  web:
    image: odoo:20.0
    depends_on:
      bd:
        condition: service_healthy
    ports:
      - "127.0.0.1:8069:8069"      # només des d'aquest equip
    volumes:
      - dades:/var/lib/odoo        # fitxers adjunts
      - ./config:/etc/odoo:ro
    networks: [interna, sortida]
    restart: unless-stopped

networks:
  interna:
    internal: true
  sortida:

volumes:
  bd:
  dades:

secrets:
  bd:
    file: ./secrets/bd
```

Abans d'engegar, troba-hi aquestes cinc decisions i digues per què hi són:

1. PostgreSQL no publica cap port i és en una xarxa interna.
2. El port 8069 només escolta a `127.0.0.1`.
3. Les versions estan fixades: `odoo:20.0`, no `latest`.
4. Hi ha **dos** volums: la base i els fitxers adjunts.
5. La contrasenya no és al fitxer.

```bash title="Preparar i crear la base"
$ cd exemples/cataleg/odoo
$ ./prepara.sh
$ docker compose pull
$ read -rsp "Contrasenya per a admin@empresa.lab: " CLAU; echo
$ docker compose run --rm --entrypoint odoo web \
    db init --language ca_ES --country ES --username admin@empresa.lab --password "$CLAU" empresa
$ docker compose run --rm --entrypoint odoo web \
    module install -d empresa contacts sale_management stock
$ unset CLAU
$ docker compose up -d
```

Cada pas pot trigar un parell de minuts. Després, `http://127.0.0.1:8069`.

!!! warning "El país, el primer dia"
    `--country ES` fa que s'instal·li el pla comptable espanyol i l'euro. Sense país, Odoo carrega un pla genèric i dòlars, i canviar-ho amb factures fetes ja no es pot. Comprova-ho a *Facturació → Configuració*.

`prepara.sh` ha escrit una configuració amb tres línies de seguretat:

| Línia | Efecte |
| --- | --- |
| `list_db = False` | Ningú no pot copiar ni eliminar la base des de `/web/database/manager` |
| `dbfilter = ^empresa$` | El servidor només atén aquesta base |
| `admin_passwd` | Contrasenya mestra aleatòria, i no `admin` |

```bash title="Comprovar"
$ docker compose ps
$ docker compose logs web --tail 20
$ curl -s http://127.0.0.1:8069/web/database/manager | grep -o 'disabled by the administrator'
$ ss -ltn | grep 8069
```

L'última ha de dir `127.0.0.1:8069`. Si diu `0.0.0.0`, qualsevol equip de l'aula hi arriba.

| Avaria | Pista |
| --- | --- |
| `password authentication failed` | El volum `bd` es va crear amb una altra contrasenya |
| La pàgina no té estils | Encara s'està iniciant, o la instal·lació del mòdul es va tallar |
| `Permission denied: /etc/odoo/odoo.conf` | Permisos del fitxer de configuració |

## 3. Configurar

1. *Configuració → Empreses*: nom, NIF inventat, adreça i correu.
2. *Facturació → Configuració → Impostos*: hi ha l'IVA del 21 %, el 10 % i el 4 %? N'hi ha un per a béns (G) i un altre per a serveis (S).
3. Mira quins mòduls s'han instal·lat **sols**. Has demanat vendes i inventari, i ha portat facturació i molts més: és la integració.

Anota cada canvi al [registre de canvis](laboratori.md).

## 4. Rols

Primer la matriu, després el programa:

| Persona | Funció | Rol a Odoo | Ha de poder | No ha de poder |
| --- | --- | --- | --- | --- |
| Núria | Comercial | *Vendes / Usuari: només mostrar documents propis* | Fer pressupostos seus | Canviar preus, veure els d'altres |
| Marc | Magatzem | *Inventari / Usuari* | Preparar enviaments | Crear vendes, canviar preus, veure factures |
| Aina | Administració | *Comptabilitat / Facturació* i *Vendes / Usuari: Tots els documents* | Facturar les vendes de tothom | Configurar el sistema |
| Tu | Sistemes | *Administrador* | Tot | Fer-lo servir per a la feina de cada dia |

*Configuració → Usuaris i Empreses → Usuaris → Nou*. Com que el laboratori no envia correu, posa la contrasenya des del menú d'accions de l'usuari.

Els rols d'Odoo combinen tres coses:

| Peça | Decideix |
| --- | --- |
| Drets d'accés | Llegir, crear, modificar o eliminar, per a cada tipus de document |
| Regles de registre | Quines files |
| Grups que n'inclouen d'altres | *Administrador* de vendes inclou *Usuari* |

**Prova-ho.** Entra amb la Núria en una finestra privada i intenta: canviar el preu d'un producte, obrir la configuració, veure un pressupost d'una altra persona, exportar la llista de clients. Anota què passa a cada cas.

!!! warning "No veure un menú no vol dir no tenir-hi accés"
    El Marc no té el menú de vendes, però per preparar els enviaments el seu rol pot **llegir** comandes i fins i tot modificar-ne camps, i amb una clau d'API ho podria fer sense passar pel menú. El que mana són els drets d'accés, no el menú. Es comproven amb l'API (apartat 8).

!!! danger "🔒 Seguretat: exportar és un permís a part"
    A la fitxa d'usuari hi ha un permís anomenat *Exportar*. Per defecte, un usuari nou no el té. Qui el té es pot endur tots els clients en un fitxer: dona'l a qui ho necessiti de debò.

    Activa també l'**autenticació de dos factors** al compte d'administració: *Les meves preferències → Seguretat*.

## 5. Importar el catàleg

Agafa `productes-odoo.csv` de l'A5.

*Vendes → Productes → Productes*, el botó d'accions (la roda dentada) → **Importar** → **Pujar**.

Odoo reconeix les columnes pel nom i les tradueix: `list_price` és *Preus de venda*. Prem **Test**.

!!! danger "«Tot sembla correcte» i els preus estan multiplicats per cent"
    Amb l'idioma en català, l'assistent suposa que el **separador de milers és el punt** i el decimal, la coma. El nostre `189.00` es converteix en **18.900,00 €**, i la prova diu que tot sembla correcte, perquè 18900 és un nombre
    vàlid.

    Abans d'importar, a la columna de l'esquerra: *Separador de milers* → **Sense separador**; *Decimals Separator* → **Punt**. Torna a prémer **Test** i després **Importar**.

I sempre, comprova-ho com a l'A5: 8 productes, 1.914,35 €. L'ordinador portàtil ha de valer 749,00 €.

**Torna a importar el mateix fitxer.** Continua havent-hi vuit productes: la columna `id` (*ID externa*) els identifica, i Odoo els actualitza en lloc de duplicar-los. Per això, si t'has equivocat amb els preus, n'hi ha prou amb tornar-ho a
importar bé.

## 6. Una venda, de punta a punta

1. *Inventari*: posa 12 unitats de `SW-024` a mà.
2. Crea un client inventat, amb un correu `@example.org`.
3. Amb la Núria: pressupost de 2 commutadors → **Confirmar**.
4. Amb el Marc: valida l'enviament.
5. Amb l'Aina: **Crea factura** i confirma-la.

| Comprova | Ha de ser |
| --- | --- |
| Base imposable | 378,00 € |
| Total, amb IVA del 21 % | 457,38 € |
| Estoc de `SW-024` | 10 |

Has escrit la quantitat **una vegada** i l'han fet servir tres departaments. Dibuixa el recorregut i digues quin mòdul fa cada pas.

La factura es pot descarregar en PDF i també en XML, en format **UBL**. Obre l'XML: reconeixeràs els espais de noms de l'A1.

## 7. Informes

| Informe | Com |
| --- | --- |
| Pressupost en PDF | Des del document, menú d'imprimir |
| Vendes per producte i mes | *Vendes → Informes*, vista dinàmica |
| Productes amb poc estoc | *Inventari → Productes*, amb un filtre desat |

Tria'n un, escriu quina decisió ajuda a prendre i contrasta el total amb la suma dels documents. Si no quadra, mira els filtres i si inclou l'IVA.

## 8. Extreure dades amb l'API

L'aplicació web necessita els preus. No li donem la contrasenya de ningú: una **clau d'API**.

*Les meves preferències → Seguretat → Claus API → Create Read-only API Key*. Una clau té els permisos de la persona que la crea, una data de caducitat i, si és de només lectura, no pot modificar res. Es veu **una sola vegada**.

<!-- exemple: odoo/extreu.sh -->
```bash title="extreu.sh"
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
```

```bash
$ read -rs ODOO_CLAU; export ODOO_CLAU
$ ./extreu.sh > preus.csv
$ head -3 preus.csv
"ref","nom","preu","estoc"
"AP-006","Punt d'accés Wi-Fi 6",129.5,0.0
"CB-305","Cable Cat 6 & connectors RJ-45",84.9,0.0
```

L'adreça és sempre `/json/2/<model>/<mètode>`. Prova les tres negatives i anota el codi HTTP:

| Prova | Resposta |
| --- | --- |
| Una clau inventada | 401, `Invalid apikey` |
| Amb la clau normal de la Núria, `product.template/write` | 403, `You are not allowed to modify 'Product'` |
| Amb una clau de només lectura, `res.partner/create` | Error: `cannot execute INSERT in a read-only transaction` |

!!! note "Exemples antics"
    Molts tutorials fan servir XML-RPC (`/xmlrpc/2`). Continua funcionant a Odoo 20 però està obsolet, i se n'ha anunciat la retirada a Odoo 22. Per a codi nou, JSON-2.

## 9. Còpia i restauració

```bash title="La còpia inclou la base i els fitxers adjunts"
$ docker compose exec -T web odoo db dump empresa - > empresa-$(date +%F).zip
$ unzip -l empresa-*.zip | head
```

```bash title="Restaurar-la amb un altre nom, i comprovar-la"
$ docker compose cp empresa-$(date +%F).zip web:/tmp/copia.zip
$ docker compose exec web odoo db load --neutralize prova /tmp/copia.zip
$ docker compose exec bd psql -U odoo -d prova -c "SELECT count(*) FROM sale_order"
$ docker compose exec web odoo db drop prova
```

`--neutralize` desactiva els correus i les connexions amb altres sistemes: una còpia de prova no ha d'enviar factures als clients. El ZIP conté **totes** les dades de l'empresa: s'ha de guardar xifrat i fora d'aquest equip, com a
[0378](https://diegogonzalez48.github.io/0378-Seguretat-alta-disponibilitat/).

## 10. El manual d'explotació

En Markdown, de dues a quatre pàgines, amb aquests apartats:

1. Què és i on és: servidor, versions, volums, ports.
2. Arrencar, aturar i comprovar que funciona.
3. Còpia i restauració, amb el temps que has mesurat.
4. Alta i baixa d'un usuari, amb la matriu de rols.
5. Actualitzar: còpia, `docker compose pull`, `up -d`, comprovar, i com es torna enrere.
6. Avaries que has trobat i solució.

Dona'l a una altra parella. Han de poder restaurar el teu sistema **sense preguntar-te res**. On s'encallin, corregeix el manual.

## 11. Lliurament

**Pt7:** comparativa i tria raonada; instal·lació amb les comprovacions; registre de canvis; matriu de rols i les proves del que **no** es pot fer; importació amb recompte i suma, abans i després de corregir els separadors; la venda completa amb els tres
imports; un informe contrastat; `preus.csv` i les tres negatives de l'API; còpia restaurada i manual d'explotació provat per una altra parella. Cap contrasenya ni clau a les captures.

## Autoavaluació

??? question "Has fet `docker compose down -v`. Què has perdut?"
    Tot: `-v` elimina els volums. `down` sol, no.

??? question "La Núria marxa de l'empresa. Elimines el seu usuari?"
    No: es desactiva, i es revoquen les claus d'API. Els seus documents han de conservar qui els va fer.

??? question "La importació ha dit que tot era correcte. Per què comproves els preus?"
    Perquè el programa comprova que siguin nombres, no que siguin els bons.

??? question "Pots actualitzar d'Odoo 20 a 21 canviant l'etiqueta de la imatge?"
    No. Entre versions principals canvia l'estructura de la base i cal migrar-la. Dins de la 20.0, sí, amb còpia prèvia.

??? question "Al laboratori, el compte `odoo` de PostgreSQL és superusuari. És correcte per a producció?"
    No. La imatge de PostgreSQL ho fa així amb l'usuari inicial. Aquí la base no és accessible des de fora. A 0377 (A3) es crea un compte amb els permisos justos.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 7a Identifica els principals sistemes de gestió empresarial. | 1 |
| 7b Reconeix els avantatges dels sistemes de gestió d'informació empresarials. | 1, 6 |
| 7c Avalua les característiques de les aplicacions de gestió empresarial principals. | 1 |
| 7d Instal·la aplicacions de gestió de la informació empresarial. | 2 |
| 7e Configura i administra les aplicacions. | 3, 9 |
| 7f* Estableix i verifica mecanismes d'accés segur a la informació, amb comptes de mínim privilegi. | 2, 4, 8 |
| 7g Genera informes. | 7 |
| 7h Realitza procediments d'extracció d'informació per al tractament i la incorporació a diversos sistemes. | 5, 8 |
| 7i Elabora documents relatius a l'explotació de l'aplicació. | 10 |
