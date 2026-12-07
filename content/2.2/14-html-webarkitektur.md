---
title: HTML og webarkitektur
summary: Hvordan websites er opbygget (presentation, logik, data), hvordan browser og server kommunikerer, og hvordan HTML strukturerer indhold. Inkluderer arbejdsmetode, versionering og de to workshops.
tags: HTML, CSS, web architecture, client-server, HTTP, URL, JSON, XML, wireframe, alt-text, versioning, README, systemarkitektur, navngivning
sources: 2.2.8 - Fra data til webapplikation.pdf; tjekpunkter-jenr-v0929.zip (filoversigt); nemlig-webapp-jenr-v1001a.zip (filoversigt); 2.2.11 - Python som bindeled mellem bruger og data.pdf
---
## Kernen
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 2, 5-6, 26*

Dagens spørgsmål (slide 2): **"Hvordan bliver en forretningsudfordring til en digital løsning?"** Hvert website har en unik adresse/URL, fx nemlig.com, borger.dk, mitid.dk, ek.dk (slide 5). En webapplikation består af tre lag – **præsentation** (hvad brugeren ser), **logik** (beregninger/regler) og **data** (lagring) (slide 6). Brugeren møder systemet gennem en brugergrænseflade; **HTML giver indholdet struktur, men ikke logik eller hukommelse**; **CSS styrer præsentation, formatering og visning** (slide 26).

Dagens plan (slide 3): bro fra forløb 2.1 → 2.2; bruger, browser, server og data; øvelser: byg med HTML; struktur, indhold og brugergrænseflade; opsamling.

## Teorier og modeller
### Systemarkitektur: præsentation – logik – data
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 6-8, 10, 14-15 (diagrammer lavet i planttext.com, slide 7, 14; selve figurerne er ikke tekstudtrækkelige)*

De tre lag udgør modellen "Systemarkitektur". Slides viser desuden "Basal struktur" (slide 8) og et "Detaljeret diagram" (slide 10) over flowet bruger → browser → server → data (og tilbage). *Kilde for formuleringen "serveren svarer med fx HTML": udenfor kursusmateriale – almen faglig viden (klient-server-modellen).*

### HTTP-statuskoder
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 9 (W3Schools, HTTP Status Messages)*

Når en browser beder en server om en tjeneste, kan der opstå en fejl – fx **404 Not Found**. Disse kaldes ofte "HTML-fejlmeddelelser", men er egentlig **HTTP-statusmeddelelser**. Den mest almindelige er **200 OK**.

### Overførbarhed (dataformater)
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 11*

Samme data kan repræsenteres som **HTML, XML, JSON eller Python dictionary** – vigtigt for overførbarhed mellem lag.

### Arbejdsmetode og værktøjer
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 12-13, 19*

- **Wireframes** (tegnede prototyper), **diagrammer** (proces, struktur).
- **Apps**: teksteditor, browser, IDE. Dokumentation i **.txt eller .md – aldrig Word** (slide 12).
- **Versionering på mappeniveau**: kun indhold relevant for produktet, brug en projektmappe, undgå rod på skrivebordet (slide 13).
- **Navngivningskonvention** *emne-gruppe-version* (slide 19): Projekt 1 `startside-<gruppenummer>-v01`; Projekt 2 `varekurv-<gruppenummer>-v01`.

### HTML-attributter
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 24; den nærmere beskrivelse af hver attribut er udenfor kursusmateriale – almen faglig viden (HTML-standard/W3Schools)*

HTML-elementer kan have attributter, som beskriver elementets egenskaber. Slides nævner `href`, `src`, `alt`, `class`, `id`. Almen viden: `href` = link-mål, `src` = kilde til billede, `alt` = alternativ tekst (tilgængelighed), `class`/`id` = identifikatorer til CSS/JS.

### Workshops
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 20-21, 23*

