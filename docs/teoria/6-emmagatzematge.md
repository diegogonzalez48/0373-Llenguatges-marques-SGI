# 6. Emmagatzematge d'informació

<!-- carpeta: biblioteca -->

!!! abstract "Resultat d'aprenentatge"
    **RA6.** Gestiona la informació en formats d'intercanvi de dades analitzant i utilitzant tecnologies d'emmagatzematge i llenguatges de consulta.

    A la pràctica: [Guia del laboratori · A6](../a6-emmagatzematge.md).

## 6.1 Sistemes d'emmagatzematge d'informació. Característiques. Tecnologies

Un document XML o JSON serveix per **transportar** dades. Quan se n'acumulen molts, o s'han de consultar sovint, cal decidir on es desen.

### Mètodes

| Mètode | Com es desa | Tecnologies |
| --- | --- | --- |
| **Fitxers** | Un document per fitxer, en carpetes | Sistema de fitxers, repositori Git, emmagatzematge d'objectes |
| **Relacional, desmuntat** (*shredding*) | Cada dada, a la seva columna; el document es reconstrueix quan cal | PostgreSQL, MariaDB, Oracle, SQL Server |
| **Relacional, sencer** | El document en una columna de tipus `xml` o `jsonb` | PostgreSQL, Oracle, SQL Server, Db2 |
| **Base nativa XML** | El document és la unitat, indexat per l'estructura | BaseX, eXist-db, MarkLogic |
| **Base documental** | Documents JSON o semblants en col·leccions | MongoDB, CouchDB |

### Avantatges i inconvenients de desar en format d'intercanvi

| Avantatges | Inconvenients |
| --- | --- |
| No cal dissenyar taules abans | Ocupa més: els noms es repeteixen a cada document |
| Estructura variable: cada document pot ser diferent | Sense esquema, l'ordre depèn de la disciplina de cadascú |
| Es conserva l'original, amb la signatura si en té | Dades repetides: canviar el nom d'un autor vol dir tocar molts documents |
| Es recupera un document sencer d'una sola lectura | Relacionar documents és més difícil que en SQL |
| Llegible sense el programa que l'ha creat | Els càlculs sobre molts documents són més lents |

### Quin triar

