---
title: Følsomhedsanalyse og målsøgning i Excel
summary: Følsomhedsanalyse undersøger, hvordan investeringens kapitalværdi ændrer sig, når centrale forudsætninger ændres, og målsøgning (Goal Seek) finder den kritiske værdi, hvor investeringen går fra rentabel til urentabel.
tags: følsomhedsanalyse, sensitivity analysis, målsøgning, goal seek, kritisk værdi, risiko, scenarier, NPV, break-even
sources: Cost-Benefit Analyse (pptx, slides 31-37 og version (1) med følsomhedsslides); Opg 9.24 intern rente og kritiske værdi (opgave + løsning); Forløb 2.2 plan (dag 6); Satair case bilag A (2 %, 5 %, 15 %)
---
## Kernen
Investeringskalkuler bygger på skøn. **Følsomhedsanalyse** (sensitivity analysis) ændrer én forudsætning ad gangen – fx investeringssum, salg/omsætning, kalkulationsrente, levetid – og ser, hvor meget kapitalværdien (eller IRR) rykker sig. **Målsøgning** i Excel (Data → Hvad-nu-hvis-analyse → Målsøgning) finder den værdi, som en input-celle skal have, for at en resultatcelle (kapitalværdi) bliver et bestemt tal, typisk **0**. Denne værdi er den **kritiske værdi**.

## Teorier og modeller
### Fremgangsmåde
*Kilde: Cost-Benefit Analyse.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

1. Byg en model, hvor alle input (rente, salg, investering, levetid) står i separate celler, og kapitalværdien er en formel.
2. Ændr ét input (fx −5 % salg, +100.000 kr. investering, 2/5/15 % reduktion i tickettid).
3. Aflæs ændring i kapitalværdi; vurdér om investeringen stadig er rentabel.
4. Brug målsøgning til at finde præcis, hvor langt forudsætningen kan ændres, før KV = 0.
5. Rapportér i tabel/scenarier (best/worst/most likely).

### Eksempler fra slides (bogens eksempel 11, s. 308-311)
*Kilde: Cost-Benefit Analyse.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

- Stiger investeringssummen med 100.000 kr., bliver kapitalværdien **negativ** – investeringen er ikke længere lønsom.
- Reduceres salget med 5 %, bliver kapitalværdien **negativ**.
Det viser, at et positivt udgangspunkt kan have lille sikkerhedsmargin.

### Målsøgning – Opg. 9.24 (investering 600.000, 6 år, ydelse 170.000)
*Kilde: Cost-Benefit Analyse.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

| Hvad søges | Resultat | Ide |
|---|---|---|
| IRR (RENTE) | 17,65 % | grundcase |
| Ydelse hvor IRR = 15 % | ca. 158.542 | ydelsen må falde fra 170.000 til dette før NPV = 0 |
| PV (maks. investering) | ca. 643.362 | investeringen må stige fra 600.000 til dette |
| Nper hvor IRR = 15 % | ca. 5,39 år | levetiden må falde til dette |
Målsøgning-parametre: "Angiv celle" = rente-celle (formel `=RENTE(...)`), "Til værdi" = 0,15, "Ved at ændre celle" = den forudsætning, der varieres (ydelse/PV/Nper). Kritisk værdi nås, når kapitalværdien er NUL (slides).

### Styrker og begrænsninger
*Kilde: Cost-Benefit Analyse.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

+ Gør risiko konkret og synliggør hvilke forudsætninger der betyder mest; understøtter dialog med interessenter.
− Ændrer kun ét tal ad gangen (ignorerer samspil); siger ikke noget om sandsynligheden for ændringerne.

## Begreber
- **Følsomhedsanalyse** – test af forudsætningers betydning for resultatet.
- **Målsøgning / Goal Seek** – Excel-værktøj, der baglæns finder input for et ønsket output.
- **Kritisk værdi** – break-even-værdi af en forudsætning (KV = 0).
- **Sikkerhedsmargin** – afstand fra grundcase til kritisk værdi.
- **Scenarie** – samlet sæt ændrede forudsætninger.

## Eksempler
**Satair bilag A:** Brown foreslår at vurdere 2 %, 5 % og 15 % reduktion i ticketbehandlingstid (1.000 tickets/dag · 365 dage · 45 min). Det er en følsomhedsanalyse på benefit-siden: hvilket procenttal kræves for at ROI/NPV bliver positiv mod udviklingsomkostningen?

**Jysk-opgaven:** Hæv CAPEX eller sænk indbetalingerne og se, hvornår kapitalværdien (grundcase ca. +246.000 kr. ved 12 %) bliver 0.

## Husk til eksamen
- Vis mindst to forudsætninger, ændringsstørrelse og effekten på KV i en tabel.
- Angiv kritiske værdier og tolk dem ("investeringen tåler højst X % lavere salg").
- Kobl til risikostyring (usikkerheder → scenarier) og CBA trin 6.
- Typisk fejl: kun at ændre ét tal uden at tolke; glemme at målsøgning kræver at resultatcellen er en formel.

## Selvtest
1. Hvad er forskellen på følsomhedsanalyse og målsøgning?
2. Hvilke tre felter udfyldes i Excel-målsøgning?
3. Hvad betyder det, at kritisk værdi nås når kapitalværdi = 0?
4. Giv eksempler på forudsætninger man typisk tester i en CBA.
5. Nævn en begrænsning ved følsomhedsanalyse.

## Referencer
- Cost-Benefit Analyse.pptx
- Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx
- Forløb 2.2 case - Satair 2026E GOLIVE.pdf (bilag A)
