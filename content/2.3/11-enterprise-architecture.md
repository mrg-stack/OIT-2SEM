---
title: Enterprise Architecture (EA)
summary: Helhedsorienteret analyse og dokumentation af en virksomhed i nutid og fremtid fra strategi-, forretnings- og teknologiperspektiv (Bernard). Skaber overblik, alignment og beslutningsstøtte.
tags: enterprise architecture, EA, EA3 cube, Bernard, AS-IS, TO-BE, green-field, brown-field, TOGAF, Zachman, S-B-T, governance, Danforth
sources: 2.3.10 - Introduction to EA 2026.pdf; Bernard - Chapter 1.pdf; 2.3.10 - Exercise.pdf; 2.3.11 - The Power of Knowledge.pdf
---
## Kernen
**EA** (Bernard) = analyse og dokumentation af en virksomhed i nuværende og fremtidig tilstand ud fra et integreret **Strategy–Business–Technology**-perspektiv. En *enterprise* er en organisation eller delaktivitet afgrænset af fælles mål, processer og ressourcer. EA fungerer som meta-disciplin, der samler "battle of the best practices", og som en by-plan frem for den enkelte bygning.

*Kilde: 2.3.10 - Introduction to EA 2026, slide 17 og 23 (definition, Bernard 2012, s. 23), slide 21 (enterprise); "battle of the best practices": Bernard - Chapter 1.pdf, s. 3–4; by-plan-metaforen: 2.3.16 - Digital transformation og løsningsarkitektur, slide 13 (Teknologisk Institut).*

EA = **S + B + T**: Strategy + Business + Technology (slide 41–51). *Strategy* = samlet plan for langsigtede mål og alignment mellem mission og omverden (Johnson, Scholes & Whittington 2008; slide 44–45). *Business* = strukturerede aktiviteter og processer, der skaber kundeværdi og profitabilitet; processer, roller, workflows (Barney & Hesterly 2012; slide 47–48). *Technology* = værktøjer, systemer og infrastruktur: hardware, software, netværk, datastyring (Laudon & Laudon 2020; slide 50–51).

## Teorier og modeller
### Formål med EA-program

*Kilde: 2.3.10 - Introduction to EA 2026, slide 35–37 (The Open Group TOGAF); slide 12 (Danforth: benefits)*

Strategisk alignment, standardiserede politikker, beslutningsstøtte, ressource-udvikling/-tilsyn. Begrundelse: et program- eller systemniveau-perspektiv er ikke nok til at styre teknologi og ressourcer i store, komplekse virksomheder; EA er den disciplin, der ser systemer holistisk *og* giver strategi- og forretningskontekst (slide 35–36).

### Seks kerneelementer

*Kilde: 2.3.10 - Introduction to EA 2026, slide 13; Bernard - Chapter 1.pdf, s. 4–5 (Governance s. 4)*

Governance, Methodology, Framework, Artifacts, Standards, Best Practices.

### Analyse/design-metoden (seks elementer)

*Kilde: Bernard - Chapter 1.pdf, s. 7–10 (EA Management Plan s. 10; threads s. 7 og 10)*
Framework, methodology, **current architecture (AS-IS)**, **future architecture (TO-BE)**, **EA Management Plan** (sekvenseringsplan, levende dokument) og **threads** (Security, Standards, Skills).

### EA3 Cube Framework

*Kilde: Bernard - Chapter 1.pdf, s. 8 (Fig. 1-7 EA3 Cube Analysis & Design Framework; LOB, segment architecture), s. 11 (reference architecture), s. 13 (EA repository); Bernard (2012)*

Niveauer (top → bund):

1. Strategic Goals & Initiatives
2. Business Services & Products
3. Data & Information
4. Systems & Applications
5. Networks & Infrastructure

Tre tværgående threads: **Security, Standards, Skills**. Begreber: Lines of Business (LOB), segment architecture, reference architecture, EA repository.

### AS-IS/TO-BE og tidshorisont

*Kilde: 2.3.10 - Introduction to EA 2026, slide 53–63 (AS-IS slide 55–56; TO-BE slide 57–58; green-field slide 60–61; brown-field slide 62–63; "messy" slide 72–74); tidshorisont 1–2 / 3–10 år: Bernard - Chapter 1.pdf, s. 10*

AS-IS = nuværende tilstand og baseline for at finde gaps og ineffektivitet. TO-BE = ønsket fremtidig tilstand, blueprint for transformation.
Fremtid drevet af nye mål, skiftende prioriteter, nye teknologier; 1–2 år taktisk, 3–10 år scenarier.
- **Green-field**: bygge nyt fra bunden – frihed, men dyrt.
- **Brown-field**: bygge på eksisterende – udnytter investering, men bundet af legacy.

### EA vs. projektledelse og systemanalyse

*Kilde: 2.3.10 - Introduction to EA 2026, slide 76–82 (Kerzner 2017; PMI 2021; Kendall & Kendall 2019; Avison & Fitzgerald 2006; Ross, Weill & Robertson 2006; Bernard 2012; Lankhorst 2017; The Open Group 2018)*

Projekt: kortsigtet, isoleret (Kerzner, PMI). Systemanalyse: enkeltsystemer (Kendall & Kendall). EA: holistisk, langsigtet, aligned (Ross, Weill & Robertson 2006; Lankhorst; TOGAF). EA integrerer strategi, forretning og teknologi på tværs af niveauer, bryder siloer og er en køreplan for løbende udvikling (slide 80–82).

