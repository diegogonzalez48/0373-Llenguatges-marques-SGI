# 4. Definició d'esquemes i vocabularis en llenguatges de marques

<!-- carpeta: biblioteca -->

!!! abstract "Resultat d'aprenentatge"
    **RA4.** Estableix mecanismes de validació de documents per a l'intercanvi d'informació utilitzant mètodes per definir-ne la sintaxi i l'estructura.

    A la pràctica: [Guia del laboratori · A4](../a4-validacio.md).

## 4.1 Tecnologies per a la definició de documents. Estructura i sintaxi

### Per què cal descriure els documents

Dues organitzacions que s'intercanvien dades han d'acordar quins elements hi ha, en quin ordre, quins són obligatoris i quins valors s'admeten. L'acord es pot escriure en un document de text, però llavors l'ha de
comprovar una persona. Un **esquema** és el mateix acord escrit en un llenguatge que un programa sap comprovar.

| Sense esquema | Amb esquema |
| --- | --- |
| L'error es descobreix quan falla l'aplicació, o no es descobreix | Es rebutja el document a l'entrada, amb la línia i el motiu |
| Cada programa fa les seves comprovacions | Les regles són en un sol lloc |
| La documentació i la realitat se separen | L'esquema **és** la documentació |

El conjunt d'elements i regles d'un àmbit s'anomena **vocabulari**. Un document que compleix les regles del seu vocabulari és **vàlid**.

### Tecnologies

| Tecnologia | Descriu | Sintaxi | Punts forts | Límits |
| --- | --- | --- | --- | --- |
| **DTD** | XML | Pròpia, heretada d'SGML | Senzilla; defineix entitats | Gairebé sense tipus de dades; no entén els espais de noms |
| **XML Schema** (XSD) | XML | XML | Tipus, restriccions, claus, espais de noms | Llarg i complex |
| **RELAX NG** | XML | XML o una de compacta | Clara i flexible | Menys estesa |
| **Schematron** | XML | XML amb XPath | Regles entre dades: «si és exhaurit, no té data de lliurament» | No descriu l'estructura; es combina amb una altra |
| **JSON Schema** | JSON i YAML | JSON | Habitual a les API (OpenAPI) | Cal indicar la versió de l'esborrany |

### DTD

Una **DTD** (*Document Type Definition*) declara elements i atributs.

<!-- exemple: biblioteca.dtd -->
```xml title="biblioteca.dtd"
<!ELEMENT biblioteca (llibre*)>
<!ATTLIST biblioteca nom CDATA #REQUIRED>
<!ELEMENT llibre (titol, autor+, preu?)>
<!ATTLIST llibre
  id        ID     #REQUIRED
  categoria (xarxes|dades|seguretat|sistemes|general) "general"
  any       CDATA  #REQUIRED>
<!ELEMENT titol (#PCDATA)>
<!ELEMENT autor (#PCDATA)>
<!ELEMENT preu  (#PCDATA)>
```

| Contingut d'un element | Significat |
| --- | --- |
| `(#PCDATA)` | Text |
| `(a, b)` | `a` i després `b` |
| `(a | b)` | `a` o `b` |
| `(#PCDATA | em)*` | Contingut mixt: text i `em` barrejats |
| `EMPTY` | Buit |
| `ANY` | Qualsevol cosa declarada |

| Indicador | Vegades |
| --- | --- |
| (cap) | Exactament una |
| `?` | Zero o una |
| `*` | Zero o més |
| `+` | Una o més |

| Tipus d'atribut | Significat |
| --- | --- |
| `CDATA` | Qualsevol text |
| `(a|b)` | Un valor de la llista |
| `ID` | Identificador únic a tot el document. No pot començar per una xifra |
| `IDREF` | Ha de coincidir amb un `ID` existent |

| Valor | Significat |
| --- | --- |
| `#REQUIRED` | Obligatori |
| `#IMPLIED` | Opcional |
| `"valor"` | Per defecte |
| `#FIXED "valor"` | Constant |

Una DTD també defineix **entitats**: `<!ENTITY centre "Biblioteca de barri">` permet escriure `&centre;`.

El límit és evident a `preu`: per a la DTD, `41.90` i `patata` són igual de bons.

### XML Schema (XSD)

És XML i pertany a l'espai de noms `http://www.w3.org/2001/XMLSchema`, normalment amb el prefix `xs`.

**Tipus simple**: un valor, sense fills ni atributs. **Tipus complex**: pot tenir fills i atributs.

