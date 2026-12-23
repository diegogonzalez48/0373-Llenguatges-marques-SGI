# A6 · Emmagatzematge i consulta

<!-- carpeta: cataleg -->

> **RA6.** Gestiona la informació en formats d'intercanvi de dades analitzant i utilitzant tecnologies d'emmagatzematge i llenguatges de consulta.

!!! tip "Teoria general"
    La teoria completa, amb els títols del currículum, és a [6. Emmagatzematge d'informació](teoria/6-emmagatzematge.md).

!!! abstract "A6 · Emmagatzematge i consulta (10 h, setmanes 24–28)"
    - **Pt6** El mateix catàleg consultat com a fitxer, a PostgreSQL i a BaseX, amb la tria raonada.
    - **Q6** Qüestionari. La prova **Pe3** (setmana 33) també avalua el RA6.

Cada mes arriba un catàleg. Compres vol saber quins preus han pujat; administració, conservar el document original; el web, una consulta ràpida.

## 1. Tres camins

| | Fitxer | PostgreSQL | BaseX |
| --- | --- | --- | --- |
| Posar-ho en marxa | Res | Cal el servidor | Un paquet |
| Un document | Molt bé | Bé | Bé |
| Centenars de documents | Lent | Bé | Bé |
| Combinar amb clients i vendes | No | **Sí** | Difícil |
| Conservar el document exacte | **Sí** | En una columna de text | L'estructura, sí |
| Document amb text i marques barrejades | Sí | Malament | **Molt bé** |

Al final de l'activitat tornaràs a aquesta taula i hi posaràs exemples teus.

## 2. Consultar fitxers

<!-- prova -->
```bash title="XPath"
$ xmllint --xpath "string(//producte[@ref='SA-650']/nom)" cataleg.xml
SAI de 650 VA
$ xmllint --xpath "count(//producte[@categoria='xarxa' and estoc > 0])" cataleg.xml
2
$ xmllint --xpath "sum(//producte[@categoria='xarxa']/preu) div count(//producte[@categoria='xarxa'])" cataleg.xml
134.467
```

<!-- prova -->
```bash title="jq"
$ jq -r '.productes | max_by(.preu) | .nom' cataleg.json
Portàtil de 14 polzades
$ jq -c '.productes | group_by(.categoria)[] | {categoria: .[0].categoria, valor: (map(.preu * .estoc) | add)}' cataleg.json
{"categoria":"energia","valor":0}
{"categoria":"ordinador","valor":7977}
{"categoria":"periferic","valor":2544}
{"categoria":"xarxa","valor":4815}
```

`div` és la divisió a XPath, perquè `/` ja vol dir una altra cosa. Escriu, per a cada consulta, com seria en SQL: és el mateix pensament amb una altra sintaxi.

## 3. PostgreSQL: de document a taula

Fes servir el PostgreSQL del [laboratori de 0372](https://diegogonzalez48.github.io/0372-Gestio-bases-dades/laboratori/). Les ordres suposen que tens les variables `PGHOST`, `PGUSER` i `PGPASSWORD` posades; vegeu
[Laboratori](laboratori.md).

<!-- fitxer: taules.sql -->
```sql title="taules.sql"
CREATE TABLE cataleg_rebut (
    id       integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    rebut_el timestamptz NOT NULL DEFAULT now(),
    document xml NOT NULL                              -- l'original, sencer
);
CREATE TABLE productes (
    ref       text PRIMARY KEY CHECK (ref ~ '^[A-Z]{2}-[0-9]{3}$'),
    nom       text NOT NULL,
    categoria text NOT NULL,
    preu      numeric(8,2) NOT NULL CHECK (preu > 0),
    estoc     integer NOT NULL CHECK (estoc >= 0)
);
```

<!-- fitxer: importa-xml.sql -->
```sql title="importa-xml.sql"
\set contingut `cat cataleg.xml`
BEGIN;
INSERT INTO cataleg_rebut (document) VALUES (xmlparse(DOCUMENT :'contingut'));

INSERT INTO productes
SELECT x.*
FROM cataleg_rebut c,
     xmltable('/cataleg/producte' PASSING c.document
              COLUMNS ref       text    PATH '@ref',
                      nom       text    PATH 'nom',
                      categoria text    PATH '@categoria',
                      preu      numeric PATH 'preu',
                      estoc     integer PATH 'estoc') AS x
WHERE c.id = (SELECT max(id) FROM cataleg_rebut);
COMMIT;
```

<!-- prova -->
```bash
$ ./valida.sh cataleg.xml
cataleg.xml validates
1 fitxers, 0 rebutjats
$ createdb cataleg
$ psql -X -q -v ON_ERROR_STOP=1 -d cataleg -f taules.sql -f importa-xml.sql
$ psql -X -d cataleg -c "SELECT categoria, count(*), sum(preu * estoc) AS valor FROM productes GROUP BY categoria ORDER BY categoria"
 categoria | count |  valor
-----------+-------+---------
 energia   |     1 |    0.00
 ordinador |     2 | 7977.00
 periferic |     2 | 2544.00
 xarxa     |     3 | 4815.00
(4 rows)
```

- Es valida **abans**. Les restriccions de la taula són la segona barrera.
- `:'contingut'` posa el fitxer com a **valor**, amb les cometes ben tancades. No es construeix mai l'SQL enganxant text.
- Es desa l'original i, a més, les columnes que es consulten.
- `BEGIN` i `COMMIT`: o entra tot, o no entra res.

### El catàleg del mes següent, en JSON

El de gener puja un preu i porta un producte nou:

<!-- fitxer: gener.json -->
```json title="gener.json"
[
  {"ref": "SW-024", "nom": "Commutador gestionable de 24 ports", "categoria": "xarxa", "preu": 199, "estoc": 9},
  {"ref": "RT-001", "nom": "Encaminador Wi-Fi 7", "categoria": "xarxa", "preu": 219, "estoc": 4}
]
```

<!-- fitxer: importa-json.sql -->
```sql title="importa-json.sql"
\set contingut `cat gener.json`
CREATE TEMP TABLE nous AS
SELECT * FROM jsonb_to_recordset(:'contingut'::jsonb)
         AS x(ref text, nom text, categoria text, preu numeric, estoc integer);

SELECT n.ref, p.preu AS abans, n.preu AS ara
FROM nous n LEFT JOIN productes p USING (ref)
WHERE p.preu IS DISTINCT FROM n.preu
ORDER BY n.ref;

INSERT INTO productes (ref, nom, categoria, preu, estoc)
SELECT ref, nom, categoria, preu, estoc FROM nous
ON CONFLICT (ref) DO UPDATE SET preu = excluded.preu, estoc = excluded.estoc;
```

<!-- prova -->
```bash title="Primer es veu què canviarà; després es canvia"
$ psql -X -q -v ON_ERROR_STOP=1 -d cataleg -f importa-json.sql
  ref   | abans  | ara
--------+--------+-----
 RT-001 |        | 219
 SW-024 | 189.00 | 199
(2 rows)
$ psql -X -At -d cataleg -c "SELECT count(*) FROM productes"
9
```

`ON CONFLICT` actualitza el producte si ja hi és. Executar-ho dues vegades dona el mateix resultat.

## 4. PostgreSQL: de taula a document

<!-- fitxer: exporta.sql -->
```sql title="exporta.sql"
SELECT jsonb_pretty(jsonb_build_object(
         'data', current_date,
         'productes', jsonb_agg(to_jsonb(p) - 'estoc' ORDER BY ref)))
FROM productes p WHERE categoria = 'energia';
```

<!-- fitxer: exporta-xml.sql -->
```sql title="exporta-xml.sql"
SELECT xmlroot(
         xmlelement(name cataleg,
           xmlattributes('empresa.lab' AS proveidor, date '2027-01-04' AS data, 'EUR' AS moneda),
           xmlagg(xmlelement(name producte, xmlattributes(ref, categoria),
                             xmlforest(nom, preu, estoc)) ORDER BY ref)),
         version '1.0')
FROM productes;
```

<!-- prova -->
```bash title="Exportar, i validar el que s'ha exportat"
$ psql -X -At -d cataleg -f exporta.sql | jq '.productes[0]'
{
  "nom": "SAI de 650 VA",
  "ref": "SA-650",
  "preu": 79.00,
  "categoria": "energia"
}
$ psql -X -At -d cataleg -f exporta-xml.sql > exportat.xml
$ ./valida.sh exportat.xml
exportat.xml validates
1 fitxers, 0 rebutjats
$ dropdb cataleg
```

La volta completa: el document que surt de la base compleix el mateix esquema que el que hi va entrar. `- 'estoc'` treu una clau: s'exporta **només** el que necessita qui ho rep.

## 5. BaseX: una base nativa

<!-- prova -->
```bash title="Crear i preguntar"
$ basex -c "CREATE DB cataleg cataleg.xml"
$ basex -i cataleg '//producte[estoc = 0]/nom/string()'
Punt d'accés Wi-Fi 6
SAI de 650 VA
```

<!-- fitxer: resum.xq -->
```xquery title="resum.xq"
<resum>{
  for $p in //producte
  let $c := string($p/@categoria)
  group by $c
  order by sum($p/(preu * estoc)) descending
  return <categoria nom="{$c}" productes="{count($p)}" valor="{sum($p/(preu * estoc))}"/>
}</resum>
```

<!-- prova -->
```bash
$ basex -i cataleg resum.xq
<resum><categoria nom="ordinador" productes="2" valor="7977"/><categoria nom="xarxa" productes="3" valor="4815"/><categoria nom="periferic" productes="2" valor="2544"/><categoria nom="energia" productes="1" valor="0"/></resum>
```

XQuery construeix directament un document nou. Compara els totals amb els de l'apartat 3: han de ser iguals.

<!-- prova -->
```bash title="Modificar"
$ basex -i cataleg 'replace value of node //producte[@ref="SW-024"]/preu with "199.00"'
$ basex -i cataleg 'delete node //producte[@ref="SA-650"]'
$ basex -i cataleg 'insert node <producte ref="RT-001" categoria="xarxa"><nom>Encaminador Wi-Fi 7</nom><preu>219.00</preu><estoc>4</estoc></producte> into /cataleg'
$ basex -i cataleg 'count(//producte), string(//producte[@ref="SW-024"]/preu)'
8
199.00
```

Amb `basexgui` tens el mateix amb finestres: l'editor, el resultat i un mapa del document.

<!-- prova -->
```bash title="Copiar, perdre-ho i recuperar-ho"
$ basex -c "CREATE BACKUP cataleg"
$ basex -i cataleg 'delete node //producte'
$ basex -i cataleg 'count(//producte)'
0
$ basex -c "RESTORE cataleg"
$ basex -i cataleg 'count(//producte)'
8
$ mkdir -p sortida && basex -c "OPEN cataleg; EXPORT sortida" && ./valida.sh sortida/cataleg.xml
sortida/cataleg.xml validates
1 fitxers, 0 rebutjats
$ basex -c "DROP BACKUP cataleg; DROP DB cataleg"
```

La còpia (`BACKUP`) és per restaurar a BaseX; l'exportació, per portar les dades a un altre lloc. Són coses diferents i calen totes dues.

!!! danger "🔒 Seguretat: si l'obres a la xarxa"
    Aquí BaseX treballa com a programa local. Si engegues el servidor (`basexserver`, `basexhttp`), canvia la contrasenya d'`admin` abans i no obris el port a tota l'aula. I no enganxis mai el que escriu un usuari dins d'una consulta:
    passa-ho com a variable, amb `basex -b nom=valor`.

## 6. Lliurament

**Pt6:** sis consultes sobre el teu catàleg, cadascuna amb XPath o `jq` i amb SQL; importació de l'XML i del JSON del mes següent, amb la llista de canvis; exportació validada; les mateixes dades a BaseX, amb dues consultes XQuery, una de
les quals agrupi, tres modificacions, còpia i restauració; la taula de l'apartat 1 amb els teus exemples i la tria raonada per a tres casos que donarà el professorat.

## Autoavaluació

??? question "Per què es desa l'XML original si les dades ja són a la taula?"
    Per poder demostrar què es va rebre i per recuperar dades que no s'havien passat a columnes.

??? question "El mateix catàleg s'importa dues vegades per error. Què passa?"
    A l'apartat 3, l'XML falla per la clau primària i la transacció no desa res. El JSON, amb `ON CONFLICT`, queda igual.

??? question "`basex -i cataleg` no veu els canvis que has fet a `cataleg.xml`. És un error?"
    No. La base té la seva pròpia còpia. S'ha de tornar a crear o modificar.

??? question "Quan triaries una columna `jsonb`?"
    Per a la part que varia: les característiques d'un monitor i d'un cable no són les mateixes.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 6a Identifica els mètodes principals d'emmagatzematge de la informació utilitzats en documents d'intercanvi de dades. | 1 |
| 6b Identifica els avantatges i els inconvenients d'emmagatzemar informació en formats d'intercanvi de dades. | 1, 6 |
| 6c Estableix tecnologies eficients d'emmagatzematge d'informació en funció de les característiques. | 1, 6 |
| 6d Identifica llenguatges i eines per al tractament i emmagatzematge d'informació i la seva inclusió en documents d'intercanvi de dades. | 2–5 |
| 6e Utilitza llenguatges de consulta i manipulació en documents d'intercanvi de dades. | 2, 5 |
| 6f Utilitza sistemes gestors de bases de dades relacionals en l'emmagatzematge d'informació en formats d'intercanvi de dades. | 3 |
| 6g Utilitza tècniques específiques per a crear documents d'intercanvi de dades a partir d'informació emmagatzemada en bases de dades relacionals. | 4 |
| 6h Identifica les característiques dels sistemes. | 1, 5 |
| 6i Utilitza eines per gestionar la informació emmagatzemada en bases de dades natives. | 5 |
