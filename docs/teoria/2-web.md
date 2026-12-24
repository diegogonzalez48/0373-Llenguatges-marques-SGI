# 2. Utilització de llenguatges de marques en entorns web

<!-- carpeta: biblioteca -->

!!! abstract "Resultat d'aprenentatge"
    **RA2.** Utilitza llenguatges de marques per a la transmissió i presentació de informació a través del web analitzant l'estructura dels documents i identificant-ne els elements.

    A la pràctica: [Guia del laboratori · A2](../a2-html-css.md).

Una pàgina web reparteix la feina entre tres llenguatges:

| Llenguatge | Responsabilitat | Pregunta que respon |
| --- | --- | --- |
| **HTML** | Estructura i significat | Què és això? |
| **CSS** | Presentació | Quin aspecte té? |
| **JavaScript** | Comportament | Què passa quan l'usuari fa alguna cosa? |

## 2.1 Estàndards web. Versions. Classificació

### Qui els fa

| Organització | Què publica |
| --- | --- |
| **WHATWG** | *HTML Living Standard*, DOM, Fetch, URL |
| **W3C** | CSS, SVG, accessibilitat (WCAG), XML i la seva família |
| **IETF** | HTTP, URI, Atom, JSON |
| **Ecma International** | ECMAScript, la norma de JavaScript |

Un **estàndard** permet que la mateixa pàgina funcioni en navegadors diferents, i que qualsevol pugui fer un navegador nou.

### Versions d'HTML

| Versió | Any | Què aporta |
| --- | --- | --- |
| HTML 2.0 | 1995 | Primera norma (RFC 1866) |
| HTML 3.2 | 1997 | Taules i etiquetes de presentació, com `<font>` |
| HTML 4.01 | 1999 | Separa contingut i presentació; variants *strict*, *transitional* i *frameset* |
| XHTML 1.0 | 2000 | HTML 4 escrit amb les regles d'XML |
| HTML5 | 2014 | Elements semàntics, àudio, vídeo, `canvas`, formularis nous |
| *HTML Living Standard* | Actual | Sense números de versió: s'actualitza contínuament |

### Semblances i diferències

| | HTML 4.01 | XHTML 1.0 | HTML actual |
| --- | --- | --- | --- |
| Sintaxi | SGML | XML | Pròpia, amb regles de recuperació d'errors |
| `DOCTYPE` | Llarg, amb la DTD | Llarg, amb la DTD | `<!doctype html>` |
| Etiquetes en minúscula | Recomanat | Obligatori | Recomanat |
| Tancar totes les etiquetes | No | Sí: `<br />`, `</p>` | No cal: `<br>` |
| Cometes als atributs | No sempre | Sempre | No sempre, però convé |
| Un error de sintaxi | El navegador se'n surt | Si se serveix com a XML, la pàgina no es mostra | El navegador se'n surt, i tots igual |
| Estructura de la pàgina | `<div id="header">` | `<div id="header">` | `<header>`, `<main>`, `<article>` |

Les tres comparteixen la base: `html`, `head`, `body`, encapçalaments, paràgrafs, enllaços, llistes i taules. Etiquetes com `<font>`, `<center>` o `<frame>` són **obsoletes**: es fan amb CSS o han desaparegut.

XHTML continua sent útil quan la pàgina s'ha de tractar amb eines d'XML. Els llibres electrònics EPUB en són un exemple.

## 2.2 Estructura d'un document HTML

```html title="El mínim correcte"
<!doctype html>
<html lang="ca">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Biblioteca de barri</title>
</head>
<body>
  <h1>Biblioteca de barri</h1>
</body>
</html>
```

| Part | Funció |
| --- | --- |
| `<!doctype html>` | Diu al navegador que faci servir el **mode estàndard**. Sense ell, entra en un mode de compatibilitat amb pàgines dels anys noranta |
| `<html lang="ca">` | Arrel. L'idioma serveix per als lectors de pantalla, la separació de paraules i els traductors |
| `<head>` | Informació **sobre** la pàgina: no es veu |
| `<meta charset>` | Codificació. Ha de ser dins dels primers 1024 bytes |
| `<meta name="viewport">` | Fa que el mòbil no simuli una pantalla gran |
| `<title>` | Títol de la pestanya, dels favorits i dels cercadors |
| `<body>` | El que es veu |

