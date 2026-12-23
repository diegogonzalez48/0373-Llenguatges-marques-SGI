# A5 · Conversió de documents

<!-- carpeta: cataleg -->

> **RA5.** Realitza conversions sobre documents per a l'intercanvi de informació utilitzant tècniques, llenguatges i eines de processament.

!!! tip "Teoria general"
    La teoria completa, amb els títols del currículum, és a
    [5. Conversió i adaptació de documents per a l'intercanvi d'informació](teoria/5-conversio.md).

!!! abstract "A5 · Conversió (8 h, setmanes 20–23)"
    - **Pt5** Del mateix XML: una pàgina HTML i el CSV que importarà l'ERP. I un CSV des del JSON.
    - **Q5** Qüestionari i prova **Pe2** (setmana 23), del RA4 i el RA5.

Tenim un original validat. El web vol HTML, l'ERP vol CSV i algú de compres vol un full de càlcul. Un original i tres conversions, cap a mà.

## 1. El full més petit possible

<!-- fitxer: noms.xsl -->
```xml title="noms.xsl"
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="text" encoding="UTF-8"/>
  <xsl:template match="/">
    <xsl:for-each select="cataleg/producte[estoc = 0]">
      <xsl:value-of select="concat(@ref, ' ', nom)"/><xsl:text>&#10;</xsl:text>
    </xsl:for-each>
  </xsl:template>
</xsl:stylesheet>
```

<!-- prova -->
```bash title="Productes esgotats"
$ xsltproc noms.xsl cataleg.xml
AP-006 Punt d'accés Wi-Fi 6
SA-650 SAI de 650 VA
```

`&#10;` és el salt de línia. Canvia la condició per `preu > 500` i torna-ho a provar: tota la gràcia és a la ruta XPath. Les rutes es proven soles, que és més ràpid:

<!-- prova -->
```bash
$ xmllint --xpath '//producte[preu > 500]/nom' cataleg.xml
<nom>Portàtil de 14 polzades</nom>
<nom>Sobretaula compacte</nom>
```

## 2. A una pàgina web

<!-- tros: a-html.xsl -->
```xml title="a-html.xsl · la pàgina"
<xsl:template match="/cataleg">
  <html lang="ca">
    <head>
      <title>Catàleg de <xsl:value-of select="@proveidor"/></title>
    </head>
    <body>
      <h1>Catàleg de <xsl:value-of select="@proveidor"/></h1>
      <table>
        <tr><th>Ref.</th><th>Nom</th><th>Preu</th><th>Estoc</th></tr>
        <xsl:apply-templates select="producte[$categoria = '' or @categoria = $categoria]">
          <xsl:sort select="preu" data-type="number" order="descending"/>
        </xsl:apply-templates>
      </table>
    </body>
  </html>
</xsl:template>
```

<!-- tros: a-html.xsl -->
```xml title="a-html.xsl · una fila"
<xsl:template match="producte">
  <tr>
    <td><xsl:value-of select="@ref"/></td>
    <td><xsl:value-of select="nom"/></td>
    <td><xsl:value-of select="format-number(preu, '0.00')"/> €</td>
    <td>
      <xsl:choose>
        <xsl:when test="estoc = 0">esgotat</xsl:when>
        <xsl:otherwise><xsl:value-of select="estoc"/></xsl:otherwise>
      </xsl:choose>
    </td>
  </tr>
</xsl:template>
```

<!-- prova -->
```bash title="Tot, i només una categoria"
$ xsltproc -o cataleg.html a-html.xsl cataleg.xml
$ vnu cataleg.html && echo "HTML vàlid"
HTML vàlid
$ xsltproc --stringparam categoria energia a-html.xsl cataleg.xml | grep '<td>'
<td>SA-650</td>
<td>SAI de 650 VA</td>
<td>79.00 €</td>
<td>esgotat</td>
```

- `apply-templates` diu **què** es processa i en quin ordre; la plantilla de `producte`, **com**.
- El `&` del nom surt bé (`&amp;`) sense fer res: el processador coneix HTML.
- `--stringparam` canvia el resultat sense tocar el full.

!!! warning "Al servidor, no al navegador"
    En tutorials antics veuràs `<?xml-stylesheet type="text/xsl" href="…"?>` perquè el navegador faci la transformació. Els navegadors ho estan retirant: el calendari publicat per Chrome la treu de la versió estable a la 158, del
    novembre de 2026. Genera l'HTML abans i publica'l.

## 3. Quan no surt el que toca

<!-- prova -->
```bash title="Plantilla que no coincideix: surt tot el text, sense etiquetes"
$ sed 's|match="/cataleg"|match="/catalogo"|' a-html.xsl > trencat.xsl
$ xsltproc trencat.xsl cataleg.xml | grep -c '<table>' || true
0
```

| Què veus | On has de mirar |
| --- | --- |
| Cap taula, però sí els textos | El `match`: nom mal escrit o espai de noms |
| La taula, sense files | El `select` de `apply-templates` |
| `NaN` al preu | `format-number` ha rebut un text: un preu amb coma? |
| Files desordenades | Falta `data-type="number"` |

Per veure un valor a mig camí: `<xsl:message>Processant <xsl:value-of select="@ref"/></xsl:message>`. Surt per pantalla i no va al fitxer.

## 4. Al CSV de l'ERP

Odoo (A7) espera un CSV amb els noms dels seus camps. Aquí la conversió **canvia els noms** i crea un identificador:

