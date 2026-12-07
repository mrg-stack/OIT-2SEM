---
title: Risikostyring og kvalitetssikring i projekter
summary: Risikostyring er en proaktiv proces med identifikation, vurdering og håndtering af usikre hændelser, der kan påvirke tid, scope, omkostning og kvalitet. Indeholder risk register, sandsynlighed × konsekvens, responsstrategier, contingency og change control.
tags: risk management, risk register, risikovurdering, probability impact matrix, risk value, FMEA, contingency plan, change control, scope creep, iron triangle, moral hazard, risk response
sources: 2.2.5 - Risk Management (pdf, slides); Heagney & Nelson (2022) kap. 6 som forberedelse (jf. plan); Larson & Gray fig. 7.1/7.6 som refereret i slides
---
## Kernen
**Risiko** (slides): usikre hændelser, som planlægning ikke kan fjerne; sandsynligheden for at projektet ikke bliver som planlagt; kombinationen af sandsynlighed og konsekvens; effekt af usikkerhed på mål (kan være positiv, negativ eller afvigelse). **Risikostyring** er et proaktivt forsøg på at genkende og håndtere interne hændelser og eksterne trusler, der påvirker projektets succes. Det er ikke kun reaktivt – det skal indgå i planlægningen. Fire spørgsmål: Hvad kan gå galt? Hvad kan gøres før? Hvordan minimeres konsekvensen? Hvad gør vi hvis det sker (contingency)?

**Risiko over tid** (risk event graph, Larson & Gray): sandsynligheden er højest i starten og falder, efterhånden som projektet gennemføres og viden vokser – men hændelser sent i projektet er meget dyre, fordi det er svært at skifte kurs.

Fordele: proaktiv fremfor reaktiv; færre overraskelser; udnytter "positive risici" (muligheder); bedre kontrol; større chance for at holde budget og tid.

## Teorier og modeller
### Risk management process ("the wheel of risk")
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

1. **Risk identification** – brainstorm, problem-identifikation, risk profiling (makro først, så specifikke hændelser); tjeklister; analyse af systemer/processer og sårbarheder; spørg andre og tidligere projekter.
2. **Risk assessment** – scenarieanalyse (sandsynlighed og konsekvens), risk assessment matrix, **FMEA**, sandsynlighedsanalyse (beslutningstræer, NPV, PERT), semikvantitativ scenarieanalyse.
3. **Risk response development** – se strategier.
4. **Risk response control** – udfør strategi, overvåg triggere, igangsæt contingency, hold øje med nye risici; gentag.

### Prioritering – fire elementer i risk management plan
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

1. **Risk register** (liste over identificerede risikohændelser).
2. **Skalaer** til scoring (defineret i planen).
3. **Probability matrix.**
4. **Impact matrix** (flere dimensioner – tid, scope, omkostning, kvalitet; vurderes uden bias). Impact placeres i **jerntrekanten** (Time–Scope–Cost, evt. Quality). Skemaet kan udvides med "detection difficulty" og projektfase.

### Risikoværdi (kvantificering)
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

**Risk value = sandsynlighed × omkostning ved hændelsen.**
Eksempel: 80 % chance for kraftig huslejestigning, ekstra udgift 500.000 → 0,80 × 500.000 = **400.000**.

### Responsstrategier (negative risici)
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

| Strategi | Betydning |
|---|---|
| Avoid | Ændre planen for at fjerne risikoen |
| Mitigate | Reducere sandsynlighed og/eller konsekvens |
| Transfer | Betale præmie/forsikring, overføre til andre (fx BOOT-bestemmelser) |
| Accept | Bevidst acceptere |
Vælg omkostningseffektivt: sjældent fornuftigt at bruge mere på at fjerne en risiko end hændelsen koster – men vær varsom ved etik/sikkerhed.

### Muligheder (positive risici)
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

Exploit (sikre den sker), Share (overdrage ejerskab til den bedst egnede), Enhance (øge sandsynlighed/effekt), Accept (udnyt hvis den opstår).

### Contingency og reserver
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

- **Contingency plan** = alternativ plan hvis en forudset hændelse indtræffer; uden plan er respons langsom og beslutninger under pres dyre.
- **Contingency funds** (kendte og ukendte risici), **budget reserves** (knyttet til arbejdspakker), **management reserves** (store, uforudsete risici, fx scope-ændring), **time buffers**.
- Typer: tekniske, tids-, omkostnings- og finansieringsrisici (fx bagudløbende backup, slack, prisbeskyttelse, ændret finansiering).

### Moral hazard
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

Relevant ved lytte til interessenter, hyre konsulenter, vælge forsikring: bliver vi vildledt af parter med informationsfordel? Kan risikoen reduceres via organisering/kontraktformulering?

### Change control system
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

Formel proces til at håndtere alle ændringer: identificér → list effekt på tid/budget → review/godkend → forhandl konflikter → tildel ansvar → justér masterplan/budget → kommunikér → spor. Formål: forhindre **scope creep**, dokumentere ændringer, bevare WBS' integritet, spore reserver. Fordele (slides): uvæsentlige ændringer afskrækkes, omkostninger logges, ansvar afklares, effekt synlig for alle.

### Styrker og begrænsninger
*Kilde: 2.2.5 - Risk Management.pdf; Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides (slide-/arknummer ikke angivet – kilden er læst som helhed)*

+ Struktureret og dialogbaseret. − Subjektive scoringer; kan give falsk tryghed; skal opdateres løbende ("ongoing process").

## Begreber
- **Risk event / trigger / contingency** – hændelse / signal / alternativ plan.
- **Risk register** – dokumenteret liste med score og ansvar.
- **Jerntrekanten** – tid, scope, omkostning (+kvalitet).
- **Scope creep** – ukontrolleret udvidelse af omfang.
- **FMEA** – analyse af fejlmåder og effekter.

## Eksempler
- Slides' øvelse: risikoplan for et atomkraftværk på Bornholm: lav risk register → scorer → respons.
- Eksempel fra slides på manglende system-data: SAS-fly endte i Bologna i stedet for Firenze (rute ikke i systemet).
- Risiko på IT-projekt (Satair): afhængighed af mange teams (Market frontend/backend, Adobe, Freshdesk, CRS) inden for ét program increment.

## Husk til eksamen
- Lav risikoregister med sandsynlighed, konsekvens, score, strategi og ejer.
- Skeln avoid/mitigate/transfer/accept og begrund valget økonomisk.
- Kobl til følsomhedsanalyse (økonomisk risiko), change control og kvalitetssikring (test/QA-ressourcer i Satair).
- Typisk fejl: kun at nævne risici uden respons; ignorere positive risici.

## Selvtest
1. Definér risiko og risikostyring.
2. Hvilke fire trin har risikostyringsprocessen?
3. Hvad er risk value? Regn: 30 % sandsynlighed, tab 200.000.
4. Forklar avoid, mitigate, transfer, accept.
5. Hvad er forskellen på budget reserves og management reserves?
6. Hvorfor falder risikoen over tid, men koster sene hændelser mere?
7. Hvad er formålet med change control?

## Referencer
- 2.2.5 - Risk Management.pdf
- Heagney & Nelson (2022), kap. 6, og Larson & Gray (fig. 7.1/7.6) som citeret i slides