### Seccions semàntiques

```text
┌───────────────── body ─────────────────┐
│ header   títol, logotip                │
│ nav      enllaços principals           │
│ ┌───────────── main ───────────────┐   │
│ │ article / section      │ aside    │   │
│ └──────────────────────────────────┘   │
│ footer   contacte, avís legal          │
└────────────────────────────────────────┘
```

| Element | Per a |
| --- | --- |
| `<header>` | Capçalera de la pàgina o d'una secció |
| `<nav>` | Grup d'enllaços de navegació |
| `<main>` | Contingut principal. N'hi ha un de visible per pàgina |
| `<article>` | Peça que té sentit sola: una notícia, una fitxa |
| `<section>` | Part temàtica, amb el seu encapçalament |
| `<aside>` | Contingut relacionat però secundari |
| `<footer>` | Peu |
| `<div>`, `<span>` | Sense significat: només per agrupar |

Es fa servir un element pel que **vol dir**, no per l'aspecte. Els encapçalaments `<h1>` a `<h6>` formen l'índex de la pàgina i no s'han de saltar nivells.

## 2.3 Identificació d'etiquetes i atributs d'HTML

### Text

| Etiqueta | Significat |
| --- | --- |
| `<p>` | Paràgraf |
| `<strong>` | Molt important |
| `<em>` | Èmfasi, que canvia el sentit de la frase |
| `<code>`, `<pre>` | Codi; text amb els espais tal com són |
| `<blockquote>`, `<cite>` | Citació; títol d'una obra |
| `<time datetime="2026-12-01">` | Data que un programa entén |
| `<br>` | Salt de línia dins d'un vers o d'una adreça, no per separar paràgrafs |

### Enllaços

```html
<a href="https://www.w3.org/">W3C</a>
<a href="llibres/l3.html">Ruta relativa</a>
<a href="#prestecs">Un punt de la mateixa pàgina</a>
<a href="mailto:taulell@biblioteca.example">Escriu-nos</a>
```

El text de l'enllaç ha de dir on va: «Horari de la biblioteca», no «clica aquí».

### Imatges i multimèdia

```html
<img src="facana.jpg" alt="Façana de la biblioteca, amb la porta oberta" width="800" height="533">
```

`alt` és el text que substitueix la imatge. Si és purament decorativa, es posa buit: `alt=""`. `width` i `height` reserven l'espai i eviten que la pàgina salti mentre es carrega.

### Llistes

`<ul>` (sense ordre), `<ol>` (amb ordre) i `<dl>` (termes i definicions). Els elements de les dues primeres són `<li>`.

### Taules

Per a **dades tabulars**, no per col·locar coses a la pàgina.

```html
<table>
  <caption>Llibres de xarxes</caption>
  <thead>
    <tr><th scope="col">Títol</th><th scope="col">Any</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Introducció a les xarxes</th><td>2018</td></tr>
    <tr><th scope="row">Tallafocs i VPN</th><td>2020</td></tr>
  </tbody>
</table>
```

`scope` diu si una capçalera ho és de la columna o de la fila. `colspan` i `rowspan` uneixen cel·les.

### Formularis

```html
<form action="/cerca" method="get">
  <label for="t">Títol</label>
  <input id="t" name="t" type="search" required minlength="3">
  <label for="c">Categoria</label>
  <select id="c" name="c">
    <option value="xarxes">Xarxes</option>
    <option value="dades">Dades</option>
  </select>
  <button>Cerca</button>
</form>
```

| Atribut | Funció |
| --- | --- |
| `action` | On s'envien les dades |
| `method` | `get`: a l'URL, per consultar. `post`: al cos de la petició, per crear o modificar |
| `name` | Nom amb què el servidor rep la dada. Sense `name`, no s'envia |
| `for` i `id` | Uneixen l'etiqueta i el camp |
| `type` | `text`, `email`, `number`, `date`, `password`, `file`, `checkbox`, `radio`… |
| `required`, `min`, `max`, `pattern` | Validació al navegador |

