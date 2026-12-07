---
title: Satair-casen – tilgang og relevante modeller
summary: Forløb 2.2's afsluttende case om kvalitetsforbedring af Satair Markets håndtering af kundefeedback, og hvordan CBA, følsomhedsanalyse, risiko, Lean, Kraljic, Top Tasks og webprototype bindes sammen.
tags: Satair, case, kundefeedback, Hotjar, Freshdesk, CBA, sensitivity analysis, 7 wastes, VoC, Top Tasks, prototype, AOG, CSIP, CRS, rapportstruktur
sources: Forløb 2.2 case - Satair 2026E GOLIVE.pdf; Overordnede temaer.pdf; 100 feedback points.pdf; McGovern (2018); Lucidchart (n.a.); 2.2.1 - consultant presentation.pdf
---
## Kernen
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 2-5*

Projektet: **"Kvalitetsforbedring af Satair Markets håndtering af kundefeedback"** (side 1). Satair er opkøbt af Airbus i 2011, har hovedkontor i København og er specialiseret i eftermarkedsløsninger; via den digitale platform **Satair Market** distribueres reservedele og ydelser til flyselskaber, leasingfirmaer og vedligeholdelsesudbydere: originale OEM-dele, Airbus-proprietære dele, værktøjer, forbrugsmaterialer, brugbare servicedele (**USM**) og overskudsdele fra tredjepart (side 2). Satair vandt fire guldpriser ved Danish Digital Awards 2023 (side 2).

**Problem** (side 3-4, Brown 2025): den årlige kundetilfredshedsundersøgelse **CSIP** er CSAT-baseret, værdifuld for en samlet vurdering, men identificerer ikke specifikke problemer i de digitale tilbud – "kompleksitet, lang behandlingstid og selektiv distribution, ofte til højtstående direktører, som typisk ikke er e-handelsbrugere". Silo-opdelte forretningsaktiviteter og manglende realtidsfeedback gør prioritering af nye funktioner svær (side 3).

**AOG-eksempel** (side 4): AOG-ordrer (Aircraft On Ground) har højeste prioritet; dele afsendes typisk inden **4 timer**, 24/7/365, men kunderne er alligevel utilfredse med oplevet leveringstid, og feedbacken er for uspecifik til at finde årsagerne.

**Scope** (side 5): en ny feedbackproces, der **supplerer – ikke erstatter** – CSIP, med særligt fokus på at styrke feedback-loopet til **Customer Resolution Services (CRS)**.

## Teorier og modeller – sådan angribes casen
### Opgavens delkrav og modeller
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 4-6, 9-10; sammenkædningen med kursusmodeller (Kraljic, bullwhip) er forslag*

| Delopgave | Model/krav (case) |
|---|---|
| Vælg løsning | Redegør for anbefaling af **Hotjar Surveys** eller **Satair Market-formular**; implementering uden at skade kunderejsen/designæstetik (side 5) |
| Business case | **CBA** med Lucidchart (n.a.) "six-step model"; data i bilag A og B (side 5); NPV/payback og følsomhedsanalyse (2 %, 5 %, 15 % reduktion i ticket-tid; side 10) – se emnesiderne 01-05 |
| Supply chain | Kategorisér 100 feedbackpunkter efter Lean's **7 spildtyper** med generativ AI; dokumentér og evaluér AI-processen kritisk; diskutér forbedringer, der kan reducere tickets (side 6) |
| Datahåndtering og arkitektur | Fungerende prototype: HTML-site + feedbackløsning (VoC-data) + README.txt; data struktureres og gemmes til prioritering efter **McGoverns (2018) Top Tasks** (side 6) |
| Risici (forslag) | Risikoregister, sandsynlighed × konsekvens – se emnesiden 06-risikostyring |
| Rapport | Konsulentstruktur/omvendt trekant (side 8; se emnesiden 09-konsulentpraesentation) |
| Forslag, supply chain-kobling | Kraljic (emnesiden 11), bullwhip og ledetid (emnesiden 10) |

### Hotjar vs. egen formular (Brown 2025)
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 4-5*

- **Hotjar surveys**: høj frekvens, lav indvirkning; registrerer øjeblikkelig stemning via fx CES ("Customer Effect Score" i casen) eller NPS uden at afbryde brugerflowet; begivenhedsudløste mikroundersøgelser baseret på brugerdefinerede events (fx `order_AOG_submitted`, `search_results_zero`, `part_not_found`); kan indsamle brugerdata (UserType, region, customername) så det kan bruges i CSIP.
- **Satair Market-formularer**: fokus på udvalgte interaktioner og strukturerede data i komplekse scenarier (fx ny integreret sporingsfunktion, AOG-proces efter checkout); høj indvirkning pga. integrationspotentiale; kan integreres til **Freshdesk**, som opretter en Service Ticket, sender til CRS med kontekst (URL, bruger-ID, feedbacktekst). Freshdesk bruges allerede ved e-mails til CRS, men mangler kontekstoplysninger.
- KPI'er lagres i **Adobe Analytics** med eksisterende Hotjar-integration. Ledelsen vil vurdere, om integrations- og automatiseringsgevinster ved formularen kan opveje de ekstra udviklingsomkostninger.

### Bilag A: CBA-data
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 9-10 (Brown 2025)*