| Característica de les dades | Tecnologia |
| --- | --- |
| Estructura fixa, moltes relacions, càlculs | Taules relacionals |
| Taules, amb una part que varia (característiques d'un producte) | Relacional amb una columna `jsonb` |
| Documents llargs amb text i marques: lleis, manuals, edicions de textos | Base nativa XML |
| Documents independents, amb estructura que canvia sovint | Base documental |
| Pocs documents que es llegeixen sencers: configuracions | Fitxers, amb control de versions |
| S'ha de conservar exactament el que es va rebre: factures | L'original desat, més les dades importants en columnes |

Aquesta última combinació és molt habitual: el document sencer com a prova, i les columnes per consultar.

### Característiques dels sistemes

| | Relacional | Nativa XML | Documental |
| --- | --- | --- | --- |
| Unitat | Fila | Document XML | Document JSON |
| Agrupació | Taula | Base o col·lecció | Col·lecció |
| Esquema | Obligatori | Opcional | Opcional |
| Llenguatge | SQL | XPath i XQuery (W3C) | Propi de cada sistema |
| Índexs | Per columna | De text, d'atributs i de text complet | Per camp |
| Transaccions | Completes | Sí, amb diferències segons el sistema | Sí, amb diferències segons el sistema |

## 6.2 Llenguatges de consulta i manipulació en documents

| Llenguatge | Sobre | Per a |
| --- | --- | --- |
| **XPath** | XML | Assenyalar nodes i calcular valors |
| **XQuery** | XML (i JSON, des de la 3.1) | Consultar, combinar i construir documents |
| **XQuery Update Facility** | XML | Inserir, modificar i eliminar |
| **SQL/XML** | Relacional | XML dins de SQL |
| **SQL/JSON** | Relacional | JSON dins de SQL |
| **JSONPath** (RFC 9535) | JSON | Assenyalar valors |
| **jq** | JSON | Consultar i transformar a la línia d'ordres |

### XPath

Una ruta és una seqüència de **passos** separats per `/`. Cada pas té un **eix**, una **prova de node** i, si cal, **predicats**.

```text
 /biblioteca/llibre[@categoria='dades']/titol
  └──pas 1──┘└─────────pas 2──────────┘└pas 3┘
              node   predicat
```

| Forma curta | Eix | Significat |
| --- | --- | --- |
| `titol` | `child::titol` | Fills |
| `@any` | `attribute::any` | Atributs |
| `//titol` | `descendant-or-self` | A qualsevol nivell |
| `..` | `parent::node()` | El pare |
| | `following-sibling::llibre` | Els germans que venen després |
| | `ancestor::biblioteca` | Avantpassats |

| Funció | Resultat |
| --- | --- |
| `count(n)`, `sum(n)` | Nombre i suma |
| `contains(a, b)`, `starts-with(a, b)` | Cerca en un text |
| `normalize-space(a)` | Treu els espais sobrers |
| `position()`, `last()` | Posició i última posició |
| `not(…)` | Negació |

<!-- prova -->
```bash
$ xmllint --xpath "//llibre[@categoria='dades']/titol/text()" biblioteca.xml
SQL pas a pas
El model relacional
$ xmllint --xpath "count(//llibre[not(preu)])" biblioteca.xml
1
$ xmllint --xpath "sum(//preu)" biblioteca.xml
200.4
$ xmllint --xpath "string(//llibre[autor='Sofia Keller'][last()]/titol)" biblioteca.xml
Tallafocs i VPN
```

!!! warning "`not(a = b)` i `a != b` no són el mateix"
    Amb diversos valors, `autor != 'Elena Riu'` vol dir «hi ha **algun** autor que no és l'Elena», i inclou els llibres que ha escrit amb algú altre. Per dir «l'Elena no n'és autora» cal
    `not(autor = 'Elena Riu')`.

### XQuery i les expressions FLWOR

XQuery inclou XPath i hi afegeix l'expressió **FLWOR**, que es llegeix *flower*. Fa el paper del `SELECT`.

| Clàusula | Funció | SQL |
| --- | --- | --- |
| `for` | Recorre | `FROM` |
| `let` | Dona nom a un resultat | `WITH` |
| `where` | Filtra | `WHERE` |
| `order by` | Ordena | `ORDER BY` |
| `return` | Construeix el resultat | `SELECT` |

Des de la versió 3.0 hi ha també `group by`.

## 6.3 Consulta i manipulació d'informació

### Consultar

<!-- fitxer: recents.xq -->
```xquery title="recents.xq"
for $l in doc("biblioteca.xml")//llibre
where $l/@any >= 2020 and $l/preu
order by xs:decimal($l/preu) descending
return <llibre preu="{$l/preu}">{$l/titol/text()}</llibre>
```

<!-- prova -->
```bash
$ basex recents.xq
<llibre preu="41.90">Criptografia pràctica</llibre>
<llibre preu="39.00">Tallafocs i VPN</llibre>
<llibre preu="35.00">Linux al servidor</llibre>
<llibre preu="28.00">SQL pas a pas</llibre>
```

Agrupar i calcular:

<!-- fitxer: categories.xq -->
```xquery title="categories.xq"
for $l in doc("biblioteca.xml")//llibre
let $c := string($l/@categoria)
group by $c
order by $c
return $c || ": " || count($l) || " llibres, " || sum($l/preu) || " €"
```

<!-- prova -->
```bash
$ basex categories.xq
dades: 2 llibres, 52 €
general: 1 llibres, 0 €
seguretat: 1 llibres, 41.9 €
sistemes: 1 llibres, 35 €
xarxes: 2 llibres, 71.5 €
```

- Els claudàtors `{…}` fan que s'avaluï l'expressió dins d'un XML literal. Sense, sortiria el text `$l/titol`.
- El contingut d'un element sense esquema és **text**: per ordenar com a nombre es converteix amb `xs:decimal`.
- Una combinació entre documents és un `for` amb dues variables i un `where`, com una composició d'SQL.

### Modificar

| Operació | XQuery Update | `jq` |
| --- | --- | --- |
| Inserir | `insert node <a/> into $x` | `.llibres += [{…}]` |
| Canviar un valor | `replace value of node $x with 30` | `.preu = 30` |
| Canviar un node | `replace node $x with <b/>` | |
| Reanomenar | `rename node $x as "c"` | |
| Eliminar | `delete node $x` | `del(.preu)` |

Sobre un fitxer, l'expressió `copy … modify … return` treballa amb una còpia i deixa l'original igual:

<!-- fitxer: rebaixa.xq -->
```xquery title="rebaixa.xq"
copy $b := doc("biblioteca.xml")
modify (
  replace value of node $b//llibre[@id = "L2"]/preu with "25.00",
  delete node $b//llibre[@any < 2021]
)
return $b//llibre/titol
```

<!-- prova -->
```bash
$ basex rebaixa.xq
<titol>SQL pas a pas</titol>
<titol>Criptografia pràctica</titol>
<titol>Linux al servidor</titol>
```

### Injecció

Construir una expressió XPath o XQuery enganxant el que escriu un usuari té el mateix perill que fer-ho amb SQL: `' or '1'='1` canvia el sentit de la condició. S'evita passant els valors com a **variables**,
separats del codi de la consulta.

## 6.4 Importació i exportació de bases de dades relacionals en diferents formats

Els exemples són per a PostgreSQL. Cada SGBD té funcions equivalents.

### De taules a documents

<!-- prova -->
```bash title="Prepara la base dels exemples"
$ createdb teoria6
$ psql -X -q -d teoria6 -c "CREATE TABLE llibres (id int PRIMARY KEY, titol text NOT NULL, categoria text, preu numeric(6,2))"
$ psql -X -q -d teoria6 -c "INSERT INTO llibres VALUES (1, 'Introducció a les xarxes', 'xarxes', 32.50), (4, 'Història de la informàtica', 'general', NULL), (6, 'Tallafocs i VPN', 'xarxes', 39.00)"
```

<!-- fitxer: a-json.sql -->
```sql title="a-json.sql"
SELECT json_agg(json_build_object('id', id, 'titol', titol, 'preu', preu) ORDER BY id)
FROM llibres;
```

<!-- fitxer: a-xml.sql -->
```sql title="a-xml.sql"
SELECT xmlelement(name biblioteca,
         xmlagg(xmlelement(name llibre, xmlattributes(id),
                           xmlforest(titol, preu)) ORDER BY id))
FROM llibres;
```

<!-- prova -->
```bash
$ psql -X -At -d teoria6 -f a-json.sql
[{"id" : 1, "titol" : "Introducció a les xarxes", "preu" : 32.50}, {"id" : 4, "titol" : "Història de la informàtica", "preu" : null}, {"id" : 6, "titol" : "Tallafocs i VPN", "preu" : 39.00}]
$ psql -X -At -d teoria6 -f a-xml.sql
<biblioteca><llibre id="1"><titol>Introducció a les xarxes</titol><preu>32.50</preu></llibre><llibre id="4"><titol>Història de la informàtica</titol></llibre><llibre id="6"><titol>Tallafocs i VPN</titol><preu>39.00</preu></llibre></biblioteca>
```

El valor nul surt com a `null` en JSON i, amb `xmlforest`, l'element **no hi és**: en XML, absent vol dir «sense valor».

| Funció | Fa |
| --- | --- |
| `json_build_object`, `row_to_json` | Una fila a objecte |
| `json_agg` | Moltes files a llista |
| `xmlelement`, `xmlattributes`, `xmlforest` | Element, atributs, grup d'elements |
| `xmlagg` | Moltes files, una darrere l'altra |

### De documents a taules

<!-- fitxer: de-xml.sql -->
```sql title="de-xml.sql"
SELECT x.*
FROM xmltable('/biblioteca/llibre'
       PASSING xmlparse(DOCUMENT '<biblioteca><llibre id="7"><titol>El model relacional</titol><preu>24.00</preu></llibre>
                                  <llibre id="8"><titol>Sense preu</titol></llibre></biblioteca>')
       COLUMNS id    int  PATH '@id',
               titol text PATH 'titol',
               preu  numeric PATH 'preu') AS x;
```

<!-- fitxer: de-json.sql -->
```sql title="de-json.sql"
SELECT *
FROM jsonb_to_recordset('[{"id": 7, "titol": "El model relacional", "preu": 24},
                          {"id": 8, "titol": "Sense preu"}]')
     AS x(id int, titol text, preu numeric);
```

<!-- prova -->
```bash
$ psql -X -d teoria6 -f de-xml.sql
 id |        titol        | preu
----+---------------------+-------
  7 | El model relacional | 24.00
  8 | Sense preu          |
(2 rows)
$ psql -X -d teoria6 -f de-json.sql
 id |        titol        | preu
----+---------------------+------
  7 | El model relacional |   24
  8 | Sense preu          |
(2 rows)
```

Amb un `INSERT INTO … SELECT …` davant, les files van a una taula. PostgreSQL 17 i posteriors tenen també `JSON_TABLE`, que és l'equivalent estàndard de `xmltable`.

### Desar el document sencer

<!-- fitxer: sencer.sql -->
```sql title="sencer.sql"
CREATE TABLE fitxes (id int PRIMARY KEY, dades jsonb NOT NULL);
INSERT INTO fitxes VALUES
  (1, '{"titol": "SQL pas a pas", "autors": ["Marc Dalmau"], "pagines": 310}'),
  (2, '{"titol": "Tallafocs i VPN", "autors": ["Elena Riu", "Sofia Keller"]}');

SELECT id, dades->>'titol' AS titol, jsonb_array_length(dades->'autors') AS autors
FROM fitxes
WHERE dades @> '{"autors": ["Elena Riu"]}';
```

<!-- prova -->
```bash
$ psql -X -q -d teoria6 -f sencer.sql
 id |      titol      | autors
----+-----------------+--------
  2 | Tallafocs i VPN |      2
(1 row)
$ dropdb teoria6
```

| Operador | Torna |
| --- | --- |
| `->` | Un valor JSON |
| `->>` | Text |
| `@>` | Cert si conté l'altre document. Un índex GIN l'accelera |
| `@?`, `@@` | Consultes amb JSONPath |

`json` guarda el text tal com ha arribat; `jsonb`, una forma binària, més ràpida de consultar i que admet índexs, però que no conserva els espais, l'ordre de les claus ni les claus repetides.

### Altres vies

- CSV amb `COPY`: el camí més ràpid per a moltes files.
- `mariadb --xml` i `mariadb-dump --xml`.
- Eines gràfiques: DBeaver exporta a CSV, JSON, XML i SQL.

## 6.5 Eines de tractament i emmagatzematge d'informació en sistemes nadius

Una base de dades **nativa** té el document com a unitat d'emmagatzematge i en conserva l'estructura: es consulta amb un llenguatge fet per a documents, i no es tradueix a taules.

| Sistema | Tipus | Llicència | Característiques |
| --- | --- | --- | --- |
| **BaseX** | Nativa XML | Lliure (BSD) | Lleugera, entorn gràfic, XQuery i actualitzacions, servidor i API REST |
| **eXist-db** | Nativa XML | Lliure (LGPL) | Pensada per publicar aplicacions web amb XQuery |
| **MarkLogic** | Nativa XML i JSON | Propietària | Grans organitzacions |
| **MongoDB** | Documental | SSPL (codi disponible, no aprovada per l'OSI) | Molt estesa; consultes amb objectes JSON |
| **CouchDB** | Documental | Lliure (Apache 2.0) | API HTTP i replicació entre nodes |

Què aporten respecte a una carpeta de fitxers:

- **Índexs**: no cal llegir tots els documents per trobar-ne un.
- **Concurrència**: diversos usuaris alhora sense trepitjar-se.
- **Permisos** i usuaris.
- **Còpies** coherents mentre es treballa.

## 6.6 Emmagatzematge i manipulació d'informació en sistemes nadius

### Cicle de treball

<!-- prova -->
```bash title="Crear la base a partir del document"
$ basex -c "CREATE DB biblioteca biblioteca.xml"
$ basex -i biblioteca "count(//llibre)"
7
```

Un cop creada, les dades són a la base: canviar `biblioteca.xml` ja no hi té cap efecte.

<!-- prova -->
```bash title="Modificar i comprovar"
$ basex -i biblioteca 'insert node <llibre id="L8" categoria="general" any="2026"><titol>Ètica digital</titol><autor>Omar Haddad</autor></llibre> into /biblioteca'
$ basex -i biblioteca 'replace value of node //llibre[@id="L2"]/preu with "26.50"'
$ basex -i biblioteca 'count(//llibre), string(//llibre[@id="L2"]/preu)'
8
26.50
```

<!-- prova -->
```bash title="Exportar i copiar"
$ mkdir -p sortida
$ basex -c "OPEN biblioteca; EXPORT sortida"
$ xmllint --noout --schema biblioteca.xsd sortida/biblioteca.xml
sortida/biblioteca.xml validates
$ basex -c "CREATE BACKUP biblioteca"
$ basex -c "DROP DB biblioteca; RESTORE biblioteca"
$ basex -i biblioteca 'count(//llibre)'
8
```

La base no obliga a complir l'esquema: es valida abans de desar i després d'exportar.

### Índexs

BaseX crea índexs del text i dels atributs. Després de modificar dades s'han d'actualitzar amb `OPTIMIZE`. L'índex de **text complet**, per cercar paraules dins de textos llargs, és opcional.

### En una base documental

Les operacions són les mateixes amb una altra sintaxi. A MongoDB:

```javascript
db.llibres.insertOne({ titol: "Ètica digital", autors: ["Omar Haddad"], any: 2026 })
db.llibres.find({ any: { $gte: 2020 } }, { titol: 1 }).sort({ any: -1 })
db.llibres.updateOne({ titol: "Ètica digital" }, { $set: { preu: 22 } })
db.llibres.deleteOne({ titol: "Ètica digital" })
```

### Seguretat

- Contrasenya d'administració pròpia i cap port obert a la xarxa si no cal. Les bases documentals accessibles des d'internet sense autenticació són una font coneguda de fuites de dades.
- Un compte per aplicació, amb els permisos mínims.
- Còpies fora del servidor, i restaurades de tant en tant per comprovar que serveixen.

## Complements

### Teorema CAP i consistència

En un sistema repartit entre diversos nodes, quan es talla la comunicació s'ha de triar entre continuar responent (**disponibilitat**) o respondre només dades segures (**consistència**). Moltes bases documentals permeten
triar-ho per operació. Es desenvolupa a [0377, bloc 5](https://diegogonzalez48.github.io/0377-Administracio-SGBD/teoria/5-distribuides/).

## Aprofundiment

### Una injecció en XPath

Una aplicació antiga desa els usuaris en XML i comprova l'entrada enganxant el que escriu la persona:

<!-- fitxer: usuaris.xml -->
```xml title="usuaris.xml"
<usuaris><u nom="nuria" clau="clau-inventada-1"/><u nom="admin" clau="clau-inventada-2"/></usuaris>
```

<!-- fitxer: entra.sh -->
```bash title="entra.sh (malament)"
n=$(xmllint --xpath "count(//u[@nom='$1' and @clau='$2'])" usuaris.xml)
[ "$n" -gt 0 ] && echo "Benvingut, $1" || echo "Accés denegat"
```

<!-- fitxer: entra.xq -->
```xquery title="entra.xq (bé: els valors són variables)"
declare variable $nom external;
declare variable $clau external;
if (doc("usuaris.xml")//u[@nom = $nom and @clau = $clau]) then "Benvingut, " || $nom else "Accés denegat"
```

<!-- prova -->
```bash
$ bash entra.sh admin dolenta
Accés denegat
$ bash entra.sh admin "' or '1'='1"
Benvingut, admin
$ basex -bnom=admin "-bclau=' or '1'='1" entra.xq
Accés denegat
```

El segon intent ha entrat com a `admin` **sense saber la clau**. Amb variables, les cometes són només text. I hi ha un segon error que la consulta parametritzada no arregla: les contrasenyes no es desen **mai** llegibles, sinó amb un resum lent.

### Document o taula, amb xifres

Cent mil llibres a PostgreSQL:

| | Columna `jsonb` | Columnes normals |
| --- | --- | --- |
| Espai | 19 MB | **9 MB** |
| Sumar tots els preus | 20 ms | **9 ms** |
| Buscar els d'un autor, sense índex | 20,3 ms | — |
| Buscar els d'un autor, amb índex GIN | **0,22 ms** | — |

- Els noms dels camps es repeteixen a cada document: el doble d'espai.
- Per sumar, cada preu s'ha de treure del document i convertir.
- Amb un **índex**, buscar dins de documents passa a ser gairebé instantani.

```sql
CREATE INDEX ON fitxes USING gin (dades jsonb_path_ops);
```

La regla: les dades que **tots** els registres tenen i que es calculen, en columnes. El que varia d'un a l'altre, en `jsonb`.

### Combinar dos documents

<!-- fitxer: prestecs6.xml -->
```xml title="prestecs6.xml"
<prestecs>
  <prestec llibre="L6" soci="B-0012" dies="25"/>
  <prestec llibre="L2" soci="B-0047" dies="3"/>
  <prestec llibre="L6" soci="B-0047" dies="8"/>
</prestecs>
```

<!-- fitxer: combina.xq -->
```xquery title="combina.xq"
<informe>{
  for $l in doc("biblioteca.xml")//llibre
  let $p := doc("prestecs6.xml")//prestec[@llibre = $l/@id]
  let $n := count($p)
  where $n > 0
  order by $n descending, $l/titol
  return <llibre titol="{$l/titol}" vegades="{$n}" mitjana="{round(avg($p/@dies), 1)}">{
    $p[@dies > 21] ! <retard soci="{@soci}" dies="{@dies - 21}"/>
  }</llibre>
}</informe>
```

<!-- prova -->
```bash
$ basex combina.xq
<informe><llibre titol="Tallafocs i VPN" vegades="2" mitjana="16.5"><retard soci="B-0012" dies="4"/></llibre><llibre titol="SQL pas a pas" vegades="1" mitjana="3"/></informe>
```

`let` recull **tots** els préstecs d'un llibre, i per això es poden comptar. Amb un segon `for` sortiria una línia per préstec. L'operador `!` aplica una expressió a cada element.

### JSONPath a la base de dades

<!-- fitxer: camins.sql -->
```sql title="camins.sql"
CREATE TEMP TABLE f (d jsonb);
INSERT INTO f VALUES ('{"id": "L6", "titol": "Tallafocs i VPN", "exemplars": [{"num": 1, "estat": "bo"}, {"num": 2, "estat": "malmès"}]}'),
                     ('{"id": "L2", "titol": "SQL pas a pas", "exemplars": [{"num": 1, "estat": "bo"}]}');

SELECT d->>'id' AS id, jsonb_path_query(d, '$.exemplars[*] ? (@.estat == "malmès").num') AS exemplar FROM f;
UPDATE f SET d = jsonb_set(d, '{exemplars,1,estat}', '"reparat"') WHERE d->>'id' = 'L6';
SELECT d->'exemplars' AS exemplars FROM f WHERE d @> '{"exemplars": [{"estat": "reparat"}]}';
```

<!-- prova -->
```bash
$ psql -X -q -d postgres -f camins.sql
 id | exemplar
----+----------
 L6 | 2
(1 row)

                          exemplars
-------------------------------------------------------------
 [{"num": 1, "estat": "bo"}, {"num": 2, "estat": "reparat"}]
(1 row)
```

Les llistes es compten des de **0** a JSONPath i a `jsonb_set`, i des d'**1** a XPath.

### Consultes que semblen correctes

| Consulta | Què passa de debò |
| --- | --- |
| `//llibre[1]` | El primer **de cada pare**. El primer del document és `(//llibre)[1]` |
| `//llibre[@any > '2020']` | A XPath 1.0 compara nombres; a XQuery, **textos** |
| `sum(//preu)` amb un preu buit | `NaN` a XPath 1.0 i un error a XQuery |
| `d->'preu' = '28'` | Compara JSON: `28` i `28.0` són iguals, i `"28"` no |
| `d->>'preu' > '100'` | Text: `'28'` és més gran que `'100'`. Cal `::numeric` |

### Desar una factura rebuda

| Columna | Tipus | Per què |
| --- | --- | --- |
| `original` | `bytea` | Els bytes **exactes** que es van rebre: la signatura en depèn |
| `sha256` | `text UNIQUE` | Detecta la mateixa factura enviada dues vegades |
| `rebuda` | `timestamptz` | Quan |
| `emissor`, `numero`, `data`, `total` | Tipus propis | Buscar i sumar |
| | `UNIQUE (emissor, numero, data)` | Un altre fitxer amb la mateixa factura |

Amb `jsonb` o `xml` no n'hi ha prou: el motor pot canviar espais o l'ordre, i la signatura deixaria de ser vàlida.

## Exercicis resolts

??? example "1. Escriu l'XPath"
    Sobre `biblioteca.xml`: a) títols de després de 2020 amb preu; b) quants autors diferents té el llibre L6; c) els que valen més que la mitjana.

    a) `//llibre[@any > 2020 and preu]/titol`. b) `count(//llibre[@id='L6']/autor)`. c) `//llibre[preu > sum(//preu) div count(//preu)]/titol`. La mitjana es divideix entre els que **tenen** preu (6) i no entre tots (7).

