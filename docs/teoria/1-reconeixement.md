# 1. Reconeixement de les característiques de llenguatges de marques

<!-- carpeta: biblioteca -->

!!! abstract "Resultat d'aprenentatge"
    **RA1.** Reconeix les característiques de llenguatges de marques analitzant i interpretant fragments de codi.

    A la pràctica: [Guia del laboratori · A1](../a1-marques.md).

Un **llenguatge de marques** (*markup language*) és una manera d'escriure un document en què el contingut va acompanyat de **marques** que diuen què és cada part o com
s'ha de tractar. Les marques són text i segueixen unes regles, de manera que les pot llegir tant una persona com un programa.

```xml
<titol>Criptografia pràctica</titol>
```

`Criptografia pràctica` és el contingut; `<titol>` i `</titol>`, les marques. No és un llenguatge de programació: no diu què s'ha de fer, sinó **què és** cada cosa.

## 1.1 Classificació

### Segons què descriuen les marques

| Tipus | Què diuen les marques | Exemples |
| --- | --- | --- |
| **De presentació** | Quin aspecte té el text | Els codis interns d'un processador de textos antic, `<b>` d'HTML |
| **De procediment** | Què ha de fer el programa que el compon | TeX, PostScript, troff |
| **Descriptives** o semàntiques | Què és cada part | XML, HTML5 (`<article>`, `<nav>`), DocBook |

La mateixa informació, dita de tres maneres:

| De presentació | De procediment | Descriptiva |
| --- | --- | --- |
| `<b>Avís</b>` | `\bfseries Avís` | `<avis>Avís</avis>` |

Les descriptives són les més útils per intercanviar informació: l'aspecte es decideix després, i un programa pot buscar tots els avisos.

### Segons l'àmbit

| Família | Llenguatges | Per a què |
| --- | --- | --- |
| **Metallenguatges**: serveixen per definir-ne d'altres | SGML, XML | Crear vocabularis nous |
| **Web** | HTML, SVG, MathML | Pàgines, gràfics, fórmules |
| **Documents** | DocBook, LaTeX, OpenDocument, Office Open XML | Llibres, articles, ofimàtica |
| **Marques lleugeres** | Markdown, AsciiDoc, reStructuredText | Documentació, README |
| **Sindicació** | RSS, Atom | Novetats i pòdcasts |
| **Negoci** | UBL, Facturae, XBRL | Factures, comptes anuals |
| **Serveis** | SOAP, WSDL, SAML | Comunicació entre aplicacions |
| **Interfícies** | XAML, FXML, els *layouts* d'Android | Pantalles d'una aplicació |

### Formats de dades que no són llenguatges de marques

**JSON**, **YAML**, **TOML** i **CSV** fan feines que abans feia XML, però no marquen un text: descriuen **estructures de dades** (objectes, llistes, valors). El currículum els inclou quan parla
de «formats d'intercanvi de dades», i per això surten a tot el mòdul.

### D'on venen

| Any | Fet |
| --- | --- |
| 1969 | IBM crea GML per separar el contingut dels documents del seu format |
| 1986 | SGML és norma ISO 8879 |
| 1991 | Tim Berners-Lee descriu les primeres etiquetes d'HTML, inspirat en SGML |
| 1998 | XML 1.0, recomanació del W3C: un SGML molt més senzill |
| 2001 | Es dona nom a JSON i es publica la primera proposta de YAML |
| 2004 | Neixen Markdown i el grup WHATWG |
| 2014 | HTML5 és recomanació del W3C |
| 2019 | W3C i WHATWG acorden una sola especificació, l'*HTML Living Standard* |

## 1.2 Característiques i àmbits d'aplicació

### Característiques generals