!!! danger "La validació del navegador és una comoditat, no una mesura de seguretat"
    Qualsevol pot enviar la petició sense passar pel formulari. El servidor ha de tornar a comprovar-ho tot.

### Atributs globals

`id` (únic a la pàgina), `class` (es pot repetir), `lang`, `title`, `hidden`, `tabindex` i `data-*` per a dades pròpies.

## 2.4 Eines de disseny web

| Tipus | Exemples | Per a què |
| --- | --- | --- |
| Editor de codi | Visual Studio Code, VSCodium | Escriure HTML, CSS i JavaScript |
| Eines del navegador | Inspector, consola, xarxa (F12) | Provar canvis, mesurar, depurar |
| Prototips | Figma, Penpot | Dissenyar abans de programar |
| Generadors de webs estàtiques | Hugo, Jekyll, Zensical | Fer un web a partir de Markdown |
| Gestors de continguts | WordPress, Drupal | Publicar sense escriure HTML (mòdul 0376) |
| Biblioteques d'estils | Bootstrap, Tailwind CSS | Components i classes ja fets |

Els editors visuals (*WYSIWYG*) són còmodes, però sovint generen HTML sobrer. Cal saber llegir el que produeixen.

### Accessibilitat

Les WCAG del W3C organitzen els requisits en quatre principis: la pàgina ha de ser **perceptible, operable, comprensible i robusta**. Hi ha tres nivells (A, AA i AAA). Al sector públic, el Reial decret 1112/2018
obliga a complir uns requisits d'accessibilitat.

Mínims que ha de tenir qualsevol pàgina: idioma declarat, text alternatiu, etiquetes als formularis, ordre d'encapçalaments, contrast suficient (4,5 : 1 per al text normal, al nivell AA) i que tot es pugui fer
amb el teclat.

## 2.5 Fulles d'estil (CSS)

### Avantatges

- Un sol fitxer controla l'aspecte de **totes** les pàgines.
- L'HTML queda net i és més curt.
- El navegador desa el full a la memòria cau.
- El mateix contingut s'adapta a la pantalla, al paper o a un altre tema.

### On es posa

| Manera | Exemple | Quan |
| --- | --- | --- |
| **Externa** | `<link rel="stylesheet" href="estil.css">` | Gairebé sempre |
| Interna | `<style> … </style>` al `<head>` | Una pàgina única |
| En línia | `<p style="color: red">` | Evita-la: no es reutilitza i costa de canviar |

### Una regla

```css
.fitxa h2 {              /* selector */
  color: #1f3a5f;        /* propietat: valor; */
  margin-bottom: 0.5rem;
}
```

### Selectors

| Selector | Tria |
| --- | --- |
| `p` | Tots els `<p>` |
| `.avis` | Els que tenen `class="avis"` |
| `#prestecs` | El que té `id="prestecs"` |
| `nav a` | `<a>` a dins de `<nav>`, a qualsevol profunditat |
| `ul > li` | `<li>` fills directes d'`<ul>` |
| `input[type="email"]` | Segons un atribut |
| `a:hover`, `input:focus` | Segons l'estat |
| `tr:nth-child(even)` | Files parelles |
| `p::first-line` | Una part de l'element |

### Cascada, especificitat i herència

Si dues regles es contradiuen, es decideix per ordre:

1. **Importància i origen**: `!important`, i després autor, usuari i navegador.
2. **Especificitat**: guanya el selector més precís.
3. **Ordre**: a igualtat, l'última regla escrita.

| Selector | `id` | Classes, atributs, pseudoclasses | Elements |
| --- | --- | --- | --- |
| `#menu a` | 1 | 0 | 1 |
| `nav a.actiu` | 0 | 1 | 2 |
| `nav ul li a` | 0 | 0 | 4 |

