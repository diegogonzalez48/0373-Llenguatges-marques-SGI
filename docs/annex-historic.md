# Annex · De l'antic MP04 a 2026-27

L'antic MP04 Llenguatges de marques i sistemes de gestió d'informació (Decret 197/2013) tenia 99 h en tres unitats formatives. Al perfil de ciberseguretat el mòdul té 66 h al centre i 33 h d'estada a l'empresa, i s'organitza per
resultats d'aprenentatge.

| Bloc de l'antic MP04 | On és ara | Què canvia |
| --- | --- | --- |
| UF1 (45 h), programació amb XML: característiques dels llenguatges de marques i XML | [A1](a1-marques.md) | S'hi afegeixen JSON i YAML |
| UF1: HTML, XHTML i CSS | [A2](a2-html-css.md) | HTML actual, disseny adaptatiu i accessibilitat. XHTML, com a comparació |
| UF1: esquemes i vocabularis | [A4](a4-validacio.md) | S'hi afegeixen JSON Schema i les entitats externes (XXE) |
| UF2 (27 h), àmbits d'aplicació de l'XML: sindicació | [A2](a2-html-css.md) | Ja no és un RA propi: són dos criteris del RA2 |
| UF2: conversió i adaptació de documents XML | [A5](a5-conversio.md) | S'hi afegeixen `jq` i les conversions a CSV |
| UF2: emmagatzematge | [A6](a6-emmagatzematge.md) | JSON a PostgreSQL, a més de la base nativa XML |
| UF3 (27 h), sistemes de gestió d'informació empresarial | [A7](a7-erp.md) | Instal·lació en contenidors, rols comprovats i API |
| No hi era | [A3](a3-dom.md) | RA nou: guions de client |

## I després d'aquest mòdul?

| Mòdul | Què hi continua |
| --- | --- |
| 0376 Implantació d'aplicacions web (1r) | El servidor que rep el formulari i genera les pàgines |
| 0372 i 0377, bases de dades (1r) | PostgreSQL, amb XML i JSON a dins; el compte de l'ERP amb els permisos justos |
| 0378 Seguretat i alta disponibilitat (1r) | Còpies de l'ERP, certificats i marc legal |
| 0374 i 0375 (2n) | Configuracions en YAML, XML i JSON a cada servei |
| C037 i C038 (2n) | XSS i XXE: com es defensen i com s'auditen |
