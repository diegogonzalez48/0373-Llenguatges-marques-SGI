# A1 · Marques i dades: XML, JSON i YAML

<!-- carpeta: cataleg -->

> **RA1.** Reconeix les característiques de llenguatges de marques analitzant i interpretant fragments de codi.

!!! tip "Teoria general"
    Aquesta pàgina explica com es treballa al laboratori. La teoria completa, amb els títols del currículum, és a
    [1. Reconeixement de les característiques de llenguatges de marques](teoria/1-reconeixement.md).

!!! abstract "A1 · Marques i dades (8 h, setmanes 1–4)"
    - **Pt1** El catàleg en XML, JSON i YAML, ben format, amb els documents dolents corregits.
    - **Q1** Qüestionari. La prova **Pe1** (setmana 14) també avalua el RA1.

Un proveïdor envia a `empresa.lab` el seu catàleg en un full de càlcul. Cada mes algú el copia a mà. Volem un fitxer que qualsevol programa entengui.

## 1. Reconèixer què tenim davant

Un administrador es troba fitxers així cada dia. Mira'ls abans de llegir la taula.

=== "a"

    ```xml
    <network>
      <name>lan</name>
      <bridge name="virbr1"/>
      <ip address="192.168.10.1" netmask="255.255.255.0"/>
    </network>
    ```

=== "b"

    ```yaml
    services:
      web:
        image: nginx:1.30
        ports: ["127.0.0.1:8080:80"]
    ```

=== "c"

    ```json
    { "log-driver": "journald", "live-restore": true }
    ```

=== "d"

    ```markdown
    ## Instal·lació
    Executa `apt install nginx` i obre el **port 443**.
    ```

=== "e"

    ```html
    <p>Torna a la <a href="/">portada</a>.</p>
    ```

=== "f"

    ```latex
    \section{Resultats}
    El rendiment és del \textbf{97\,\%}.
    ```

| | Què és | Marques o dades | Per a què |
| --- | --- | --- | --- |
| a | XML, vocabulari de libvirt | Marques, descriptiu | Definir una xarxa virtual |
| b | YAML, vocabulari de Compose | Dades | Definir contenidors |
| c | JSON, configuració de Docker | Dades | Configurar el dimoni |
| d | Markdown | Marques, lleuger | Documentar |
| e | HTML | Marques, descriptiu | Pàgina web |
| f | LaTeX | Marques, de procediment | Document imprès |

## 2. L'entorn

Segueix [Laboratori i normes](laboratori.md) i comprova que ho tens tot:

```bash
$ cd 0373-Llenguatges-marques-SGI/exemples/cataleg
$ xmllint --version; jq --version; yamllint --version
```

## 3. El catàleg en XML

<!-- tros: cataleg.xml -->
```xml title="cataleg.xml (el principi)"
<?xml version="1.0" encoding="UTF-8"?>
<!-- Catàleg inventat del proveïdor d'empresa.lab -->
<cataleg proveidor="Subministraments Montseny" data="2026-12-01" moneda="EUR">
  <producte ref="SW-024" categoria="xarxa">
    <nom>Commutador gestionable de 24 ports</nom>
    <preu>189.00</preu>
    <estoc>12</estoc>
  </producte>
```

Decisions que s'han pres, i per què:

- `ref` i `categoria` són **atributs**: identifiquen i classifiquen, són curts i no es repeteixen.
- `nom`, `preu` i `estoc` són **elements**: són el contingut, i algun dia poden tenir parts.
- La moneda és **un cop**, a l'arrel, perquè és la mateixa per a tots.
- El preu porta punt decimal i cap símbol: és una dada, no un text per ensenyar.

<!-- prova -->
```bash title="Comprova que està ben format"
$ xmllint --noout cataleg.xml && echo "Ben format"
Ben format
$ xmllint --xpath 'count(//producte)' cataleg.xml
8
```

`xmllint --format fitxer.xml` torna a sagnar un document que ve en una sola línia. Molt útil amb fitxers que genera un programa.

!!! tip "Escriu-ho tu"
    Copiar el fitxer no serveix de res. Comença amb un document buit i dos productes, passa `xmllint` cada cop que en tanquis un, i no continuïs fins que calli.

## 4. El mateix en JSON i en YAML

<!-- tros: cataleg.json -->
```json title="cataleg.json (el principi)"
{
  "proveidor": "Subministraments Montseny",
  "data": "2026-12-01",
  "moneda": "EUR",
  "productes": [
    {"ref": "SW-024", "categoria": "xarxa", "nom": "Commutador gestionable de 24 ports", "preu": 189, "estoc": 12},
```

<!-- tros: cataleg.yaml -->
```yaml title="cataleg.yaml (el principi)"
---
# Catàleg inventat del proveïdor d'empresa.lab
proveidor: Subministraments Montseny
data: "2026-12-01"
moneda: EUR
productes:
  - ref: SW-024
    categoria: xarxa
    nom: Commutador gestionable de 24 ports
    preu: 189.00
    estoc: 12
```

<!-- prova -->
```bash title="Comprova'ls i compara'ls"
$ jq '.productes | length' cataleg.json
8
$ yamllint cataleg.yaml && echo "YAML correcte"
YAML correcte
$ python3 -c 'import json, yaml; print(json.load(open("cataleg.json")) == yaml.safe_load(open("cataleg.yaml")))'
True
```

L'última ordre demostra que els dos fitxers diuen **exactament el mateix**. Fixa't en `yaml.safe_load`: la funció `yaml.load` antiga podia crear objectes de Python i executar codi si el fitxer era maliciós.

