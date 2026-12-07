---
title: Forretningsprocesser, systemlandskaber og sekvensdiagrammer
summary: Hvordan flere systemer og eksterne tjenester hænger sammen via API'er, og hvordan man dokumenterer kommunikationen med sekvensdiagrammer (PlantUML) og processerne med BPMN.
tags: sequence diagram, PlantUML, system landscape, BPMN, API, Postman, query string, SMS gateway, integration, ER diagram, dependencies
sources: 2.3.15 - Forretningsprocesser og systemlandskaber.pdf; 2.3.16 - Digital transformation og løsningsarkitektur.pdf
---
## Kernen
Et system er sjældent alene. **Systemlandskabet** = systemer + data + integrationer/afhængigheder. **ER-diagram** beskriver data; **sekvensdiagram** beskriver kommunikation (hvem, hvad, i hvilken rækkefølge).

*Kilde: 2.3.16 - Digital transformation og løsningsarkitektur, slide 2 og 18 ("Systemlandskabet er systemerne og deres data – vi er opmærksomme på integrationer og afhængigheder"); 2.3.15 - Forretningsprocesser og systemlandskaber, slide 22 (ER vs. sekvensdiagram).*

Dagens spørgsmål (2.3.15, slide 2): hvordan bruger en applikation API'er til at hente data og kommunikere med andre systemer? Dagens pointer (slide 22): en webapplikation består af flere dele med forskellige roller; client-server og trelagsarkitektur forklarer sammenhængen; API'er lader dele og systemer kommunikere; ER- og sekvensdiagrammer beskriver hhv. data og kommunikation.

## Teorier og modeller
### Web-API i praksis

*Kilde: 2.3.15 - Forretningsprocesser og systemlandskaber, slide 11–14 (query string, API-nøgle), slide 7–8 (Postman), slide 16–17 (SMS-gateway); What is an API (in 5 minutes): slide 10 (video)*

- Dokumentation først (slide 12). **Query string**: `?nøgle=værdi&...` (fx OpenWeatherMap `lat=56&lon=12` + API-nøgle `appid`; cvrapi.dk `country=dk&vat=…`). Slide 11 viser parametre også i en Google Maps-URL; slide 13 spørger: hvad er keys og values? Svar i JSON.
- **Postman** (browser vs. desktop) til at teste kald: browser-versionen kræver ingen installation og er god til åbne API'er; desktop-appen kan forbinde til localhost og interne API'er (slide 8).
- **SMS-gateway**: opret konto, integrér API, konfigurér afsender-ID og beskedindhold, test. Udbydere: GatewayAPI, Compaya/SMS.dk, LINK Mobility, Twilio. Fælles princip: vores system kalder leverandørens API; leverandøren håndterer forbindelsen til mobilnettet (slide 17).
- MCBL-opgaven (slide 4): kør lokalt, find/forklar endpoints, foreslå nyt endpoint, tegn ER- og sekvensdiagram.

### Sekvensdiagram (UML)

*Kilde: anvendelse i 2.3.15 - Forretningsprocesser og systemlandskaber, slide 21 (PlantText-opgave); elementoversigten (livslinjer, alt/loop-fragmenter) er udenfor kursusmateriale – almen faglig viden (UML)*

Elementer: deltagere (aktører/systemer), livslinjer, synkrone/asynkrone beskeder, svar, alt/loop-fragmenter. Træner fagsprog, systemforståelse og dokumentation.

### BPMN

*Kilde: 2.3.16 - Digital transformation og løsningsarkitektur, slide 9 (Proces-tegning med BPMN, Teknologisk Institut) og slide 16 (forretningsproces vist med BPMN – kun diagram); elementerne er udenfor kursusmateriale – almen faglig viden (OMG BPMN)*

Forretningsprocessen i flow: events, tasks, gateways, pools/lanes.

## Begreber
- **Participant** – deltager i diagram.
- **Synkront kald** – afsender venter på svar.
- **Dependency** – system der afhænger af et andet.
- **API-nøgle** – identifikation/adgangskontrol.

## Eksempler

*Kilde: 2.3.15 - Forretningsprocesser og systemlandskaber, slide 21 (opgaven starter med Kunde -> App : Bestil mad og "Fortsæt her..."); den færdige kode nedenfor er en udfyldt løsning = forslag, ikke fra slides*

Take-away-app (PlantText): deltagere Kunde, Takeaway-app, Restaurant, Betaling, Levering, SMS-gateway.
```
@startuml
actor Kunde
participant "Takeaway-app" as App
participant Betaling
participant Restaurant
participant "SMS-gateway" as SMS
participant Levering
Kunde -> App : Bestil mad
App -> Betaling : Opret betaling
Betaling --> App : Betaling godkendt
App -> Restaurant : Send ordre
Restaurant --> App : Ordre accepteret
App -> SMS : Send bekræftelse
SMS --> Kunde : SMS
App -> Levering : Book levering
@enduml
```

## Husk til eksamen
- Brug sekvensdiagram til at vise integrationer og afhængigheder i casen; ER til data.
- Kortlæg landskabet før forandring ("hvad afhænger af det?").
- Kobling: IT-arkitektur, EA, digital transformation.

## Selvtest
1. Forskel på ER- og sekvensdiagram?
2. Hvordan opbygges en query string?
3. Hvordan integreres en SMS-gateway?
4. Tegn et sekvensdiagram for en bestilling med betaling.
5. Hvad er forskellen på Postman i browseren og desktop-appen?
6. Hvorfor er "ét system sjældent bare ét system"?

## Referencer

Kursusfiler:

- 2.3.15 - Forretningsprocesser og systemlandskaber.pdf (slide 1–22)
- 2.3.16 - Digital transformation og løsningsarkitektur.pdf (slide 2, 9, 16, 18)

Eksterne kilder nævnt i slides: OpenWeatherMap API-dokumentation (openweathermap.org/current, slide 12); cvrapi.dk (slide 13); Teknologisk Institut (BPMN-figur, 2.3.16 slide 16); video "What is an API (in 5 minutes)" (slide 10). Ingen akademisk litteratur i disse slides.
