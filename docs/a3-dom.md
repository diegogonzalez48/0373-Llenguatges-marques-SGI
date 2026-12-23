# A3 · JavaScript i DOM

<!-- carpeta: cataleg -->

> **RA3.** Accedeix i manipula documents web utilitzant llenguatges de guions de client.

!!! tip "Teoria general"
    La teoria completa, amb els títols del currículum, és a [3. Manipulació de documents Web](teoria/3-dom.md).

!!! abstract "A3 · JavaScript i DOM (8 h, setmanes 11–14)"
    - **Pt3** Catàleg que es carrega del JSON, es filtra i no executa codi amagat a les dades.
    - **Q3** Qüestionari i prova **Pe1** (setmana 14), del RA1, el RA2 i el RA3.

A l'A2 la taula s'ha escrit a mà i ja no coincideix amb el catàleg. Ara l'ha de fer el navegador a partir de `cataleg.json`.

## 1. La consola

Amb el servidor engegat (`python3 -m http.server --bind 127.0.0.1 8000`), obre `cataleg.html`, prem **F12** i ves a **Consola**. Escriu línia per línia:

```javascript
document.title
document.querySelector("h1").textContent
document.querySelectorAll("tbody tr").length
document.querySelector("tbody tr").classList.add("esgotat")
document.querySelector("#unitats").value
document.querySelector("#unitats").value + 1
```

L'última dona `"11"`, i no 2: el valor d'un camp és text. Prova `Number(document.querySelector("#unitats").value) + 1`.

La primera fila ha canviat de color només al teu navegador. Recarrega i torna a ser com abans: el **DOM** és a la memòria, el fitxer no s'ha tocat.

!!! danger "🔒 Seguretat: «enganxa això a la consola»"
    El que s'escriu a la consola s'executa amb la teva sessió iniciada. És un engany habitual per robar comptes. No hi enganxis mai codi que no entenguis.

## 2. La pàgina

<!-- tros: web/cataleg-viu.html -->
```html title="cataleg-viu.html · el que importa"
<meta http-equiv="Content-Security-Policy" content="default-src 'self'">
<title>Catàleg viu · empresa.lab</title>
<link rel="stylesheet" href="estil.css">
<script src="cataleg.js" defer></script>
```

El `<tbody id="files">` és buit: l'omplirà el guió. `role="status"` fa que un lector de pantalla llegeixi el recompte quan canvia.

## 3. Crear

<!-- tros: web/cataleg.js -->
```javascript title="cataleg.js · seleccionar un cop"
const cos = document.querySelector("#files");
const filtre = document.querySelector("#filtre");
const estat = document.querySelector("#estat");
const euros = new Intl.NumberFormat("ca-ES", { style: "currency", currency: "EUR" });
```

<!-- tros: web/cataleg.js -->
```javascript title="cataleg.js · crear una cel·la i una fila"
// Crea una cel·la. textContent tracta la dada com a text, mai com a HTML.
function cella(text, etiqueta = "td") {
  const c = document.createElement(etiqueta);
  c.textContent = text;
  return c;
}

function fila(producte) {
  const tr = document.createElement("tr");
  tr.dataset.ref = producte.ref;
  tr.classList.toggle("esgotat", producte.estoc === 0);
  tr.append(
    cella(producte.ref, "th"),
    cella(producte.nom),
    cella(euros.format(producte.preu)),
    cella(producte.estoc),
  );
  return tr;
}
```

Aquí hi ha tot el que demana el criteri 3d: `createElement`, contingut, atribut i `append`. El format dels diners es deixa per al final, quan es mostra: al JSON el preu continua sent un nombre.

## 4. Carregar

<!-- tros: web/cataleg.js -->
```javascript title="cataleg.js · demanar les dades"
async function carrega() {
  try {
    const resposta = await fetch("../cataleg.json");
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const cataleg = await resposta.json();
    cos.replaceChildren(...cataleg.productes.map(fila));
    compta();
  } catch (error) {
    estat.textContent = `No s'ha pogut carregar el catàleg: ${error.message}`;
  }
}
```

Canvia el nom del fitxer per un que no existeixi: ha de sortir un missatge, no una pàgina en blanc.

| Missatge | Causa |
| --- | --- |
| `Failed to fetch`, amb l'adreça `file://…` | Has obert la pàgina amb doble clic. Fes servir el servidor |
| `Cannot read properties of null` | El selector no troba res: mira l'`id`, i que hi hagi `defer` |
| `Unexpected token` | El JSON està mal format: `jq . cataleg.json` |

