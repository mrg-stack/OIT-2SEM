---
title: Flask, templates, 3-tier, CRUD og MySQL
summary: Hvordan en Flask-app forbinder browser, Python og database: routes, templates, 3-tier-arkitektur, REST/JSON-flow og CRUD. Koden er illustrative standardeksempler.
tags: Flask, Jinja2, templates, render_template, 3-tier architecture, REST API, JSON, CRUD, MySQL, mysql-connector, SQL, client-server, browser
sources: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf; 2.2.11 - Python som bindeled mellem bruger og data.pdf; nemlig-webapp-jenr-v1001a.zip (filoversigt)
---
## Kernen
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 2, 5, 8, 16*

Dagens spørgsmål (slide 2): **"Hvordan arbejder en webapplikation med data?"** I en **client-server**-model sender browseren forespørgsler; serveren svarer. **Flask** forbinder requests med Python-funktioner; med **templates** indsættes variable i HTML, og med en database gøres siden datadrevet. Bemærk: slides indeholder ingen færdig Flask/MySQL-kode (løsningen ligger i `nemlig-webapp-jenr-v1001a.zip`, slide 12); kodeeksemplerne herunder er illustrative standardeksempler (*Kilde: udenfor kursusmateriale – forslag*).

Dagens plan (slide 3): opsamling (browser, Python, database); demonstration og øvelse "fra MySQL til HTML i browseren"; den samlede webapplikation; opsamling og videre projektarbejde.

## Teorier og modeller
### Client-server-modellen
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 5*

Grundlaget for mange applikationer. **Klienter** sender forespørgsler, ofte via brugergrænseflader (UI); **servere** leverer ressourcer eller data som svar. Eksempel på slide: Netflix.

### Hvad gør en browser?
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 6*

Browseren (1) læser HTML-dokumentet, (2) finder referencer til CSS, billeder og andre filer, (3) henter disse ressourcer, (4) sammensætter og viser resultatet for brugeren.

### Python-pakker: Flask og mysql-connector
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 7; se også emnesiden 15-python-terminal-pip*

Flask → webserver, routing og templates; mysql-connector → forbindelse til MySQL. Begge er Python-pakker; navnet i pip og navnet i koden kan være forskellige.

### Request-flow i Flask (templates)
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 8*

1. Flask får en request. 2. Python-koden kalder `render_template`. 3. Flask henter HTML-filen fra `templates`-mappen. 4. Flask indsætter eventuelle variabler. 5. Flask sender den færdige HTML tilbage til browseren.

### 3-tier-arkitektur
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 9-10; PlantText-diagram på slide 10*

**Tier** = et lag i en logisk opbygning (slide 9). Lagene: præsentation (browser/HTML) – logik (Flask/Python, API) – data (MySQL) (jf. slide 16). Slidens sekvensdiagram (PlantText, slide 10): Bruger klikker "Hent data" → Webklient `GET /data` → REST API → `SELECT ...` mod Database → resultatsæt → API returnerer **JSON-respons** → webklienten viser data på siden.

### CRUD
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 16; SQL-mapping er udenfor kursusmateriale – almen faglig viden*

CRUD beskriver fire grundlæggende handlinger med data: **Create, Read, Update, Delete**. Almen viden om SQL: INSERT, SELECT, UPDATE, DELETE. **Fokus i dagens undervisning: Read** – at hente og vise data (slide 16).

### Debugging
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 16*

"Når noget ikke virker, undersøger vi ét lag ad gangen" – fx browser/HTML → route → SQL/forbindelse (rækkefølgen er et forslag).

### Dagens pointer
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 16*

- UI, logik og data er forskellige lag i samme webapplikation.
- Browseren sender requests, og Flask forbinder dem med Python-funktioner.
- Python kan hente data fra databasen og sende dem til en HTML-template.
- En template gør det muligt at vise forskellige data med samme HTML-struktur.

### Projektstruktur (nemlig-webapp)
*Kilde: nemlig-webapp-jenr-v1001a.zip (filoversigt; filindholdet er ikke udtrukket); gennemgås på 2.2.12, slide 12*

`app.py`, `config.py`, `requirements.txt`, `README.txt`, `.gitignore`, `templates/index.html`, `static/styles.css`, `static/app.js`, `static/images/` (produktbilleder, hero.svg, basket.svg, IMAGE_CREDITS.txt).

## Begreber
*Kilde: 2.2.12 - Udvikling af datadrevne webapplikationer.pdf, slide 5-10; "config holdes ude af git" er udenfor kursusmateriale – forslag (zip'en indeholder en .gitignore)*

- **Route**, **template** (slide 8), **Jinja2** (almen viden), **REST API** og **JSON** (slide 10), **static-mappe**, **config** (adgangsdata adskilt og ude af git – forslag).
- **Tier** (slide 9).

## Eksempler
*Kilde: udenfor kursusmateriale – forslag (illustrative standardeksempler; ikke fra slides eller zip-indhold)*

```python
from flask import Flask, render_template
import mysql.connector
from config import DB

app = Flask(__name__)

@app.route("/")
def index():
    con = mysql.connector.connect(**DB)
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT navn, pris FROM varer")
    varer = cur.fetchall()
    con.close()
    return render_template("index.html", varer=varer)

if __name__ == "__main__":
    app.run(debug=True)
```

```html
<ul>
{% for v in varer %}
  <li>{{ v.navn }} – {{ v.pris }} kr</li>
{% endfor %}
</ul>
```

```sql
INSERT INTO varer (navn, pris) VALUES ('Mælk', 12.95);
SELECT * FROM varer;
UPDATE varer SET pris = 13.50 WHERE navn = 'Mælk';
DELETE FROM varer WHERE navn = 'Mælk';
```

## Husk til eksamen
- Forklar flowet fra klik til data og tilbage, og hvilket lag der gør hvad (slide 8-10).
- Brug CRUD-begreberne og nævn parameteriserede queries (almen viden) mod SQL injection.

## Selvtest
1. Hvad gør render_template? (slide 8)
2. Tegn 3-tier-flowet. (slide 10)
3. Hvad står CRUD for og hvilket SQL-udtryk hører til hver? (slide 16)
4. Hvorfor ligger templates og static i separate mapper? (almen viden: HTML-skabeloner vs. statiske filer)
5. Hvad gør en browser, når den modtager et HTML-dokument? (slide 6)

## Referencer
**Kursusfiler**

- 2.2.12 - Udvikling af datadrevne webapplikationer.pdf
- 2.2.11 - Python som bindeled mellem bruger og data.pdf
- nemlig-webapp-jenr-v1001a.zip (filoversigt)

**Litteratur**

- Ingen litteraturreferencer angivet på slides.
