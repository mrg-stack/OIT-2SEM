---
title: Forretningsobjekter, klasser, entiteter og relationer (ER)
summary: Hvordan man identificerer forretningsobjekter, klassificerer dem i klasser og formaliserer dem som entiteter med attributter og relationer. Grundlaget for en datamodel og dermed for databaser og informationssystemer.
tags: forretningsobjekt, business object, klasse, objekt, entitet, entity, attribut, relation, kardinalitet, ER-model, forretningsregler, primærnøgle, fremmednøgle
sources: 2.1.3 - Databehandling.pdf (slide 15-21, 23-29, 31-32, 34-36); 2.1.8 - Datamodellering og MySQL.pdf (slide 4, 9-14); Kurv - nemlig.com - Online supermarked - Dagligvarer på nettet.pdf (side 1)
---
## Kernen
Et it-system modellerer forretningens verden. Første skridt er at finde de "navneord" forretningen handler om (Kunde, Ordre, Vare, Betaling) og afgøre, hvad der skal gemmes om dem, og hvordan de hænger sammen. Uden relationer er databasen "bare lister".

*Kilde: 2.1.3 - Databehandling, slide 15 (navneord) og slide 24 (relationer)*

## Teorier og modeller

### Hvad gør noget til et forretningsobjekt? (4 spørgsmål fra 2.1.3)
*Kilde: 2.1.3 - Databehandling, slide 15-16 og 21*

1. Har det **identitet**?
2. Findes der **mange** af dem?
3. Er det **relevant** for forretningen?
4. **Gentages** det over tid?

Eksempler: Kunde, Ordre, Vare, Betaling. Ikke-håndgribelige ting kan også være objekter (fx en ordre, en betaling) – så spørger man: hvilken klasse, og hvilken overklasse/kategori?

### Klasse vs. objekt
*Kilde: 2.1.3 - Databehandling, slide 17-21 (slide 19: klasse = opskrift; slide 20: systemets grænser; slide 18: retsinformation.dk)*

- **Klasse** = opskriften/skabelonen (fx at hunde har navn, race, fødselsdato).
- **Objekt** = den konkrete forekomst (de konkrete hunde).
- Klasser kan klassificeres i overklasser (kategorier). Eksemplet i undervisningen var en "fysisk klasse" fra retsinformation.dk.
- Objekter agerer inden for **systemets grænser** (system boundary).

### Entitet
*Kilde: 2.1.3 - Databehandling, slide 23 og 26; "identitet i praksis en nøgle" er udenfor kursusmateriale – almen faglig viden*

En **entitet** er noget, vi vil gemme data om. Den har:
- **identitet** (kan skelnes fra andre – i praksis en nøgle)
- **attributter** (egenskaber, fx navn, pris)

Ikke alt er en entitet: *systemet selv* er næppe en entitet i sit eget system. Skel: **entitet er begrebet i modellen; tabel er implementeringen i databasen.**

### Relation og kardinalitet
*Kilde: 2.1.3 - Databehandling, slide 24-25 (eksempel og kontrolspørgsmål); kardinalitetstyperne 1:1/1:N/M:N og koblingstabel er udenfor kursusmateriale – almen faglig viden*

Relationer forklarer, hvordan data hænger sammen. Eksempel fra 2.1.3:
- Én kunde → mange ordrer (1:N)
- En ordre → præcis én kunde

Kontrolspørgsmål: **"Kan dette eksistere uden det andet?"** (afgør obligatorisk/valgfri relation).

Typiske kardinaliteter (standardviden): 1:1, 1:N, M:N. M:N løses i en logisk/fysisk model med en **koblingstabel** (fx Ordrelinje mellem Ordre og Vare, som også kan bære attributter som antal og pris).

### Forretningsregler
*Kilde: 2.1.3 - Databehandling, slide 29; eksempler på håndhævelse (NOT NULL, UNIQUE) udenfor kursusmateriale – almen faglig viden; nemlig-regler: Kurv - nemlig.com, side 1*