**Del 1 – personlig startside** (slide 20): 1) opret projektmappen `startside-<gruppenummer>-v01`; 2) opret `index.html` og åbn løbende i browseren; 3) mindst 6 links til tjenester; 4) mapper til billeder (`images`) og styling (`css`); 5) mindst ét billede med alt-tekst; 6) `README.txt` med instruktioner.

**Del 2 – simpel indkøbskurv** (slide 21): 1) kopiér projektmappen; 2) omdøb til `varekurv-<gruppenummer>-v01`; 3) tilpas `index.html` til en simpel indkøbskurv; 4) mindst 3 varer (fra nemlig.com) med navn, antal og pris; 5) vis varerne i en tabel og tilføj en samlet pris; 6) opdatér README.txt.

Fremvisning (slide 23): hvilke filer/mapper består projektet af? Hvordan er indholdet struktureret? Hvordan møder brugeren løsningen? Slide 16: "CV for Pernille Python" – åbn kode (HTML og CSS) i VS Code og vis resultatet i Firefox.

### Tjekpunkt-zip: filstruktur
*Kilde: tjekpunkter-jenr-v0929.zip (filoversigt)*

Zip-filen indeholder `index.html`, `css/styles.css` og `README.txt` – altså den struktur, workshoppen kræver. Den senere `nemlig-webapp-jenr-v1001a.zip` (se emnesiden 16-flask-crud-mysql) har en Flask-struktur med `app.py`, `config.py`, `requirements.txt`, `templates/index.html`, `static/` (styles.css, app.js, images/) og README.txt.

## Begreber
*Kilde: 2.2.8 - Fra data til webapplikation.pdf, slide 5, 11, 12, 24; "statisk side" og file:// vs http:// er udenfor kursusmateriale – almen faglig viden*

- **URL** – unik adresse (slide 5).
- **Statisk side** – fast indhold; kan ikke regne, reagere, hente data eller gemme.
- **file:///** vs **http://** – lokal fil vs. serveret via webserver.
- **Wireframe** (slide 12), **alt-text** (slide 24), **README** (slide 20).

## Eksempler
*Kilde: forslag – illustrativt eksempel, ikke fra slides (workshop-kravene stammer fra 2.2.8, slide 20-21)*

```html
<!DOCTYPE html>
<html lang="da">
<head>
  <meta charset="utf-8">
  <title>Min startside</title>
  <link rel="stylesheet" href="css/styles.css">
</head>
<body>
  <h1>Min startside</h1>
  <a href="https://www.kea.dk">KEA</a>
  <img src="images/foto.jpg" alt="Portræt">
  <table>
    <tr><th>Vare</th><th>Pris</th></tr>
    <tr><td>Mælk</td><td>12,95</td></tr>
  </table>
</body>
</html>
```

## Husk til eksamen
- Forklar lagdeling og hvorfor statisk HTML ikke er nok til en kurv med beregning (HTML har ikke logik eller hukommelse, slide 26).
- Skeln HTML/CSS/logik.
- Man lærer kode ved selv at skrive, afprøve og rette (slide 26).

## Selvtest
1. Tre lag i en webapp? (slide 6)
2. Hvad betyder 404, og hvad er 200? (slide 9)
3. Hvad gør alt-attributten?
4. Hvorfor kan en statisk indkøbskurv ikke beregne total? (slide 26)
5. Nævn fire formater, samme data kan have. (slide 11)
6. Hvordan navngives projektmapper? (slide 19)

## Referencer
**Kursusfiler**

- 2.2.8 - Fra data til webapplikation.pdf
- tjekpunkter-jenr-v0929.zip
- nemlig-webapp-jenr-v1001a.zip

**Eksterne henvisninger i slides**

- W3Schools: HTTP Status Messages. https://www.w3schools.com/tags/ref_httpmessages.asp
- Systemarkitektur-diagrammer: egen fremstilling via planttext.com (2025), jf. slide 7, 14.
