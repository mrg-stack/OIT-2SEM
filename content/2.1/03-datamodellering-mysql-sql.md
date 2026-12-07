---
title: Fra datamodel til database – MySQL, SQL og JOINs
summary: Hvordan en datamodel implementeres i en relationel database (MySQL) og forespørges med SQL (SELECT/FROM/WHERE og JOIN). Er værktøjet til at gøre modeller til datadrevne løsninger.
tags: MySQL, SQL, DBMS, SELECT, WHERE, JOIN, primary key, foreign key, relationel database, MySQL Workbench, CRUD, CVR, tabel
sources: 2.1.8 - Datamodellering og MySQL.pdf (slide 2-6, 15-25); 2.1.3 - Databehandling.pdf (slide 26-29); 2.1.1 Præsentation af 2. semester.pdf (slide 19); 2.1.pdf (itslearning-plan, side 5, dag 8: W3Schools MySQL/SQL som forberedelse); kode-eksempler udover slide 23 er standard SQL tilføjet til forklaring (udenfor kursusmateriale)
---
## Kernen
Dag 8 (2.1.8) besvarer: **Hvordan implementerer vi en datamodel i en rigtig database (MySQL)?** Datamodellen er stadig "bare" en model; her bliver den til tabeller. Programmet: fra model til database → databaser, DBMS og MySQL → SQL i praksis (SELECT, FROM, WHERE) → JOIN. Værktøjer: MySQL Workbench (og Postman senere i semesteret).

*Kilde: 2.1.8 - Datamodellering og MySQL, slide 2-3 (dagens spørgsmål og program); 2.1.1 Præsentation af 2. semester, slide 19 (MySQL Workbench og Postman); 2.1.pdf, side 5 (plan dag 8)*

## Teorier og modeller

### Model → database
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 4-5*

| Modelbegreb | Databasebegreb |
|---|---|
| Entitet | Tabel |
| Attribut | Kolonne |
| Forekomst/instans | Række |
| Relation | Fremmednøgle |

"Datamodellen fortæller, hvilke spørgsmål databasen kan besvare."

### Database, DBMS, tabel
*Kilde: 2.1.3 - Databehandling, slide 27; 2.1.8 - Datamodellering og MySQL, slide 16 og 18 (DBMS, SQL, MySQL, Workbench); primær-/fremmednøgle-forklaringen udover slide 4 er udenfor kursusmateriale – almen faglig viden*

- **Database** – struktureret samling data (tabeller bor i en navngiven database, de "svæver ikke frit").
- **DBMS** – systemet der styrer databasen (MySQL). Applikationen taler med DBMS'et, ikke direkte med filerne.
- **Tabel** – kolonner (attributter) og rækker (data).
- **Primærnøgle / fremmednøgle** – entydig identifikation / reference til anden tabel (relationen).

### Hverdagssprog vs. fagbegreber (2.1.8)
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 6*

| Hverdag | Fagbegreb |
|---|---|
| Klikker på noget | Brugerinteraktion |
| Spørger | Request |
| Får svar | Response |
| Noget sker på serveren | Forretningslogik |
| Data gemmes | Persistens |

### SQL – grundsyntaks
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 18-23 (kommando vs. script; eksempel med USE/SELECT DISTINCT/FROM/WHERE/ORDER BY, se nedenfor)*

Tre grundklausuler: **SELECT** (hvilke kolonner), **FROM** (hvilken tabel), **WHERE** (hvilke rækker). Slide 20-21: en kommando kan køres enkeltvis; et script er en samling kommandoer kørt i rækkefølge, gemt som fil og altid kommenteret.

### JOIN
*Kilde: 2.1.8 - Datamodellering og MySQL, slide 24-25 (introduktion til JOIN; slide 25 er et YouTube-link). Forklaringen af INNER/LEFT JOIN er udenfor kursusmateriale – almen faglig viden*

Når data hænger sammen på tværs af tabeller, kobles de via nøgler. INNER JOIN returnerer kun rækker med match i begge tabeller; LEFT JOIN beholder alle rækker fra venstre tabel (NULL hvor der ikke er match).
- **Styrke:** undgår redundans (data gemmes ét sted).
- **Begrænsning:** kræver gennemtænkt model og korrekte nøgler.