- Ca. **1.000 tickets/dag**; antaget **45 min.** gennemsnit pr. ticket; scenarie: 5 % forbedring → 1.000 × 5 % × 365 × 45 min. = X minutter sparet (side 9). Følsomhed: **2 %, 5 %, 15 %** reduktion (side 10); tid sparet kan absorberes af ekstra AOG-support (kvalitet frem for ren besparelse).
- Investeringsressourcer (side 9): 1 FTE CRS (2 ugers kapacitet over 6 mdr.), 2 FTE backend-udviklere (4 ugers kapacitet over 6 uger), 1 FTE frontend (4 uger over 6 uger), 1 FTE Adobe Analytics-udvikler (2 uger over 8 uger), 1 FTE Freshdesk-udvikler, samt 1 FTE til IT-test, projektledelse og QA.
- **Lønninger er ikke oplyst**: grupperne skal selv opstille og begrunde realistiske omkostningsantagelser (side 9).
- Passer i ét **program increment** (SAFe; Satairs version bygger på Spotify), 4 måneders planlægning (side 9).
- Bilag B ("Udfordringer med kundefeedback og operationel efficiens", Brown 2026, side 10) er en figur uden tekstudtræk.

### Overordnede temaer (10)
*Kilde: Overordnede temaer.pdf, side 1*

1. Lange leveringstider og manglende reservedele (ofte >3 mdr.; A380, A350, A330, A220); 2. Problemer i forsyningskæden; 3. Utilstrækkelig støtte ved AOG; 4. Manglende lokal lagerbeholdning (Nordamerika, Asien); 5. Manglende kommunikation og gennemsigtighed; 6. Utilfredshed med performance/SLA; 7. Logistik- og transportproblemer; 8. Prisforhøjelser og manglende fleksibilitet; 9. Langsomme reparationsprocesser; 10. Ønske om bedre Airbus-kanalsamarbejde.

### 100 feedback points
*Kilde: 100 feedback points.pdf, side 1-5 ("Top 100 feedback points", engelsksprogede kundeudsagn)*

Nummereret liste af kundeudsagn (fx nr. 1: dele til A380 er meget svære at få fat i; nr. 12: lange forsendelsestider forlænger aircraft out-of-service-perioder). Bruges som evidens til Lean-klassificering og gruppering efter de ti temaer.

### Format og rapportstruktur
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 7-8*

Skriftlig gruppeopgave (anbefalet 3-5 deltagere), uploades i WISEflow senest **tirsdag 20. oktober 2026 kl. 10.00**; max **10 sider** inkl. forside, indholdsfortegnelse og litteraturliste, **ikke** bilag; bilag er kun reference (indgår som udgangspunkt ikke i bedømmelsen); omfattende beregninger (fuld CBA) i bilag, men væsentlige resultater skal præsenteres i analysen. Vægter **30 %** af semesterkarakteren. Foreslået struktur (side 8): titelside (1 s.), indholdsfortegnelse (1 s.), 1. Introduktion (omvendt trekant, ca. 1 s.), 2. Metode (ca. 1 s.), 3. Analyse (ca. 3 s.), 4. Diskussion – validering med empiri (ca. 1 s.), 5. Konklusion (ca. 1 s.), litteraturliste (ca. 1 s.), bilag. Præsentation **23. oktober 2026**: 30 min. = 7 min. præsentation + 8 min. feedback + 15 min. til rapporten; bedømmelsen baseres kun på det skriftlige.

## Begreber
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 2-5, 9; VoC-definition er udenfor kursusmateriale – almen faglig viden*

- **AOG** – Aircraft On Ground; **OEM/USM** – originale/brugte servicedele; **CRS** – Customer Resolution Services; **CSIP/CSAT** – årlig kundetilfredshedsundersøgelse; **PI** – program increment (SAFe); **VoC** – Voice of the Customer; **Top Tasks** – kundens hovedprioriteter (McGovern 2018, side 3).

## Eksempler
*Kilde: forslag – mapping fra 100 feedback points til Lean/Kraljic er ikke fra casen; casens eget eksempel er AOG (side 4)*

Feedback "lang ventetid" → muda: *ventetid*; "forkert del leveret" → *defekt*; "lokalt lager mangler" → Kraljic/lagerstrategi og bullwhip. Hotjar-trigger: `part_not_found` (casen side 4).

## Husk til eksamen
- Vis rød tråd: problem → evidens (100 punkter, temaer) → analyse (Lean, CBA, risiko) → anbefaling (jf. emnesiden 09).
- Dokumentér antagelser (løn, tid/ticket) og lav følsomhedsanalyse (side 9-10).
- Vær kritisk over for AI-klassificering (validering, bias, hallucination; casen side 6 kræver kritisk evaluering).

## Selvtest
1. Hvorfor er CSIP utilstrækkelig? (side 3)
2. Sammenlign Hotjar og egen formular. (side 4-5)
3. Hvordan laves følsomhedsanalyse i casen? (side 9-10)
4. Hvilke Lean-spild matcher "lang leveringstid"?
5. Hvilke teorier bruger du til at gå fra feedback til anbefaling?
6. Hvilke formelle krav gælder til rapporten (sider, frist, struktur)? (side 7-8)

## Referencer
**Kursusfiler**

- Forløb 2.2 case - Satair 2026E GOLIVE.pdf
- Overordnede temaer.pdf
- 100 feedback points.pdf
- 2.2.1 - consultant presentation.pdf (rapportstruktur)

**Litteratur (nævnt i casen; fulde referencer er ikke angivet i den udtrukne tekst)**

- McGovern, G. (2018). Top Tasks (citat s. 108) – jf. casen side 1, 3, 6.
- Lucidchart (n.a.). How to conduct a cost-benefit analysis ("six-step model").
- Brown, M. (2025). Interview/oplæg, Agile Delivery Manager, Satair (som citeret i casen).
- McKinsey & Company (2025), HubSpot (2025), DHL (2025), Merkle (2023), SAP (2024), Satair (2025) – som citeret i casen.