- **Text pla.** S'obren amb qualsevol editor, es comparen amb `diff` i es guarden en un repositori.
- **Autodescriptius.** Les marques expliquen el contingut, sobretot si els noms estan ben triats.
- **Estructura jeràrquica.** Les parts s'enclouen les unes dins les altres i formen un arbre.
- **Independents** del sistema operatiu, del programa i del fabricant.
- **Extensibles**, en el cas dels metallenguatges: cadascú defineix les etiquetes que necessita.
- **Processables**: hi ha analitzadors (*parsers*) a tots els llenguatges de programació.

### Avantatges en el tractament de la informació

| Avantatge | Què permet |
| --- | --- |
| Separar contingut i presentació | Un sol document surt en pantalla, en paper i en àudio |
| Validar | Rebutjar un document que no compleix les regles, abans de fer-lo servir |
| Transformar | Convertir-lo a un altre format de manera automàtica |
| Buscar per estructura | «Els títols dels llibres de xarxes», no «la paraula xarxes» |
| Durar | Un text amb marques de fa trenta anys encara es llegeix |

També tenen **inconvenients**: ocupen més que un format binari, són més lents d'analitzar i els que són molt estrictes costen d'escriure a mà.

### La necessitat d'un llenguatge de propòsit general

Abans d'XML, cada aplicació tenia el seu format i calia un programa per a cada parella d'aplicacions. Amb un llenguatge **de propòsit general** només canvia el vocabulari: l'analitzador, el validador i
l'eina de transformació són els mateixos per a una factura, un dibuix o una configuració.

| XML | HTML |
| --- | --- |
| De propòsit general: les etiquetes les defineix qui l'usa | De propòsit específic: les etiquetes són fixes |
| Descriu dades | Descriu pàgines web |
| Un error atura el processament | El navegador intenta arreglar-ho |
| Majúscules i minúscules són diferents | A les etiquetes, tant li fa |

### Quin format convé

| Situació | Format habitual | Per què |
| --- | --- | --- |
| Document amb text i marques barrejades | XML, HTML | JSON no té una manera natural de dir «aquesta paraula, en negreta» |
| Intercanvi formal entre organitzacions | XML | Esquemes, espais de noms i signatura electrònica |
| API web | JSON | Lleuger i natural per a JavaScript |
| Configuració que escriu una persona | YAML, TOML | Admeten comentaris i tenen poc soroll |
| Taula simple | CSV | L'obre un full de càlcul |
| Documentació tècnica | Markdown | S'entén fins i tot sense convertir |

Exemples que un administrador troba sovint: `docker-compose.yml` i els *playbooks* d'Ansible (YAML), `package.json` i `/etc/docker/daemon.json` (JSON), les definicions de xarxa de libvirt i les directives de grup
de Windows (XML), i els fitxers `.docx` i `.odt`, que són un ZIP ple d'XML.

## 1.3 Estructura i sintaxi

### XML

```xml title="Un document complet"
<?xml version="1.0" encoding="UTF-8"?>
<!-- Un llibre del catàleg -->
<llibre id="L3" categoria="seguretat">
  <titol>Criptografia pràctica</titol>
  <autor>Sofia Keller</autor>
  <preu moneda="EUR">41.90</preu>
  <exhaurit/>
</llibre>
```

| Part | Exemple | Notes |
| --- | --- | --- |
| **Declaració** | `<?xml version="1.0" encoding="UTF-8"?>` | Recomanada. Si hi és, ha de ser el primer de tot |
| **Element** | `<titol>…</titol>` | Etiqueta d'obertura, contingut i etiqueta de tancament |
| **Element buit** | `<exhaurit/>` | Equival a `<exhaurit></exhaurit>` |
| **Element arrel** | `<llibre>` | N'hi ha un i només un, i conté tots els altres |
| **Atribut** | `id="L3"` | Parella nom-valor dins de l'etiqueta d'obertura, sempre entre cometes |
| **Comentari** | `<!-- … -->` | No pot contenir `--` |
| **Instrucció de procés** | `<?xml-stylesheet …?>` | Missatge per a una aplicació |
| **Secció CDATA** | `<![CDATA[ if (a < b) ]]>` | Text que no s'analitza |
| **Entitat** | `&lt;` | Representa un caràcter o un text |