## Begreber
- **Relationel database** – data i tabeller forbundet via nøgler.
- **DBMS** – database management system.
- **SQL** – Structured Query Language.
- **Query** – en forespørgsel til databasen.
- **JOIN** – kobling af tabeller via relation.
- **Constraint** – regel databasen håndhæver (PRIMARY KEY, FOREIGN KEY, NOT NULL, UNIQUE).
- **Redundans** – dobbeltlagring af samme data.

## Eksempler
*Kilde: første kodeblok (slide 23) fra 2.1.8; øvrige eksempler (CREATE/INSERT/JOIN) er udenfor kursusmateriale – forslag/almen faglig viden*

Eksempel fra undervisningen (2.1.8, slide 23) – postdistrikter hvor nemlig.com leverer:
```sql
USE Nemlig_v2025i;
SELECT DISTINCT postdistrikt
FROM Postnummer
WHERE ViLeverer IS TRUE
ORDER BY postdistrikt;
```
Opret tabeller for en simpel webshop:
```sql
CREATE TABLE Kunde (
  kunde_id INT PRIMARY KEY AUTO_INCREMENT,
  navn VARCHAR(100) NOT NULL,
  email VARCHAR(150) UNIQUE
);

CREATE TABLE Ordre (
  ordre_id INT PRIMARY KEY AUTO_INCREMENT,
  kunde_id INT NOT NULL,
  ordredato DATE,
  FOREIGN KEY (kunde_id) REFERENCES Kunde(kunde_id)
);
```
Indsæt og hent data:
```sql
INSERT INTO Kunde (navn, email) VALUES ('Mette', 'mette@example.com');

SELECT navn, email
FROM Kunde
WHERE navn = 'Mette';
```
JOIN – alle ordrer med kundens navn:
```sql
SELECT k.navn, o.ordre_id, o.ordredato
FROM Ordre o
INNER JOIN Kunde k ON o.kunde_id = k.kunde_id
WHERE o.ordredato >= '2026-01-01';
```
Kunder uden ordrer:
```sql
SELECT k.navn
FROM Kunde k
LEFT JOIN Ordre o ON o.kunde_id = k.kunde_id
WHERE o.ordre_id IS NULL;
```
**CVR** blev brugt som eksempel på en datamodel med relationer i praksis (2.1.8, slide 9-14): virksomhed (CVR-nummer) – én eller flere P-enheder (10-cifret P-nummer) – personer (CPR) med roller som relation.

## Husk til eksamen
- Forklar oversættelsen entitet→tabel, attribut→kolonne, relation→fremmednøgle.
- JOIN-betingelsen er match på PK/FK; glemmes ON, fås et kartesisk produkt.
- Kobl til trelagsarkitekturen: databasen er datalaget; SQL kaldes fra applikationslaget.
- Kobling til 2.2: Python/webapplikationer læser og skriver til databasen.

## Selvtest
1. Hvordan implementeres en 1:N-relation i MySQL?
2. Hvad gør SELECT, FROM og WHERE?
3. Forskellen på INNER JOIN og LEFT JOIN?
4. Hvad er et DBMS, og hvad er forskellen på database og tabel?
5. Skriv en query, der finder alle varer over 50 kr. (tabel Vare, kolonne pris).

## Referencer
**Kursusfiler**

- 2.1.8 - Datamodellering og MySQL (slide 2-6, 9-25)
- 2.1.3 - Databehandling (slide 26-29)
- 2.1.1 Præsentation af 2. semester (slide 19)
- 2.1 (itslearning-plan, side 5, dag 8)

**Litteratur (APA)**

- W3Schools. *MySQL Tutorial / SQL Tutorial*. https://www.w3schools.com (anbefalet forberedelse jf. plan dag 8; ikke obligatorisk pensum, ingen år angivet).
- Erhvervsstyrelsen. *Om CVR*. https://datacvr.virk.dk/artikel/om-cvr (link i 2.1.8, slide 10).
