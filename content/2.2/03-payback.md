---
title: Payback-metoden (statisk og dynamisk tilbagebetalingstid)
summary: Payback måler, hvor lang tid det tager at tjene investeringssummen hjem, og supplerer NPV/IRR med et likviditetsperspektiv. Den dynamiske variant tager højde for renter via nutidsværdier.
tags: payback, pay-back, tilbagebetalingstid, statisk, dynamisk, NPER, likviditet, akkumuleret kapitalværdi, investeringsrestbeløb
sources: Forløb 2.2 - Intro til investering (Dag 1, pptx, payback-slides); Payback - opgave 1 - Excel ark; Løsning Fix af Cost-benefit analyse - student.xlsx; opgaver - Student.xlsx (9.17); Cost-Benefit Analyse (pptx, slide 33)
---
## Kernen
**Pay-back-metoden** (tilbagebetalingsmetoden) vurderer en investerings likviditetsforløb ved at beregne, hvor lang tid der går, før investeringen er betalt tilbage via projektets nettoindbetalinger. Jo kortere tid, desto bedre likviditetsmæssigt. Slides understreger: skal **altid bruges som supplement** til de mere omfattende kalkuler (NPV, IRR).

## Teorier og modeller
### Statisk payback
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Payback - opgave 1 - Excel ark v.2 - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

Ignorerer renter og kan være misvisende, fordi fremtidige beløb har mindre købekraft.
- Gradvis opbygning af **investeringsrestbeløb**: rest_n = rest_(n−1) + nettobetaling_n.
- Slides' eksempel: investering 750; nettobetalinger 150, 150, 225, 225: rest −750 → −600 → −450 → −225 → **0 i år 4**.
- Ved fast annuitet: payback = investering / årlig nettobetaling = 750/150 = **5 år**.

### Dynamisk payback
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Payback - opgave 1 - Excel ark v.2 - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

Tager hensyn til renter ved at bruge **nutidsværdien** af nettoindbetalingerne: NV = FV · 1/(1+r)ⁿ. Man opbygger den **akkumulerede kapitalværdi** (nutidsværdier) og ser, hvornår den bliver ≥ 0.
- Ved faste nettobetalinger kan antal år beregnes i Excel med **NPER** (tager højde for rentes rente). Slides' eksempel (Coral, bogens fig. 9.16): **5,198 år** → 5 år + 0,198·12 = 2,376 mdr. → 2 måneder + 0,376·30 ≈ 11 dage (+ timer). "Vi arbejder med hele måneder."

### Eksakt tilbagebetalingstidspunkt (Jysk-opgaven)
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Payback - opgave 1 - Excel ark v.2 - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

1. Find året, hvor akkumuleret kapitalværdi skifter fortegn.
2. Tag gælden ved årets start (restbeløb fra året før).
3. Fordel det pågældende års nutidsværdi af nettoindbetaling jævnt (÷12 pr. måned, evt. ÷dage pr. dag).
4. Træk måned for måned (og dag for dag) fra, til gælden er nul.

### Styrker og begrænsninger
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Payback - opgave 1 - Excel ark v.2 - Students.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

+ Enkel, intuitiv, fokus på likviditet og risiko (kort horisont = mindre usikkerhed).
− Statisk: ingen tidsværdi. Begge: ignorerer betalinger efter tilbagebetalingstidspunktet, så en kort payback siger ikke noget om samlet lønsomhed.

## Begreber
- **Statisk payback** – uden rente.
- **Dynamisk payback** – på nutidsværdier.
- **Akkumuleret kapitalværdi** – løbende sum af diskonterede nettobetalinger inkl. år 0.
- **NPER** – Excel-funktion for antal perioder (kræver fast ydelse).
- **Investeringsrestbeløb / "gæld"** – hvad der endnu mangler at blive tilbagebetalt.

## Eksempler
**Opg. 9.17 (egen gennemregning, 15 %)** – år 0..6: −800; 240; 240; 240; 160; 160; 160.
- Statisk: akkumuleret −800, −560, −320, −80, **+80** (år 4) → payback mellem år 3 og 4 (≈ 3,5 år).
- Dynamisk (nutidsværdier): −800; 208,7; 181,5; 157,8; 91,5; 79,5; 69,2. Akkumuleret: −591; −410; −252; −161; −81; **−12** efter år 6 → ikke tilbagebetalt inden for levetiden, kapitalværdi ≈ −11,8. Et godt eksempel på at statisk og dynamisk payback kan give forskellig konklusion.

**Jysk Møbelproduktion (CBA-opgave, 12 %, egen gennemregning)** – CAPEX 1.950.000 + 50.000 + 500.000 = 2.500.000; indbetalinger 950.000; 950.000; 1.000.000; 1.200.000; 800.000; OPEX 250.000/år; scrap 200.000 i år 5. Netto: 700.000; 700.000; 750.000; 950.000; 750.000. Akkumuleret kapitalværdi: −2.500.000; −1.875.000; −1.316.964; −783.129; −179.387; **+246.183**. Tilbagebetaling i år 5: 179.387 / (425.570/12) ≈ 5,06 måneder, dvs. kort inde i juni år 5.

## Husk til eksamen
- Angiv altid, om payback er statisk eller dynamisk; dynamisk er mest retvisende.
- Brug payback til at kommentere likviditet og risiko, ikke som eneste kriterium.
- Skriv beregningsmetoden for måneder/dage hvis eksakt tidspunkt kræves (rest ÷ månedlig nettobetaling).
- Kobl til CBA trin 6 ("hvor hurtigt er investeringen finansieret").

## Selvtest
1. Forskellen på statisk og dynamisk payback?
2. Hvorfor bør payback kun være et supplement?
3. Hvad bruges NPER til i Excel, og hvilken forudsætning kræver den?
4. Statisk payback for investering 600 og årlig nettobetaling 150?
5. Beskriv trinene til at finde tilbagebetalingsdatoen på dagen.

## Referencer
- Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx
- Payback - opgave 1 - Excel ark v.2 - Students.xlsx
- Cost-Benefit Analyse.pptx
