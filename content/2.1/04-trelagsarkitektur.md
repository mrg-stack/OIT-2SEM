---
title: Trelagsarkitektur (webarkitektur)
summary: Opdeling af en webløsning i præsentationslag (UI), applikationslag (forretningslogik) og datalag (database). Giver et fælles sprog for, hvordan bruger, applikation og database spiller sammen.
tags: three-tier architecture, trelagsmodel, presentation layer, application layer, data layer, request, response, forretningslogik, persistens, webarkitektur, DBMS, SQL, MySQL, CVR, forretningsregler
sources: 2.1.8 - Datamodellering og MySQL.pdf (slide 4-8, 18-23); 2.1.3 - Databehandling.pdf (slide 8, 23-29, 36); Kurv - nemlig.com - Online supermarked - Dagligvarer på nettet.pdf (side 1); 2.1.4 - Datamodellering og prototyper.pdf (slide 4, 16); 2. semesterguide, efterår 2026.pdf; Forløb 2.1 case - Project W version 2026E - version GO Live.pdf
---
## Kernen
På dag 8 (2.1.8) introduceres webarkitektur, "herunder trelagsmodellen og samspillet mellem brugergrænseflade, applikation og database" (plan for dag 8 i itslearning/content.py). Modellen forklarer, hvad der sker, når en bruger klikker på noget, og hvor i systemet de enkelte ting bor.

*Kilde: 2.1.8 - Datamodellering og MySQL, slide 6-8 (slide 7 "Arkitektur med tre lag" og slide 8 "Alt kan bygges… 3 lag" er billedslides; selve tegningen er ikke tekstudtrækkelig)*

Kæden fra 2.1.3 er den røde tråd: **forretningsobjekter → klasser/objekter → entiteter/relationer → databaser/tabeller**. Trelagsmodellen placerer den sidste del (databasen) som ét af tre lag i en komplet løsning.

*Kilde: 2.1.3 - Databehandling, slide 8*

## Teorier og modeller

### Trelagsmodellen
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 6-8 (lagnavne og tegning); kolonnen "Typisk teknologi" er udenfor kursusmateriale – almen faglig viden*

| Lag | Rolle | Typisk teknologi (standardviden) |
|---|---|---|
| **Præsentationslag** (brugergrænseflade/UI) | Det brugeren ser og interagerer med | Web/app-frontend, Figma-design |
| **Applikationslag** (logik) | Forretningslogik, regler, behandling | Server-kode, API, fx Python |
| **Datalag** | Persistens: lagring og hentning | Database (MySQL) |

Kommunikationen sker som **request/response**: brugeren spørger, applikationen behandler (og spørger evt. databasen via SQL), svaret returneres.

*Kilde: 2.1.8 - Datamodellering og MySQL, slide 6 (request/response); forbindelsen til SQL: slide 18 og 23*

### Oversættelse fra hverdagssprog
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 6 ("Daglig tale vs. fagbegreber"); kolonnen "Lag" er udenfor kursusmateriale – almen faglig viden (tolkning)*

| Hverdag | Fagbegreb | Lag |
|---|---|---|
| Klikker på noget | Brugerinteraktion | Præsentation |
| Spørger | Request | Præsentation → applikation |
| Får svar | Response | Applikation → præsentation |
| Noget sker på serveren | Forretningslogik | Applikation |
| Data gemmes | Persistens | Data |

### Fra model til database (datalaget)
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 4-5; 2.1.3 - Databehandling, slide 26-28*

Datalaget er der, hvor datamodellen bliver virkelig:

| I modellen | I databasen |
|---|---|
| Entitet | Tabel |
| Attribut | Kolonne |
| Forekomst/instans | Række |
| Relation | Fremmednøgle |

- "Datamodellen fortæller, hvilke spørgsmål databasen kan besvare." (slide 5)
- "Entitet er begrebet i modellen; tabel er implementeringen i databasen." Tabeller har kolonner og rækker, bor i en navngiven database og "eksisterer ikke frit svævende" (2.1.3 slide 26-27).

### DBMS, SQL, MySQL og Workbench
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 16 og 18-21*

- **DBMS** (DataBase Management System): den samlede softwarepakke, der får databasesystemet til at køre.
- **SQL** (Structured Query Language): sproget databasesystemet forstår.
- **MySQL**: et specifikt DBMS – open source.
- **MySQL Workbench**: grafisk brugergrænseflade til MySQL-servere; "blot en ud af flere mulige grænseflader" til databaserne.
- **Kommando** kan køres enkeltvis; et **script** er en samling kommandoer kørt i rækkefølge, gemt som fil. "Kommentér altid dit script!"

### SQL-eksempel: applikationen spørger datalaget
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 23 (eksempel på SELECT/FROM/WHERE)*

```sql
USE Nemlig_v2025i;
SELECT DISTINCT postdistrikt
FROM Postnummer
WHERE ViLeverer IS TRUE
ORDER BY postdistrikt;
```

Forespørgslen henter de postdistrikter, hvor nemlig.com leverer. I en trelagsløsning er det applikationslaget, der formulerer en sådan forespørgsel, når brugeren i præsentationslaget fx taster sit postnummer ("Leverer vi hos dig?").

