---
title: Investeringskalkuler og kapitalværdimetoden (NPV)
summary: Grundbegreber i investeringsteori og kapitalværdimetoden, hvor fremtidige nettoindbetalinger tilbagediskonteres til nutidsværdi og sammenlignes med investeringssummen. Er kernen i at vurdere, om en IT-investering er rentabel.
tags: investering, kapitalværdi, NPV, net present value, nutidsværdi, kalkulationsrente, diskonteringsrente, realrente, risikotillæg, nettobetalinger, scrapværdi, annuitetsmetoden, CAPEX, OPEX
sources: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode (Dag 1, pptx); manual beregning - nutidsværdi; opgaver med løsning.xlsx (9.2, 9.4, 9.10); opgaver - Student.xlsx; Bang et al. (2019) kap. 9 som refereret i slides
---
## Kernen
En **investering** er (Investopedia, via slides) et aktiv eller en genstand, der erhverves for at generere indkomst eller opnå værdistigning. Fordi penge i dag er mere værd end samme beløb i fremtiden (man kan forrente dem), skal alle betalinger omregnes til **nutidsværdi (NV/PV)**, før man kan sammenligne dem. **Kapitalværdimetoden** summerer nutidsværdien af alle fremtidige nettoindbetalinger og trækker investeringssummen fra. Er resultatet (kapitalværdi = NPV) positivt, er investeringen rentabel.

Investeringstyper i slides: udskiftnings-, ekspansions-, rationaliserings-, tvangs- (lovkrav) og velfærdsinvestering.

## Teorier og modeller
### Tre investeringskalkyler (Bang et al., 2019, kap. 9)
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; manual beregning - nutidsværdi - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

| Metode | Princip | Beslutningsregel |
|---|---|---|
| Kapitalmetoden (NPV) | Nutidsværdi af nettoindbetalinger − investeringssum | Kapitalværdi > 0 = rentabel |
| Intern rentefod (IRR) | Den rente hvor kapitalværdi = 0 | IRR ≥ kalkulationsrente = rentabel |
| Annuitetsmetoden | Fordeler nettoindbetalingerne jævnt som årlig annuitet | Positiv annuitet = rentabel |

Payback ses som supplement (se eget emne).

### Nutidsværdi (tidsværdi af penge)
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; manual beregning - nutidsværdi - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

- **NV = FV · 1/(1+r)ⁿ** = FV · (1+r)⁻ⁿ
- FV = fremtidsværdi (beløbet i år n), r = kalkulationsrente, n = antal perioder/år.
- Konvention: **nettoindbetalinger placeres ved årets slutning** (år 0 = i dag, ikke diskonteret). Husk dette i Excel.

### Kapitalværdi
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; manual beregning - nutidsværdi - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

Kapitalværdi = Σ [Nettobetaling_t / (1+r)ᵗ], t = 0..n, hvor år 0 indeholder investeringssummen (negativ). Scrapværdi lægges til nettobetalingen i sidste år.

### Fastlæggelse af kalkulationsrenten (synonymer: diskonteringsrente/-rate)
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; manual beregning - nutidsværdi - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

- **Realrente**: højeste af låne-, markeds- eller alternativrente minus inflation.
- Kalkulationsrente = realrente + **risikotillæg** (afhænger af investeringstypen).
- Slides' eksempel (2026): udlånsrente 3,5–4,0 % og inflation 1,7–1,8 % giver ca. 4,6–4,7 % + risikotillæg (tallene er slidens egne).

### Hvad indgår i beregningen?
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; manual beregning - nutidsværdi - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