### Standarder

*Kilde: 2.3.10 - Introduction to EA 2026, slide 24–33 (ISO-arkitekturbeskrivelse slide 27–28; Challenger slide 29–30; TOGAF slide 31; Bowker & Star slide 33)*

ISO (arkitekturbeskrivelse), TOGAF; Challenger-ulykken (28. januar 1986, O-ring-svigt, jf. manglende organisatoriske standarder) som standardfejl; Bowker & Star (*Sorting Things Out*). Standarder sikrer konsistens, interoperabilitet, skalerbarhed og compliance – "men i virkeligheden er det kompliceret" (slide 31).

### Modenhedsmodeller

*Kilde: se emne 12 – 2.3.11 - The Power of Knowledge, slide 38–68.*

## Begreber
- **Artifact** – dokumentation/model i EA.
- **Reference architecture** – genbrugelig skabelon.
- **Legacy** – gamle systemer.
- **EA er "messy"** – kompleksitet og modstand.

## Eksempler

*Kilde: Danforth: 2.3.10 - Introduction to EA 2026, slide 6–14; TRNWWUM: 2.3.10 - Exercise.pdf, s. 1–2; DOGE: 2.3.10 - Introduction to EA 2026, slide 64–71 (Fox News-interview 27. marts 2025)*
- **Danforth Manufacturing** (Bernard): forsinkelser, dobbeltarbejde, inkonsistente data/rapporter, stigende omkostninger + strategisk misalignment og fragmenteret landskab. Forventede gevinster: alignment, beslutninger, strømlining.
- **TRNWWUM-øvelsen**: siloede systemer, forældet ERP, ingen data-/IT-governance, ufleksibel infrastruktur. Opgaver: 3 EA-fordele, AS-IS/TO-BE for ét problem, green vs. brown-field, implementeringsudfordringer (rimelig anbefaling: brown-field med trinvis TO-BE).
- **DOGE (marts 2025)**: at fjerne "omkostninger" uden kortlagte afhængigheder er arkitektonisk naivt – spørg: "Hvad afhænger af det?" Slides: DOGE lovede "15 % reduktion" og $1 bio. i besparelser, påstod $175 mia., men de reelle, reviderbare besparelser var væsentligt lavere; modellen behandlede udgifter som løsrevne omkostninger frem for ressourcer bag sammenhængende kapabiliteter (slide 65–71). Slides' pointe: kortlæg kapabiliteter, interessenter, juridiske krav, systemer/dataflow og transitionsomkostninger før indgreb (slide 70).

## Husk til eksamen
- Brug S-B-T som kompas, selv uden fuld EA (som i Grant Thornton-opgaven).
- Vis AS-IS, TO-BE, gap og prioriteret plan; begrund green/brown.
- Kobling: modenhedsmodeller, IT-arkitektur, change management.

## Selvtest
1. Definér EA og enterprise.
2. Nævn EA3-cubens niveauer og threads.
3. Forskellen på AS-IS og TO-BE; green- og brown-field?
4. Hvordan adskiller EA sig fra projektledelse?
5. Hvad lærer DOGE-eksemplet?
6. Hvad er formålet med et EA-program (fire formål)?
7. Hvad er fordele og udfordringer ved green-field hhv. brown-field?

## Referencer

Kursusfiler:

- 2.3.10 - Introduction to EA 2026.pdf
- Bernard - Chapter 1.pdf
- 2.3.10 - Exercise.pdf
- 2.3.11 - The Power of Knowledge.pdf (modenhedsmodeller)
- 2.3.16 - Digital transformation og løsningsarkitektur.pdf (byplan-metaforen)

Litteratur (fra slide 86–89 i 2.3.10 - Introduction to EA 2026):

- Bernard, S. A. (2012). *An Introduction to Enterprise Architecture* (3rd ed.). AuthorHouse.
- Ross, J. W., Weill, P., & Robertson, D. C. (2006). *Enterprise architecture as strategy: Creating a foundation for business execution.* Harvard Business School Press.
- Lankhorst, M. (2017). *Enterprise architecture at work: Modelling, communication and analysis* (4th ed.). Springer.
- The Open Group (2018). *TOGAF Standard, Version 9.2.* https://www.opengroup.org/togaf
- Johnson, G., Scholes, K., & Whittington, R. (2008). *Exploring corporate strategy* (8th ed.). Pearson.
- Barney, J. B., & Hesterly, W. S. (2012). *Strategic management and competitive advantage* (4th ed.). Pearson.
- Laudon, K. C., & Laudon, J. P. (2020). *Management information systems: Managing the digital firm* (16th ed.). Pearson.
- Kerzner, H. (2017). *Project management: A systems approach to planning, scheduling, and controlling* (12th ed.). Wiley.
- Kendall, K. E., & Kendall, J. E. (2019). *Systems analysis and design* (10th ed.). Pearson.
- Project Management Institute (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7th ed.). PMI.
- Avison & Fitzgerald (2006) – som citeret på slide 78.
- Bowker & Star, *Sorting Things Out* (slide 33).
- Zachman (nævnt i tags): *Kilde: 2.3.11 - The Power of Knowledge, slide 64–65 – Zachman Maturity Model; ikke selvstændigt behandlet i 2.3.10.*
