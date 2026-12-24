# 7. Sistemes de gestió empresarial

<!-- carpeta: biblioteca -->

!!! abstract "Resultat d'aprenentatge"
    **RA7.** Efectua operacions amb sistemes empresarials de gestió d'informació realitzant tasques d'importació, integració, assegurament i extracció de la informació.

    A la pràctica: [Guia del laboratori · A7](../a7-erp.md).

## 7.1 Aplicacions de gestió empresarial. Tipus. Característiques

Una **aplicació de gestió empresarial** desa i processa la informació amb què treballa una organització: clients, comandes, existències, factures, persones.

### El problema que resolen

Una empresa petita comença amb un full de càlcul de clients, un altre d'estoc i un programa de factures. Cada dada és en tres llocs, i en cadascun és diferent. Un sistema integrat la desa **una vegada** i tots els
departaments hi treballen.

| Avantatges | Inconvenients |
| --- | --- |
| Una sola versió de cada dada | Cost de llicències, implantació i formació |
| Processos automàtics: la venda descompta estoc i prepara la factura | Cal adaptar la manera de treballar |
| Traçabilitat: qui ha fet què, i quan | Si s'atura, s'atura tota l'empresa |
| Informes amb dades actuals | Dependència del proveïdor |
| Permisos i compliment legal en un sol lloc | Concentra informació molt sensible |

### Tipus

| Tipus | Nom | Per a |
| --- | --- | --- |
| **ERP** | Planificació de recursos empresarials | Integrar compres, vendes, estoc, producció, comptabilitat i persones |
| **CRM** | Gestió de relacions amb clients | Contactes, oportunitats, campanyes, atenció |
| **SCM** | Gestió de la cadena de subministrament | Proveïdors, logística |
| **BI** | Intel·ligència de negoci | Anàlisi, quadres de comandament |
| **DMS** i **ECM** | Gestió documental i de continguts | Documents, versions, circuits d'aprovació |
| **HRM** | Gestió de persones | Contractes, absències, nòmines |
| **ITSM** | Gestió de serveis informàtics | Incidències, inventari, canvis |

### Característiques d'un ERP

- **Integral**: cobreix tots els processos.
- **Modular**: s'activen les parts que calen.
- **Adaptable**: configuració, i programació si no n'hi ha prou.
- **Una sola base de dades** per a tots els mòduls.

### Com s'ofereix

| Model | Qui l'administra | Punts forts | Punts febles |
| --- | --- | --- | --- |
| **Local** (*on-premise*) | L'empresa | Control de dades i de versions | Servidor, còpies i pedaços a càrrec propi |
| **SaaS** | El proveïdor | Posada en marxa ràpida, quota mensual | Menys control; cal poder treure'n les dades |
| **Allotjat** en un núvol | Compartit | Sense maquinari propi | L'aplicació l'has de mantenir tu |

### Principals productes

| Producte | Llicència | Orientació |
| --- | --- | --- |
| SAP S/4HANA | Propietària | Gran empresa |
| Oracle Fusion Cloud ERP, NetSuite | Propietària, SaaS | Gran i mitjana empresa |
| Microsoft Dynamics 365 | Propietària, SaaS | Mitjana i gran empresa |
| Sage, Holded, A3 | Propietària | Petita i mitjana empresa, a Espanya |
| **Odoo** | *Community*, lliure (LGPL v3); *Enterprise*, propietària | Petita i mitjana empresa |
| ERPNext | Lliure (GPL v3) | Petita i mitjana empresa |
| Dolibarr | Lliure (GPL v3) | Microempresa i associacions |
| SuiteCRM | Lliure (AGPL v3) | CRM |

### Com s'avalua

1. **Funcions** que cobreix sense programar.
2. **Localització**: impostos, pla comptable, idioma, factura electrònica del país.
3. **Cost total** en cinc anys: llicències, implantació, formació, servidor, manteniment.
4. **Integració**: API, importació i exportació.
5. **Seguretat**: rols, registre d'activitat, segon factor, ritme de pedaços.
6. **Sortida**: en quin format es recuperen les dades si es canvia de producte.
7. **Suport** i comunitat; data de fi de suport de la versió.

## 7.2 Instal·lació

### Arquitectura

La majoria tenen **tres capes**:

```text
 navegador ──HTTPS──► proxy invers ──► servidor d'aplicació ──► base de dades
                                             │
                                             └── fitxers adjunts
```