*Kilde (koblingen til lagene): udenfor kursusmateriale – almen faglig viden/forslag; "Leverer vi hos dig?" fra Kurv - nemlig.com, side 1*

### Forretningsregler hører til logik og data
*Kilde: 2.1.3 - Databehandling, slide 29*

"Virksomheden bestemmer reglerne. Modellen beskriver reglerne. Databasen håndhæver (ofte) reglerne." Det er netop samspillet mellem applikationslag (beregning/validering) og datalag (struktur og begrænsninger).

### CVR som eksempel på en datastruktur bag et system
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 9-14*

CVR bruges som eksempel på informationssøgning og på datamodel/relationer:

- **Virksomhed** (CVR-nummer): juridisk enhed med navn, form, status.
- **Produktionsenhed/P-enhed** (10-cifret P-nummer): fysisk sted (butik, lager, kontor, fabrik). En virksomhed kan have mange P-enheder; hver P-enhed hører til én virksomhed.
- **Person** (CPR): indehaver, direktør, bestyrelse, reelle ejere. "Rollen er en relation, ikke en egenskab."

Et opslag i CVR er altså en request fra et UI, som besvares ud fra en database med netop disse relationer.

*Sidste sætning: udenfor kursusmateriale – forslag til kobling*

### Styrker og begrænsninger
*Kilde: udenfor kursusmateriale – almen faglig viden (lagdelt arkitektur); slidenes pointe er citeret fra 2.1.8, slide 8*

- **Styrker:** adskillelse af ansvar; lag kan udskiftes/skaleres uafhængigt; forretningsregler samles ét sted; databasen er ikke direkte eksponeret.
- **Begrænsninger:** mere kompleksitet; forsinkelse mellem lag; kræver veldefinerede grænseflader (API'er).
- Slidenes pointe: "Alt kan bygges…" – men det kræver, at man forstår sammenhængen mellem UI, logik og data.

## Begreber
- **Præsentationslag / applikationslag / datalag** – de tre lag (2.1.8, slide 7).
- **Request / response** – forespørgsel og svar mellem klient og server (2.1.8, slide 6).
- **Forretningslogik** – regler og beregninger, fx leveringsgebyr (2.1.8, slide 6; eksemplet: Kurv - nemlig.com).
- **Persistens** – varig lagring (2.1.8, slide 6).
- **DBMS / SQL / MySQL / Workbench** – se ovenfor (2.1.8, slide 16-18).
- **Fremmednøgle** – implementering af en relation (2.1.8, slide 4).
- **API** – grænseflade mellem lag (kobler til 2.2, Postman; udenfor 2.1-materialet).
- **Komponent** – genbrugeligt UI-element i præsentationslaget; "relaterer sig godt til koden" (2.1.4, slide 16).

## Eksempler
**nemlig.com** (Kurv - nemlig.com, side 1): brugeren lægger varer i kurven (præsentation) → applikationen beregner "Varer i alt", pant (6 enheder = 10,00 kr.), pakkegebyr (3 zoner = 17,85 kr.), levering (49,00 kr.) og kontrollerer "Minimumskøb på 500 kr. opnået" (logik) → kurv/ordre og varer gemmes i tabeller (data). Totalen i det konkrete skærmbillede er 658,35 kr. Fordelingen på lag er en tolkning (udenfor kursusmateriale – almen faglig viden).

**Project W** (forslag, udenfor kursusmateriale): app-UI (Social Wall/Wallet/Time Machine, jf. Forløb 2.1 case) → backend/AI/blockchain-logik → lagring. Casen kræver en Figma-prototype for ét af Spaces, dvs. præsentationslaget.

## Husk til eksamen
- Placér regler (forretningslogik) i applikationslaget og data i datalaget.
- Brug modellen til at forklare, hvor en given funktion (fx prisberegning) bor.
- Kobl til datamodel (datalag; entitet → tabel), prototype (præsentationslag; 2.1.4) og 2.2 (udvikling af datadrevne webapplikationer).
- Forklar forskellen på DBMS, SQL og MySQL.

## Selvtest
1. Navngiv de tre lag og deres ansvar.
2. Beskriv en request/response-cyklus for en nemlig.com-bestilling.
3. Hvorfor er det en fordel at adskille forretningslogik fra databasen?
4. Hvad er persistens?
5. Hvad svarer entitet, attribut, instans og relation til i en database?
6. Hvad er forskellen på en kommando og et script, og hvad er et DBMS?

## Referencer
**Kursusfiler**

- 2.1.8 - Datamodellering og MySQL (slide 4-8, 9-14, 16-23)
- 2.1.3 - Databehandling (slide 8, 23-29, 36)
- 2.1.4 - Datamodellering og prototyper (slide 4, 16)
- Kurv - nemlig.com - Online supermarked - Dagligvarer på nettet (side 1)
- Forløb 2.1 case - Project W version 2026E - version GO Live

**Litteratur (APA)**

- Ingen litteraturlistetitel er knyttet direkte til dette emne i kursusmaterialet. Videre læsning (Semesterinformation, litteraturlisten): Bernard, S. A. (2012). *An Introduction to Enterprise Architecture*. AuthorHouse. (anbefalet; bruges i 2.3).
