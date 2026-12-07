---
title: Data, struktur og abstraktion
summary: Hvordan virkeligheden beskrives digitalt gennem data, modeller og abstraktionsniveauer – og forskellen på struktur og data. Er grundlaget for al datamodellering og for at forstå, hvorfor digitale virksomheder "bygger på data".
tags: data, struktur, abstraktion, ladder of abstraction, model, klassifikation, konceptuel, logisk, fysisk, datahåndtering, nemlig.com
sources: 2.1.3 - Databehandling.pdf (slide 2, 8, 10-13, 26-29, 35-36); 2.1.8 - Datamodellering og MySQL.pdf (slide 4-5); Kurv - nemlig.com - Online supermarked - Dagligvarer på nettet.pdf (side 1); 2.1.pdf (itslearning-plan, side 2, dag 3); læsningen "The Ladder of Abstraction" (ikke i kursusfilerne som tekst)
---
## Kernen
Forløb 2.1 starter med spørgsmålet: **Hvad er data, og hvordan repræsenteres virkeligheden digitalt?** Udgangspunktet er, at digitale virksomheder bygger på data, og at man kan forstå sammenhængen mellem *virkelighed → forretning → information → IT*.

Kæden fra undervisningen (2.1.3):

**Forretningsobjekter → klasser/objekter → entiteter/relationer → databaser/tabeller**

*Kilde: 2.1.3 - Databehandling, slide 2 (dagens spørgsmål) og slide 8 (kæden); "virkelighed → forretning → information → IT" stammer fra plan dag 1 i 2.1.pdf, side 1*

Nøglebudskaber fra dagens "vigtigste pointer" (*Kilde: 2.1.3 - Databehandling, slide 36*):
- **Forretning før it** – it-systemer afspejler den måde, forretningen fungerer på (fx hvordan nemlig.com opbygger en kurv og beregner levering).
- **Modeller som forenkling** – en model viser det væsentlige, ikke alt.
- **Tre niveauer i datatænkning**: forretningsobjekter (begreber fra forretningen, fx Kurv, Vare, Kunde) → entiteter (samme begreber formaliseret i en datamodel) → tabeller (fysisk implementering).
- Når modellen implementeres, bliver entiteter til tabeller (entiteten *Vare* → tabellen *Vare*).

## Teorier og modeller

### Struktur ≠ data
*Kilde: 2.1.3 - Databehandling, slide 10 ("Struktur ≠ data") og 35 (opgaven); eksempeltabellen er udenfor kursusmateriale – tolkning af Kurv - nemlig.com, side 1*

| | Struktur | Data |
|---|---|---|
| Hvad | Rammen/formen: hvilke typer oplysninger der findes, og hvordan de hænger sammen | Selve indholdet: de konkrete værdier |
| nemlig.com-eksempel | At en vare har navn, mængde, pris og kampagnepris | "Æg str. M/L øko., 10 stk., Danæg, 35,00 kr." |

Strukturen svarer til tabellens kolonner (og relationerne), data til rækkerne. Rækkefølgen af varer i en kurv er ikke nødvendigvis vigtig for, hvordan data gemmes – det er en visning, ikke strukturen.

### Abstraktion og "The Ladder of Abstraction"
*Kilde: 2.1.3 - Databehandling, slide 11 ("Abstraktion – gælder i alle fag!"); abstraktionsstigen: artiklen er forberedelseslæsning (2.1.pdf, side 2, dag 3), men teksten ligger ikke i kursusfilerne – forklaringen herunder er udenfor kursusmateriale – almen faglig viden; forfatter/år ikke angivet i materialet*

Abstraktion = at lade detaljer falde væk for at fange det væsentlige (gælder "i alle fag"). Man kan bevæge sig op og ned ad en "abstraktionsstige": nedad mod konkrete eksempler og detaljer, opad mod generelle begreber og mønstre.

### Tre abstraktionsniveauer i datamodellering
*Kilde: 2.1.3 - Databehandling, slide 12 (konceptuel: forretningens sprog, ingen datatyper; logisk: relationer, struktur; fysisk: SQL, tabeller). Uddybningen i kolonnen "Indhold" (nøgler, kardinalitet, datatyper) er udenfor kursusmateriale – almen faglig viden*

| Niveau | Fokus | Indhold |
|---|---|---|
| **Konceptuel** | Forretningens sprog | Ingen datatyper; begreber og sammenhænge forretningen forstår |
| **Logisk** | Relationer og struktur | Entiteter, attributter, nøgler, kardinalitet |
| **Fysisk** | Implementering | SQL, tabeller, kolonner, datatyper i et konkret DBMS (fx MySQL) |