L'estat és en **dos llocs**: la base i els fitxers adjunts. Una còpia de només un dels dos no serveix.

### Abans d'instal·lar

| Pregunta | Exemples |
| --- | --- |
| Quants usuaris alhora? | Dimensiona CPU i RAM |
| Quines versions de sistema, llenguatge i base demana? | Notes de la versió |
| Fins quan té suport? | Política de versions |
| Què ha de ser accessible, i des d'on? | Xarxa interna, VPN, internet |
| On aniran les còpies? | Un altre servidor |

### Maneres d'instal·lar

| Manera | Avantatge | Inconvenient |
| --- | --- | --- |
| Paquet del fabricant | S'actualitza amb el sistema | Una versió per servidor |
| **Contenidors** | Reproduïble, versió fixada, fàcil de repetir | S'han de declarar els volums |
| Codi font | Control total | Més feina de manteniment |
| Màquina virtual preparada | Ràpida per provar | Es desconeix com s'ha fet |

### Procés

1. Preparar el servidor, el nom DNS i el certificat.
2. Instal·lar la base de dades, amb un compte propi per a l'aplicació, **sense** privilegis de superusuari.
3. Instal·lar l'aplicació i connectar-la.
4. Canviar totes les contrasenyes per defecte.
5. Crear la base de l'empresa.
6. Comprovar el servei, els registres i que torna sol després de reiniciar.
7. Fer una còpia i **restaurar-la** en un altre lloc.
8. Documentar-ho.

S'instal·la primer un entorn de **proves**. Quan es copia producció a proves, s'han de desactivar els correus sortints, els pagaments i les tasques automàtiques: el procés s'anomena *neutralitzar*.

## 7.3 Administració i configuració

### Configuració inicial

| Què | Per què ara |
| --- | --- |
| Dades de l'empresa: nom, NIF, adreça, país | Surten a totes les factures, i el país decideix impostos i pla comptable |
| Moneda i idioma | Costa de canviar amb moviments fets |
| Pla comptable i impostos | No es pot canviar un cop hi ha factures |
| Sèries i numeració | La llei demana numeració correlativa dins de cada sèrie |
| Correu sortint | Enviar documents i invitacions |

**Configurar** és triar opcions del programa. **Personalitzar** és modificar-lo. El segon encareix cada actualització: només quan no hi ha alternativa.

### Administració diària

| Tasca | Freqüència |
| --- | --- |
| Còpies, amb comprovació del resultat | Diària |
| Prova de restauració | Trimestral |
| Pedaços | Quan surten, primer a proves |
| Revisió de comptes i permisos | Trimestral, i a cada alta i baixa |
| Registres i espai de disc | Setmanal, o amb alertes |
| Canvi de versió principal | Planificat, abans de la fi de suport |

### Mòduls de tercers

Un mòdul és codi que s'executa amb accés a totes les dades. Abans d'instal·lar-lo es comprova qui el manté, quan es va actualitzar, amb quina versió funciona i, si es pot, el codi.

## 7.4 Integració de mòduls

La integració vol dir que una acció en un mòdul té efecte als altres sense tornar a escriure les dades.

```text
 pressupost ─► comanda ─► albarà ─► factura ─► cobrament
  (vendes)    (vendes)  (inventari) (comptabilitat)
                 │          │            │
              client i   existències   assentament
              producte   descomptades  comptable
```

| Dada mestra | Qui la fa servir |
| --- | --- |
| **Contacte** | Vendes, compres, comptabilitat, projectes |
| **Producte** | Vendes, compres, inventari, producció |
| **Persona empleada** | Projectes, despeses, absències |

Si les **dades mestres** són dolentes, tots els mòduls ho pateixen. Abans d'importar s'han d'eliminar duplicats, unificar formats i decidir un identificador.

### Amb altres sistemes

| Mètode | Quan |
| --- | --- |
| Fitxers (CSV, XML) | Intercanvi puntual o nocturn |
| **API** | En temps real |
| *Webhook* | L'ERP avisa l'altre sistema quan passa alguna cosa |
| Base de dades directa | Només lectura i amb molta cura: se salta els permisos i les regles de l'aplicació |

## 7.5 Mecanismes d'accés segur a la informació. Rols i privilegis

### Qui pot fer què

| Nivell | Pregunta | Exemple |
| --- | --- | --- |
| **Autenticació** | Qui ets? | Contrasenya llarga i segon factor |
| **Mòdul** | Quines aplicacions veus? | Comercial: vendes |
| **Operació** | Llegir, crear, modificar, eliminar? | Magatzem llegeix productes i no els crea |
| **Registre** | Quines files? | Cada comercial, les seves comandes |
| **Camp** | Quines dades? | El cost i el marge, només direcció |

