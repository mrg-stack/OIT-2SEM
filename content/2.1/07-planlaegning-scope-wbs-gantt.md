---
title: Planlægning – scope, WBS, milestones, Gantt og trekantsmodellen
summary: Hvordan et projekts scope defineres og brydes ned (WBS), følges op med milepæle og Gantt-diagram og balanceres mellem tid, cost og scope. Inkl. scope creep og lærdom fra Rejsekortet og Montreal-OL.
tags: scope, project scope checklist, statement of work, WBS, work breakdown structure, Gantt, milestone, iron triangle, triple constraint, scope creep, gold plating, acceptance criteria, Rejsekort
sources: 2.1.6 - Defining and Planning Projects.pdf (slide 4-80); 2.1.pdf (itslearning-plan, side 4, dag 6); Forløb 2.1 case - Project W version 2026E - version GO Live.pdf (side 6); Harboe et al. (2015); Rigsrevisionen (2011); Patel, Bosela & Delatte (1976 Montreal Olympics case study); Larson & Gray (2018); Heagney (2022) kap. 3, 7, 8, 9 (læseliste)
---
## Kernen
Dag 6: sætte konkrete mål for, hvad projektet skal opnå, og hvordan udførelsen planlægges – så fremskridt kan følges, og nåede mål kan holdes op mod tid og omkostninger. Rækkefølge: **Project Charter ("go ahead") → Scope → Statement of Work → WBS → plan/Gantt.**

*Kilde: 2.1.6 - Defining and Planning Projects, slide 4 (agenda) og slide 31 (rækkefølgen); plan dag 6: 2.1.pdf, side 4*

## Teorier og modeller

### Project Scope Checklist (8 punkter)
*Kilde: 2.1.6 - Defining and Planning Projects, slide 49-68 (checkliste: slide 51; objective: 53-54; product scope: 56; justification: 58; deliverables: 60; milestones: 62; technical requirements: 64; limits/exclusions: 66; acceptance criteria: 68); begreb "scope": slide 50 (Oxford Dictionary)*

1. **Project objective** – besvarer hvad, hvornår, hvorfor, hvor meget (og evt. hvor). Eks.: software der oversætter engelsk→russisk på 3 år for max 1,5 mio. USD.
2. **Product scope description** – detaljeret beskrivelse af slutresultatet (mobil: skærm, batteri, processor…); uddybes løbende.
3. **Justification** – business case: problem/mulighed, cost/benefit, strategisk betydning (fx forventet ROI 30 %).
4. **Deliverables** – forventede, målbare outputs gennem livscyklussen (specifikationer → kode og manual → prototype → tests/godkendt software).
5. **Milestones** – signifikant hændelse på et tidspunkt; første grove estimat af tid/cost/ressourcer; naturlige kontrolpunkter, nemme at genkende (fx "test færdig 1. juli").
6. **Technical requirements** – præciserer ydeevne (fx 911 skal vise opkalderens position; databasekapacitet og integration i IT-projekter).
7. **Limits and exclusions** – hvad er *ikke* med (fx ingen landskabspleje, ingen træning).
8. **Acceptance criteria** – betingelser for godkendelse (fx <1 % fejlrate, tredjepartscertificering, kundeinspektion).

### Statement of Work (SOW)
*Kilde: 2.1.6 - Defining and Planning Projects, slide 69-70 (link til The Digital Project Manager, slide 31)*

Narrativ beskrivelse af arbejdskrav: aktiviteter, deliverables, tidslinjer for en leverandør; ofte krav, priser, vilkår; følger med master service agreement eller RFP.

### Prioritering: Iron Triangle / Triple Constraint
*Kilde: 2.1.6 - Defining and Planning Projects, slide 71-74*

Tid – Scope – Cost med **kvalitet** (projektsucces) i midten. Ændring af én påvirker de andre: mere scope → mere tid/cost; kortere tid → mere cost eller mindre scope; lavere cost → mindre scope eller længere tid. Succes = opfylde/overgå forventninger til budget, tid og ydeevne (scope).

### Work Breakdown Structure (WBS)
*Kilde: 2.1.6 - Defining and Planning Projects, slide 75-78 (figur: Larson & Gray, 2018, slide 78) og slide 79-80 (øvelse)*

Deliverable-orienteret nedbrydning af projektet i mindre komponenter; PMBOK: "hierarkisk dekomponering af det totale arbejdsomfang". Giver rammen for detaljeret cost-estimering/kontrol og vejledning til tidsplanlægning. Terminal elements og summary elements udgør WBS, som Gantt viser. Øvelse: lav WBS for 3-retters middag til 12 (uden AI → med AI → sammenlign); alternativt gokart eller jeres case.

