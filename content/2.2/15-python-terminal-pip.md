---
title: Python, terminal, pip/PyPI og IPO-modellen
summary: Grundlæggende værktøjer til at køre Python: terminalkommandoer, REPL, scripts, IPO-modellen (input–proces–output), moduler og pakkeinstallation.
tags: Python, terminal, command line, pip, PyPI, IPO, input process output, module, REPL, f-string, virtual environment, projektstruktur, file, http
sources: 2.2.11 - Python som bindeled mellem bruger og data.pdf; nemlig-webapp-jenr-v1001a.zip (filoversigt); tjekpunkter-jenr-v0929.zip
---
## Kernen
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 2, 16, 19, 23*

Dagens spørgsmål (slide 2): **"Hvordan forbinder logikken brugeren med data?"** Python-programmer køres fra terminalen eller en editor. Et program kan beskrives med **IPO-modellen**: Input → Process → Output (slide 16). Ekstra funktionalitet hentes som moduler/pakker (slide 19). Et Python-program består af instruktioner, der udføres i en bestemt rækkefølge; logikken kan modtage input, behandle værdier og skabe et resultat; **Flask er en Python-pakke, der forbinder browserens requests med Python-funktioner**; projektmappe, filer, terminal og VS Code skal pege på det samme projekt (slide 23).

Dagens plan (slide 3): projektstruktur, terminal og Python (8.30); øvelse: dit første Python-script; moduler, PyPI og pip; fra Python-script til webapplikation; opsamling.

## Teorier og modeller
### Tjekpunkter og statisk varekurv (genopfriskning)
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 4-7; tjekpunkter-jenr-v0929.zip*

Sidst (slide 4) oprettede I projekter med mapper og filer, byggede en simpel HTML-side, kopierede et projekt og viste en statisk indkøbskurv. Tjekpunkter (slide 5): oprette projektmappe med bevidst struktur; navngive filer korrekt (fx `index.html`); forstå forskellen på **mappe, fil og sti**; gemme filer det rigtige sted (ikke tilfældigt på skrivebordet); åbne en html-fil i browser; kunne identificere om man arbejder med **file:///** (lokal fil) eller **http://** (server).

Den statiske varekurv (slide 6): HTML kan vise varer, antal, priser og samlet pris – *fordi vi har håndkodet det*. HTML kan **ikke** selv beregne kurvens værdi, reagere på brugerens valg, hente aktuelle data eller gemme noget (persistens i browseren duer ikke). Det er motivationen for at tilføje logik i Python.

### Terminalkommandoer
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 8-10*

Mac: Terminal.app; Windows: Kommandoprompt og PowerShell – i daglig tale "en terminal" (slide 9). Terminalen er en anden måde at se mappestrukturen på (slide 8).

| Funktion | Mac (bash/zsh) | Windows (cmd/PowerShell) |
|---|---|---|
| Vis hvor du er (sti) | pwd | cd |
| Vis indhold i mappe | ls | dir |
| Gå ind i en mappe | cd mappenavn | cd mappenavn |
| Opret ny mappe | mkdir navn | mkdir navn |
| Slet en fil | rm fil.txt | del fil.txt |
| Slet en tom mappe | rmdir navn | rmdir navn |

### Python: version, REPL og script
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 11-14, 17*

- Tjek installation: `python3 --version` (slide 12; slide viser Python 3.14.6).
- **REPL / interaktivt**: `python3` starter Python uden script (slide 13): `a = 42`, `b = 8`, `a+b` → 50; `print(f"Tallene {a} plus {b} giver sammenlagt {a+b}.")`.
- Brugergrænseflader til Python (slide 14): Terminal, IDLE, Code (VS Code).
- **Script**: fil med kode, kørt fx med `python3 fil.py` *(kørselskommando: udenfor kursusmateriale – almen faglig viden)*.

### IPO-modellen
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 16-17*