| Al catàleg | A Odoo | Notes |
| --- | --- | --- |
| `@ref` | `id` | `montseny_SW_024`: identifica el producte **i** el proveïdor |
| `@ref` | `default_code` | Referència interna |
| `nom` | `name` | Entre cometes |
| `preu` | `list_price` | Amb punt decimal |
| — | `is_storable` | 1: se'n controla l'estoc |

<!-- tros: a-odoo.xsl -->
```xml title="a-odoo.xsl · una línia"
<xsl:template match="producte">
  <xsl:value-of select="concat('montseny_', translate(@ref, '-', '_'), ',', @ref, ',')"/>
  <xsl:call-template name="camp"><xsl:with-param name="text" select="nom"/></xsl:call-template>
  <xsl:value-of select="concat(',', preu, ',1&#10;')"/>
</xsl:template>
```

<!-- prova -->
```bash
$ xsltproc -o productes-odoo.csv a-odoo.xsl cataleg.xml
$ head -4 productes-odoo.csv
id,default_code,name,list_price,is_storable
montseny_SW_024,SW-024,"Commutador gestionable de 24 ports",189.00,1
montseny_AP_006,AP-006,"Punt d'accés Wi-Fi 6",129.50,1
montseny_CB_305,CB-305,"Cable Cat 6 & connectors RJ-45",84.90,1
```

La plantilla `camp` posa el text entre cometes i dobla les que hi hagi a dins. Sense, un producte que es digués `Monitor 24", negre` trencaria la línia en dues columnes de més.

## 5. Del JSON al CSV, amb `jq`

<!-- prova -->
```bash
$ jq -r '["ref","nom","preu"], (.productes[] | select(.estoc > 0) | [.ref, .nom, .preu]) | @csv' cataleg.json > disponibles.csv
$ cat disponibles.csv
"ref","nom","preu"
"SW-024","Commutador gestionable de 24 ports",189
"CB-305","Cable Cat 6 & connectors RJ-45",84.9
"PT-014","Portàtil de 14 polzades",749
"SB-001","Sobretaula compacte",529
"MN-024","Monitor de 24 polzades",139
"TC-102","Teclat amb fil",14.95
```

La mateixa feina, amb una línia. Per a dades, `jq` i JSON; per a documents o per generar HTML, XSLT.

| Eina | Fes-la servir quan |
| --- | --- |
| `xsltproc` | L'origen és XML |
| Saxon (XSLT 3.0) | Calen agrupaments, dates, JSON o diverses sortides |
| `jq` | L'origen és JSON |
| Pandoc | És un document de text: `pandoc informe.md -o informe.docx` |
| Python | Hi ha càlculs o s'ha de parlar amb altres sistemes |

## 6. Comprovar que no s'ha perdut res

<!-- prova -->
```bash title="Recompte i suma, a l'entrada i a la sortida"
$ xmllint --xpath 'concat(count(//producte), " productes, ", sum(//preu), " €")' cataleg.xml
8 productes, 1914.35 €
$ python3 -c 'import csv; f = list(csv.DictReader(open("productes-odoo.csv"))); print(len(f), "productes,", round(sum(float(p["list_price"]) for p in f), 2), "€")'
8 productes, 1914.35 €
```

Si no quadra, **no s'importa**.

!!! danger "🔒 Seguretat: un CSV pot portar fórmules"
    El segon producte de `maliciosos.json` es diu `=HYPERLINK(…)`. En obrir el CSV, el full de càlcul el tractaria com una fórmula. Abans de lliurar un CSV amb dades de fora, busca-ho:

<!-- prova -->
```bash
$ jq -r '.productes[] | select(.nom | test("^[=+@\\-]")) | "Fórmula a \(.ref)"' maliciosos.json
Fórmula a XX-002
```

## 7. Lliurament

**Pt5:** full XSLT a HTML amb ordenació, condició i un paràmetre, i HTML validat amb el teu full d'estil enllaçat; full XSLT al CSV d'Odoo; filtre `jq` amb els productes esgotats; comprovació amb recompte i suma de cada conversió; una
avaria provocada i explicada; detecció de fórmules; resum en anglès, de cinc a deu línies, d'un apartat del manual de `jq` o de la documentació d'XSLT de MDN.

Guarda `productes-odoo.csv`: és l'entrada de l'A7.

## Autoavaluació

??? question "Per què `estoc = 0` funciona si l'estoc és un text?"
    Perquè XPath converteix el text en nombre quan l'altre costat de la comparació ho és.

??? question "Canvien els noms de les columnes d'Odoo. Què has de tocar?"
    Només `a-odoo.xsl`. El catàleg, l'esquema i la pàgina web no canvien.

??? question "El CSV té vuit línies de dades i el catàleg vuit productes. És prou prova?"
    No. Pot haver-hi un producte repetit i un altre perdut, o preus mal convertits. Per això també se sumen.

??? question "Podries fer-ho amb «cerca i substitueix»?"
    Un cop, potser. Cada mes i sense errors, no.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 5a Identifica la necessitat de la conversió de documents per l'intercanvi de la informació. | 2, 4 |
| 5b Estableix àmbits aplicables. | 2, 5 |
| 5c Analitza les tecnologies implicades i el mode de funcionament. | 1–3, 5 |
| 5d Descriu la sintaxi específica utilitzada a la conversió i adaptació de documents per a l'intercanvi d'informació. | 1, 2, 4 |
| 5e Crea especificacions de conversió. | 1, 2, 4, 5 |
| 5f Identifica i caracteritza eines específiques relacionades amb la conversió de documents per a l'intercanvi d'informació. | 5 |
| 5g Realitza conversions sobre documents per a l'intercanvi d'informació. | 2, 4–6 |
| 5h* Interpreta documentació professional en llengua anglesa. | 7 |