- **Styrke:** Adskiller "hvad forretningen mener" fra "hvordan det gemmes", så fagfolk og udviklere kan tale sammen.
- **Begrænsning:** En model er altid en forenkling – den kan udelade noget, der senere viser sig vigtigt.

### Datamodel = forenkling
*Kilde: 2.1.3 - Databehandling, slide 13; 2.1.8 - Datamodellering og MySQL, slide 5*

"En model betyder en forenkling." Spørgsmålet er, hvor data skal opbevares (eks. egen nemlig.com-faktura). Datamodellen "fortæller, hvilke spørgsmål databasen kan besvare" (2.1.8).

### Fra entitet til tabel og forretningsregler
*Kilde: 2.1.3 - Databehandling, slide 26-29; 2.1.8 - Datamodellering og MySQL, slide 4*

Entitet er begrebet i modellen, tabel er implementeringen; tabeller har kolonner (attributter) og rækker (data). "Virksomheden bestemmer reglerne. Modellen beskriver reglerne. Databasen håndhæver (ofte) reglerne."

## Begreber
- **Data** – konkrete registrerede værdier om virkeligheden.
- **Struktur** – formen data gemmes i (typer, felter, sammenhænge).
- **Abstraktion** – udeladelse af detaljer for at fremhæve det væsentlige.
- **Model** – bevidst forenklet beskrivelse af (en del af) virkeligheden.
- **Klassifikation** – at gruppere ting i klasser/kategorier efter fælles egenskaber.
- **Konceptuel/logisk/fysisk model** – tre niveauer af stigende teknisk detaljering.
- **Forretningsregel** – regel virksomheden bestemmer; modellen beskriver den, databasen håndhæver den ofte.
- **Persistens** – at data gemmes varigt (hverdagssprog: "data gemmes").

## Eksempler
*Kilde: 2.1.3 - Databehandling, slide 34-35 (opgaven); tal og varer: Kurv - nemlig.com, side 1*

**nemlig.com-kurven** (opgaven): 36 varer, varer i alt 581,50 kr., pant (6 enheder) 10,00 kr., pakkegebyr 17,85 kr., levering 49,00 kr., **i alt 658,35 kr.**; minimumskøb 500 kr. opnået. Opgaven: find 3-4 forretningsobjekter (fx Kunde, Kurv, Vare, Levering), angiv oplysninger pr. objekt, find mindst én relation, forklar om ordresummen er den endelige pris (nej – pant, gebyrer og levering kommer til), beskriv forretningsregler (minimumskøb, leveringszoner, tilbud som "Mix 2 stk. 75,-"), og skeln mellem struktur og data. Har man forstået én webshop, har man forstået mange mekanismer i digitale virksomheder.

## Husk til eksamen
- Brug de tre niveauer (forretningsobjekt/entitet/tabel) eksplicit, når du forklarer fra virkelighed til database.
- Skeln præcist mellem struktur og data; typisk fejl er at kalde en konkret værdi for en entitet.
- Husk at en model er en forenkling – begrund, hvad du har valgt fra.
- Kobling: forretningsregler (pris/levering) → datamodel → UI (Figma) → SQL.

## Selvtest
1. Forklar forskellen på struktur og data med et eksempel fra nemlig.com.
2. Hvad kendetegner konceptuel, logisk og fysisk model?
3. Hvorfor er en model altid en forenkling, og hvad er risikoen?
4. Hvilke tre niveauer indgår i "datatænkning", og hvordan hænger de sammen?
5. Hvad menes med "forretning før it"?

## Referencer
**Kursusfiler**

- 2.1.3 - Databehandling (slide 2, 8, 10-13, 26-29, 35-36)
- 2.1.8 - Datamodellering og MySQL (slide 4-5)
- Kurv - nemlig.com - Online supermarked - Dagligvarer på nettet (side 1)
- 2.1 (itslearning-plan, side 2, dag 3)

**Litteratur (APA)**

- *The Ladder of Abstraction* – læsning i planen; ikke i kursusfilerne som tekst, forfatter/årstal ikke angivet.
- Furbo Sørensen, Sundvang & Bang (2019). *Erhvervsøkonomi* (5. udg.). Hans Reitzels Forlag. (litteraturlisten; ikke direkte anvendt her)
