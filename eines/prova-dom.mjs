// Obre cataleg-viu.html amb jsdom i comprova que fa el que diu l'A3: node eines/prova-dom.mjs CARPETA
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { JSDOM } from "jsdom";

const carpeta = process.argv[2];
const llegeix = (f) => readFileSync(join(carpeta, f), "utf8");

async function obre(dades, ok = true) {
  const dom = new JSDOM(llegeix("web/cataleg-viu.html"), { runScripts: "outside-only", url: "http://localhost:8000/web/" });
  dom.window.fetch = async () => ({ ok, status: ok ? 200 : 404, json: async () => JSON.parse(llegeix(dades)) });
  dom.window.eval(llegeix("web/cataleg.js"));
  await new Promise((r) => setTimeout(r, 20));
  return dom.window;
}

let w = await obre("cataleg.json");
const files = () => [...w.document.querySelectorAll("#files tr:not([hidden])")];
const estat = () => w.document.querySelector("#estat").textContent;
assert.equal(files().length, 8);
assert.equal(estat(), "8 productes");
assert.equal(files()[2].cells[1].textContent, "Cable Cat 6 & connectors RJ-45");
assert.match(files()[0].cells[2].textContent, /^189,00\s€$/);

const filtre = w.document.querySelector("#filtre");
filtre.value = "24";
filtre.dispatchEvent(new w.Event("input"));
assert.equal(estat(), "2 productes");
filtre.value = "";
filtre.dispatchEvent(new w.Event("input"));

w.document.querySelector("#treu-esgotats").click();
assert.equal(estat(), "6 productes");

w = await obre("maliciosos.json");
assert.equal(w.document.querySelectorAll("#files img").length, 0);
assert.match(w.document.querySelector("#files").textContent, /<img src=x/);

w = await obre("cataleg.json", false);
assert.match(estat(), /HTTP 404/);
console.log("DOM: tot correcte");