"IPO (Input-Process-Output) er en klassisk model fra systemanalyse og programmering, som beskriver, hvordan et program behandler information. Et program modtager input, udfører en bearbejdning og producerer et output." Slides illustrerer med en ECTS- og kaffeberegner (kommentarerne i koden: Input = ECTS og kopper kaffe pr. dag; Processing = beregner timer og kaffeforbrug; Output = viser resultatet).

### Moduler, pip og PyPI
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 19; installationsdetaljer er udenfor kursusmateriale – almen faglig viden*

Python udvides med **moduler og pakker** (slide 19). Eksempler: `os` → arbejde med mapper og filer; **Flask** → webserver og routing; **mysql-connector** → forbindelse til database. "Det er stadig Python, der kører det hele." Det, der hentes fra pypi.org, kaldes teknisk set **pakker**, men bruges som moduler i koden.

*Almen viden:* eksterne pakker installeres med `pip install` fra **PyPI**; installationsnavn kan afvige fra importnavn (fx `mysql-connector-python` → `import mysql.connector`); afhængigheder listes i `requirements.txt` (filen findes i `nemlig-webapp-jenr-v1001a.zip`, jf. filoversigten).

### Fra script til webapplikation
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 20-21, 23*

Slides slutter med en **Flask-demonstration** ("Din egen webserver", slide 21): Flask forbinder browserens requests med Python-funktioner (slide 23). Videre i emnesiden 16-flask-crud-mysql.

## Begreber
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 5, 13, 17, 19*

- **REPL** – interaktiv Python (slide 13).
- **Script** – fil med kode (slide 17).
- **f-string** – formateret tekst `f"{a}"` (slide 13).
- **Modul/pakke**, **PyPI** (slide 19).
- **Sti, fil, mappe** (slide 5); **file:///** vs **http://** (slide 5).

## Eksempler
*Kilde: 2.2.11 - Python som bindeled mellem bruger og data.pdf, slide 13, 17 (gengivet; linjeombrydning tilpasset)*

Script fra slide 17:

```python
# ECTS- og kaffeberegner
# Input: ECTS og kopper kaffe pr. dag
# Processing: Beregner timer og kaffeforbrug
# Output: Viser resultatet på skærmen
ects = int(input("Hvor mange ECTS-point giver faget? "))
kaffe_pr_dag = int(input("Hvor mange kopper kaffe drikker du om dagen? "))
timer = ects * 27
kaffe_i_semester = kaffe_pr_dag * 100
print()
print("Faget svarer til cirka", timer, "arbejdstimer.")
print("Du kommer sandsynligvis til at drikke omkring", kaffe_i_semester, "kopper kaffe i løbet af semesteret.")
```

*Kilde: udenfor kursusmateriale – forslag:* installation af pakker til Flask-projektet:

```
pip install flask mysql-connector-python
```

## Husk til eksamen
- Forklar IPO på et konkret program (slide 16-17).
- Forklar hvorfor pip og requirements.txt gør projekter reproducerbare (almen viden).
- Forklar hvorfor statisk HTML ikke er nok (slide 6).

## Selvtest
1. Hvad er IPO? (slide 16)
2. Forskel på ls og dir? (slide 10)
3. Hvad er PyPI? (slide 19)
4. Hvorfor kan pip-navn og import-navn være forskellige? (almen viden)
5. Hvad kan en statisk HTML-varekurv ikke? (slide 6)
6. Hvordan ser man, om en side er åbnet lokalt eller via server? (slide 5)

## Referencer
**Kursusfiler**

- 2.2.11 - Python som bindeled mellem bruger og data.pdf
- nemlig-webapp-jenr-v1001a.zip (filoversigt)
- tjekpunkter-jenr-v0929.zip (filoversigt)

**Eksterne henvisninger**

- Python (docs.python.org) – introduktion, jf. forløbsplanen (2.2.pdf); pypi.org (slide 19).
- Projektstruktur-diagram: egen fremstilling via planttext.com (2025), slide 7.
