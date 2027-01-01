"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def mateixa_dada():
    d = Dibuix("mateixa-dada", 452, "La mateixa dada, en tres formats",
        "Un llibre amb títol, autora i preu escrit en XML, JSON i YAML. Els tres descriuen el mateix arbre: canvia com es marca on comença i on acaba cada cosa.")
    for i, (t, c, ls, peu) in enumerate((("XML", "o", ('<llibre id="L2">', "  <titol>Tallafocs</titol>", "  <preu>41.90</preu>", "</llibre>"), "Etiquetes que s'obren i es tanquen"), ("JSON", "b", ("{", '  "id": "L2",', '  "titol": "Tallafocs",', '  "preu": 41.90', "}"), "Claus, comes i cometes dobles"), ("YAML", "l", ("id: L2", "titol: Tallafocs", "preu: 41.90"), "El sagnat mana: espais, mai tabuladors"))):
        x = 28 + i * 252; d.zona(x, 62, 240, 166, t, c)
        for j, l in enumerate(ls): d.text(x + 14, 108 + j * 21, l.replace(" ", "\u00a0"), 13, anc="start", mono=True)
        d.text(x + 120, 250, peu, 12.5, C[c][0], pes=600)
    d.bloc(400, 298, 130, 38, "llibre L2", c="t", ple=True)
    for x, t, s in ((250, "títol", "Tallafocs"), (550, "preu", "41.90")): d.linia([(400, 318), (400, 334), (x, 334), (x, 346)], TEAL, 2.4, fletxa=True); d.bloc(x, 372, 170, 48, t, s, c="t")
    d.text(400, 362, "el mateix arbre", 13, SUAU)
    d.nota(404, "Atenció als tipus: a XML tot és text fins que un esquema digui el contrari. A JSON, 41.90 és un nombre.")
    return d


def caixa():
    d = Dibuix("model-caixa", 400, "Cada element és una caixa dins d'una altra",
        "El model de caixa de CSS: el contingut, l'espai interior padding, la vora border i l'espai exterior margin. Amb box-sizing content-box, l'amplada total és la suma de tot.")
    for x, y, w, h, t, c in ((28, 66, 430, 236, "margin · separa dels veïns", "o"), (72, 100, 342, 168, "border · la vora", "l"), (100, 134, 286, 100, "padding · aire per dins", "t")): d.caixa(x, y, w, h, C[c][1], C[c][0], 6, 2); d.text(x + 12, y + 22, t, 14, C[c][0], "start", 700)
    d.caixa(140, 166, 206, 54, FONS, BLAU, 4, 2); d.text(243, 198, "contingut", 16, BLAU, pes=700)
    d.text(490, 84, "width: 200px; padding: 20px;", 14, anc="start", mono=True); d.text(490, 106, "border: 5px; margin: 10px;", 14, anc="start", mono=True)
    for y, t, r, s, c in ((126, "content-box (per defecte)", "250 px", "200 + 2×20 + 2×5", "v"), (216, "border-box", "200 px", "tot hi cap a dins", "t")): d.caixa(490, y, 282, 78, C[c][1], C[c][0], 8, 1.6); d.text(504, y + 24, t, 14, C[c][0], "start", 700); d.text(504, y + 56, r, 22, anc="start", pes=700); d.text(758, y + 54, s, 13, SUAU, "end")
    d.nota(318, "El marge no compta en l'amplada de la caixa, però sí en l'espai que ocupa a la pàgina.", "Per això molts fulls comencen amb: * { box-sizing: border-box; }")
    return d


def dom():
    d = Dibuix("arbre-dom", 440, "De l'HTML a l'arbre que toca JavaScript",
        "El document té html, amb head i body. Dins del body hi ha un h1 i una llista ul amb identificador llista, que conté dos elements li. La crida querySelectorAll de llista li selecciona els dos li.")
    def n(x, y, t, c, w=116, m=True): d.caixa(x - w / 2, y - 17, w, 34, C[c][1], C[c][0], 7, 1.8); d.text(x, y + 5, t, 14, C[c][0], pes=700, mono=m)
    def l(x1, y1, x2, y2, c=SUAU): d.linia([(x1, y1 + 18), (x1, (y1 + y2) / 2), (x2, (y1 + y2) / 2), (x2, y2 - 18)], c, 2.2)
    l(400, 82, 400, 138); l(400, 138, 180, 196); l(400, 138, 560, 196); l(180, 196, 180, 254); l(560, 196, 400, 254); l(560, 196, 640, 254); l(640, 254, 540, 318, TARONJA); l(640, 254, 710, 318, TARONJA)
    n(400, 82, "document", "t"); n(400, 138, "html", "g"); n(180, 196, "head", "g"); n(560, 196, "body", "g"); n(180, 254, "title", "g"); n(400, 254, "h1", "b"); n(640, 254, "ul#llista", "b", 130); n(540, 318, "li.xarxes", "o", 130); n(710, 318, "li.dades", "o", 120)
    d.caixa(28, 300, 416, 56, TARONJA_C, TARONJA, 8, 1.6); d.text(42, 324, "document.querySelectorAll('#llista li')", 14, TARONJA, "start", 700, True); d.text(42, 345, "torna els dos elements taronja", 14, anc="start"); d.linia([(446, 320), (472, 320)], TARONJA, 2.6, fletxa=True)
    d.nota(372, "El que es veu a la pantalla és l'arbre, no el fitxer. Si un guió hi afegeix un li, el fitxer HTML no canvia.", "El text també és un node: «SQL pas a pas» penja del li.dades.")
    return d


