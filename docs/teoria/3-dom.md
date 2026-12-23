# 3. Manipulació de documents Web

<!-- carpeta: biblioteca -->

!!! abstract "Resultat d'aprenentatge"
    **RA3.** Accedeix i manipula documents web utilitzant llenguatges de guions de client.

    A la pràctica: [Guia del laboratori · A3](../a3-dom.md).

## 3.1 Llenguatges de guions de client. Característiques i sintaxi bàsica. Estàndards

### Client i servidor

| | Guió de client | Guió de servidor |
| --- | --- | --- |
| On s'executa | Al navegador de cada visitant | Al servidor web |
| Llenguatges | JavaScript | PHP, Python, Java, C#, JavaScript (Node.js) |
| El codi es pot llegir | Sí, tothom | No |
| Serveix per a | Resposta immediata, modificar la pàgina | Bases de dades, permisos, lògica de negoci |
| Es pot confiar en les seves comprovacions | **No** | Sí |

### Classificació

| Tecnologia | Situació |
| --- | --- |
| **JavaScript** | L'únic llenguatge de guions que tots els navegadors executen directament |
| **TypeScript** | JavaScript amb tipus. Es tradueix a JavaScript abans de publicar-lo |
| **WebAssembly** | Format binari per a codi compilat des de C, C++ o Rust. Complementa JavaScript |
| VBScript, miniaplicacions Java, Flash | Abandonats |

### Estàndards

JavaScript és el nom comú; la norma és **ECMAScript** (ECMA-262).

| Versió | Any | Què aporta |
| --- | --- | --- |
| ES3 | 1999 | La base que van implementar tots els navegadors |
| ES5 | 2009 | Mode estricte, JSON |
| **ES2015** (ES6) | 2015 | `let`, `const`, funcions fletxa, classes, mòduls, promeses |
| ES2016 i següents | Cada any | Millores petites, com `async` i `await` (2017) |

La norma del llenguatge no parla de pàgines web. L'accés al document el defineix l'estàndard **DOM**, i la resta (temporitzadors, xarxa, emmagatzematge) són API del navegador.

### Com s'inclou

```html
<script src="guio.js" defer></script>
```

| Forma | Quan s'executa |
| --- | --- |
| `<script src>` | A l'acte: atura la lectura de la pàgina |
| `defer` | Quan el document ja s'ha llegit, en ordre. És l'opció habitual |
| `async` | Tan bon punt arriba, sense ordre |
| `type="module"` | Com `defer`, i permet `import` i `export` |

Un fitxer a part es pot reutilitzar, i permet prohibir els guions escrits dins de l'HTML amb una política de seguretat.

### Sintaxi bàsica

#### Variables i tipus

<!-- fitxer: tipus.js -->
```javascript title="tipus.js"
const titol = "SQL pas a pas";     // no es pot tornar a assignar
let exemplars = 3;                 // sí que canvia
exemplars = exemplars - 1;

console.log(typeof titol, typeof exemplars, typeof true, typeof undefined);
console.log(`${titol}: en queden ${exemplars}`);
```

<!-- prova -->
```bash
$ node tipus.js
string number boolean undefined
SQL pas a pas: en queden 2
```

`var` és la forma antiga, amb regles d'àmbit que porten a errors: no la facis servir en codi nou.

| Tipus | Exemple |
| --- | --- |
| Cadena | `"text"`, `'text'`, `` `text ${variable}` `` |
| Nombre | `42`, `3.14` (no distingeix enters i decimals) |
| Booleà | `true`, `false` |
| Sense valor | `undefined` (no assignat), `null` (buit a propòsit) |
| Objecte | `{ titol: "SQL", any: 2021 }` |
| Llista | `[1, 2, 3]` (és un objecte) |

#### Operadors

La comparació amb `==` converteix els tipus abans de comparar; `===`, no. Fes servir sempre `===` i `!==`.

<!-- fitxer: compara.js -->
```javascript title="compara.js"
console.log("7" == 7, "7" === 7);
console.log("3" + 4, Number("3") + 4);
console.log(0.1 + 0.2 === 0.3);
```

<!-- prova -->
```bash
$ node compara.js
true false
34 7
false
```

La segona línia ensenya l'error més típic amb formularis: el valor d'un camp és **sempre text**, i `+` l'enganxa en lloc de sumar. La tercera, que els nombres decimals no són exactes: els diners es compten en cèntims o
s'arrodoneixen.

#### Control de flux i funcions

<!-- fitxer: funcions.js -->
```javascript title="funcions.js"
const llibres = [
  { titol: "SQL pas a pas", any: 2021, preu: 28 },
  { titol: "El model relacional", any: 2012, preu: 24 },
  { titol: "Criptografia pràctica", any: 2023, preu: 41.9 },
];

function antiguitat(llibre, avui = 2026) {
  if (avui - llibre.any > 10) return "antic";
  return "recent";
}

for (const llibre of llibres) {
  console.log(llibre.titol, antiguitat(llibre));
}

const recents = llibres.filter((l) => antiguitat(l) === "recent");
const total = recents.reduce((suma, l) => suma + l.preu, 0);
console.log(recents.map((l) => l.titol), total.toFixed(2));
```