Es compara d'esquerra a dreta: `#menu a` guanya les altres dues. Algunes propietats, com `color` i `font-family`, a més s'**hereten** dels pares; d'altres, com `margin` i `border`, no.

### Model de caixa

```text
┌──────────── margin ────────────┐
│ ┌───────── border ───────────┐ │
│ │ ┌─────── padding ────────┐ │ │
│ │ │        contingut       │ │ │
│ │ └────────────────────────┘ │ │
│ └────────────────────────────┘ │
└────────────────────────────────┘
```

Per defecte, `width` mesura només el contingut. Amb `box-sizing: border-box` inclou també el farciment i la vora, que és més fàcil de calcular.

### Unitats i colors

| Unitat | Relativa a |
| --- | --- |
| `px` | Píxel CSS, fix |
| `rem` | Mida de lletra de l'arrel. Respecta la preferència de l'usuari |
| `em` | Mida de lletra de l'element |
| `%` | L'element que el conté |
| `vw`, `vh` | 1 % de l'amplada o de l'alçada de la finestra |

Colors: `#1f3a5f`, `rgb(31 58 95)`, `hsl(214 51% 25%)` o un nom. Les **propietats personalitzades** (`--principal: #1f3a5f`, i després `var(--principal)`) eviten repetir valors.

### Distribució

| Tècnica | Per a |
| --- | --- |
| **Flexbox** (`display: flex`) | Una dimensió: una fila de botons, una barra |
| **Grid** (`display: grid`) | Dues dimensions: l'estructura de la pàgina, una galeria |
| `position` | Casos concrets: una capçalera fixa |

### Disseny adaptatiu

La mateixa pàgina s'adapta a la mida de la pantalla. S'acostuma a començar pel mòbil i afegir columnes quan hi ha espai (*mobile first*):

```css
main { display: grid; gap: 1rem; }

@media (min-width: 50rem) {
  main { grid-template-columns: 2fr 1fr; }
}
```

## 2.6 Validació de documents HTML i CSS

Validar és comprovar que el document segueix l'estàndard. Com que el navegador amaga els errors, sense validar no es veuen.

