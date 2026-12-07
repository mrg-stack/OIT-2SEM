---
title: Brugeroplevelser, eye tracking/iMotions og kundefeedback (VoC)
summary: Hvordan man indsamler data om brugeres adfærd og oplevelser – via iMotions (blikretning), og i Satair-casen via Hotjar-mikroundersøgelser og formularer – og bruger det til at prioritere udvikling (Top Tasks).
tags: iMotions, eye tracking, webcam eye tracking, user experience, UX, brugeradfærd, Voice of the Customer, VoC, CSAT, NPS, CES, Hotjar, Top Tasks, McGovern, feedback loop, prototyping, Figma
sources: 2.2.pdf (forløbsplan, dag 1 og dag 3); 2.2.1 - Præsentation af forløb 2.2.pdf (slide 10); Forløb 2.2 case - Satair 2026E GOLIVE.pdf (side 2-6)
---
## Kernen
Forløbet kobler projektstyring og IT med brugeroplevelser: man skal forstå, hvilke data der kan indsamles om brugere, og hvordan de bruges i udvikling af digitale løsninger. I workshoppen (Tech & Story Lab, dag 3) introduceres **iMotions** til analyse af **blikretning, opmærksomhed og brugerreaktioner** på et konkret website, samt diskussion af digitale spor og privatliv. (Kildematerialet indeholder kun forløbsbeskrivelsen af workshoppen, ikke detaljerede iMotions-slides – dybden her er derfor begrænset.)

*Kilde: 2.2.pdf, side 2 (Dag 3 – Test af brugeroplevelser med iMotions); 2.2.1 - Præsentation af forløb 2.2.pdf, slide 10 (faglige hovedpunkter: Prototyping, Figma + HTML, iMotions)*

## Teorier og modeller
### Eye tracking (generelt og fra forløbsplanen)
*Kilde: 2.2.pdf, side 2 (forberedelse: "Webcam vs. Infrared Eye Tracking. How accurate is it?"); outputs: udenfor kursusmateriale – almen faglig viden. iMotions-slides er ikke i det udtrækkelige kildemateriale.*

- Måler hvor brugeren kigger, hvor længe, og i hvilken rækkefølge (opmærksomhed).
- Forberedelse: sammenligning Webcam vs. Infrared eye tracking (nøjagtighed).
- Typiske outputs (generel viden): heatmaps, gaze plots, areas of interest. Kombineres med reaktioner/interviews.

### Top Tasks (McGovern, 2018)
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 2 og side 6; McGovern (2018, s. 108)*

"It has never been more important to understand what matters most to customers": identificér kundens **top tasks** – hovedprioriteterne i beslutningsprocessen – og prioritér funktionalitet derefter. Styrker tillid, tilfredshed og loyalitet. Satair-opgaven kræver at feedback struktureres, så den kan bruges til prioritering efter Top Tasks eller tilsvarende.

### Feedback-målinger (Satair-casen)
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf; definitionerne af CSAT/NPS/CES er almen faglig viden (udenfor kursusmateriale)*

| Mål | Betydning |
|---|---|
| **CSAT** (Customer Satisfaction Score) | Tilfredshed; Satairs årlige CSIP-undersøgelse bygger på det |
| **NPS** (Net Promoter Score) | Villighed til at anbefale |
| **CES** (Customer Effort Score) | Hvor meget besvær brugeren oplevede (casen skriver "Customer Effect Score") |

### Hotjar vs. egen formular (Brown, 2025)
*Kilde: Forløb 2.2 case - Satair 2026E GOLIVE.pdf, side 3-5; Brown (2025)*

| | Hotjar Surveys | Satair Market-formular |
|---|---|---|
| Karakteristik | Høj frekvens, lav indvirkning; micro-surveys udløst af events (fx order_AOG_submitted, search_results_zero, part_not_found) | Strukturerede data til komplekse scenarier, fx integreret sporing/AOG-proces efter checkout |
| Fordel | Nem; afbryder ikke brugerflow; kan sende UserType, region, customername | Høj indvirkning; integration til Freshdesk → automatisk Service Ticket til CRS med URL, bruger-ID, tekst |
| Ulempe | Mindre dybde | Højere udviklings- og implementeringsomkostning |
Data lagres som KPI'er i Adobe Analytics (eksisterende Hotjar-integration).

## Begreber
- **VoC (Voice of the Customer)** – struktureret kundefeedback.
- **Feedback loop** – kunde → indsigt → udvikling → kunde.
- **Event-triggered survey** – spørgeskema udløst af bestemt brugerhandling.
- **Prototyping (Figma + HTML)** – hurtig visualisering og test af løsning.
- **Agil produktudvikling** – kontinuerlig iterativ videreudvikling med brugertest.

## Eksempler
Satair har ~1.000 supportanmodninger/dag og en årlig CSIP; ønsker realtime feedback. AOG-ordrer sendes typisk inden 4 timer, men kunder er alligevel utilfredse med leveringstiden – uden specifik feedback kan årsagen ikke identificeres.

## Husk til eksamen
- Argumentér for valg af feedbackmetode i forhold til kunderejse, design og omkostning (kobl til CBA).
- Nævn privacy-aspekter ved at indsamle brugerdata (kobl til Danezis & Gürses).
- Struktureret lagring af feedback (databasen) muliggør Top Tasks-prioritering.

## Selvtest
1. Hvad kan eye tracking fortælle om en brugeroplevelse?
2. Forklar CSAT, NPS og CES.
3. Hvornår vælger man Hotjar frem for en egen formular i Satair-casen?
4. Hvad er "top tasks"?
5. Hvorfor er årlig CSIP ikke nok til produktprioritering?

## Referencer
- 2.2.pdf (forløbsplan, dag 1 og dag 3).
- 2.2.1 - Præsentation af forløb 2.2.pdf, slide 9-10.
- Forløb 2.2 case - Satair 2026E GOLIVE.pdf (inkl. Brown, 2025).
- McGovern, G. (2018). Top tasks (citeret i Satair-casen).
- Danezis & Gürses (2010): se siden 07-data-privacy.