## 5. Modificar, eliminar i canviar estils

<!-- tros: web/cataleg.js -->
```javascript title="cataleg.js · filtrar amagant files"
function filtra() {
  const busca = filtre.value.trim().toLowerCase();
  for (const tr of cos.rows) {
    tr.hidden = !tr.cells[1].textContent.toLowerCase().includes(busca);
  }
  compta();
}
```

<!-- tros: web/cataleg.js -->
```javascript title="cataleg.js · eliminar de debò"
function treuEsgotats() {
  cos.querySelectorAll(".esgotat").forEach((tr) => tr.remove());
  compta();
}
```

<!-- tros: web/cataleg.js -->
```javascript title="cataleg.js · respondre a l'usuari"
filtre.addEventListener("input", filtra);
document.querySelector("#treu-esgotats").addEventListener("click", treuEsgotats);
carrega();
```

Filtrar **amaga**, i les files tornen quan s'esborra el filtre. Treure els esgotats **elimina**: per recuperar-los s'ha de recarregar. Tria segons si es pot desfer.

Dos exercicis:

1. Una casella que ressalti els productes de més de 200 €, amb una classe.
2. Una barra a la columna d'estoc: `style.width` calculat i la resta al CSS.

## 6. El proveïdor maliciós

El fitxer `maliciosos.json` té un producte que es diu així:

```text
<img src=x onerror="alert('XSS')">
```

1. Canvia l'adreça del `fetch` a `../maliciosos.json` i recarrega. Veus el text tal com és: `textContent` ha fet la seva feina.
2. En una **còpia**, canvia `c.textContent = text` per `c.innerHTML = text`. Què passa? Mira la consola: el navegador ha creat la imatge, però la política de seguretat del `<meta>` ha bloquejat el codi.
3. Treu també el `<meta http-equiv="Content-Security-Policy">` de la còpia. Ara s'executa.
4. Torna-ho a deixar bé.

| Barrera | Què fa |
| --- | --- |
| `textContent` | El problema no existeix |
| *Content-Security-Policy* | Si algú s'equivoca, el navegador no executa el codi |

Un `alert` és inofensiu. Un atacant posaria un codi que envia les dades de la pàgina a un altre lloc. Prova-ho **només** amb els teus fitxers.

<!-- oculta: node "$EINES/prova-dom.mjs" . -->

## 7. Lliurament

**Pt3:** `cataleg-viu.html` amb les teves dades; filtre per nom **i** per categoria; botó que elimina i botó que ho torna a carregar; ressaltat per preu; missatge d'error quan falta el fitxer; captura de les quatre proves de
l'apartat 6 amb l'explicació; HTML validat i consola sense errors.

## Autoavaluació

??? question "Has canviat la taula des de la consola. Ho veuen els altres visitants?"
    No. Has canviat el teu DOM. El servidor continua enviant el mateix.

??? question "Per què `cos.replaceChildren(…)` i no `append` dins de `carrega`?"
    Perquè si es torna a carregar, substitueix les files. Amb `append` quedarien duplicades.

??? question "La pàgina té CSP. Puc fer servir `innerHTML` tranquil·lament?"
    No. La CSP és la segona barrera. Encara es podria alterar la pàgina, per exemple amb un formulari fals.

??? question "Quin navegador executa TypeScript?"
    Es tradueix a JavaScript abans de publicar-lo, i és això el que s'executa.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 3a Identifica i classifica els llenguatges de guions de client relacionats amb el web i les diferents versions i estàndards. | [Teoria 3.1](teoria/3-dom.md), 1 |
| 3b Identifica la sintaxi bàsica dels llenguatges de guions de client. | 1, 3 |
| 3c Utilitza mètodes per a la selecció i l'accés dels diferents elements d'un document web. | 1, 3 |
| 3d* Crea i modifica elements de documents web, tractant les dades externes com a text. | 3–6 |
| 3e Elimina elements de documents web. | 5 |
| 3f Realitza modificacions sobre els estils d'un document web. | 3, 5 |