<!-- prova -->
```bash
$ node funcions.js
SQL pas a pas recent
El model relacional antic
Criptografia pràctica recent
[ 'SQL pas a pas', 'Criptografia pràctica' ] 69.90
```

`(l) => l.preu` és una **funció fletxa**. `filter`, `map` i `reduce` recorren una llista sense escriure el bucle.

#### Errors i dades de xarxa

```javascript
async function carrega(url) {
  try {
    const resposta = await fetch(url);
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    return await resposta.json();
  } catch (error) {
    console.error("No s'ha pogut carregar:", error.message);
    return null;
  }
}
```

`await` espera el resultat sense bloquejar la pàgina. `fetch` no considera error un 404: s'ha de mirar `ok`.

### Què no pot fer un guió de client

El navegador l'executa en un **entorn aïllat**: no llegeix els fitxers de l'equip i, per la **política del mateix origen**, no pot llegir les respostes d'un altre web si aquest no ho autoritza (CORS). L'**origen** és la
combinació de protocol, nom i port.

## 3.2 Selecció i accés a elements

### El DOM

El **DOM** (*Document Object Model*) és la representació del document com un arbre d'objectes. El navegador el construeix a partir de l'HTML, i el que es veu és el DOM, no el fitxer.

```text
document
 └─ html
     ├─ head ─ title ─ "Biblioteca"
     └─ body
         ├─ h1 ─ "Llibres"
         └─ ul#llista
             ├─ li.xarxes ─ "Tallafocs i VPN"
             └─ li.dades ── "SQL pas a pas"
```

### Seleccionar

| Mètode | Torna |
| --- | --- |
| `document.querySelector("ul li")` | El primer que compleix el selector CSS, o `null` |
| `document.querySelectorAll("li.dades")` | Tots, en una llista fixa |
| `document.getElementById("llista")` | El d'aquest `id` |
| `document.getElementsByClassName("dades")` | Una col·lecció **viva**: canvia sola quan canvia el document |

`querySelector` accepta qualsevol selector CSS, i per això és la més usada. Si no troba res torna `null`, i fer servir `null` és l'error més habitual:

```text
TypeError: Cannot read properties of null (reading 'textContent')
```

### Recórrer

| Propietat | Va a |
| --- | --- |
| `parentElement` | El pare |
| `children` | Els fills que són elements |
| `firstElementChild`, `lastElementChild` | El primer i l'últim fill |
| `nextElementSibling`, `previousElementSibling` | Els germans |
| `closest("section")` | L'avantpassat més proper que compleix el selector |

`childNodes` inclou també els textos i els comentaris, com els espais entre etiquetes.

### Llegir

| Propietat | Contingut |
| --- | --- |
| `textContent` | El text de l'element i dels seus descendents |
| `value` | El valor d'un camp de formulari, sempre text |
| `getAttribute("href")` | Un atribut, tal com és a l'HTML |
| `dataset.ref` | L'atribut `data-ref` |
| `classList` | Les classes |

### Esdeveniments

Un **esdeveniment** avisa que ha passat alguna cosa: un clic, una tecla, l'enviament d'un formulari.

```javascript
const formulari = document.querySelector("form");

formulari.addEventListener("submit", (esdeveniment) => {
  esdeveniment.preventDefault();          // no enviïs encara
  console.log(esdeveniment.target);       // qui l'ha provocat
});
```

| Esdeveniment | Quan |
| --- | --- |
| `click` | Es prem amb el ratolí, el dit o el teclat |
| `input`, `change` | Canvia un camp; `change`, en sortir-ne |
| `submit` | S'envia un formulari |
| `keydown` | Es prem una tecla |
| `DOMContentLoaded` | El document s'ha llegit |

Els esdeveniments **pugen** (*bubbling*) de l'element als seus avantpassats. Això permet la **delegació**: un sol escoltador a la llista atén tots els elements, també els que s'hi afegeixin després.

## 3.3 Creació i modificació d'elements

### Crear i inserir

```javascript
const li = document.createElement("li");
li.textContent = "Linux al servidor";
li.dataset.id = "L5";
document.querySelector("#llista").append(li);
```

| Mètode | On el posa |
| --- | --- |
| `pare.append(node)` | Al final, a dins |
| `pare.prepend(node)` | Al principi, a dins |
| `node.before(altre)`, `node.after(altre)` | Al costat |
| `node.replaceWith(altre)` | Al seu lloc |
| `pare.replaceChildren(...nodes)` | Substitueix tot el contingut |
| `node.cloneNode(true)` | Copia el node i els descendents |

Un node només pot ser en un lloc: si s'insereix un que ja hi era, **es mou**.

Per a estructures repetides, l'element `<template>` guarda un fragment d'HTML que no es mostra i que es clona tantes vegades com calgui.

### Modificar

