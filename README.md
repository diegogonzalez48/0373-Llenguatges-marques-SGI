# 0373 · Llenguatges de marques i sistemes de gestió d'informació (ASIX1)

**🌐 Web dels apunts: <https://diegogonzalez48.github.io/0373-Llenguatges-marques-SGI/>**

Apunts de teoria del mòdul **0373 (MP04) Llenguatges de marques i sistemes de gestió d'informació** del CFGS ASIX, perfil professional en ciberseguretat, 1r curs, organitzats per resultats d'aprenentatge (RA1–RA7) i activitats (A1–A7).

Els apunts tenen dues parts: la [Teoria del currículum](docs/teoria/index.md), amb els títols oficials dels set blocs de continguts, i la guia del laboratori:

| Activitat | Tema | RA |
| --- | --- | --- |
| [Laboratori i normes](docs/laboratori.md) | Eines, fitxers i normes | — |
| [A1](docs/a1-marques.md) | Marques i dades: XML, JSON i YAML | RA1 |
| [A2](docs/a2-html-css.md) | HTML, CSS i sindicació | RA2 |
| [A3](docs/a3-dom.md) | JavaScript i DOM | RA3 |
| [A4](docs/a4-validacio.md) | Validació: DTD, XSD i JSON Schema | RA4 |
| [A5](docs/a5-conversio.md) | Conversió de documents | RA5 |
| [A6](docs/a6-emmagatzematge.md) | Emmagatzematge i consulta | RA6 |
| [A7](docs/a7-erp.md) | ERP: Odoo | RA7 |
| [Annex](docs/annex-historic.md) | De l'antic MP04 a 2026-27 | — |

Els fitxers de les pràctiques són a [`exemples/`](exemples/): `cataleg/` per a la guia i `biblioteca/` per a la teoria.

## Web

El web es genera amb [Zensical](https://zensical.org/) (successor de Material for MkDocs, que llegeix el mateix
`mkdocs.yml`) i es publica a GitHub Pages automàticament amb cada `push` a `main`.

Per activar-ho la primera vegada: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Treballar en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r requirements.txt
zensical serve          # http://127.0.0.1:8000
```

Les pàgines són fitxers Markdown a `docs/`; el menú es defineix a `mkdocs.yml`.

## Provar els exemples

Un comentari abans de cada bloc de les pàgines (`<!-- prova -->`, `<!-- exemple: cataleg.xsd -->`…) diu què s'ha de comprovar: que l'ordre dona la sortida mostrada, o que el codi és el del fitxer. Amb les eines de
[Laboratori](docs/laboratori.md) instal·lades i un PostgreSQL accessible (`PGHOST`, `PGUSER`, `PGPASSWORD`):

```bash
npm ci --prefix eines && export PATH="$PWD/eines/node_modules/.bin:$PATH"
python3 eines/prova.py            # comprova
python3 eines/prova.py --escriu   # i torna a escriure les sortides mostrades
```

Crea i esborra les bases `teoria6` i `cataleg`: **no el passis en un servidor que en tingui amb aquests noms**.

Les ordres amb Docker de l'A7 no entren en aquesta prova automàtica: s'han de provar al laboratori.

## Manteniment

El web és estàtic: el risc és a la cadena de construcció (Python, Zensical i les actions), no al servidor.
Aquest repositori comparteix la plantilla de manteniment amb la resta de mòduls.

| Component | Versió fixada | Fi de suport |
| --- | --- | --- |
| Odoo Community (contingut) | 20.0 | setembre de 2029 (prevista) |
| PostgreSQL (contingut) | 18 | 14/11/2030 |
| Eines XML, `jq` i BaseX (contingut) | les d'Ubuntu 26.04 LTS | la de la distribució |
| `vnu-jar` i `jsdom` (proves) | fixades a `eines/package-lock.json` | Dependabot |
| Zensical (generador) | 0.1.8 (beta, MIT) | sense data; manté `mkdocs.yml` |
| Python (CI) | 3.14 | 31/10/2030 |
| Runner de GitHub Actions | `ubuntu-26.04` | 29/05/2031 |
| Actions (checkout, setup-python, pages) | fixades per SHA | Node 24: 30/04/2028 |

**Automàtic**

- Dependabot obre cada dilluns una PR agrupada si hi ha versions noves (amb 7 dies d'espera).
- El workflow *Auditoria de seguretat* passa `pip-audit` (PyPI i OSV) a cada *push*, PR i l'1 de cada mes, i revisa els enllaços externs.
- El workflow *Exemples dels apunts* executa el codi de les pàgines a cada canvi i l'1 de cada mes.
- Cal tenir actives les alertes de Dependabot i el *secret scanning* amb *push protection* a *Settings → Advanced Security*.

**Revisions manuals**: cada setembre, fusionar les PR pendents, revisar aquesta taula i mirar si hi ha una versió nova d'Odoo; abans de l'octubre de 2030, passar a Python 3.15; abans del maig de 2031, canviar el runner a la següent LTS
d'Ubuntu.

### Actualitzar les dependències a mà

```bash
pip install pip-tools
pip-compile --generate-hashes --strip-extras --allow-unsafe -o requirements.txt requirements.in
pip-compile --generate-hashes --strip-extras --allow-unsafe -o .github/audit/requirements.txt .github/audit/requirements.in
```

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Els textos oficials del currículum són de la Generalitat de Catalunya.