Els noms comencen per una lletra o `_`, no poden tenir espais i distingeixen majúscules de minúscules.

#### L'arbre

Tot document XML és un **arbre de nodes**. D'aquí ve el vocabulari: pare, fill, germà, avantpassat i descendent.

```text
              llibre  (id, categoria)
      ┌─────────┼──────────┬───────────┐
    titol     autor      preu       exhaurit
      │         │      (moneda)
 "Criptogr…" "Sofia…"   "41.90"
```

#### Element o atribut?

| Element | Atribut |
| --- | --- |
| La dada pot créixer, repetir-se o tenir parts | Valor simple, únic i curt |
| És contingut | És informació sobre el contingut: identificador, unitat, idioma |

`<autor>` ha de ser un element perquè un llibre pot tenir dos autors, i un atribut no es pot repetir.

#### Entitats predefinides

| Caràcter | S'escriu |
| --- | --- |
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |
| `"` | `&quot;` |
| `'` | `&apos;` |

A més, qualsevol caràcter es pot escriure pel codi: `&#8364;` o `&#x20AC;` és `€`.

### JSON

JSON (RFC 8259) té sis tipus de valors: objecte, llista, cadena, nombre, booleà i `null`.

```json
{
  "id": "L3",
  "titol": "Criptografia pràctica",
  "autors": ["Sofia Keller"],
  "preu": 41.9,
  "exhaurit": true,
  "observacions": null
}
```

Regles que es trenquen sovint: les claus i les cadenes van entre **cometes dobles**, no hi pot haver una coma després de l'últim element, no admet comentaris i s'ha d'intercanviar en UTF-8.

### YAML

YAML 1.2 fa servir el **sagnat** per indicar l'estructura. Tot document JSON és, a la pràctica, també YAML.

```yaml
---
id: L3
titol: Criptografia pràctica
autors:
  - Sofia Keller
preu: 41.90
exhaurit: true   # admet comentaris
```

El sagnat es fa amb **espais, mai amb tabuladors**. El perill és el tipus que el programa endevina quan no hi ha cometes:

| S'escriu | Es pot llegir com | Solució |
| --- | --- | --- |
| `versio: 1.10` | El nombre 1,1 | `"1.10"` |
| `pais: NO` | `false`, amb un analitzador de YAML 1.1 | `"NO"` |
| `data: 2026-12-01` | Una data, no un text | `"2026-12-01"` |
| `codi: 010` | 8 en YAML 1.1; 10 en YAML 1.2 | `"010"` |

### El mateix en els tres