Els permisos s'assignen a **rols** (grups) que corresponen a funcions de la feina, i les persones reben rols.

| Rol | Contactes | Productes | Vendes | Factures | Configuració |
| --- | --- | --- | --- | --- | --- |
| Comercial | Llegeix | Llegeix | Les seves | — | — |
| Magatzem | Llegeix | Llegeix | — | — | — |
| Administració | Modifica | Modifica | Llegeix | Modifica | — |
| Administració del sistema | — | — | — | — | Modifica |

### Principis

- **Mínim privilegi**: només el necessari.
- **Separació de funcions**: qui crea un proveïdor no n'aprova els pagaments.
- **Comptes nominals**: un per persona. Un compte compartit fa inútil el registre.
- **Baixes immediates**: es bloqueja el compte el mateix dia. No s'elimina, per conservar la traça.
- **Verificar**: s'entra amb cada rol i es prova el que **no** ha de poder fer.

### El servidor

| Mesura | Contra què |
| --- | --- |
| HTTPS amb proxy invers | Lectura de contrasenyes a la xarxa |
| Desactivar el gestor de bases de dades de l'aplicació | Copiar o eliminar la base des del navegador |
| Claus d'API per a cada integració, amb caducitat i de només lectura si n'hi ha prou | Contrasenyes de persones dins de guions |
| Base de dades sense port públic | Accés directe a les dades |
| Limitar intents d'inici de sessió | Força bruta |

### Protecció de dades

Un ERP tracta dades personals de clients i treballadors. S'hi apliquen el RGPD i la LOPDGDD: finalitat, minimització, terminis de conservació, dret d'accés i de supressió, i contracte d'encarregat amb el proveïdor si és
al núvol. L'exportació massiva és el punt més delicat: convé que la pugui fer poca gent.

## 7.6 Elaboració d'informes

| Tipus | Per a qui | Exemple |
| --- | --- | --- |
| **Document** | Extern | Factura, albarà, pressupost, en PDF |
| **Llistat** | Operatiu | Productes sense estoc |
| **Anàlisi** (taula dinàmica, gràfic) | Comandament | Vendes per mes i comercial |
| **Quadre de comandament** | Direcció | Indicadors principals en una pantalla |
| **Legal** | Administració pública | Declaracions d'impostos |

Per fer-lo bé:

1. **Quina decisió** ha d'ajudar a prendre?
2. Definir l'indicador amb precisió: «vendes» són comandes confirmades o factures emeses? Amb IVA o sense?
3. Triar filtres, agrupament i període.
4. Contrastar el total amb una altra font.
5. Dir la data de les dades i qui el pot veure.

Un indicador útil (**KPI**) té un objectiu i algú que en respon.

## 7.7 Exportació d'informació

### Mecanismes

| Mecanisme | Format | Per a |
| --- | --- | --- |
| Exportació des de la pantalla | CSV, full de càlcul | Una persona, puntualment |
| **API** | JSON o XML | Una altra aplicació |
| Informes programats | PDF, CSV | Enviament periòdic |
| Còpia de la base | Propi del sistema | Restaurar, no intercanviar |
| Factura electrònica | UBL, Facturae, CII | Clients i administració pública |

El procés d'**extreure**, **transformar** i **carregar** dades d'un sistema a un altre s'anomena **ETL**.

### Importar i exportar sense errors

- Conservar l'**identificador** de cada registre: permet tornar a importar el fitxer i actualitzar en lloc de duplicar.
- Provar primer amb pocs registres i en un entorn de proves.
- Respectar l'ordre: primer contactes i productes, després comandes.
- Comprovar recomptes i sumes.
- Fixar separador, decimals i codificació.

### Factura electrònica

Una factura en PDF enviada per correu no és una factura electrònica **estructurada**. Aquesta és un document que un programa processa sense que ningú el torni a escriure, normalment XML. La norma europea EN 16931 en
defineix el contingut, i UBL i CII són dues maneres d'escriure'l.

A Espanya, la factura a les administracions públiques és electrònica i en format Facturae. Entre empreses i professionals, la Llei 18/2022 ho estableix com a obligatori i el **Reial decret 238/2026** ho desenvolupa: admet UBL, CII,
EDIFACT i Facturae. És diferent de **Veri\*factu** (Reial decret 1007/2023), que regula com han de registrar les factures els programes perquè no es puguin alterar.

