const cos = document.querySelector("#files");
const filtre = document.querySelector("#filtre");
const estat = document.querySelector("#estat");
const euros = new Intl.NumberFormat("ca-ES", { style: "currency", currency: "EUR" });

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

function compta() {
  const visibles = cos.querySelectorAll("tr:not([hidden])").length;
  estat.textContent = `${visibles} productes`;
}

function filtra() {
  const busca = filtre.value.trim().toLowerCase();
  for (const tr of cos.rows) {
    tr.hidden = !tr.cells[1].textContent.toLowerCase().includes(busca);
  }
  compta();
}

function treuEsgotats() {
  cos.querySelectorAll(".esgotat").forEach((tr) => tr.remove());
  compta();
}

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

filtre.addEventListener("input", filtra);
document.querySelector("#treu-esgotats").addEventListener("click", treuEsgotats);
carrega();