[![Un llibre escrit en XML, JSON i YAML, i l'arbre que tenen en comú](../assets/images/mateixa-dada.svg){ width="800" loading=lazy }](../assets/images/mateixa-dada.svg)

| Concepte | XML | JSON | YAML |
| --- | --- | --- | --- |
| Text barrejat amb marques | Sí | No | No |
| Tipus de dades propis | No, els dona l'esquema | Sí | Sí |
| Atributs | Sí | No | No |
| Comentaris | Sí | No | Sí |
| Espais de noms | Sí | No | No |
| Llenguatge d'esquemes habitual | XSD | JSON Schema | JSON Schema |
| Diversos documents en un fitxer | No | No (sí a JSON Lines) | Sí, separats per `---` |

### La codificació de caràcters

Un fitxer de text és una seqüència de **bytes**. La codificació diu quin caràcter representa cada grup de bytes.

| Codificació | `à` | Notes |
| --- | --- | --- |
| UTF-8 | `C3 A0` | De 1 a 4 bytes per caràcter. L'habitual avui |
| ISO-8859-1, Windows-1252 | `E0` | Un byte per caràcter; fitxers antics |
| UTF-16 | `00 E0` o `E0 00` | 2 o 4 bytes; intern a Windows i a Java |

Si es llegeix UTF-8 com si fos Windows-1252, `à` es veu `Ã` seguit d'un espai. Si passa al revés, l'analitzador d'XML s'atura, perquè `E0` no és UTF-8 correcte. La declaració `encoding` ha de coincidir amb com
s'ha desat **de debò** el fitxer: canviar-la no el converteix.

## 1.4 Eines d'edició

| Tipus | Exemples | Què aporten |
| --- | --- | --- |
| Editors de codi | Visual Studio Code, VSCodium, Notepad++, Vim | Ressaltat, plegat, tancament d'etiquetes, extensions |
| Editors especialitzats en XML | Oxygen XML Editor, XMLSpy | Validació, vista d'arbre, XSLT i XQuery (de pagament) |
| Línia d'ordres | `xmllint`, `jq`, `yamllint` | Comprovar i formatar dins d'un guió |
| En línia | Validadors del W3C | Sense instal·lar res |

Què s'espera d'un bon editor: ressaltat de sintaxi, sagnat automàtic, avís d'errors mentre s'escriu, autocompleció a partir de l'esquema i indicació de la codificació del fitxer.

!!! warning "Eines en línia i dades reals"
    Un validador en línia rep una còpia del document. No hi enganxis fitxers amb dades personals, contrasenyes ni configuracions d'una empresa.

## 1.5 Elaboració de documents ben formats

Un document XML està **ben format** (*well-formed*) quan compleix les regles sintàctiques d'XML:

1. Hi ha **un sol element arrel**.
2. Tota etiqueta oberta es **tanca**.
3. Els elements estan **ben niats**: l'últim que s'obre és el primer que es tanca.
4. Els valors dels atributs van **entre cometes** i cap atribut es repeteix en un mateix element.
5. `<` i `&` no surten sols al contingut.
6. Els noms són correctes, i coincideixen en majúscules i minúscules.
7. La codificació real és la que es declara.

<!-- prova -->
```bash title="Comprovar-ho: si no diu res, està ben format"
$ xmllint --noout biblioteca.xml
```

<!-- fitxer: dolent.xml -->
```xml title="dolent.xml"
<llibre>
  <titol>Tallafocs i <em>VPN</titol></em>
</llibre>
```

<!-- prova: falla -->
```bash
$ xmllint --noout dolent.xml
dolent.xml:2: parser error : Opening and ending tag mismatch: em line 2 and titol
  <titol>Tallafocs i <em>VPN</titol></em>
                                    ^
dolent.xml:2: parser error : Opening and ending tag mismatch: titol line 2 and em
  <titol>Tallafocs i <em>VPN</titol></em>
                                         ^
```

L'analitzador diu el fitxer, la línia i què esperava. Es corregeix **sempre el primer error**: els altres poden ser-ne conseqüència.

### Per què és tan estricte

L'especificació obliga l'analitzador d'XML a **aturar-se** davant d'un error de sintaxi: no pot endevinar què volia dir l'autor. Això té dues conseqüències:

- Un document mal format no arriba a processar-se a mitges. En una factura o una configuració, és preferible.
- Tots els programes entenen el mateix. Quan dos analitzadors interpreten de manera diferent un document dubtós, s'obre la porta a errors i a atacs.

HTML va triar el contrari: els navegadors recuperen els errors seguint unes regles comunes, perquè la pàgina es vegi igualment.

### Ben format i vàlid

| | Ben format | Vàlid |
| --- | --- | --- |
| Compleix | La sintaxi d'XML | A més, les regles d'un vocabulari (DTD, XSD…) |
| Què detecta | Etiquetes sense tancar | Un preu negatiu, un títol que falta |
| Obligatori | Sempre | Quan l'aplicació ho demana |

La validació és el [bloc 4](4-esquemes.md).

## 1.6 Utilització d'espais de noms

Quan es barregen vocabularis, dos elements es poden dir igual i voler dir coses diferents: `<titol>` d'un llibre i `<titol>` acadèmic. Un **espai de noms** (*namespace*) identifica a quin vocabulari pertany
cada nom.

<!-- fitxer: fitxa.xml -->
```xml title="fitxa.xml"
<?xml version="1.0" encoding="UTF-8"?>
<fitxa xmlns="https://biblioteca.example/ns/fitxa"
       xmlns:p="https://biblioteca.example/ns/persona">
  <titol>Criptografia pràctica</titol>
  <p:autor>
    <p:nom>Sofia Keller</p:nom>
    <p:titol>Doctora en matemàtiques</p:titol>
  </p:autor>
</fitxa>
```

| Peça | Significat |
| --- | --- |
| `xmlns="…"` | **Espai per defecte**: el dels elements sense prefix, en aquest element i els seus descendents |
| `xmlns:p="…"` | Associa el **prefix** `p` a un espai |
| `https://…/persona` | El nom de l'espai: un **URI** |

Punts que confonen:

- L'URI és només un **identificador únic**. No cal que hi hagi res en aquesta adreça i l'analitzador no hi va.
- El que compta és l'URI, no el prefix. `p:titol` i `x:titol` són el mateix element si `p` i `x` apunten al mateix URI.
- Els **atributs sense prefix** no pertanyen a cap espai, ni tan sols al per defecte.
- Un prefix sense declarar és un error.

### Avantatges

- Eviten **col·lisions** de noms en combinar vocabularis.
- Permeten que un programa processi només els elements que coneix.
- Identifiquen la **versió** d'un vocabulari, si es posa dins de l'URI.

La conseqüència pràctica surt en consultar el document: `//titol` busca elements **sense** espai de noms i aquí no en troba cap.

<!-- prova -->
```bash
$ xmllint --xpath 'count(//titol)' fitxa.xml
0
$ xmllint --xpath 'count(//*[local-name()="titol"])' fitxa.xml
2
$ xmllint --xpath 'string(//*[local-name()="titol" and namespace-uri()="https://biblioteca.example/ns/persona"])' fitxa.xml
Doctora en matemàtiques
```

Espais habituals:

| Vocabulari | URI |
| --- | --- |
| XHTML | `http://www.w3.org/1999/xhtml` |
| SVG | `http://www.w3.org/2000/svg` |
| XML Schema | `http://www.w3.org/2001/XMLSchema` |
| XSLT | `http://www.w3.org/1999/XSL/Transform` |
| Atom | `http://www.w3.org/2005/Atom` |

## Complements

### Com es processa un document

| Model | Com treballa | Quan convé |
| --- | --- | --- |
| **DOM** | Carrega tot l'arbre a la memòria | Documents petits o mitjans; cal moure-s'hi i modificar |
| **SAX** (esdeveniments) | Llegeix i avisa: «s'ha obert un element» | Documents enormes; una sola passada |
| **StAX** (*pull*) | El programa demana el fragment següent | Com SAX, amb més control |

Un document XML ocupa a la memòria, com a DOM, diverses vegades el que ocupa al disc.

### Markdown

Markdown marca amb signes que ja semblen el que volen dir. CommonMark n'és l'especificació més estesa.

```markdown
# Títol
Text amb **negreta**, `codi` i un [enllaç](https://www.w3.org/).

- Un element
- Un altre
```

Es converteix a HTML i és el format dels README, de la documentació tècnica i d'aquests apunts.

## Aprofundiment

### Quant ocupa i quant triga

Cent mil llibres inventats, amb les mateixes dades en cada format:

| Format | Mida | Comprimit amb gzip |
| --- | --- | --- |
| XML | 13,8 MB | 1,38 MB |
| JSON | 12,8 MB | 1,36 MB |
| CSV | **5,8 MB** | 1,22 MB |

Sense comprimir, XML ocupa més del doble que CSV, perquè els noms es repeteixen a cada llibre. **Comprimit**, la diferència gairebé desapareix. Per això els servidors envien les respostes comprimides, i per això «XML ocupa massa» no sol ser un bon argument.

Comptar els llibres de xarxes del fitxer XML, amb Python:

| Manera de llegir | Temps | Memòria |
| --- | --- | --- |
| Arbre sencer, amb una biblioteca lenta (`minidom`) | 2,45 s | 322 MB |
| Arbre sencer, amb `ElementTree` | 0,22 s | 102 MB |
| **En flux**: llegeix un llibre, el compta i l'oblida | 0,27 s | **14 MB** |

L'arbre ocupa entre 7 i 23 vegades la mida del fitxer. Amb un document d'1 GB, l'arbre no cap a l'ordinador, i el flux continua ocupant 14 MB.

### Accents trencats: diagnòstic

<!-- prova -->
```bash title="Els bytes no enganyen"
$ printf 'à' | od -An -tx1
 c3 a0
$ printf 'à' | iconv -f UTF-8 -t ISO-8859-1 | od -An -tx1
 e0
$ printf 'Història' | iconv -f ISO-8859-1 -t UTF-8
HistÃ²ria
```

La tercera ordre reprodueix l'error de sempre: un text que **ja era** UTF-8 es torna a convertir.

| Es veu | Ha passat | Solució |
| --- | --- | --- |
| `HistÃ²ria` | UTF-8 llegit com si fos Windows-1252 | Dir al programa que és UTF-8 |
| `Hist�ria` | Windows-1252 llegit com si fos UTF-8 | Convertir el fitxer amb `iconv` |
| `HistÃƒÂ²ria` | S'ha convertit **dues** vegades | Tornar a l'original; no afegir una tercera conversió |
| `Hist?ria` | S'ha desat en una codificació que no té la lletra | S'ha **perdut**: cal l'original |

### Les trampes de YAML, executades

<!-- fitxer: trampes.yaml -->
```yaml title="trampes.yaml"
versio: 1.10
pais: NO
permisos: 0644
port: 22:22
actiu: "no"
```

<!-- prova -->
```bash
$ python3 -c "import yaml; print(yaml.safe_load(open('trampes.yaml')))"
{'versio': 1.1, 'pais': False, 'permisos': 420, 'port': 1342, 'actiu': 'no'}
```

| Volíem | Hem obtingut | Per què |
| --- | --- | --- |
| La versió 1.10 | `1.1` | És un nombre, i el zero final no compta |
| Noruega | `False` | YAML 1.1 entén `NO` com a booleà |
| Permisos 0644 | `420` | El zero inicial vol dir octal |
| Port 22 cap a 22 | `1342` | Nombre en base 60: 22 × 60 + 22 |
| El text «no» | `'no'` | Aquest porta **cometes** |

La norma pràctica: cometes a tot el que és un **codi** (versions, telèfons, ports, països), encara que sembli un nombre.

### Són el mateix document?

Dos sistemes generen aquests fitxers. `diff` diu que són diferents:

<!-- fitxer: a.xml -->
```xml title="a.xml"
<llibre id="L3" any="2023"><exhaurit/></llibre>
```

<!-- fitxer: b.xml -->
```xml title="b.xml"
<llibre   any='2023' id='L3'><exhaurit></exhaurit></llibre>
```

<!-- prova -->
```bash title="La forma canònica elimina les diferències que no volen dir res"
$ xmllint --c14n a.xml
<llibre any="2023" id="L3"><exhaurit></exhaurit></llibre>
$ xmllint --c14n b.xml
<llibre any="2023" id="L3"><exhaurit></exhaurit></llibre>
```

Per a XML, l'ordre dels atributs, el tipus de cometes i la manera d'escriure un element buit **no tenen significat**. La forma canònica (C14N) n'escull una de sola. És imprescindible per **signar** documents: se signa la forma canònica i no els bytes, i així la signatura d'una factura no es trenca perquè un programa ha canviat unes cometes.

### On n'hi ha en un sistema

| Fitxer | Format | Error típic |
| --- | --- | --- |
| `/etc/netplan/*.yaml` | YAML | Sagnat: la xarxa no puja |
| `/etc/docker/daemon.json` | JSON | Una coma de més: Docker no arrenca |
| `compose.yaml` | YAML | Ports sense cometes |
| `document.docx` | ZIP amb XML a dins | Un sol XML mal format i el programa diu que està danyat |
| `.ini`, `.conf` | Text clau-valor, sense norma comuna | Un comentari a la mateixa línia, que passa a formar part del valor |
| `.gpx` d'una ruta | XML | Espai de noms que la consulta ignora |

Abans de reiniciar un servei, **sempre** es comprova el fitxer: `netplan try`, `jq . daemon.json`, `docker compose config`.

## Exercicis resolts

??? example "1. Troba els errors"
    ```xml
    <?xml version="1.0"?>
    <Comanda num=17>
      <client>Ferrer & Fills</client>
      <nota>Entregar <b>abans de les <i>12 h</b></i></nota>
    </comanda>
    ```

    1. `num=17` sense cometes. 2. `&` sol: cal `&amp;`. 3. `<b>` i `<i>` encreuats. 4. `<Comanda>` es tanca amb `</comanda>`: majúscules diferents. Es corregeixen **d'un en un**, començant pel primer que diu l'analitzador.

??? example "2. Quin format?"
    a) La configuració d'un servidor que editen tres persones. b) Les lectures d'un sensor, una per segon. c) Un contracte amb text, notes i referències que s'ha de signar. d) La resposta d'una API per a una aplicació de mòbil.

    a) **YAML** o TOML: admet comentaris. b) **CSV** o JSON Lines: s'hi afegeix una línia sense tocar la resta. c) **XML**: contingut mixt, esquema i signatura. d) **JSON**.

