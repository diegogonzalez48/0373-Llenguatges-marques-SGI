# A2 · HTML, CSS i sindicació

<!-- carpeta: cataleg -->

> **RA2.** Utilitza llenguatges de marques per a la transmissió i presentació de informació a través del web analitzant l'estructura dels documents i identificant-ne els elements.

!!! tip "Teoria general"
    La teoria completa, amb els títols del currículum, és a [2. Utilització de llenguatges de marques en entorns web](teoria/2-web.md).

!!! abstract "A2 · HTML, CSS i sindicació (12 h, setmanes 5–10)"
    - **Pt2** Web del catàleg: pàgina semàntica, formulari, full d'estil adaptatiu, tot validat, i un canal Atom.
    - **Q2** Qüestionari. La prova **Pe1** (setmana 14) també avalua el RA2.

El catàleg ja és en un format net. Ara l'han de poder llegir les persones: des del mòbil, i també amb un lector de pantalla.

## 1. Mirar abans de fer

Obre un web qualsevol i prem **F12** (o clic dret → *Inspecciona*).

1. Quin `DOCTYPE` té? Quin idioma declara?
2. Hi ha `<main>`, `<nav>`, `<header>`? O són tots `<div>`?
3. A la pestanya de xarxa, quants fitxers CSS i JavaScript carrega, i de quants dominis diferents?

Compara'l amb una pàgina dels anys noranta a la [Wayback Machine](https://web.archive.org/): hi trobaràs `<font>`, `<center>` i taules per col·locar-ho tot.

## 2. L'estructura

El projecte té dos fitxers, a `exemples/cataleg/web/`:

<!-- tros: web/cataleg.html -->
```html title="cataleg.html · capçalera"
<!doctype html>
<html lang="ca">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Catàleg d'equips · empresa.lab</title>
  <link rel="stylesheet" href="estil.css">
  <link rel="alternate" type="application/atom+xml" title="Novetats del catàleg" href="novetats.atom">
</head>
```

<!-- tros: web/cataleg.html -->
```html title="cataleg.html · navegació"
<header>
  <h1>Catàleg d'equips</h1>
  <nav aria-label="Principal">
    <ul>
      <li><a href="#productes">Productes</a></li>
      <li><a href="#pressupost">Pressupost</a></li>
    </ul>
  </nav>
</header>
```

Escriu primer **tot l'HTML sense CSS**. Si la pàgina s'entén així, l'estructura és bona. Un lector de pantalla la llegeix d'aquesta manera.

Per veure-la, engega un servidor web que només escolti al teu equip:

```bash
$ python3 -m http.server --bind 127.0.0.1 8000
```

I obre `http://127.0.0.1:8000/web/cataleg.html`. El necessitaràs a l'A3, perquè un fitxer obert amb doble clic no pot carregar dades.

## 3. La taula

<!-- tros: web/cataleg.html -->
```html title="cataleg.html · taula"
<table>
  <caption>Preus sense IVA, desembre de 2026</caption>
  <thead>
    <tr>
      <th scope="col">Referència</th>
      <th scope="col">Nom</th>
      <th scope="col">Preu</th>
      <th scope="col">Estoc</th>
    </tr>
  </thead>
```

<!-- tros: web/cataleg.html -->
```html title="cataleg.html · una fila"
<tr class="esgotat">
  <th scope="row">AP-006</th>
  <td>Punt d'accés Wi-Fi 6</td>
  <td class="num">129,50 €</td>
  <td class="num">0</td>
</tr>
```

La referència és `<th scope="row">` perquè identifica la fila. La classe `esgotat` diu **què és**, no de quin color: si demà el vols gris, l'HTML no canvia. I la informació no depèn només del color, perquè el zero també hi és.

## 4. El formulari