- Virksomheden **bestemmer** reglerne.
- Modellen **beskriver** reglerne.
- Databasen **håndhæver** (ofte) reglerne (fx NOT NULL, fremmednøgler, UNIQUE).
Eksempler fra nemlig.com: minimumskøb 500 kr., leveringsgebyr afhænger af zoner, pant lægges til.

### Fra model til database (2.1.8)
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 4; 2.1.3 - Databehandling, slide 27*

| Model | Database |
|---|---|
| Entitet | Tabel |
| Attribut | Kolonne |
| Forekomst/instans | Række |
| Relation | Fremmednøgle |

### Notation
*Kilde: 2.1.3 - Databehandling, slide 31 (PlantText) og 32 (MySQL Workbench)*

Datamodeller blev tegnet i PlantText (tekstbaseret UML/ER) og som relationer i MySQL Workbench (EER-diagram). Entiteten Kurv indgår i eksemplet.

## Begreber
- **Forretningsobjekt** – begreb fra forretningen, der har identitet og er relevant.
- **Klasse/objekt** – skabelon vs. konkret forekomst.
- **Entitet/attribut** – det vi gemmer data om / dets egenskaber.
- **Relation** – forbindelse mellem entiteter.
- **Primærnøgle (PK)** – kolonne(r), der entydigt identificerer en række.
- **Fremmednøgle (FK)** – kolonne, der peger på en andens primærnøgle og implementerer relationen.
- **Forretningsregel** – virksomhedens regel, som modellen afspejler.

## Eksempler
*Kilde: 2.1.3 - Databehandling, slide 34-35 (opgaven) og Kurv - nemlig.com, side 1; selve modelbuddet nedenfor er udenfor kursusmateriale – forslag*

Bud på model for nemlig.com-kurven:
- **Kunde**(kunde_id, navn, adresse) 1 — N **Ordre**(ordre_id, dato, leveringsgebyr, pakkegebyr)
- **Ordre** 1 — N **Ordrelinje**(antal, pris) N — 1 **Vare**(vare_id, navn, vægt, enhedspris, pant)
Struktur: kolonnerne. Data: "Rød grapefrugt-sodavand, 1 l, 75,00 kr. (Mix 2 stk.)". CVR-registret bruges også som eksempel på en datamodel med relationer i praksis (2.1.8, slide 11-14): virksomhed (CVR-nr.) 1 — N produktionsenhed (P-nr., 10 cifre); person relateret til virksomhed(er) – "rollen er en relation, ikke en egenskab".

## Husk til eksamen
- Vis, at du kan gå fra forretningsobjekt → entitet → tabel og begrunde valg (identitet, mange, relevans, gentagelse).
- Angiv altid kardinalitet og kontrollér "kan den eksistere uden den anden?".
- Typisk fejl: at blande entitet og forekomst, eller at lave en entitet ud af "systemet".
- Kobling: forretningsregler påvirker både datamodel, UI og SQL-constraints.

## Selvtest
1. Hvilke fire spørgsmål afgør, om noget er et forretningsobjekt?
2. Hvad er forskellen på klasse og objekt? Giv et eksempel.
3. Forklar relationen mellem Kunde og Ordre og kardinaliteten.
4. Hvordan oversættes entitet, attribut, forekomst og relation til databasebegreber?
5. Hvem bestemmer, beskriver og håndhæver forretningsreglerne?

## Referencer
**Kursusfiler**

- 2.1.3 - Databehandling (slide 15-21, 23-29, 31-32, 34-36)
- 2.1.8 - Datamodellering og MySQL (slide 4, 9-14)
- Kurv - nemlig.com - Online supermarked - Dagligvarer på nettet (side 1)

**Litteratur (APA)**

- Ingen selvstændig litteraturliste-titel knytter sig til dette emne i kursusmaterialet; begreberne stammer fra slides. CVR: Erhvervsstyrelsen, *Om CVR* (https://datacvr.virk.dk/artikel/om-cvr; link angivet i 2.1.8, slide 10).