def validar():
    d = Dibuix("ben-format-valid", 400, "Ben format no és el mateix que vàlid",
        "Primer es comprova la sintaxi: etiquetes tancades i ben encaixades. Després, l'esquema: que hi siguin els camps que toquen i amb el tipus correcte. Finalment hi ha regles que cap esquema no comprova.")
    passos = ((154, "1 · Sintaxi", "Està ben format?", "xmllint --noout", "b", ("etiqueta sense tancar", "cometes obertes")), (400, "2 · Esquema", "És vàlid?", "DTD, XSD, JSON Schema", "l", ("falta el títol", "l'any és «dos mil»")), (646, "3 · Sentit", "És veritat?", "persones o programa", "o", ("any de publicació: 2190", "l'ISBN és d'un altre")))
    for i, (x, t, q, e, c, er) in enumerate(passos):
        d.bloc(x, 112, 212, 84, t, q, e, c=c)
        if i < 2: d.linia([(x + 108, 112), (x + 138, 112)], TEAL, 3.4, fletxa=True)
        d.linia([(x, 156), (x, 184)], VERMELL, 2.6, fletxa=True); d.caixa(x - 106, 188, 212, 88, VERMELL_C, VERMELL, 8, 1.5); d.text(x, 210, "El que atura", 13, VERMELL, pes=700); d.text(x, 234, er[0], 14); d.text(x, 257, er[1], 14)
    d.nota(294, "Un document pot estar ben format i no ser vàlid. No pot ser vàlid si no està ben format.", "L'esquema és un contracte: diu a qui envia i a qui rep què hi ha d'haver.", "No llegeixis XML d'altri amb entitats externes activades: és una porta d'atac (XXE).")
    return d


def transformar():
    d = Dibuix("transformar-document", 388, "Un document, un full i molts resultats",
        "El processador XSLT rep el document XML i un full XSL. Segons el full, en surt una pàgina HTML, un CSV per a l'ERP o un altre XML.")
    d.full(90, 112, BLAU); d.text(90, 154, "cataleg.xml", 14, pes=700, mono=True); d.text(90, 173, "les dades", 13, SUAU)
    for i, (f, r, s, c) in enumerate((("a-html.xsl", "pàgina HTML", "per a les persones", "o"), ("a-odoo.xsl", "CSV", "per a l'ERP", "l"), ("a-proveidor.xsl", "un altre XML", "per al proveïdor", "t"))):
        y = 92 + i * 82; col = C[c][0]; d.bloc(422, y, 150, 50, "Processador", "XSLT", c="g", mida=14); d.linia([(118, 112), (180, 112), (180, y + 12), (344, y + 12)], BLAU, 2.4, fletxa=True)
        d.etiqueta(258, y - 12, f, col, C[c][1], 13, True); d.linia([(324, y - 12), (344, y - 12)], col, 2.4, fletxa=True); d.linia([(500, y), (566, y)], col, 3, fletxa=True); d.full(592, y, col); d.text(620, y - 2, r, 15, col, "start", 700); d.text(620, y + 17, s, 13, SUAU, "start")
    d.nota(302, "Si canvia un preu, es canvia en un sol lloc i es tornen a generar tots els resultats.", "Després de convertir es compta: tants llibres a l'entrada, tants a la sortida.")
    return d


def erp():
    d = Dibuix("erp-cadena", 420, "Una venda, sense tornar a escriure res",
        "El pressupost es converteix en comanda, la comanda en albarà, l'albarà en factura i la factura en cobrament. Cada pas pertany a un mòdul i actualitza existències i comptabilitat.")
    passos = (("b", "Pressupost", "proposta"), ("b", "Comanda", "acord"), ("o", "Albarà", "lliurament"), ("l", "Factura", "deute"), ("t", "Cobrament", "deute saldat"))
    for x, w, t, c in ((24, 300, "Vendes", "b"), (328, 144, "Inventari", "o"), (476, 300, "Comptabilitat", "l")): d.zona(x, 62, w, 118, t, c)
    xs = d.cadena(134, passos, 64, 32, 768, 22)
    for x, t, s in ((xs[1], "Client i producte", "ja hi són: no es reescriuen"), (xs[2], "Existències", "−2 unitats"), (xs[3], "Assentament", "es fa sol")): d.linia([(x, 168), (x, 212)], TEAL, 2.6, fletxa=True)
    d.caixa(28, 216, 744, 88, TEAL_C, TEAL, 10, 1.6); d.text(44, 240, "Una sola base de dades", 15, TEAL, "start", 700)
    for x, t, s in ((xs[1] - 20, "Client i producte", "ja hi són"), (xs[2], "Existències", "en surten 2 unitats"), (xs[3], "Assentament", "es fa sol"), (xs[4], "Compte corrent", "conciliat")): d.text(x, 266, t, 14, pes=700); d.text(x, 286, s, 13, SUAU)
    d.nota(322, "Sense ERP, cada departament té el seu full de càlcul i les xifres no quadren mai.", "Si el preu mestre és erroni, l'error arriba a tot arreu igual de ràpid: per això es controla qui pot canviar-lo.", "Una còpia ha d'incloure la base de dades i els fitxers adjunts.")
    return d


desa(mateixa_dada, caixa, dom, validar, transformar, erp)
