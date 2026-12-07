---
title: Intern rente (IRR) og kritisk værdi
summary: Den interne rentefod er den rente, hvor kapitalværdien er nul; den bruges til at vurdere og rangere investeringer og til at finde "kritiske værdier" for forudsætninger. Vigtig supplerende kalkule til NPV.
tags: IRR, internal rate of return, intern rentefod, lineær interpolation, kritisk værdi, RENTE, IA, målsøgning, goal seek, investeringskalkyle
sources: Forløb 2.2 - Intro til investering (Dag 1, pptx, slides om intern rente); Opg 9.24 intern rente og kritiske værdi (opgave + løsning, xlsx); opgaver med løsning.xlsx (9.6); Bang et al. (2019) kap. 9
---
## Kernen
**Intern rentefod (IRR)** er den rentesats, hvor nutidsværdien af alle pengestrømme (positive og negative) er lig med nul, dvs. kapitalværdi = 0. Er IRR ≥ kalkulationsrenten, er investeringen rentabel. IRR kan bruges til at rangere flere projekter på ensartet grundlag; er investeringssummerne ens, vælges typisk projektet med højeste IRR (slides' forbehold).

## Teorier og modeller
### Definition
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

Find r så: −I₀ + Σ NBSₜ/(1+r)ᵗ = 0.
Ikke løsbar ved en lukket formel for flere perioder – man bruger iteration (Excel) eller **lineær interpolation**.

### Excel
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

- Funktionen **IA** (engelsk IRR): marker alle celler med nettobetalingsstrømmen (år 0 til n).
- Ved en fast ydelse: `=RENTE(Nper; PMT; PV; FV; Type)` (engelsk RATE). Multiplicér med 100 for procent.

### Manuel beregning – lineær interpolation
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

1. Beregn kapitalværdi ved to renter, hvor den ene giver positiv og den anden negativ kapitalværdi.
2. Interpolér: IRR ≈ r₁ + KV₁ / (KV₁ − KV₂) · (r₂ − r₁).

Slides' eksempel (bogen): KV(13 %) = 35,77 og KV(15 %) = −25,03:
IRR ≈ 13 % + 35,77/(35,77 + 25,03) · 2 % = 13 % + 1,18 % ≈ **14,18 %**. (Slidens tekst viser "4,17 %" – tydeligt en slåfejl.) Interpolationen rammer tæt på Excels iterationsresultat.

### Kritisk værdi
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

En **kritisk værdi** er den værdi af en forudsætning (rente, ydelse, investeringssum, antal år), hvor kapitalværdien lige præcis er nul. Findes med **målsøgning** i Excel eller ved at vende formlen (se følsomhedsanalyse).

### Styrker og begrænsninger
*Kilde: Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx; Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx (slide-/arknummer ikke angivet – kilden er læst som helhed)*

+ Giver et procenttal, der er let at sammenligne med kalkulationsrenten; kræver ikke at renten er fastlagt på forhånd.
− Kan ikke alene sige noget om projektets størrelse (kroner); ens investeringssum forudsættes ved rangering; flere fortegnsskift kan give flere løsninger (generel viden).

## Begreber
- **IRR / intern rente** – rente hvor NPV = 0.
- **Kritisk værdi** – forudsætningsværdi hvor investeringen er på vippen.
- **Iteration** – prøve sig frem med gradvis forbedring (Excel).
- **PMT/ydelse, PV, Nper, FV, Type** – Excels annuitetsfunktioner; Type 0 = betaling ved periodens slutning.

## Eksempler
**Opg. 9.6 (løsningsark)**: investering −1.000.000; indtjeningsbidrag 125.000; 300.000; 375.000; 500.000; 265.000 → netto samme; **intern rente = 14,99 %** (≈ 15 %). Indtjeningsbidrag = DB i alt − markedsføring − vedligeholdelse (fx år 1: 375.000 − 200.000 − 50.000 = 125.000; DB pr. stk. = 75 − 70 = 5).

**Gruppeopgave 2 / eksempel (egen kontrol)**: strømmen fra gruppeopgave 1 giver IRR ≈ 7,4 % – lidt over 7 %, så kapitalværdien er svagt positiv (+159.608 kr.).

**Opg. 9.24** (investering 600.000, 6 år, årlig ydelse 170.000, `RENTE(6;170000;-600000;0;0)`):
| Spørgsmål | Resultat |
|---|---|
| Intern rente ved ydelse 170.000 | **17,65 %** |
| Ydelse 169.000 | 17,42 % |
| Kritisk ydelse ved 15 % kalkulationsrente (målsøgning) | ca. **158.542 kr.** pr. år |
| Kritisk investering (PV) ved ydelse 170.000 og 15 % | ca. **643.362 kr.** |
| Kritisk antal år ved 15 % (Nper) | ca. **5,39 år** |
Kritisk værdi nås, når kapitalværdien er nul, dvs. renten = 15 %.

## Husk til eksamen
- Sammenlign altid IRR med kalkulationsrenten, ikke med nul.
- Brug IRR sammen med NPV; ved ranking af projekter af forskellig størrelse er NPV mest informativ (generel viden).
- Forklar hvad kritisk værdi betyder for risiko: jo tættere på kritisk værdi, des mere sårbar er investeringen.
- Kobl til følsomhedsanalyse og målsøgning.

## Selvtest
1. Definér intern rente og angiv beslutningsreglen.
2. Hvordan finder du IRR manuelt med lineær interpolation?
3. Hvilken Excel-funktion bruges ved ujævne betalinger, og hvilken ved fast ydelse?
4. Hvad er en kritisk værdi, og hvordan findes den?
5. Beregn IRR-interpolation: KV(10 %) = 20, KV(12 %) = −10.

## Referencer
- Forløb 2.2 - Intro til investering - Kapitalmetode - Intern rentefodsmetode Dag 1 Student 2.pptx
- Opg 9.24 intern rente og kritiske værdi løsning Student.xlsx
- opgaver med løsning.xlsx
- Bang et al. (2019), kap. 9
