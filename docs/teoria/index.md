# Teoria del currículum

Aquesta secció desenvolupa els **continguts oficials** del mòdul 0373 *Llenguatges de marques i sistemes de gestió d'informació* (currículum del CFGS ASIX, perfil professional en ciberseguretat). Hi trobaràs els
mateixos títols i la mateixa numeració que el currículum, explicats de manera general.

- **Teoria del currículum** (aquesta secció): conceptes, sintaxi i criteris per triar. Serveix per estudiar i per preparar les proves.
- **Guia del laboratori** (secció següent del menú): com es fa tot això amb les eines de l'aula, activitat per activitat.

Cada pàgina indica el resultat d'aprenentatge (RA) que treballa. Al final hi ha un apartat de **complements**, amb temes que ajuden a entendre els criteris d'avaluació però que no surten a la llista de continguts; un
**aprofundiment** amb casos, mesures i exemples executats; **exercicis resolts**, i unes preguntes per repassar.

| Bloc de continguts | Resultat d'aprenentatge | Guia del laboratori |
| --- | --- | --- |
| [1. Reconeixement de les característiques de llenguatges de marques](1-reconeixement.md) | RA1 | [A1](../a1-marques.md) |
| [2. Utilització de llenguatges de marques en entorns web](2-web.md) | RA2 | [A2](../a2-html-css.md) |
| [3. Manipulació de documents Web](3-dom.md) | RA3 | [A3](../a3-dom.md) |
| [4. Definició d'esquemes i vocabularis en llenguatges de marques](4-esquemes.md) | RA4 | [A4](../a4-validacio.md) |
| [5. Conversió i adaptació de documents per a l'intercanvi d'informació](5-conversio.md) | RA5 | [A5](../a5-conversio.md) |
| [6. Emmagatzematge d'informació](6-emmagatzematge.md) | RA6 | [A6](../a6-emmagatzematge.md) |
| [7. Sistemes de gestió empresarial](7-sge.md) | RA7 | [A7](../a7-erp.md) |

## Els documents dels exemples

Els exemples fan servir una **biblioteca** inventada, la mateixa de la teoria de 0372 i 0377, en XML i en JSON. És a
[`exemples/biblioteca/`](https://github.com/diegogonzalez48/0373-Llenguatges-marques-SGI/tree/main/exemples/biblioteca).

| Dada | A l'XML | Al JSON |
| --- | --- | --- |
| Llibre | `<llibre id categoria any>`, 7 vegades | Element de la llista `llibres` |
| Títol | `<titol>` | `titol` |
| Autors | `<autor>`, un o més | `autors`, sempre una llista |
| Preu | `<preu>`, opcional | `preu`, `null` si és una donació |

## Convencions

- Una línia que comença per `$` és una ordre. La resta és el que respon.
- Un bloc amb títol i extensió, com `llista.xsl`, és un fitxer que pots copiar tal com és.
- Les sortides mostrades s'han obtingut executant els exemples.