| Eina | Què comprova |
| --- | --- |
| [Nu Html Checker](https://validator.w3.org/nu/) | HTML i CSS. També es pot instal·lar |
| [CSS Validation Service](https://jigsaw.w3.org/css-validator/) | CSS |
| [W3C Feed Validation Service](https://validator.w3.org/feed/) | RSS i Atom |
| Lighthouse, axe, WAVE | Accessibilitat i rendiment |

Errors freqüents:

| Error | Conseqüència |
| --- | --- |
| Un `id` repetit | Enllaços, etiquetes i guions troben només el primer |
| Un element mal niat: `<p><div></div></p>` | El navegador tanca el `<p>` abans, i l'arbre no és el que s'ha escrit |
| Falta `alt` | La imatge no existeix per a qui no la veu |
| Falta el `label` | El camp no té nom |
| Propietat CSS mal escrita | S'ignora en silenci |

Una pàgina vàlida no és necessàriament bona: el validador no sap si el text alternatiu té sentit ni si s'ha fet servir l'element adequat.

## 2.7 Llenguatges de marques per a la sindicació de continguts

La **sindicació** publica un fitxer amb les novetats d'un web, el **canal** (*feed*), perquè altres programes el consultin. Qui el llegeix no ha de visitar la pàgina ni donar el correu.

```text
 web ──► canal (feed.atom) ◄── consulta periòdica ── agregador ──► persona
```

### Tecnologies

| Format | Base | Notes |
| --- | --- | --- |
| **RSS 2.0** | XML | El més antic i estès. És el dels pòdcasts |
| **Atom** (RFC 4287) | XML, amb espai de noms | Norma de l'IETF, més precisa: identificador i data obligatoris |
| **JSON Feed** | JSON | Recent, menys estès |

### Estructura

=== "Atom"

    <!-- fitxer: novetats.atom -->
    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <feed xmlns="http://www.w3.org/2005/Atom" xml:lang="ca">
      <title>Novetats de la biblioteca</title>
      <id>https://biblioteca.example/novetats</id>
      <updated>2026-03-12T09:00:00Z</updated>
      <author><name>Biblioteca de barri</name></author>
      <entry>
        <title>Nou llibre: Tallafocs i VPN</title>
        <id>https://biblioteca.example/llibres/l6</id>
        <link href="https://biblioteca.example/llibres/l6"/>
        <updated>2026-03-12T09:00:00Z</updated>
        <summary>Ja es pot demanar en préstec.</summary>
      </entry>
    </feed>
    ```

=== "RSS 2.0"

    <!-- fitxer: novetats.rss -->
    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <rss version="2.0">
      <channel>
        <title>Novetats de la biblioteca</title>
        <link>https://biblioteca.example/</link>
        <description>Llibres nous i avisos</description>
        <item>
          <title>Nou llibre: Tallafocs i VPN</title>
          <link>https://biblioteca.example/llibres/l6</link>
          <guid>https://biblioteca.example/llibres/l6</guid>
          <pubDate>Thu, 12 Mar 2026 09:00:00 GMT</pubDate>
        </item>
      </channel>
    </rss>
    ```

| Concepte | Atom | RSS 2.0 |
| --- | --- | --- |
| Arrel | `feed` | `rss` > `channel` |
| Novetat | `entry` | `item` |
| Identificador | `id`, obligatori | `guid`, opcional |
| Data | `updated`, ISO 8601 | `pubDate`, format del correu electrònic |

L'identificador no ha de canviar mai: l'agregador el fa servir per saber què ja s'ha llegit.

La pàgina anuncia el canal al `<head>`:

```html
<link rel="alternate" type="application/atom+xml" title="Novetats" href="/novetats.atom">
```

### Àmbits d'aplicació

- Notícies, blogs i revistes científiques.
- **Pòdcasts**: un canal RSS amb un element `enclosure` que apunta a l'àudio.
- **Avisos de seguretat**: fabricants i equips de resposta publiquen les vulnerabilitats en canals.
- Versions noves de programari i canvis en repositoris.
- Alimentar una altra pàgina o un xat d'equip de manera automàtica.

Un **agregador** pot ser una aplicació (Thunderbird), un servei web o un programa instal·lat al servidor propi (FreshRSS). Un **directori** recull canals per temes.

!!! warning "Un canal és contingut d'un tercer"
    Els resums poden portar HTML. Qui els mostra n'ha de treure els guions abans, i no ha de resoldre les entitats externes de l'XML.

## Complements

### HTML i seguretat

| Risc | Mesura a l'HTML |
| --- | --- |
| Guions o estils d'un servidor aliè que algú ha modificat | Atribut `integrity` (SRI), o servir-los des del mateix web |
| Injecció de guions | Capçalera o `<meta>` *Content-Security-Policy* |
| Enviar dades sense xifrar | Tot el web amb HTTPS |
| Informació oblidada | Cap contrasenya ni comentari intern al codi: tothom el pot llegir |

## Aprofundiment

### El que s'escriu i el que entén el navegador

```html title="El que hem escrit"
<p>Horari: <div>de 9 a 14 h</div></p>
```

```html title="L'arbre que en fa el navegador"
<p>Horari: </p><div>de 9 a 14 h</div><p></p>
```

Un `<div>` no pot anar dins d'un `<p>`. El navegador tanca el paràgraf, treu el `<div>` a fora i inventa un paràgraf buit per a l'etiqueta de tancament que sobra. La regla `p div { color: red }` no s'aplicarà mai, i mirant el fitxer no s'entén per què. L'**inspector** ensenya l'arbre real.

### Què rep el servidor

El formulari de cerca, amb «Tallafocs & VPN» al camp i enviat amb `get`:

<!-- prova -->
```bash
$ node -p "new URLSearchParams({ t: 'Tallafocs & VPN', c: 'xarxes', any: 'més de 5' }).toString()"
t=Tallafocs+%26+VPN&c=xarxes&any=m%C3%A9s+de+5
```

| Caràcter | A l'URL | Per què |
| --- | --- | --- |
| Espai | `+` | Un URL no pot tenir espais |
| `&` | `%26` | Separa un camp del següent |
| `é` | `%C3%A9` | Els dos bytes d'UTF-8 |

Tot això queda a l'historial, als favorits i als registres del servidor i del proxy. Per això una contrasenya no s'envia **mai** amb `get`.

### Contrast, calculat

<!-- fitxer: contrast.js -->
```javascript title="contrast.js"
function lluminositat(hex) {
  const [r, g, b] = hex.match(/\w\w/g).map((x) => {
    const c = parseInt(x, 16) / 255;
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}
for (const [text, fons] of [["#1f3a5f", "#ffffff"], ["#8a8a8a", "#ffffff"], ["#e67e22", "#ffffff"], ["#000000", "#e67e22"]]) {
  const [clar, fosc] = [lluminositat(text), lluminositat(fons)].sort((a, b) => b - a);
  const c = (clar + 0.05) / (fosc + 0.05);
  console.log(text, "sobre", fons, c.toFixed(2), c >= 4.5 ? "correcte" : c >= 3 ? "només text gran" : "insuficient");
}
```

<!-- prova -->
```bash
$ node contrast.js
#1f3a5f sobre #ffffff 11.48 correcte
#8a8a8a sobre #ffffff 3.45 només text gran
#e67e22 sobre #ffffff 2.85 insuficient
#000000 sobre #e67e22 7.37 correcte
```

Text blanc sobre un botó taronja és molt habitual i **no arriba** al mínim. Amb text negre, sobra.

### Quina regla guanya

| Regla | `id` | Classes | Elements |
| --- | --- | --- | --- |
| `#menu li` | 1 | 0 | 1 |
| `.actiu.destacat` | 0 | 2 | 0 |
| `nav ul li.actiu a` | 0 | 1 | 4 |
| `style="…"` a l'HTML | Guanya totes les anteriors | | |

Quan una regla «no fa cas», l'ordre de comprovació és:

1. El selector troba l'element? (inspector)
2. Surt **ratllada**? Una altra més específica la guanya.
3. Surt amb un avís? La propietat o el valor estan mal escrits.
4. El full s'ha carregat, o es veu el de la memòria cau?

Afegir `!important` resol el problema d'avui i en crea un altre per demà: la propera regla també l'haurà de portar.

### La caixa, amb números

`width: 300px; padding: 20px; border: 5px solid; margin: 10px`

| | `content-box` (per defecte) | `border-box` |
| --- | --- | --- |
| Amplada visible | 300 + 40 + 10 = **350 px** | **300 px** |
| Espai del contingut | 300 px | 300 − 40 − 10 = 250 px |
| Espai que ocupa, amb marge | 370 px | 320 px |

Tres columnes de 33,33 % amb farciment **no caben** en una fila amb `content-box`. És la raó de la línia que obre gairebé tots els fulls d'estil: `*, *::before, *::after { box-sizing: border-box; }`.

### Protegir els fitxers d'un altre servidor

Si una pàgina carrega un guió d'un servidor aliè i algú el modifica, el codi modificat s'executa a la nostra pàgina. L'atribut `integrity` porta el resum del fitxer que esperem:

<!-- prova -->
```bash
$ printf 'console.log("hola");' > guio.js
$ echo "sha384-$(openssl dgst -sha384 -binary guio.js | openssl base64 -A)"
sha384-xmmcoZfVS4NFcmnRIQ3Xc43pM7b/fW7kc5Stt143Ea3OMJAS6B/efablnfcMS3Bn
$ printf 'console.log("robat");' > guio.js
$ echo "sha384-$(openssl dgst -sha384 -binary guio.js | openssl base64 -A)"
sha384-hRBQVsxn9B5t7MwjvbaczyUj2Z2TtFxoJrYSVTqPvzYT0UlWH8xKqpvlrfu/kA5c
```

```html
<script src="https://cdn.example/guio.js" integrity="sha384-…" crossorigin="anonymous"></script>
```

Si el resum no coincideix, el navegador **no l'executa**. L'alternativa més senzilla és tenir el fitxer al nostre servidor.

### Llegir un canal amb una ordre

<!-- prova -->
```bash title="Els títols d'un Atom i d'un RSS"
$ xmllint --xpath '//*[local-name()="entry"]/*[local-name()="title"]/text()' novetats.atom
Nou llibre: Tallafocs i VPN
$ xmllint --xpath '//item/title/text()' novetats.rss
Nou llibre: Tallafocs i VPN
```

Atom té espai de noms i RSS no: per això una consulta és més llarga. Un guió que faci això cada matí amb els canals de seguretat dels fabricants és un sistema d'avisos que no costa res.

### Llista abans de publicar

- [ ] `lang`, `charset` i `viewport`.
- [ ] Un sol `<h1>`, i cap nivell saltat.
- [ ] `alt` a totes les imatges; buit si són decoratives.
- [ ] `label` a tots els camps.
- [ ] Es pot fer tot amb el **teclat** i es veu on és el focus.
- [ ] Contrast comprovat.
- [ ] A 320 px d'amplada no cal desplaçar-se de costat.
- [ ] Zero errors al validador.
- [ ] Cap comentari intern ni contrasenya al codi.

## Exercicis resolts

??? example "1. Millora l'HTML"
    ```html
    <div class="titol"><b>Llibres</b></div>
    <div onclick="obre()">Més informació</div>
    <img src="x.png">
    ```

    ```html
    <h2>Llibres</h2>
    <button type="button">Més informació</button>
    <img src="x.png" alt="Portada d'Introducció a les xarxes">
    ```

    Un `<div>` amb `onclick` no rep el focus del teclat ni s'anuncia com a botó. `<button>` ho fa tot sol. Si porta a una altra pàgina, no és un botó: és un `<a href>`.

??? example "2. De quin color és?"
    ```css
    p { color: black; }
    .avis { color: orange; }
    article p { color: blue; }
    p.avis { color: red; }
    ```
    `<article><p class="avis">Tancat</p></article>`

    **Vermell**. `p.avis` suma una classe i un element (0,1,1); `.avis` en té una (0,1,0); `article p`, cap classe (0,0,2). L'ordre no hi intervé perquè no hi ha empat.

??? example "3. La pàgina no s'adapta"
    Al mòbil la pàgina es veu minúscula, i el full té `@media (max-width: 600px)`. Què hi falta?

    El `<meta name="viewport" …>`. Sense ell, el mòbil fingeix una pantalla d'uns 980 px i la condició no es compleix mai.

??? example "4. Un canal que repeteix les notícies"
    Cada nit, el web torna a generar el canal i a l'agregador totes les notícies surten com a noves. Per què?

    L'`id` canvia cada vegada, segurament perquè es calcula amb la data d'avui o a l'atzar. Ha de ser **fix**: l'adreça permanent de la notícia o un UUID desat a la base. Si només es corregeix el text, es canvia `updated` i no l'`id`.

## Preguntes de repàs

??? question "Per què convé `<nav>` en lloc de `<div class=menu>`?"
    Perquè té significat: un lector de pantalla hi pot saltar directament i un programa sap que són enllaços de navegació.

??? question "`#menu a` diu blau i `nav ul li a` diu vermell. De quin color és l'enllaç?"
    Blau. Un identificador pesa més que qualsevol nombre d'elements.

??? question "La pàgina es veu bé. Per què s'ha de validar?"
    Perquè el navegador corregeix els errors sense dir-ho. Un altre navegador, un lector de pantalla o un guió poden trobar un arbre diferent del que s'esperava.

??? question "Quan `get` i quan `post`?"
    `get` per consultar, perquè les dades van a l'URL i es pot repetir. `post` per crear o modificar.

??? question "Què guanya un administrador de sistemes amb la sindicació?"
    Rebre els avisos de seguretat i les versions noves de tot el que administra en un sol lloc, sense visitar cada web.