| Tipus predefinits | Exemples |
| --- | --- |
| Text | `xs:string`, `xs:token` (sense espais sobrers) |
| Nombres | `xs:integer`, `xs:nonNegativeInteger`, `xs:decimal` |
| Dates | `xs:date` (`2026-12-01`), `xs:dateTime`, `xs:gYear` |
| Altres | `xs:boolean`, `xs:anyURI`, `xs:ID` |

Un tipus simple es **restringeix** amb facetes:

| Faceta | Limita |
| --- | --- |
| `minInclusive`, `maxInclusive`, `minExclusive`, `maxExclusive` | El valor |
| `length`, `minLength`, `maxLength` | La llargada |
| `totalDigits`, `fractionDigits` | Les xifres |
| `enumeration` | Una llista de valors |
| `pattern` | Una expressió regular |

<!-- tros: biblioteca.xsd -->
```xml title="Restricció d'un tipus simple"
<xs:simpleType name="Preu">
  <xs:restriction base="xs:decimal">
    <xs:minInclusive value="0"/>
    <xs:fractionDigits value="2"/>
  </xs:restriction>
</xs:simpleType>
```

<!-- tros: biblioteca.xsd -->
```xml title="Tipus complex amb seqüència i atributs"
<xs:complexType name="Llibre">
  <xs:sequence>
    <xs:element name="titol" type="xs:string"/>
    <xs:element name="autor" type="xs:string" maxOccurs="unbounded"/>
    <xs:element name="preu" type="Preu" minOccurs="0"/>
  </xs:sequence>
  <xs:attribute name="id" type="xs:ID" use="required"/>
  <xs:attribute name="categoria" type="Categoria" default="general"/>
  <xs:attribute name="any" type="xs:gYear" use="required"/>
</xs:complexType>
```

| Model de contingut | Significat |
| --- | --- |
| `xs:sequence` | Tots, en aquest ordre |
| `xs:choice` | Un dels que hi ha |
| `xs:all` | Tots, en qualsevol ordre |

`minOccurs` i `maxOccurs` valen 1 si no s'indiquen: un element és **obligatori i únic** per defecte. Els atributs, en canvi, són opcionals si no es posa `use="required"`.

Un element amb text **i** atribut, com `<preu moneda="EUR">32.50</preu>`, és un tipus complex de contingut simple:

```xml
<xs:element name="preu">
  <xs:complexType>
    <xs:simpleContent>
      <xs:extension base="xs:decimal">
        <xs:attribute name="moneda" type="xs:string" use="required"/>
      </xs:extension>
    </xs:simpleContent>
  </xs:complexType>
</xs:element>
```

`xs:unique`, `xs:key` i `xs:keyref` són l'equivalent de les claus d'una base de dades: valors únics i referències que han d'existir.

### JSON Schema

<!-- tros: biblioteca.schema.json -->
```json title="Un llibre"
"llibre": {
  "type": "object",
  "required": ["id", "titol", "autors", "any"],
  "additionalProperties": false,
  "properties": {
    "id": { "type": "string", "pattern": "^L[0-9]+$" },
```

| Paraula clau | S'aplica a |
| --- | --- |
| `type`, `enum`, `const` | Qualsevol valor |
| `minimum`, `exclusiveMinimum`, `multipleOf` | Nombres |
| `minLength`, `pattern`, `format` | Cadenes |
| `required`, `properties`, `additionalProperties` | Objectes |
| `items`, `minItems`, `uniqueItems` | Llistes |
| `$ref`, `$defs` | Reutilitzar definicions |
| `anyOf`, `oneOf`, `allOf`, `not` | Combinar regles |

Dues trampes: sense `required` totes les propietats són **opcionals**, i sense `"additionalProperties": false` s'accepten propietats desconegudes, també les mal escrites. A més, `format` pot ser només
informatiu, segons el validador i com es configuri.

## 4.2 Creació de descripcions de documents

Mètode, amb independència de la tecnologia:

1. **Recollir exemples** reals, també els estranys: el llibre sense preu, el de dos autors.
2. **Fer la taula de regles**, amb qui coneix les dades.
3. **Traduir-la** a l'esquema, començant pels tipus simples.
4. **Provar** amb documents bons i amb documents que han de fallar, un per regla.
5. **Documentar i versionar.**