<!-- tros: web/cataleg.html -->
```html title="cataleg.html · formulari"
<form action="/pressupost" method="post">
  <p>
    <label for="correu">Correu electrònic</label>
    <input id="correu" name="correu" type="email" autocomplete="email" required>
  </p>
  <p>
    <label for="ref">Referència</label>
    <input id="ref" name="ref" pattern="[A-Z]{2}-[0-9]{3}" title="Dues majúscules, guió i tres xifres" required>
  </p>
```

Prova: clica sobre el text «Correu electrònic». Si el cursor va al camp, el `label` està ben lligat.

!!! danger "🔒 Seguretat: el navegador no et protegeix"
    Amb l'inspector, treu `required` i `pattern` i torna a enviar. Deu segons. El servidor (0376) ho ha de comprovar tot una altra vegada. Aquí l'enviament dona error, perquè encara no hi ha ningú que el rebi.

Demana només el que cal. Un pressupost no necessita la data de naixement: és el principi de minimització de dades.

## 5. L'estil

<!-- tros: web/estil.css -->
```css title="estil.css · colors en un sol lloc"
:root {
  --principal: #1f3a5f;
  --fons: #ffffff;
  --text: #1c1c1c;
  --suau: #eef2f7;
}
```

<!-- tros: web/estil.css -->
```css title="estil.css · capçalera amb flexbox"
header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  color: white;
  background: var(--principal);
}
```

<!-- tros: web/estil.css -->
```css title="estil.css · dues columnes només si hi caben"
@media (min-width: 50rem) {
  main { grid-template-columns: 2fr 1fr; }
}
```

Fes-lo per parts i mira cada canvi:

1. Tipografia i colors del `body`.
2. La taula: vores, farciment, nombres a la dreta.
3. La capçalera, amb *flexbox*.
4. Dues columnes, amb *grid*.
5. Estreny la finestra (**Ctrl+Maj+M** a Firefox) fins a 360 píxels. Es desborda res?

| No funciona | Mira |
| --- | --- |
| L'estil no canvia | Pestanya de xarxa: es carrega `estil.css`? Recarrega amb **Ctrl+F5** |
| La regla surt ratllada a l'inspector | Una altra de més específica guanya |
| `var(--…)` no fa res | El nom és exacte? Distingeix majúscules |

## 6. Validar