| Què | Com |
| --- | --- |
| Text | `e.textContent = "Nou"` |
| Atribut | `e.setAttribute("href", url)`, `e.href = url` |
| Treure un atribut | `e.removeAttribute("disabled")` |
| Valor d'un camp | `e.value = "3"` |

### `innerHTML` i la injecció de codi

`innerHTML` interpreta el text **com a HTML**. Si el text ve de fora, qui l'ha escrit decideix què s'executa a la pàgina: és un atac **XSS** (*cross-site scripting*).

```javascript
const nom = '<img src=x onerror="alert(1)">';   // arriba d'un formulari o d'un fitxer

e.innerHTML = nom;       // MALAMENT: executa alert(1)
e.textContent = nom;     // bé: es veu el text tal com és
```

| Tipus d'XSS | D'on ve el codi |
| --- | --- |
| Emmagatzemat | De la base de dades: afecta tothom qui visita la pàgina |
| Reflectit | De l'URL o del formulari que acaba d'enviar la víctima |
| Basat en el DOM | El guió de client agafa una dada i l'insereix malament |

Amb un XSS, l'atacant actua com la víctima: llegeix el que ella veu, fa peticions amb la seva sessió o canvia la pàgina. **Prevenció**: `textContent` per a dades; una biblioteca de neteja si realment s'ha
d'acceptar HTML; i *Content-Security-Policy* com a segona barrera.

## 3.4 Eliminació d'elements

| Mètode | Què fa |
| --- | --- |
| `e.remove()` | Treu l'element i tot el que conté |
| `pare.removeChild(e)` | El mateix, forma antiga |
| `pare.replaceChildren()` | Buida l'element |

```javascript
document.querySelectorAll("li.dades").forEach((li) => li.remove());
```

Dues precaucions:

- Amb una col·lecció **viva**, eliminar mentre es recorre fa saltar elements, perquè la llista s'escurça. Amb `querySelectorAll`, que és fixa, no passa.
- Eliminar i **amagar** són diferents. Amb `hidden` l'element continua al document, i qualsevol el pot llegir amb l'inspector: no serveix per protegir dades.

## 3.5 Manipulació d'estils

| Manera | Exemple | Quan |
| --- | --- | --- |
| **Classes** | `e.classList.add("esgotat")` | Gairebé sempre: l'aspecte queda al CSS |
| Propietat en línia | `e.style.width = "40%"` | Valors calculats, com una barra de progrés |
| Propietat personalitzada | `e.style.setProperty("--color", "teal")` | Canviar un tema |
| Atribut `hidden` | `e.hidden = true` | Mostrar i amagar |

| Mètode de `classList` | Efecte |
| --- | --- |
| `add("a")`, `remove("a")` | Posa o treu |
| `toggle("a")` | La posa si no hi és, i la treu si hi és |
| `toggle("a", condicio)` | La posa només si es compleix la condició |
| `contains("a")` | Diu si hi és |

Els noms de propietat amb guió s'escriuen en *camelCase*: `background-color` és `style.backgroundColor`. `style` només veu els estils en línia; el resultat final de tota la cascada el dona `getComputedStyle(e)`.

## Complements

### Eines per depurar

| Eina del navegador | Per a |
| --- | --- |
| Consola | Missatges, errors i proves ràpides |
| Punts d'interrupció | Aturar el codi i mirar les variables |
| Xarxa | Quines peticions es fan i què responen |
| Inspector | L'arbre real i els estils que s'hi apliquen |

### Emmagatzematge al navegador

| Mecanisme | Dura | S'envia al servidor |
| --- | --- | --- |
| Galetes | Fins a la data indicada | Sí, a cada petició |
| `localStorage` | Fins que s'esborra | No |
| `sessionStorage` | Fins que es tanca la pestanya | No |

Qualsevol guió de la pàgina pot llegir `localStorage`: no hi desis testimonis de sessió. Una galeta de sessió amb `HttpOnly`, `Secure` i `SameSite` queda fora de l'abast de JavaScript.

### Biblioteques i marcs de treball

React, Vue, Angular o Svelte eviten manipular el DOM a mà: es descriu com ha de quedar la pàgina segons les dades i la biblioteca fa els canvis. Per sota, fan servir el mateix DOM.

## Preguntes de repàs

??? question "El formulari ja comprova la dada amb JavaScript. Per què ho ha de repetir el servidor?"
    Perquè el client es pot modificar o saltar. La comprovació de client estalvia temps a l'usuari; la del servidor protegeix les dades.

??? question "Què val `'2' + 3`?"
    `'23'`. Amb una cadena, `+` concatena. S'ha de convertir abans amb `Number`.

??? question "Per què `defer`?"
    Perquè el guió s'executi quan els elements ja existeixen, sense aturar la lectura de la pàgina.

??? question "Quan és acceptable `innerHTML`?"
    Quan el text és fix i l'ha escrit el programador. Mai amb dades de l'usuari, d'un fitxer o d'una API.

??? question "Amaguem les dades d'administració amb `hidden`. És segur?"
    No. Les dades ja han arribat al navegador. El servidor no les ha d'enviar a qui no les pot veure.