| Camp | Obligatori | Repetible | Regla |
| --- | --- | --- | --- |
| `id` | Sí | No | Únic |
| `titol` | Sí | No | No buit |
| `autor` | Sí | Sí | |
| `preu` | No | No | Decimal, no negatiu, dos decimals |
| `categoria` | No | No | De la llista; per defecte, `general` |

### Equivalències

| Regla | DTD | XSD | JSON Schema |
| --- | --- | --- | --- |
| Opcional | `preu?` | `minOccurs="0"` | No posar-lo a `required` |
| Un o més | `autor+` | `maxOccurs="unbounded"` | `"minItems": 1` |
| Llista de valors | `(a|b)`, només en atributs | `xs:enumeration` | `enum` |
| Nombre positiu | No es pot | `xs:minExclusive` | `exclusiveMinimum` |
| Valor únic | `ID` | `xs:unique` | No es pot per a una propietat |
| Patró | No es pot | `xs:pattern` | `pattern` |

### Estil i evolució

- Tipus **amb nom** quan es reutilitzen; dins de l'element quan només surten un cop.
- Ni massa estricte ni massa lax: si el nom només pot tenir lletres, fallarà amb `L'Hospitalet` o `R+D`.
- Afegir un element **opcional** és compatible amb els documents antics. Afegir-ne un d'obligatori, treure'n o reanomenar-ne no ho és, i demana una versió nova.

### Vocabularis existents

Abans de crear-ne un, convé buscar si ja n'hi ha: UBL i Facturae per a factures, Atom per a novetats, SVG per a gràfics, DocBook per a manuals, GPX per a recorreguts.

## 4.3 Associació de descripcions amb documents. Validació

### Com s'associen

=== "DTD externa"

    ```xml
    <!DOCTYPE biblioteca SYSTEM "biblioteca.dtd">
    <biblioteca nom="…">
    ```

=== "DTD interna"

    ```xml
    <!DOCTYPE nota [
      <!ELEMENT nota (#PCDATA)>
    ]>
    <nota>Hola</nota>
    ```

=== "XSD sense espai de noms"

    ```xml
    <biblioteca nom="…"
      xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
      xsi:noNamespaceSchemaLocation="biblioteca.xsd">
    ```

=== "XSD amb espai de noms"

    ```xml
    <biblioteca nom="…"
      xmlns="https://biblioteca.example/ns"
      xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
      xsi:schemaLocation="https://biblioteca.example/ns biblioteca.xsd">
    ```

    `schemaLocation` conté **parelles**: l'espai de noms i on és el seu esquema. L'esquema ha de declarar el mateix espai a `targetNamespace`.

=== "JSON"

    JSON no té una manera normalitzada de dir quin esquema segueix un document. Alguns editors llegeixen una propietat `$schema`; el més segur és indicar-ho en validar.

!!! warning "Qui tria l'esquema és qui valida"
    Si el document diu quin esquema s'ha de fer servir, qui l'ha escrit pot posar-ne un que ho accepti tot. Un programa que rep documents de fora ha de validar amb **el seu** esquema i ignorar la indicació.

### Validar

<!-- prova -->
```bash
$ xmllint --noout --dtdvalid biblioteca.dtd biblioteca.xml
$ xmllint --noout --schema biblioteca.xsd biblioteca.xml
biblioteca.xml validates
$ python3 valida-json.py biblioteca.schema.json biblioteca.json
biblioteca.json: vàlid
```

Un document que ha de fallar:

<!-- fitxer: dolenta.xml -->
```xml title="dolenta.xml"
<?xml version="1.0" encoding="UTF-8"?>
<biblioteca nom="Prova">
  <llibre id="L1" categoria="cuina" any="2018">
    <autor>Elena Riu</autor>
    <titol>Introducció a les xarxes</titol>
    <preu>-3</preu>
  </llibre>
</biblioteca>
```

<!-- prova: falla -->
```bash
$ xmllint --noout --schema biblioteca.xsd dolenta.xml
dolenta.xml:3: Schemas validity error : Element 'llibre', attribute 'categoria': [facet 'enumeration'] The value 'cuina' is not an element of the set {'xarxes', 'dades', 'seguretat', 'sistemes', 'general'}.
dolenta.xml:4: Schemas validity error : Element 'autor': This element is not expected. Expected is ( titol ).
dolenta.xml fails to validate
```

L'esquema atura la revisió del llibre quan l'ordre no és el previst, i per això no diu res del preu. Es corregeix, es torna a validar i surt l'error següent.

### Què no comprova un esquema