| | XML | JSON | YAML |
| --- | --- | --- | --- |
| Un nombre és un nombre | No, tot és text | Sí | Sí |
| Admet comentaris | Sí | No | Sí |
| Error més típic | Etiqueta sense tancar, `&` | Coma de més | Sagnat, tabuladors |
| Per a aquest catàleg | Si l'han de validar altres empreses | Si l'ha de llegir una aplicació web | Si l'escriu una persona |

La data va entre cometes al YAML perquè no es converteixi en un tipus data, que JSON no té.

## 5. Hospital de documents

A `errors/` hi ha vuit fitxers malalts. Per a cadascun: llegeix el missatge, digues **quina regla** s'ha trencat, corregeix-lo i torna-ho a provar.

<!-- prova: falla -->
```bash title="Un exemple"
$ xmllint --noout errors/1-encreuat.xml
errors/1-encreuat.xml:3: parser error : Opening and ending tag mismatch: nom line 3 and producte
  <producte><nom>Teclat</producte></nom>
                                  ^
errors/1-encreuat.xml:3: parser error : Opening and ending tag mismatch: producte line 3 and nom
  <producte><nom>Teclat</producte></nom>
                                        ^
```

La línia 3 obre `nom` dins de `producte` i tanca primer `producte`. El segon missatge n'és una conseqüència: corregit el primer, desapareix.

<!-- prova: falla -->
```bash title="La codificació"
$ xmllint --noout errors/5-codificacio.xml
errors/5-codificacio.xml:2: I/O error : Invalid bytes in character encoding
Bytes: 0xE0 0x74 0x69 0x6C
<producte>Port
              ^
```

```bash title="Quina codificació té de debò, i com es converteix"
$ file errors/5-codificacio.xml
$ iconv -f WINDOWS-1252 -t UTF-8 errors/5-codificacio.xml > arreglat.xml
```

<!-- prova: falla -->
```bash title="JSON i YAML"
$ jq . errors/6-coma.json || true
jq: parse error: Expected another key-value pair at line 4, column 1
$ yamllint -d relaxed errors/8-tabulador.yaml
errors/8-tabulador.yaml
  3:1       error    syntax error: found character '\t' that cannot start any token (syntax)
```

??? example "Pistes per als altres"
    | Fitxer | Pista |
    | --- | --- |
    | `2-cometes.xml` | Els valors dels atributs |
    | `3-ampersand.xml` | Un caràcter que té un significat especial |
    | `4-dues-arrels.xml` | Quants elements hi ha al nivell de dalt? |
    | `7-cometes.json` | JSON només n'accepta d'un tipus |

## 6. Espais de noms en un document real

Una factura electrònica UBL combina tres vocabularis. Aquest és un tros simplificat de com les genera un ERP:

<!-- fitxer: factura.xml -->
```xml title="factura.xml"
<?xml version="1.0" encoding="UTF-8"?>
<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2"
         xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
         xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
  <cbc:ID>INV/2026/00001</cbc:ID>
  <cbc:IssueDate>2026-12-23</cbc:IssueDate>
  <cac:LegalMonetaryTotal>
    <cbc:PayableAmount currencyID="EUR">457.38</cbc:PayableAmount>
  </cac:LegalMonetaryTotal>
</Invoice>
```

- `Invoice` no porta prefix: pertany a l'espai **per defecte**.
- `cbc` són dades simples; `cac`, grups. Els prefixos els tria qui escriu; el que identifica el vocabulari és l'URN.

<!-- prova -->
```bash title="L'error que tothom fa un cop"
$ xmllint --xpath 'count(//PayableAmount)' factura.xml
0
$ xmllint --xpath 'string(//*[local-name()="PayableAmount"])' factura.xml
457.38
```

El primer dona zero: busca un element **sense** espai de noms. Si una consulta «no troba res» en un document que té la dada davant dels teus ulls, mira si hi ha `xmlns`.

## 7. Lliurament

**Pt1:** el catàleg de la teva categoria de productes, amb un mínim de deu, en els tres formats; la comprovació que els tres diuen el mateix; els vuit fitxers corregits amb la regla trencada; un document amb dos espais de noms; i un
paràgraf que raona quin format triaries per rebre el catàleg cada mes.

## Autoavaluació

??? question "Un fitxer comença per `{`. Pot ser YAML?"
    Sí. Gairebé tot document JSON és també YAML.

??? question "`xmllint` dona set errors. Per on comences?"
    Pel primer. Els altres solen ser-ne conseqüència.

??? question "Per què `<preu>189,00 €</preu>` és pitjor que `<preu>189.00</preu>`?"
    Perquè barreja la dada amb la presentació. Un programa hauria de treure el símbol i canviar la coma abans de sumar.

??? question "Canvies `encoding=UTF-8` per `ISO-8859-1` i l'error desapareix. Ho has arreglat?"
    Pot ser, si el fitxer estava desat així. Però no l'has convertit: tothom qui el llegeixi ha de respectar la declaració. Convé convertir-lo a UTF-8.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 1a Identifica les característiques generals dels llenguatges de marques. | 1 |
| 1b Reconeix els avantatges que proporcionen al tractament de la informació. | 1, 4 |
| 1c Classifica els llenguatges de marques i n'identifica els més rellevants. | 1 |
| 1d Diferencia els àmbits d'aplicació dels llenguatges de marques. | 1, 4 |
| 1e Reconeix la necessitat i els àmbits específics d'aplicació d'un llenguatge de marques de propòsit general. | 3, 6 |
| 1f Analitza les característiques pròpies de diferents llenguatges de marques. | 3, 4 |
| 1g Identifica l'estructura d'un document i les regles sintàctiques. | 3, 4 |
| 1h Contrasta la necessitat de crear documents ben formats i la influència en el processament. | 5 |
| 1i Identifica els avantatges que aporten els espais de noms. | 6 |
