# 7. Sistemes de gestió empresarial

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
    Les dates d'aplicació de les dues normes s'han ajornat diverses vegades. Consulta-les a la [seu de l'Agència Tributària](https://sede.agenciatributaria.gob.es/) i al [BOE](https://www.boe.es/) abans de donar-les per bones.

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