- **Investeringssum**: alle udgifter til aktivet er klar til brug (købspris, fragt, installation, uddannelse). Langfristet kredit medregnes først, når betaling sker.
- **Irreversible omkostninger** (allerede afholdte, fx udvikling/markedsføring) indgår ikke. **Bogført værdi** af gammel maskine er irrelevant; byttepris = købspris ny − salgspris gammel.
- **Levetid**: teknisk (fysisk brugbar) vs. **økonomisk** (så længe det kan betale sig) – ofte kortere.
- **Scrapværdi**: salgs-/bytteværdi ved afslutning; demonteringsudgifter kan gøre den negativ.
- **Nettobetaling** = merindtjening: ekspansion = merindtægter − meromkostninger; rationalisering = omkostninger gammelt anlæg − omkostninger nyt anlæg. Baseres på ændringer, ikke likviditet.

### Styrker og begrænsninger
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; manual beregning - nutidsværdi - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

+ Tager højde for tidsværdi og hele levetiden; giver absolut kroneværdi.
− Afhænger af skøn over nettobetalinger og kalkulationsrente; følsom over for forudsætninger (se følsomhedsanalyse).

## Begreber
- **Kapitalværdi / NPV** – nutidsværdi af nettobetalinger minus investeringssum.
- **Kalkulationsrente** – krav til forrentning; realrente + risikotillæg.
- **Nutidsværdi** – fremtidigt beløb omregnet til værdi i dag.
- **Scrapværdi** – restværdi ved levetidens udløb.
- **Nettobetalingsstrøm** – årlig merindtjening.
- **CAPEX/OPEX** – investeringsudgift hhv. drifts- og vedligeholdelsesudgift (Jysk-casen).
- **Kapitaltjeneste/annuitet** – fast årligt beløb svarende til kapitalværdien (Excel: YDELSE/PMT).

## Eksempler
**Gruppeopgave 1 (slides, 7 %)** – årligt resultat år 0–10: −5.000.000; −500.000; 0; 100.000; 100.000; 100.000; 300.000; 1.500.000; 2.500.000; 2.500.000; 2.850.000. Diskonteret (7 %): −5.000.000; −467.290; 0; 81.630; 76.290; 71.299; 199.903; 934.125; 1.455.023; 1.359.834; 1.448.795. Sum (egen beregning) ≈ **+159.608 kr.** → rentabel. Excel: `=x*(1+r)^-n`.

**Opg. 9.2 (løsningsark)** – investering −1.250.000 i år 0; nettobetalinger 25.000; 150.000; 465.000; 500.000; 600.000; 275.000 (år 6 inkl. scrap 50.000). Summen af kapitalværdier i arket = **20.417 kr.** (svarer til kalkulationsrente 12 %, egen kontrol). Markedsføringsbidrag = dækningsbidrag − reklameomkostninger; DB = omsætning − variable omkostninger.

**Opg. 9.4** – investering −500.000; netto-besparelser 117.000; 181.000; 149.000; 117.000; 85.000 (+ scrap 50.000 år 5). Kapitalværdi = **31.633 kr.** (10 %, egen kontrol).

## Husk til eksamen
- Placer altid betalinger ved årets slutning; år 0 diskonteres ikke.
- Skriv kalkulationsrenten og argumentér for den (inflation + risiko).
- Glem ikke scrapværdi i sidste år, og medtag ikke irrelevante/irreversible omkostninger.
- Kobl til CBA (6-trinsmodel), følsomhedsanalyse og payback; Satair-casen kræver CBA af to alternativer.
- Typisk fejl: bruge nominelle beløb med realrente (eller omvendt); blande likviditet og merindtjening.

## Selvtest
1. Forklar hvorfor 100.000 kr. om 3 år er mindre værd end 100.000 kr. i dag, og angiv formlen.
2. Hvad er forskellen på teknisk og økonomisk levetid?
3. Hvordan beregnes nettobetalingen ved en rationaliseringsinvestering?
4. Hvilke omkostninger indgår ikke i investeringssummen?
5. Hvad er kalkulationsrenten sammensat af?
6. Beregn kapitalværdien: investering 100.000, nettobetaling 60.000 pr. år i 2 år, r = 10 %.

## Referencer
- Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx
- manual beregning - nutidsværdi - Students.xlsx
- opgaver med løsning.xlsx
- Bang et al. (2019), kap. 9, som citeret i slides
