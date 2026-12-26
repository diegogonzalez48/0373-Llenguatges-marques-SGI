# 0373 · Llenguatges de marques i sistemes de gestió d'informació

Apunts de teoria del mòdul **0373 (MP04) Llenguatges de marques i sistemes de gestió d'informació** del CFGS **Administració de Sistemes Informàtics en Xarxa (ASIX)**, perfil professional en ciberseguretat, 1r curs. Curs 2026-27.

!!! info "Què és aquest mòdul"
    Gairebé tot el que administraràs es configura, s'exporta o es comunica amb XML, JSON, YAML o HTML. Aquí aprens a **llegir-los i escriure'ls**, a **publicar-los** en una pàgina, a **rebutjar** els que no compleixen les regles, a
    **convertir-los**, a **desar-los** i a portar-los fins a un **ERP**. Els apunts s'organitzen per resultats d'aprenentatge (RA), sense unitats formatives.

| Camp | Valor |
| --- | --- |
| Durada | 66 h al centre (2 h/setmana, setmanes 1–33) + 33 h d'estada a l'empresa |
| Entorn | Ubuntu 26.04 LTS, eines lliures de línia d'ordres, PostgreSQL 18, BaseX i Odoo 20 Community |
| Abans has de saber | Moure't per carpetes i fer servir un terminal. Per a l'A6, consultes de [0372](https://diegogonzalez48.github.io/0372-Gestio-bases-dades/) |
| Referència | RD 1629/2009 (títol ASIX), RD 500/2024 i currículum de Catalunya, perfil de ciberseguretat (promocions 2024-2026 i posteriors) |

!!! note "Calendari provisional"
    Les setmanes són una proposta i poden canviar segons l'horari i el calendari de l'estada.

## Resultats d'aprenentatge

| RA | Enunciat | Activitat | Pes |
| --- | --- | --- | --- |
| RA1 | Reconeix les característiques de llenguatges de marques analitzant i interpretant fragments de codi. | A1 | 12 % |
| RA2 | Utilitza llenguatges de marques per a la transmissió i presentació de informació a través del web analitzant l'estructura dels documents i identificant-ne els elements. | A2 | 18 % |
| RA3 | Accedeix i manipula documents web utilitzant llenguatges de guions de client. | A3 | 12 % |
| RA4 | Estableix mecanismes de validació de documents per a l'intercanvi d'informació utilitzant mètodes per definir-ne la sintaxi i l'estructura. | A4 | 15 % |
| RA5 | Realitza conversions sobre documents per a l'intercanvi de informació utilitzant tècniques, llenguatges i eines de processament. | A5 | 12 % |
| RA6 | Gestiona la informació en formats d'intercanvi de dades analitzant i utilitzant tecnologies d'emmagatzematge i llenguatges de consulta. | A6 | 15 % |
| RA7 | Efectua operacions amb sistemes empresarials de gestió d'informació realitzant tasques d'importació, integració, assegurament i extracció de la informació. | A7 | 16 % |

## Activitats i calendari

| Setmanes | Activitat | RA | Hores |
| --- | --- | --- | --- |
| 1–4 | [A1 · Marques i dades: XML, JSON i YAML](a1-marques.md) | RA1 | 8 |
| 5–10 | [A2 · HTML, CSS i sindicació](a2-html-css.md) | RA2 | 12 |
| 11–14 | [A3 · JavaScript i DOM](a3-dom.md) (Pe1) | RA3 | 8 |
| 15–19 | [A4 · Validació: DTD, XSD i JSON Schema](a4-validacio.md) | RA4 | 10 |
| 20–23 | [A5 · Conversió de documents](a5-conversio.md) (Pe2) | RA5 | 8 |
| 24–28 | [A6 · Emmagatzematge i consulta](a6-emmagatzematge.md) | RA6 | 10 |
| 29–33 | [A7 · ERP: Odoo](a7-erp.md) (Pe3) | RA7 | 10 |

Totes treballen el mateix **catàleg d'un proveïdor**: el que surt d'una activitat és l'entrada de la següent.

```text
 A1 escriure ─► A2 publicar ─► A3 fer-lo viu
      │
      └──────► A4 validar ─► A5 convertir ─► A6 desar i consultar ─► A7 importar a l'ERP
```

## Com s'avalua

Cada RA es qualifica de 0 a 10 i se supera amb un 5. Amb tots els RA superats:

**QMP = 0,9 · (0,12 · RA1 + 0,18 · RA2 + 0,12 · RA3 + 0,15 · RA4 + 0,12 · RA5 + 0,15 · RA6 + 0,16 · RA7) + 0,1 · Estada**

| Instrument | Què és | Quan |
| --- | --- | --- |
| **Pt1–Pt7** · Pràctiques amb fitxers font i informe tècnic | 55 % de cada RA | A cada activitat |
| **Pe1–Pe3** · Proves individuals teoricopràctiques | 25 % del RA | Setmanes 14, 23 i 33 |
| **Q1–Q7** · Qüestionaris a Moodle | 10 % del RA | Al final de cada activitat |
| **G** · Graella d'observació | 10 % | A totes les sessions |

Un document sense la validació que el dona per bo no està acabat.

## Com fer servir aquests apunts

- **[Teoria del currículum](teoria/index.md)**: els continguts oficials del mòdul, amb els mateixos títols i la mateixa numeració, explicats de manera general. És la referència per estudiar i preparar les proves.
- **Guia del laboratori** (les pàgines A1–A7): com es fa amb les eines de l'aula, activitat per activitat.

Cada pàgina de la guia té l'explicació amb ordres reals, el lliurament, preguntes d'autoavaluació i els criteris d'avaluació. Els criteris marcats amb un asterisc (*) estan contextualitzats o afegits a la programació.

!!! tip "Convencions"
    - A la guia, l'empresa fictícia `empresa.lab`; a la teoria, una biblioteca. Totes les persones i les dades són inventades.
    - Una línia que comença per `$` és una ordre; la resta és el que respon.
    - L'ús d'IA generativa es permet per entendre codi i errors, però s'ha de declarar a l'informe i cal provar cada resultat. No hi enganxis mai dades personals, contrasenyes ni claus.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Les marques són dels seus propietaris. Els textos oficials del currículum (resultats d'aprenentatge, criteris i títols dels continguts) són de la Generalitat de Catalunya.