??? example "2. De SQL a XQuery"
    `SELECT titol FROM llibres WHERE categoria = 'dades' ORDER BY preu DESC LIMIT 1`

    ```xquery
    (for $l in //llibre[@categoria = "dades"]
     order by xs:decimal($l/preu) descending
     return $l/titol)[1]
    ```

    El parèntesi és imprescindible: `[1]` s'aplica al resultat ordenat, i no a cada títol.

??? example "3. On ho deses?"
    a) Fitxes de productes amb característiques diferents: talla per a la roba, litres per a neveres. b) Els 1 200 articles d'una llei amb les versions de cada un. c) Els moviments d'un compte bancari. d) La configuració de vint encaminadors.

    a) **Relacional amb `jsonb`** per a les característiques. b) **Base nativa XML**. c) **Relacional**: transaccions i sumes. d) **Fitxers en Git**: es veu qui ha canviat què.

??? example "4. La base oberta"
    Trobes una base documental accessible des d'internet, sense contrasenya, amb dades de clients. És de la teva empresa. Primers passos?

    1. **Tancar** el port ara mateix, al tallafoc. 2. No esborrar els registres: diran qui hi ha entrat. 3. Avisar la persona responsable i, si n'hi ha, la delegada de protecció de dades: és una possible **bretxa**, i el termini per notificar-la és de 72 hores des que se'n té constància. 4. Activar l'autenticació, canviar les claus i escoltar només a la xarxa interna. 5. Mirar si n'hi ha més.

## Preguntes de repàs

??? question "Rebem factures en XML que s'han de conservar i, alhora, sumar per client. Com les deses?"
    El document original sencer, com a prova, i les dades que es consulten (client, data, import) en columnes.

??? question "Què fa `//llibre[autor != 'Elena Riu']` amb un llibre de l'Elena i la Sofia?"
    El selecciona, perquè té un autor que no és l'Elena. Per excloure'l cal `not(autor = 'Elena Riu')`.

??? question "Per què `order by $l/preu` pot ordenar malament?"
    Perquè sense esquema el contingut és text. Es converteix amb `xs:decimal`.

??? question "`json` o `jsonb`?"
    `jsonb` per consultar i indexar. `json` només si s'ha de conservar el text exacte.

??? question "He modificat el fitxer XML i BaseX continua donant les dades velles. Per què?"
    La base en va fer una còpia en crear-se. S'ha de tornar a carregar o modificar la base.
