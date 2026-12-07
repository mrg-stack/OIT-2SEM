---
title: IT-arkitektur som fundament – client-server, 3-tier, REST og API
summary: Hvordan en digital løsning er opbygget teknisk: filformater, client-server, 3-tier, REST/API, gateways og mikrotjenester. Bro fra database (2.1) og applikation (2.2) til virksomhedens systemer.
tags: client-server, 3-tier, REST, API, HTTP, JSON, XML, microservices, API gateway, file formats, stateless, Flask, MCBL
sources: 2.3.9 - IT-arkitektur som fundament.pdf; mcbl-jenr-v1106b.zip (MyCozyBookLibrary); JENR (2024) frit efter Teknologisk Institut
---
## Kernen
Forløbet går fra *forretning som data* (ER, SQL) over *data i en digital løsning* (UI, logik, DB) til *løsning i virksomheden*. Arkitektur beskriver, hvordan delene kommunikerer.

*Kilde: 2.3.9 - IT-arkitektur som fundament, slide 2 (dagens spørgsmål: hvordan hænger delene i en webapplikation sammen, og hvordan beskriver vi dem som IT-arkitektur?), slide 4–6 (brobygning).*

Brobygning (slide 4–6): **2.1** forretningen som data – forretningsobjekter, relationer, datamodeller, SQL; **2.2** data i en digital løsning – brugergrænseflade, applikationslogik og database, UX, iMotions, tre lag, HTML/CSS; **2.3** fra løsning til virksomhed – processer, data, systemer, integrationer og afhængigheder.

## Teorier og modeller
### Filformater

*Kilde: 2.3.9 - IT-arkitektur som fundament, slide 12–19 (tekst/binær: slide 12–15; standardisering: slide 16; tidslinje: slide 17)*

- **Tekst**: .txt, .csv, .json, .xml, .html, .sql, .md.
- **Binære**: .mp4, .jpg/.png, .docx/.xlsx/.pptx (zip + XML), .pdf, .exe/.app, .zip.
- Standardisering: IETF (RFC), W3C, ISO. Tidslinje: HTML 1989, XML 1.0 1998, JSON 2001 (Crockford), AJAX 2005, HTML5 2014, JSON RFC 8259/ECMA-404 2017.

### Client-server

*Kilde: 2.3.9 - IT-arkitektur som fundament, slide 22; JENR (2024) frit efter Teknologisk Institut, slide 21*

Klienter sender requests via UI; servere leverer ressourcer/data (fx Netflix).

### 3-tier

*Kilde: 2.3.9 - IT-arkitektur som fundament, slide 23 (definition af tier som logisk lag); "adskillelse giver udskiftelighed, skalerbarhed og ansvarsfordeling" er udenfor kursusmateriale – almen faglig viden*

Tier = logisk lag: **presentation** (UI), **logic** (applikation), **data** (database). Adskillelse giver udskiftelighed, skalerbarhed og klar ansvarsfordeling.

### REST (Representational State Transfer)

*Kilde: 2.3.9 - IT-arkitektur som fundament, slide 25–26 (selvstudie-henvisning: slide 27: LinkedIn Learning "Learning REST APIs"); metodetabellen med hent/opret/opdatér/slet er udenfor kursusmateriale – almen faglig viden (slides nævner kun navnene GET, POST, PUT, DELETE)*

Arkitekturstil over HTTP – ikke en teknologi. Principper: klient/server adskilt, **stateless**, ressourcer via URL/URI (fx `/produkter`), standardmetoder **GET/POST/PUT/DELETE**. "Limen mellem lagene"; svar typisk JSON.

| Metode | Betydning |
|---|---|
| GET | hent |
| POST | opret |
| PUT | opdatér |
| DELETE | slet |

### API Gateway og mikrotjenester

*Kilde: udenfor kursusmateriale – almen faglig viden; slide-teksten i 2.3.9 omtaler hverken API gateway eller mikrotjenester (gateway indgår kun som forberedelsesmateriale i planen)*

API gateway = fælles indgang, der router, autentificerer og samler kald til flere tjenester. Mikrotjenester = applikationen opdelt i små, selvstændige tjenester med egne API'er (kontrast: monolit). (Forberedelsesmateriale i planen; uddybes med standardviden.)

## Begreber
- **Endpoint** – URL der udstiller en funktion.
- **Stateless** – serveren gemmer ikke klientens tilstand mellem kald.
- **JSON** – letvægts tekstformat med nøgle/værdi.
- **Tier vs. layer** – her: logisk lag.

## Eksempler

*Kilde: 2.3.9 - IT-arkitektur som fundament, slide 29–30; mcbl-jenr-v1106b.zip (cozy_library_app.py, mcbl_ddl.sql, mcbl_dml.sql)*

MyCozyBookLibrary (Flask: `cozy_library_app.py`, `mcbl_ddl.sql`, `mcbl_dml.sql`, 20 bøger). Opgaver: kør lokalt, find og forklar API-endpoints, foreslå nyt endpoint, tegn ER- og sekvensdiagram for ét API-kald.
```
GET /books  ->  App-logik  ->  SELECT * FROM books  ->  JSON-liste
```

## Husk til eksamen
- Forklar hvert lag og hvad der sker ved ét kald.
- Skeln ER (data) fra sekvens (kommunikation).
- Kobling: forretningsprocesser/systemlandskaber, EA (Systems & Applications-laget).

## Selvtest
1. Hvad er de tre tiers?
2. Hvorfor siges REST at være stateless?
3. Hvad gør GET/POST/PUT/DELETE?
4. Hvad er forskellen på monolit og mikrotjenester? Hvad gør en API gateway?
5. Forskel på tekst- og binære filformater?
6. Hvem standardiserer henholdsvis HTML, XML/JSON og PDF?

## Referencer

Kursusfiler:

- 2.3.9 - IT-arkitektur som fundament.pdf (slide 1–31)
- mcbl-jenr-v1106b.zip (MyCozyBookLibrary)

Standarder og kilder nævnt i slides (slide 18–19):

- IETF RFC 4180 (CSV), RFC 8259 (JSON), RFC 6350 (vCard), RFC 5545 (iCalendar); W3C: XML-specifikationen; WHATWG: HTML Living Standard; ISO 32000-1:2008 (PDF); ISO/IEC 26300:2006 (ODF).
- JENR (2024), frit efter Teknologisk Institut samt fagbeskrivelsen i gældende studieordning (slide 21).