En línia, a [validator.w3.org/nu](https://validator.w3.org/nu/), o a l'equip:

<!-- prova -->
```bash
$ vnu web/cataleg.html && vnu --css web/estil.css && echo "HTML i CSS correctes"
HTML i CSS correctes
```

Quatre errors típics en un sol fitxer:

<!-- fitxer: web/dolent.html -->
```html title="dolent.html"
<!doctype html>
<html>
<head><meta charset="utf-8"></head>
<body>
  <h1 id="a">Catàleg</h1>
  <img src="logo.png">
  <p id="a"><div>Oferta</div></p>
</body>
</html>
```

<!-- prova: falla -->
```bash
$ vnu --format text web/dolent.html
Error: Element “head” is missing a required instance of child element “title”.
From line 3, column 29; to line 3, column 35 in resource web/dolent.html
Error: An “img” element must have an “alt” attribute, except under certain conditions. For details, consult guidance on providing text alternatives for images.
From line 6, column 3; to line 6, column 22 in resource web/dolent.html
Error: Duplicate ID “a”.
From line 7, column 3; to line 7, column 12 in resource web/dolent.html
Warning: The first occurrence of ID “a” was here.
From line 5, column 3; to line 5, column 13 in resource web/dolent.html
Error: No “p” element in scope but a “p” end tag seen.
From line 7, column 30; to line 7, column 33 in resource web/dolent.html
Warning: Consider adding a “lang” attribute to the “html” start tag to declare the language of this document.
From line 1, column 16; to line 2, column 6 in resource web/dolent.html
Document checking completed.
```

Llegeix-los en anglès i tradueix cada missatge a una acció. L'últim error és el més curiós: el navegador tanca el `<p>` quan troba `<div>`, i el `</p>` final es queda sense parella.

La validació no ho veu tot. Repassa a mà: es pot fer tot amb el teclat? El text `alt` diu alguna cosa? El contrast arriba a 4,5 : 1? L'inspector del navegador el calcula.

## 7. El canal de novetats

<!-- exemple: web/novetats.atom -->
```xml title="novetats.atom"
<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="ca">
  <title>Novetats del catàleg</title>
  <id>https://www.empresa.lab/cataleg/</id>
  <link rel="self" href="https://www.empresa.lab/cataleg/novetats.atom"/>
  <link href="https://www.empresa.lab/cataleg/"/>
  <updated>2026-12-01T09:00:00Z</updated>
  <author><name>empresa.lab</name></author>
  <entry>
    <title>Torna a haver-hi SAI de 650 VA</title>
    <id>https://www.empresa.lab/cataleg/novetats/2026-12-sai</id>
    <link href="https://www.empresa.lab/cataleg/novetats/2026-12-sai"/>
    <updated>2026-12-01T09:00:00Z</updated>
    <summary>Arribaran deu unitats el 15 de desembre.</summary>
  </entry>
</feed>
```

<!-- prova -->
```bash
$ xmllint --noout web/novetats.atom && echo "Ben format"
Ben format
```

Ben format no vol dir que sigui un Atom correcte: comprova'l també al [validador de canals del W3C](https://validator.w3.org/feed/). Després obre'l amb un lector de canals, com el de Thunderbird, afegeix una entrada i mira si surt.

**Feina d'administrador:** subscriu-te a tres canals d'avisos de seguretat, per exemple els de la teva distribució de Linux, del teu gestor de continguts i d'un CERT. Arribaran sols, sense haver de visitar res.

!!! warning "Posa la data en el format correcte"
    Atom demana ISO 8601 amb zona horària: `2026-12-01T09:00:00Z`. I l'`id` d'una entrada no canvia **mai**, encara que en corregeixis el títol: si canvia, tothom la rep com a nova.

## 8. Lliurament

**Pt2:** pàgina del teu catàleg amb taula, formulari i peu; full d'estil propi (sense Bootstrap ni semblants) que funcioni a 360 i a 1280 píxels; canal Atom amb tres entrades, anunciat al `<head>`; resultat de les tres validacions;
taula de semblances i diferències entre un tros en HTML 4.01, XHTML i HTML actual; i un resum en anglès, de cinc a deu línies, d'una pàgina de MDN que t'hagi servit.

## Autoavaluació

??? question "Per què `class=esgotat` i no `class=vermell`?"
    Perquè la classe descriu el significat. L'aspecte és cosa del CSS i pot canviar.

??? question "Què passa si `<label>` no té `for`?"
    Si no envolta el camp, no hi està lligat: clicar-hi no fa res i un lector de pantalla no diu quin camp és.

??? question "La pàgina es veu minúscula al mòbil. Què falta?"
    `<meta name="viewport" …>`.

??? question "`<br>` o `<br />`?"
    `<br>` en HTML. La segona forma ve d'XHTML; el navegador l'accepta però no hi afegeix res.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2a Identifica i classifica els llenguatges de marques relacionats amb el web i les diferents versions i estàndards. | 1, 8 |
| 2b Analitza l'estructura d'un document HTML i n'identifica les seccions que el componen. | 1, 2 |
| 2c Reconeix la funcionalitat de les principals etiquetes i els atributs del llenguatge HTML. | 2–4 |
| 2d Estableix les semblances i diferències entre les diferents versions d'HTML. | 1, 8 |
| 2e Utilitza eines per crear documents web. | 1, 2, 5 |
| 2f Identifica els avantatges que aporta la utilització de fulls d'estil. | 3, 5 |
| 2g Aplica fulls d'estil. | 5 |
| 2h Valida documents HTML i CSS. | 6 |
| 2i Identifica les tecnologies en què es basa la sindicació de continguts. | 7 |
| 2j Reconeix els àmbits d'aplicació de la sindicació de continguts. | 7 |
| 2k* Interpreta documentació professional en llengua anglesa. | 6, 8 |
