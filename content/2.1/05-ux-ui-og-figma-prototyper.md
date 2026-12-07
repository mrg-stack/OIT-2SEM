---
title: UX, UI, komponentbaseret design og Figma-prototyper
summary: Hvordan data og forretningsobjekter bliver til brugeroplevelser: forskellen på UX og UI, komponentbaseret design og klikbare prototyper i Figma. Vigtigt for at kunne visualisere og diskutere løsninger før de udvikles.
tags: UX, UI, user experience, user interface, Figma, prototype, wireframe, komponent, instance, design system, klikbar prototype, EU-visibility
sources: 2.1.4 - Datamodellering og prototyper.pdf (slide 2-24, gæsteforelæsning Jonas Hasle); Support kit for EU visibility_ 2021-2027 brand_book.pdf (side 12, 13, 21); Forløb 2.1 case - Project W version 2026E - version GO Live.pdf (side 6); 2.1.pdf (itslearning-plan, side 3, dag 4)
---
## Kernen
Dag 4 spørger: **Hvordan bliver data og forretningsobjekter til brugeroplevelser?** Brugeren møder data gennem en brugergrænseflade; forretning, data og UI hænger sammen. Figma bruges til at visualisere og diskutere digitale løsninger *før* de bygges.

*Kilde: 2.1.4 - Datamodellering og prototyper, slide 2 og 4; 2.1.pdf, side 3 (plan dag 4)*

## Teorier og modeller

### Den digitale designers rolle
*Kilde: 2.1.4 - Datamodellering og prototyper, slide 8-9 (Jonas Hasle)*

Skaber visuelle og interaktive oplevelser på skærme (hjemmesider, platforme), løser problemer med kreativitet + teknologi og styrker brandidentitet og brugerens tillid. Historisk perspektiv i forelæsningen: print-æra → tidligt digitalt design (1980'erne–2000'erne) → moderne digitalt design (2010'erne–i dag).

### UX vs. UI
*Kilde: 2.1.4 - Datamodellering og prototyper, slide 13-14 (UI-definition: "den del af et system, en hjemmeside eller en app, som brugeren interagerer med"). UX-kolonnen og spørgsmålsrækken er udenfor kursusmateriale – almen faglig viden (slide 15 er et billede)*

| | UI (User Interface) | UX (User Experience) |
|---|---|---|
| Handler om | Den del af systemet brugeren interagerer med: knapper, menuer, billeder, layout | Den samlede oplevelse: flow, forståelighed, tilfredshed, opgaveløsning |
| Spørgsmål | Hvordan ser det ud, og hvad kan jeg klikke på? | Giver det mening for brugeren og forretningen? |

### Komponentbaseret design
*Kilde: 2.1.4 - Datamodellering og prototyper, slide 16 og 21-22 (komponenter, instances); "master", automatisk opdatering og designsystem som begreb: udenfor kursusmateriale – almen faglig viden (dog nævnes "designsystemer" på slide 12)*

UI-designeren arbejder med **komponenter** – genbrugelige elementer (knap, kort, navigationsbar) – hvilket "relaterer sig godt til koden". I Figma: lav en **komponent** (master), indsæt **instances**; ændres masteren, opdateres instances. Opsamlede komponenter udgør et **designsystem**.

### Hvorfor Figma
*Kilde: 2.1.4 - Datamodellering og prototyper, slide 12*

- **Samarbejde** – arbejde sammen i realtid
- **Tværplatform** – Mac, Windows, Linux, browser
- **Alt-i-et** – design, prototype, test
- **Konsistent** – genanvendelige komponenter og designsystemer

### Arbejdsgang i øvelsen (3 trin)
*Kilde: 2.1.4 - Datamodellering og prototyper, slide 17-18 og 20-23*

1. Interface, frames (presets, fx Android Compact), shapes/farver/strokes.
2. Identificér og begrund komponenter (genbrug på tværs af sider).
3. Tilføj instances; **connect frames** i prototype-mode → klikbar prototype.
Princip: Det er vigtigere, at prototypen **fungerer og kan klikkes igennem**, end at den er flot – fokus på funktion og struktur.

### Wireframe vs. prototype (standardviden)
*Kilde: wireframes nævnes i 2.1.4, slide 18 ("Der findes allerede wireframes, men de er kun et udkast"); definitionerne er udenfor kursusmateriale – almen faglig viden*

Wireframe = skitse af layout/struktur. Prototype = interaktiv simulation, der kan testes med brugere.

## Begreber
- **Frame** – skærm-/artboard i Figma.
- **Komponent / instance** – genbrugeligt element / en forekomst af det.
- **Designsystem** – samling af regler og komponenter.
- **Klikbar prototype** – forbundne frames, der simulerer flow.
- **Brugerflow** – de skærme en bruger gennemgår for at løse en opgave.

## Eksempler
*Kilde: Europa App: 2.1.4, slide 18-19; EU-regler: Support kit for EU visibility, side 12 (Annex IX 1.2-1.7), side 13 og side 21 (3.6 Don'ts); Project W: case, side 6*

- **Europa App-opgaven:** MobilePay + andre europæiske betalingstjenester udvikler "Europa App"; wireframes findes som udkast, gruppen laver klikbar prototype. EU-logoet "Funded by the European Union" skal indgå og følge reglerne fra side 21 i brandbogen: fx kun tilladte skrifttyper (Arial, Calibri, Garamond, Tahoma, Trebuchet, Ubuntu, Verdana), ingen font-effekter, ingen ekstra grafiske elementer, kun farverne Reflex blue, hvid eller sort, teksten må ikke forkortes til "EU" (skal være "European Union") og må ikke skrives med store bogstaver.
- **Project W:** lav Figma-prototype for én af tre fokusfunktioner (Social Wall, Wallet eller Time Machine) med detaljeniveau, der gør det muligt at vurdere flow, layout, centrale skærme og visuelle prioriteringer; behøver ikke være fuldt interaktiv. Brug af Figma Make/AI skal dokumenteres, inkl. token-/kreditbegrænsninger.

## Husk til eksamen
- Argumentér for, hvad prototypen viser, hvilke forbedringer den foreslår, og dens begrænsninger.
- Forklar komponenter og hvorfor de er genbrugelige.
- Kobl UI → datamodel: hver skærm viser/ændrer entiteter (fx kurv = Kurv + Vare).
- Skel mellem UX og UI; typisk fejl er at tale kun om farver.

## Selvtest
1. Forskellen på UX og UI?
2. Hvad er en komponent og en instance i Figma?
3. Hvorfor prioriteres funktion over æstetik i en klikbar prototype?
4. Hvilke fordele har Figma ifølge forelæsningen?
5. Hvordan hænger en brugergrænseflade sammen med datamodellen?

## Referencer
**Kursusfiler**

- 2.1.4 - Datamodellering og prototyper (slide 2-24)
- Support kit for EU visibility_ 2021-2027 brand_book (side 12, 13, 21)
- Forløb 2.1 case - Project W version 2026E - version GO Live (side 6)
- 2.1 (itslearning-plan, side 3, dag 4)

**Litteratur (APA)**

- European Union. (2023). *Support kit for EU visibility: 2021-2027 brand book for managing authorities and project beneficiaries* (revised ed.). Publications Office of the European Union. https://doi.org/10.2776/016982 (jf. side 2). Logo-download: https://ec.europa.eu/regional_policy/information-sources/logo-download-center_en (link i 2.1.4, slide 19).