!!! note "Calendaris"
    Les dates han canviat diverses vegades. A finals de 2026: factura electrònica entre empreses, des del **6/10/2027** si es facturen més de 8 milions d'euros i des del **6/10/2028** per a la resta (Ordre HAC/1028/2026); i Veri\*factu, ajornat també fins a
    l'octubre de 2028. Comprova-ho a la [seu de l'Agència Tributària](https://sede.agenciatributaria.gob.es/) i al [BOE](https://www.boe.es/) abans de donar-les per bones.

## 7.8 Elaboració de documentació

| Document | Per a qui | Conté |
| --- | --- | --- |
| **Manual d'instal·lació** | Qui l'administra | Requisits, versions, passos, comprovacions |
| **Manual d'explotació** | Qui l'administra | Arrencar i aturar, còpies, restauració, altes i baixes, avaries conegudes |
| **Manual d'usuari** | Qui hi treballa | Tasques, una per una, amb el rol que les fa |
| **Registre de canvis** | Administració | Què, qui, quan, per què i com es desfà |
| **Registre d'incidències** | Suport | Símptoma, causa, solució |
| **Matriu de rols** | Administració i auditoria | Qui pot fer què |

Un bon manual d'explotació permet que una persona que no ha fet la instal·lació restauri el servei. La manera de comprovar-ho és donar-l'hi i mirar on s'encalla.

Cada procediment porta: objectiu, qui el fa, passos numerats, com es comprova i com es torna enrere. I una data de revisió: un manual que descriu una versió anterior fa més mal que bé.

## Complements

### Implantació

| Fase | Resultat |
| --- | --- |
| Anàlisi | Processos actuals i requisits |
| Selecció | Producte i proveïdor |
| Configuració | Entorn de proves amb dades d'exemple |
| Migració | Dades mestres netes i carregades |
| Formació | Persones que saben fer la seva feina |
| Arrencada | Producció, amb suport reforçat |
| Millora | Revisió després d'uns mesos |

La majoria de problemes no són tècnics: dades de poca qualitat, poca formació i processos que ningú no havia escrit mai.

## Aprofundiment

### Una venda, de punta a punta

La botiga ven 30 teclats. Què canvia a cada mòdul:

| Pas | Vendes | Inventari | Comptabilitat |
| --- | --- | --- | --- |
| Pressupost | Esborrany | — | — |
| Comanda confirmada | Compromís amb el client | 30 **reservats** | — |
| Albarà validat | Lliurat | 30 **menys** | Cost de la venda |
| Factura | Facturat | — | El client **deu** l'import, i l'IVA |
| Cobrament | — | — | Entra al banc; el client ja no deu res |

Quan algú diu «hi ha 12 unitats al sistema i n'hi ha 42 al prestatge», la primera pregunta és quins albarans falten per validar.

### El preu mitjà de les existències

Es compren 100 teclats a 10 € i, més tard, 50 a 13 €. Quant val cadascun?

```text
(100 × 10 + 50 × 13) / 150 = 1 650 / 150 = 11 €
```

Si se'n venen 30 a 18 €: marge = 30 × (18 − 11) = **210 €**, un 38,9 % de la venda. Amb el mètode **FIFO** (surten primer els més antics) el cost seria 10 € i el marge, 240 €. Cap dels dos és fals: el mètode es tria **abans** de començar i no es canvia a mig any.

### L'IVA i el cèntim que falta

<!-- fitxer: iva.py -->
```python title="iva.py"
from decimal import Decimal, ROUND_HALF_UP

def arrodoneix(x):
    return x.quantize(Decimal("0.01"), ROUND_HALF_UP)

linies = [Decimal("1.15"), Decimal("2.35"), Decimal("3.45")]
iva = Decimal("0.21")
print("línia a línia:", sum(arrodoneix(l * iva) for l in linies))
print("sobre el total:", arrodoneix(sum(linies) * iva))
```

<!-- prova -->
```bash
$ python3 iva.py
línia a línia: 1.45
sobre el total: 1.46
```

Un cèntim de diferència. Els dos càlculs són raonables, i si l'ERP en fa servir un i la botiga en línia l'altre, les factures no quadraran **mai**. S'ha de saber quin fa cada sistema. A la factura electrònica europea, l'IVA es calcula sobre la base **total de cada tipus**.

### Comprovar una factura estructurada

Una factura simplificada, amb la forma que tenen les de debò:

<!-- fitxer: factura.xml -->
```xml title="factura.xml"
<?xml version="1.0" encoding="UTF-8"?>
<factura numero="F-2027-0031" data="2027-03-02" moneda="EUR">
  <linia quantitat="3" preu="28.00" import="84.00"/>
  <linia quantitat="1" preu="39.00" import="39.00"/>
  <base>123.00</base>
  <iva tipus="21">25.83</iva>
  <total>149.83</total>
</factura>
```

<!-- fitxer: revisa.sh -->
```bash title="revisa.sh"
mira() { printf '%-28s %s\n' "$1" "$(xmllint --xpath "$2" factura.xml)"; }
mira "línies mal multiplicades"   'count(//linia[round(@quantitat * @preu * 100) != round(@import * 100)])'
mira "base correcta"              'round(sum(//linia/@import) * 100) = round(//base * 100)'
mira "IVA correcte"               'round(//base * //iva/@tipus) = round(//iva * 100)'
mira "total correcte"             'round((//base + //iva) * 100) = round(//total * 100)'
```

<!-- prova -->
```bash
$ bash revisa.sh
línies mal multiplicades    0
base correcta                true
IVA correcte                 true
total correcte               false
```

La factura està ben formada, tindria un esquema correcte i el **total està malament**: 123,00 + 25,83 són 148,83. Un PDF amb el mateix error només el trobaria algú amb una calculadora.

### Netejar abans d'importar

<!-- fitxer: clients.csv -->
```text title="clients.csv"
nom;nif;correu
Ferrer i Fills SL;b-12345674;info@ferrer.example
FERRER I FILLS, S.L.;B12345674;INFO@FERRER.EXAMPLE
Òptica Sol;A87654321;optica.example
Taller Vidal;;taller@vidal.example
```

<!-- fitxer: neteja.py -->
```python title="neteja.py"
import csv, re

vistos = {}
for n, c in enumerate(csv.DictReader(open("clients.csv", encoding="utf-8"), delimiter=";"), start=2):
    nif = re.sub(r"[^0-9A-Z]", "", c["nif"].upper())
    correu = c["correu"].strip().lower()
    if not nif:
        print(f"línia {n}: {c['nom']}: falta el NIF")
    elif nif in vistos:
        print(f"línia {n}: duplicat de la línia {vistos[nif]} ({nif})")
    elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", correu):
        print(f"línia {n}: correu incorrecte: {correu}")
    else:
        vistos[nif] = n
        print(f"línia {n}: correcta")
```

<!-- prova -->
```bash
$ python3 neteja.py
línia 2: correcta
línia 3: duplicat de la línia 2 (B12345674)
línia 4: correu incorrecte: optica.example
línia 5: Taller Vidal: falta el NIF
```

De quatre files, una de bona. És una proporció habitual en fulls de càlcul que han crescut durant anys. El duplicat s'ha trobat pel **NIF**, no pel nom: «Ferrer i Fills SL» i «FERRER I FILLS, S.L.» són textos diferents.

### Importar dues vegades sense duplicar

<!-- fitxer: importa.sql -->
```sql title="importa.sql"
CREATE TEMP TABLE productes (ref_externa text PRIMARY KEY, nom text NOT NULL, preu numeric(8,2) NOT NULL);
INSERT INTO productes VALUES ('P-1', 'Teclat', 18), ('P-2', 'Ratolí', 9);

INSERT INTO productes VALUES ('P-2', 'Ratolí sense fil', 11), ('P-3', 'Cable', 4)
ON CONFLICT (ref_externa) DO UPDATE SET nom = excluded.nom, preu = excluded.preu
RETURNING ref_externa, nom, preu;

SELECT count(*) FROM productes;
```

<!-- prova -->
```bash
$ psql -X -q -d postgres -f importa.sql
 ref_externa |       nom        | preu
-------------+------------------+-------
 P-2         | Ratolí sense fil | 11.00
 P-3         | Cable            |  4.00
(2 rows)

 count
-------
     3
(1 row)
```

L'**identificador extern** diu que P-2 ja existia: s'actualitza. Sense, hi hauria dos ratolins. Els ERP fan això mateix quan el fitxer porta la columna de l'identificador.

### El mateix fitxer, dos preus

Un fitxer porta `189.00`. Si el programa espera format català, el punt separa **milers**: 18 900 €. L'assistent d'importació pot dir que «tot és correcte», perquè 18 900 és un preu possible. Sempre es mira **un registre conegut** després d'importar, i es compara la suma.

### Qui pot fer una trampa

| Si la mateixa persona pot… | …i també… | El risc |
| --- | --- | --- |
| Crear proveïdors | Pagar factures | Un proveïdor inventat, que és ella |
| Canviar el compte bancari d'un proveïdor | Fer la transferència | Cobrar en lloc d'altri |
| Fer descomptes | Tancar la caixa | Vendre barat a un amic |
| Ajustar l'inventari | Treure material | El robatori sembla un error de recompte |

El canvi de **compte bancari** mereix una regla pròpia. El frau més habitual comença amb un correu fals: «hem canviat de banc». Es comprova trucant al número que **ja teníem**, no al del correu.

### Còpia i restauració, amb temps

| Dada | Valor |
| --- | --- |
| Base | 12 GB; adjunts, 80 GB |
| Còpia de la base | Cada 4 hores |
| Adjunts | Cada nit, incremental |
| Pèrdua màxima (RPO) | 4 hores de comandes |
| Copiar 92 GB a 100 MB/s | 920 s, uns **15 minuts** |
| Restauració completa, assajada | 1 h 40 min |

La còpia de fitxers és una sisena part del temps. La resta és instal·lar la **mateixa versió**, importar, reconnectar i comprovar. I si la base és de les 12 h i els adjunts de la nit, les factures del matí no tindran PDF: cal saber-ho abans.

## Exercicis resolts

??? example "1. Quina aplicació?"
    a) Els comercials perden contactes. b) Ningú sap quants cargols queden. c) Direcció vol veure les vendes de cinc anys per comarca. d) Els contractes signats són a cinc carpetes.

    a) **CRM**. b) **ERP**, mòdul d'inventari. c) **BI**, amb les dades de l'ERP. d) **Gestió documental**. Un ERP pot cobrir les quatre amb mòduls, i no sempre convé: primer es resol el problema més car.