- Que la dada sigui **certa**: un preu de 32,50 € pot ser vàlid i equivocat.
- Que coincideixi amb **un altre sistema**: que l'autor existeixi a la base de dades.
- En una DTD o un XSD 1.0, les relacions entre camps. Per això hi ha Schematron, les assercions d'XSD 1.1 o el codi de l'aplicació.

### Entitats externes i atacs

Una DTD pot definir una entitat que es carrega d'un fitxer o d'una adreça. Si l'analitzador ho permet, qui envia el document decideix què llegeix el servidor. És l'atac **XXE** (*XML External Entity*).

<!-- fitxer: secret.txt -->
```text title="secret.txt (un fitxer del servidor)"
contrasenya-de-la-base
```

<!-- fitxer: xxe.xml -->
```xml title="xxe.xml (el document que envia l'atacant)"
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE llibre [
  <!ENTITY robada SYSTEM "secret.txt">
]>
<llibre><titol>&robada;</titol></llibre>
```

<!-- prova -->
```bash title="Amb les entitats activades, el secret surt al document"
$ xmllint --noent xxe.xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE llibre [
<!ENTITY robada SYSTEM "secret.txt">
]>
<llibre><titol>contrasenya-de-la-base
</titol></llibre>
$ xmllint xxe.xml | tail -1
<llibre><titol>&robada;</titol></llibre>
```

| Atac | Efecte | Defensa |
| --- | --- | --- |
| **XXE** | Llegir fitxers del servidor o fer peticions des d'ell | No resoldre entitats externes; no acceptar `DOCTYPE` de documents de fora |
| **Expansió d'entitats** (*billion laughs*) | Entitats que contenen entitats: pocs bytes es converteixen en gigabytes | Límits de l'analitzador; prohibir la DTD |
| Documents enormes | Esgotar la memòria | Límit de mida abans d'analitzar |

La configuració per defecte depèn de la biblioteca i de la versió. S'ha de consultar, i s'ha de provar.

## 4.4 Eines de creació i validació

| Eina | Tipus | Què fa |
| --- | --- | --- |
| `xmllint` (libxml2) | Línia d'ordres | DTD, XSD 1.0 i RELAX NG |
| Jing i Trang | Línia d'ordres | RELAX NG; Trang converteix entre DTD, RELAX NG i XSD |
| Xerces | Biblioteca Java i C++ | XSD; la versió Java, també XSD 1.1 |
| Oxygen, XMLSpy | Editors | Disseny gràfic de l'esquema, generació d'exemples |
| Extensió XML de Visual Studio Code | Editor | Validació i autocompleció mentre s'escriu |
| `jsonschema` (Python), Ajv (JavaScript) | Biblioteques | JSON Schema |

### On es valida

1. **A l'editor**, mentre s'escriu.
2. **Al repositori**, a cada canvi, amb una tasca automàtica.
3. **A l'entrada del sistema**, abans de processar un document de fora. Aquesta és la que no pot faltar.

Per generar un primer esborrany, moltes eines dedueixen l'esquema a partir d'un exemple. És un punt de partida: l'exemple no diu què és opcional ni quins valors són possibles.

## Complements

### Schematron

Descriu regles amb XPath i dona un missatge entenedor:

```xml
<sch:rule context="llibre">
  <sch:assert test="not(preu) or preu &lt; 500">Un llibre de més de 500 € s'ha de revisar.</sch:assert>
</sch:rule>
```

La factura electrònica europea (EN 16931) es comprova així: un XSD per a l'estructura i regles de Schematron per als càlculs i les condicions.

## Preguntes de repàs

??? question "Un document està ben format i no és vàlid. Posa'n un exemple."
    Un llibre amb totes les etiquetes ben tancades però sense títol, si l'esquema l'exigeix.

??? question "Quan n'hi ha prou amb una DTD?"
    Quan només importa quins elements hi ha i en quin ordre, com en un manual, i no el tipus de les dades.

??? question "A l'XSD, un element sense `minOccurs` és opcional?"
    No. Val 1: és obligatori.

??? question "JSON Schema accepta un objecte amb la clau `preuu`. Per què?"
    Perquè no té `"additionalProperties": false`. Si `preu` tampoc és a `required`, l'error passa desapercebut.

??? question "El nostre servidor valida cada XML amb l'esquema que el document indica. Quin problema hi ha?"
    L'emissor pot indicar un esquema propi que ho accepti tot. A més, el servidor podria anar a buscar una adreça triada per l'atacant.