??? example "3. La consulta que no troba res"
    `xmllint --xpath '//trk/name' ruta.gpx` respon *XPath set is empty*, i l'element hi és. Què passa?

    El fitxer té un **espai de noms per defecte** (`xmlns="http://www.topografix.com/GPX/1/1"`), i `trk` sense prefix busca elements sense espai. Solució ràpida: `//*[local-name()="trk"]/*[local-name()="name"]`. En un programa, es declara el prefix.

??? example "4. D'XML a JSON, a mà"
    Escriu en JSON: `<alumne dni="X"><nom>Ada</nom><modul>0373</modul></alumne>`. Un alumne pot tenir diversos mòduls.

    ```json
    { "dni": "X", "nom": "Ada", "moduls": ["0373"] }
    ```

    `moduls` és una **llista** encara que només n'hi hagi un, i `"0373"` va entre cometes: com a nombre, `0373` no és JSON vàlid, i si ho fos perdria el zero.

## Preguntes de repàs

??? question "Per què JSON no és un llenguatge de marques?"
    Perquè no afegeix marques a un text: descriu una estructura de dades amb objectes, llistes i valors.

??? question "Pot ser vàlid un document que no està ben format?"
    No. Primer ha d'estar ben format; si no, ni tan sols es pot analitzar.

??? question "Un fitxer declara UTF-8, però s'ha desat en Windows-1252. Què passa?"
    Si té accents, l'analitzador troba bytes que no són UTF-8 i s'atura. S'ha de convertir el fitxer, no la declaració.

??? question "Els prefixos `a:nom` i `b:nom` poden ser el mateix element?"
    Sí, si `a` i `b` estan associats al mateix URI.

??? question "Quan triaries un atribut en lloc d'un element?"
    Per a un valor simple, que no es repeteix i que informa sobre l'element: un identificador, una unitat o un idioma.