??? example "2. La comercial que ho veu tot"
    Una comercial només ha de veure les seves comandes. Al menú és així, però amb l'exportació a full de càlcul surten les de tothom. Què està mal fet?

    S'ha **amagat** la pantalla i no s'ha posat una regla a nivell de **registre**. Els permisos s'han d'aplicar a les dades, i es comproven per totes les vies: pantalla, cerca, exportació, informes i API.

??? example "3. Cost a cinc anys"
    Opció A: SaaS a 25 € per usuari i mes, 20 usuaris, implantació de 4 000 €. Opció B: servidor propi, 0 € de llicència, implantació de 12 000 €, servidor de 3 000 € i 6 hores al mes de manteniment a 35 €.

    A: 25 × 20 × 60 + 4 000 = **34 000 €**. B: 12 000 + 3 000 + 6 × 60 × 35 = **27 600 €**. La B és més barata **si** hi ha algú que en sap i les 6 hores són reals. Amb 10 hores al mes ja costaria 36 000 €.

??? example "4. El servidor de proves que enviava factures"
    Es copia la base de producció a proves i, l'endemà, 300 clients reben una factura repetida. Què ha fallat i com s'evita?

    No s'ha **neutralitzat** la còpia: el servidor de correu i les tasques programades continuaven actius. S'evita amb una eina o guió de neutralització, un entorn de proves **sense sortida** al correu, i dades personals substituïdes per inventades. També és un incident de protecció de dades que cal avaluar.

## Preguntes de repàs

??? question "ERP o CRM: una empresa vol saber quants clients ha perdut aquest any i per què."
    CRM: és seguiment de la relació amb els clients. Molts ERP en porten un mòdul.

??? question "Tenim còpia diària de la base de l'ERP. N'hi ha prou?"
    No. Falten els fitxers adjunts, que solen ser fora de la base, i comprovar que la còpia es pot restaurar.

??? question "Per què no convé que una altra aplicació escrigui directament a la base de l'ERP?"
    Perquè se salta els permisos i les regles: es pot vendre sense descomptar estoc o trencar la numeració. Ha de fer servir l'API.

??? question "Una comercial necessita consultar preus. Li donem permís per modificar productes «per si de cas»?"
    No. Mínim privilegi: lectura. Si algun dia ho necessita, es demana i es registra.

??? question "Un PDF enviat per correu és una factura electrònica estructurada?"
    No. Un programa no en pot llegir les dades de manera fiable. L'estructurada segueix un format com UBL o Facturae.