### Gantt-diagram
*Kilde: 2.1.6 - Defining and Planning Projects, slide 34-42 (Gantt: slide 37-38, 41-42); online Gantt-værktøjer og projektplan-guide: slide 46-47 (links). Critical path og afhængigheder (Heagney kap. 8-9): udenfor kursusmateriale – almen faglig viden; kapitlet er ikke tekstudtrækkeligt*

Henry Gantt (1861-1919), scientific management, 1910'erne; brugt til Hoover Dam og Interstate-systemet. Søjlediagram (harmonogram): opgaver på lodret akse, tid på vandret, søjlebredde = varighed; viser start/slut for opgaver og summary-elementer. Tilføjelser (Heagney kap. 8-9): afhængigheder, critical path (standardviden: længste sti uden slack, bestemmer minimum projektvarighed).

### Scope creep
*Kilde: 2.1.6 - Defining and Planning Projects, slide 18-22 (definition: slide 19; årsager: slide 21-22)*

Tendens til at scope vokser via ændrede krav/prioriteter → ekstra cost og forsinkelser. **Årsager:** dårlig kravanalyse ("I'll know it when I see it"), brugere ikke involveret tidligt, undervurderet kompleksitet, manglende **change control**, **gold plating** (tilføje ekstra features uden for scope).

## Begreber
- **Scope** – samlede mål og krav for at gennemføre projektet.
- **Deliverable / milestone / acceptance criteria.**
- **WBS** – hierarkisk opdeling af arbejdet.
- **Gantt chart** – tidsplan som bar chart.
- **Change control** – proces for kontrolleret ændring af scope.
- **Sunk cost** – afholdte udgifter, der gør det svært at skifte kurs.

## Eksempler
*Kilde: Rejsekort: 2.1.6, slide 5-14 (Harboe et al., 2015; Rigsrevisionen, 2011; kontaktløse kort-pointe slide 12-13); Montreal-OL: slide 24-28 (Patel, Bosela & Delatte – "1976 Montreal Olympics: Case Study of Project Management Failure"); Project W: case, side 6*

- **Rejsekort:** 9 års forsinkelse, ca. 1 mia. kr. overskridelse. Problemer: kravspecifikationen beskrev ikke konkrete opgaver og kunne fortolkes på mange måder; leverandøren forstod ikke kravene; leverandøren kunne ikke overholde tidsplan; Rejsekort prioriterede sin juridiske position og reagerede for svagt i risikostyring (Rigsrevisionen 2011; Harboe et al. 2015). Kontaktløse bankkort var umodne i 2003, mainstream i 2015 – sunk cost gjorde det svært at pivotere.
- **Montreal-OL 1976:** estimat 120 mio. USD, endte på 1,5 mia. (830 mio. til stadion); urealistisk tidsplan, "cavalier" holdning til omkostninger.
- **Project W:** WBS af jeres anbefalede løsning, evt. AI-støttet – metode, prompts og kritisk vurdering skal dokumenteres.

## Husk til eksamen
- Brug scope-checklisten til at afgrænse en case; nævn *exclusions* og *acceptance criteria*.
- WBS er deliverable-orienteret (ikke blot aktivitetsliste) og skal vise, hvad der skal bygges.
- Brug trekanten til at vise trade-offs; nævn scope creep-årsager og change control.
- Kobl til AI-regler: dokumentér AI-brug i WBS.

## Selvtest
1. Nævn de 8 elementer i scope-checklisten.
2. Hvad er forskellen på deliverable og milestone?
3. Forklar iron triangle og hvad der sker, hvis scope øges.
4. Hvad er en WBS, og hvordan hænger den sammen med Gantt?
5. Nævn tre årsager til scope creep og hvad gold plating er.
6. Hvilke lærdomme giver Rejsekort-casen?

## Referencer
**Kursusfiler**

- 2.1.6 - Defining and Planning Projects (slide 4-80)
- Forløb 2.1 case - Project W version 2026E - version GO Live (side 6)
- 2.1 (itslearning-plan, side 4, dag 6)

**Litteratur (APA)**

- Heagney, J. (2022). *Fundamentals of project management* (6th ed.). HarperCollins Leadership. (kap. 3, 7, 8, 9 jf. plan dag 6)
- Harboe, et al. (2015). [Rejsekort-casen; fuld titel ikke angivet i slides 7-9].
- Rigsrevisionen. (2011). [Rejsekort-rapport; titel ikke angivet i slide 8-9].
- Patel, A., Bosela, P. A., & Delatte, N. J. (n.d.). 1976 Montreal Olympics: Case study of project management failure (slide 27-28; år/tidsskrift ikke angivet i slides).
- Larson, E., & Gray, C. (2018). [WBS-figur, slide 78; titel ikke angivet i slides].
- Mastercard/Finextra – contactless rollout (https://www.finextra.com/newsarticle/10562/mastercard-opens-new-fronts-in-contactless-and-pre-paid-cards; slide 12).
