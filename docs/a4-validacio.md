# A4 · Validació: DTD, XSD i JSON Schema

<!-- carpeta: cataleg -->

> **RA4.** Estableix mecanismes de validació de documents per a l'intercanvi d'informació utilitzant mètodes per definir-ne la sintaxi i l'estructura.

!!! tip "Teoria general"
    La teoria completa, amb els títols del currículum, és a
    [4. Definició d'esquemes i vocabularis en llenguatges de marques](teoria/4-esquemes.md).

!!! abstract "A4 · Validació (10 h, setmanes 15–19)"
    - **Pt4** Tres descripcions del catàleg, un guió que rebutja els fitxers dolents i una prova per a cada regla.
    - **Q4** Qüestionari. La prova **Pe2** (setmana 23) també avalua el RA4.

El proveïdor ha enviat un preu negatiu i dues referències iguals. El fitxer estava ben format, i ningú no se n'ha adonat fins que un client ha demanat un commutador per menys 189 €.

## 1. Acordar les regles

En grups de tres, abans d'escriure cap esquema. Feu de proveïdor, de magatzem i de botiga.

| Dada | Obligatòria | Regla | Pregunta que cal fer |
| --- | --- | --- | --- |
| `ref` | Sí | Dues majúscules, guió, tres xifres. Única | I si arribem a mil productes? |
| `categoria` | Sí | `xarxa`, `ordinador`, `periferic` o `energia` | Qui n'afegeix una de nova? |
| `nom` | Sí | D'1 a 80 caràcters | |
| `preu` | Sí | Més gran que zero, dos decimals | I un producte de regal? |
| `estoc` | Sí | Enter, zero o més | Comandes pendents, són negatives? |
| `descripcio` | No | Text | |
| `data` | Sí | Data de debò | |

El catàleg dolent que farem servir tot el dia:

<!-- exemple: cataleg-dolent.xml -->
```xml title="cataleg-dolent.xml"
<?xml version="1.0" encoding="UTF-8"?>
<cataleg proveidor="Subministraments Montseny" data="2026-13-01" moneda="EUR">
  <producte ref="SW-024" categoria="xarxa">
    <nom>Commutador gestionable de 24 ports</nom>
    <preu>-189.00</preu>
    <estoc>12</estoc>
  </producte>
  <producte ref="SW-024" categoria="xarxa">
    <nom>Punt d'accés Wi-Fi 6</nom>
    <preu>129.50</preu>
    <estoc>pocs</estoc>
  </producte>
</cataleg>
```

Busca-hi els **quatre** errors a ull. Després mira quants en troba cada eina.

## 2. DTD

<!-- exemple: cataleg.dtd -->
```xml title="cataleg.dtd"
<!ELEMENT cataleg (producte+)>
<!ATTLIST cataleg
  proveidor CDATA #REQUIRED
  data      CDATA #REQUIRED
  moneda    (EUR|USD|GBP) "EUR">
<!ELEMENT producte (nom, preu, estoc, descripcio?)>
<!ATTLIST producte
  ref       ID    #REQUIRED
  categoria (xarxa|ordinador|periferic|energia) #REQUIRED>
<!ELEMENT nom        (#PCDATA)>
<!ELEMENT preu       (#PCDATA)>
<!ELEMENT estoc      (#PCDATA)>
<!ELEMENT descripcio (#PCDATA)>
```

<!-- prova -->
```bash title="El bo"
$ xmllint --noout --dtdvalid cataleg.dtd cataleg.xml && echo "Vàlid"
Vàlid
```

<!-- prova: falla -->
```bash title="El dolent"
$ xmllint --noout --dtdvalid cataleg.dtd cataleg-dolent.xml
Document cataleg-dolent.xml does not validate against cataleg.dtd
```

La DTD el rebutja, perquè un `ID` no es pot repetir, però no diu gran cosa més. Corregeix la segona referència i la DTD el dona per bo, amb un preu negatiu i un estoc de «pocs»: **per a una DTD, tot és text**.

## 3. XSD

El fitxer sencer és a [`cataleg.xsd`](https://github.com/diegogonzalez48/0373-Llenguatges-marques-SGI/blob/main/exemples/cataleg/cataleg.xsd). S'escriu de baix a dalt: primer què pot valer una dada, després com es
combinen.

<!-- tros: cataleg.xsd -->
```xml title="1. Tipus simples"
<xs:simpleType name="Referencia">
  <xs:restriction base="xs:string">
    <xs:pattern value="[A-Z]{2}-[0-9]{3}"/>
  </xs:restriction>
</xs:simpleType>

<xs:simpleType name="Preu">
  <xs:restriction base="xs:decimal">
    <xs:minExclusive value="0"/>
    <xs:fractionDigits value="2"/>
  </xs:restriction>
</xs:simpleType>
```

<!-- tros: cataleg.xsd -->
```xml title="2. Tipus complex"
<xs:complexType name="Producte">
  <xs:sequence>
    <xs:element name="nom" type="Text"/>
    <xs:element name="preu" type="Preu"/>
    <xs:element name="estoc" type="xs:nonNegativeInteger"/>
    <xs:element name="descripcio" type="xs:string" minOccurs="0"/>
  </xs:sequence>
  <xs:attribute name="ref" type="Referencia" use="required"/>
  <xs:attribute name="categoria" type="Categoria" use="required"/>
</xs:complexType>
```

<!-- tros: cataleg.xsd -->
```xml title="3. Referències úniques, dins de l'element arrel"
<xs:unique name="ref-unica">
  <xs:selector xpath="producte"/>
  <xs:field xpath="@ref"/>
</xs:unique>
```

<!-- prova: falla -->
```bash
$ xmllint --noout --schema cataleg.xsd cataleg.xml
cataleg.xml validates
$ xmllint --noout --schema cataleg.xsd cataleg-dolent.xml
cataleg-dolent.xml:2: Schemas validity error : Element 'cataleg', attribute 'data': '2026-13-01' is not a valid value of the atomic type 'xs:date'.
cataleg-dolent.xml:5: Schemas validity error : Element 'preu': [facet 'minExclusive'] The value '-189.00' must be greater than '0'.
cataleg-dolent.xml:11: Schemas validity error : Element 'estoc': 'pocs' is not a valid value of the atomic type 'xs:nonNegativeInteger'.
cataleg-dolent.xml:8: Schemas validity error : Element 'producte': Duplicate key-sequence ['SW-024'] in unique identity-constraint 'ref-unica'.
cataleg-dolent.xml fails to validate
```

Els quatre, amb la línia i el motiu. Aquest missatge es pot enviar al proveïdor tal com és.

| Missatge | Vol dir |
| --- | --- |
| `[facet 'minExclusive']` | El valor no compleix una restricció |
| `is not a valid value of the atomic type` | El tipus no és el que toca |
| `This element is not expected. Expected is` | Falta un element, en sobra un o l'ordre no és el previst |
| `The attribute 'ref' is required but missing` | Falta un atribut obligatori |
| `Duplicate key-sequence` | Valor repetit |

!!! tip "Que t'ajudi l'editor"
    Afegeix al document `xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"` i `xsi:noNamespaceSchemaLocation="cataleg.xsd"`. Amb l'extensió XML de Visual Studio Code, els errors surten subratllats i l'editor proposa les
    etiquetes. És la manera d'**associar** el document i l'esquema (criteri 4f).

## 4. JSON Schema

<!-- tros: cataleg.schema.json -->
```json title="cataleg.schema.json · un producte"
"producte": {
  "type": "object",
  "required": ["ref", "categoria", "nom", "preu", "estoc"],
  "additionalProperties": false,
  "properties": {
    "ref": { "type": "string", "pattern": "^[A-Z]{2}-[0-9]{3}$" },
    "categoria": { "enum": ["xarxa", "ordinador", "periferic", "energia"] },
    "nom": { "type": "string", "minLength": 1, "maxLength": 80 },
    "preu": { "type": "number", "exclusiveMinimum": 0 },
    "estoc": { "type": "integer", "minimum": 0 },
```

`^` i `$` són imprescindibles: sense ells, `xxSW-024zz` també compleix el patró. En un XSD no calen, perquè el patró sempre s'aplica a tot el valor.

<!-- prova: falla -->
```bash
$ python3 valida-json.py cataleg.schema.json cataleg.json
cataleg.json: vàlid
$ python3 valida-json.py cataleg.schema.json cataleg-dolent.json
$.data: '2026-13-01' is not a 'date'
$.productes[0].preu: -189 is less than or equal to the minimum of 0
$.productes[1].estoc: 'pocs' is not of type 'integer'
cataleg-dolent.json: NO és vàlid
```

**En falta un.** La referència repetida ha passat: JSON Schema no sap dir «aquesta propietat no es pot repetir a la llista». S'ha de comprovar a part:

<!-- prova -->
```bash
$ jq -r '.productes | group_by(.ref)[] | select(length > 1) | .[0].ref' cataleg-dolent.json
SW-024
```

El guió `valida-json.py` té vint línies i fa servir la biblioteca `jsonschema`. Llegeix-lo: una de les opcions, `format_checker`, és la que fa que la data es comprovi de debò.

## 5. Un guió que ho faci sol

<!-- exemple: valida.sh -->
```bash title="valida.sh"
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
```

<!-- prova: falla -->
```bash
$ ./valida.sh cataleg.xml cataleg.json cataleg-dolent.json
cataleg.xml validates
cataleg.json: vàlid
$.data: '2026-13-01' is not a 'date'
$.productes[0].preu: -189 is less than or equal to the minimum of 0
$.productes[1].estoc: 'pocs' is not of type 'integer'
cataleg-dolent.json: NO és vàlid
3 fitxers, 1 rebutjats
```

El que compta és el **codi de sortida**: 0 si tot és correcte i 1 si no. Així es pot posar al davant d'una importació, `./valida.sh nou.xml && ./importa.sh nou.xml`, o en una tasca del repositori.

### Provar l'esquema

Un esquema que ho accepta tot també dona per bo el catàleg bo. Cal un document **per a cada regla**, que falli només per aquella:

| Fitxer | Què té malament | Ha de fallar? |
| --- | --- | --- |
| `sense-nom.xml` | Falta `nom` | Sí |
| `ref-curta.xml` | `ref="SW-24"` | Sí |
| `preu-zero.xml` | `<preu>0</preu>` | Sí |
| `tres-decimals.xml` | `<preu>1.999</preu>` | Sí |
| `estoc-zero.xml` | `<estoc>0</estoc>` | **No** |
| `accents.xml` | `<nom>Cable d'àudio «Pro»</nom>` | **No** |

## 6. Documents que ataquen

!!! danger "🔒 Seguretat: demostració al teu equip i amb els teus fitxers"
    Provar això contra un servidor aliè és un delicte.

<!-- fitxer: intern.txt -->
```text title="intern.txt, un fitxer que no ha de sortir mai"
clau-del-magatzem
```

<!-- fitxer: xxe.xml -->
```xml title="xxe.xml, enviat pel «proveïdor»"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE cataleg [ <!ENTITY e SYSTEM "intern.txt"> ]>
<cataleg proveidor="X" data="2026-12-01"><producte ref="XX-001" categoria="xarxa">
<nom>&e;</nom><preu>1.00</preu><estoc>1</estoc></producte></cataleg>
```

<!-- prova -->
```bash title="Un programa que resol les entitats posa el secret al catàleg"
$ xmllint --noent --xpath 'string(//nom)' xxe.xml
clau-del-magatzem
$ xmllint --xpath 'string(//nom)' xxe.xml | wc -w
0
```

Sense `--noent` no hi ha cap paraula: l'entitat no s'ha obert. Quan després es publiqui el catàleg, tothom veuria la clau. Per això:

1. **No acceptis `DOCTYPE`** en documents de fora: un catàleg no en necessita.
2. **No activis** la resolució d'entitats: `--noent` a `xmllint`, `resolve_entities=True` a `lxml`.
3. Afegeix `--nonet`, com fa `valida.sh`, perquè l'analitzador no surti a la xarxa.
4. Posa un límit de mida abans d'analitzar.

<!-- prova -->
```bash title="La comprovació més simple, abans de res"
$ grep -l '<!DOCTYPE' cataleg.xml xxe.xml
xxe.xml
```

L'altre atac és l'**expansió d'entitats**: una entitat que en conté deu, que en contenen deu més. Les biblioteques actuals tenen un límit i s'aturen. Comprova-ho amb la teva, amb pocs nivells i la memòria limitada
(`ulimit -v 500000`).

## 7. Lliurament

**Pt4:** la taula de regles acordada; DTD, XSD i JSON Schema del teu catàleg; el document associat al seu XSD; `valida.sh` adaptat, que rebutgi també els `DOCTYPE` i les referències repetides del JSON; els sis casos de prova,
amb el resultat esperat i l'obtingut; taula que digui quina de les tres tecnologies detecta cada error; captura de la prova de l'apartat 6.

## Autoavaluació

??? question "El catàleg valida. Són correctes els preus?"
    Tenen un format correcte. Que siguin els que toquen només ho sap qui ven.

??? question "Has posat `minOccurs=0` a `preu` perquè un producte no en tenia. Quina conseqüència té?"
    Que ara cap producte no està obligat a tenir-ne, i qui oblidi el preu no rebrà cap avís. Potser calia parlar amb el proveïdor.

??? question "Per què `valida.sh` acaba amb un codi de sortida diferent de zero?"
    Perquè un altre guió o una tasca programada pugui decidir sense llegir el text.

??? question "El proveïdor vol afegir `garantia`. És un canvi compatible?"
    Si és opcional, els catàlegs antics continuen sent vàlids. Però qui validi amb l'esquema antic rebutjarà els nous: s'ha d'avisar i canviar primer els que reben.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 4a Estableix la necessitat de descriure la informació transmesa als documents i les seves regles. | 1 |
| 4b Identifica les tecnologies relacionades amb la definició de documents. | 2–4 |
| 4c Analitza l'estructura i la sintaxi específica utilitzada en la descripció. | 2–4 |
| 4d Crea descripcions de documents. | 2–4 |
| 4e* Utilitza descripcions en l'elaboració i la validació de documents, sense carregar entitats externes de documents no fiables. | 5, 6 |
| 4f Associa les descripcions amb els documents. | 3 |
| 4g Utilitza eines específiques de validació. | 2–5 |
