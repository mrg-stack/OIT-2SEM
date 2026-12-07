---
title: Critical Big Data Management
summary: Kritisk tilgang til Big Data: hvad data er, 5 V'er, myter, apophenia, korrelation vs. kausalitet og bias i algoritmer (Barocas & Selbst). Vigtigt for at bruge data og AI ansvarligt i analyser.
tags: Big Data, 5 V's, apophenia, correlation, causation, bias, disparate impact, Boyd & Crawford, data information knowledge, AI, data quality, governance
sources: 2.3.4 - Critical Big Data Management.pdf; Barocas, S. Selbst, A. D. (2015). Big Data's Disparate Impact.pdf; Boyd & Crawford
---
## Kernen
Big Data handler mindre om størrelse end om evnen til at søge, aggregere og krydsreferere data (Boyd & Crawford). Data er ikke neutrale: valg af data, mål og fortolkning former resultatet. Kurset lærer at se data kritisk på tre planer: **kritisk, teknisk, praktisk**.

## Teorier og modeller
### Data → information → viden

*Kilde: 2.3.4 - Critical Big Data Management, slide 3 (agenda), 14 (datum/data), 18–20 (Tuborg)*

Tuborg-eksemplet: "60 kr" er data; "steg fra 60 til 75" er information; forventningen om, at ølfustagepriser slår igennem på barpriser, er viden (data + kontekst + erfaring).

### Boyd & Crawford: Big Data = Teknologi + Analyse + Mytologi

*Kilde: 2.3.4 - Critical Big Data Management, slide 24, 40, 43; Boyd & Crawford (fuld reference ikke angivet i materialet)*

Mytologien: troen på, at flere data automatisk giver sandhed, objektivitet og præcision.

### 5 V'er

*Kilde: 2.3.4 - Critical Big Data Management, slide 134–137*

| V | Betydning |
|---|---|
| Volume | Mængden |
| Variety | Forskellige typer/formater (struktureret, tekst, billede) |
| Velocity | Hastighed data genereres/behandles |
| Variability | Betydning og format ændrer sig |
| Veracity | Troværdighed/kvalitet |

En Big Data-ressource er en samling data stillet til rådighed for analyse; Big Data er en samling *processer*, ikke et produkt. Fronter/KEA-databaser er ikke Big Data; Eurostat-arbejdsløshedsdata er.

### Fælder

*Kilde: 2.3.4 - Critical Big Data Management, slide 47 (Paul the Octopus), 54–58 (apophenia), 76 (Anderson 2008), 78 (Vigen), 84–85 (90-9-1, Nielsen 2006), 103 (MIT Sloan 2010), 106–113 (AI som anvendelseslag); Inceptionism-slidens placering ikke fastslået*

- **Apophenia**: at se mønstre, der ikke er der (A Beautiful Mind, konspirationer, Googles Inceptionism, Paul the Octopus).
- **Korrelation ≠ kausalitet**: Tyler Vigens spurious correlations (Internet Explorer vs. mordrate, pirater vs. global opvarmning). Anderson (2008): "tallene taler for sig selv" afvises – teori, forskningsdesign og fortolkning er nødvendige.
- **90-9-1-reglen** (Nielsen): 90 % lurkers, 9 % bidragydere, 1 % skabere – "users ≠ people", data repræsenterer ikke alle.
- **Kæden "mere data → indsigt → beslutning → værdi"** har huller (MIT Sloan 2010); værdi kræver lederskab.
- AI som anvendelseslag (Big Data → AI → fortolkning → handling), men de gamle problemer vender tilbage: datakvalitet, siloer, governance, metadata, legacy.

### Barocas & Selbst (2015): fem mekanismer for diskrimination i data mining

*Kilde: 2.3.4 - Critical Big Data Management, slide 117–133 (mekanisme 1 slide 120–121; 2 slide 122–124; 3 slide 125–126; proxies slide 128; bevidst diskrimination slide 132–133); Barocas & Selbst (2015) (sidetal i artiklen ikke fastslået)*

1. **Target variable og class labels** – hvordan "god" kandidat/kunde defineres.
2. **Training data** – fordomsfuld mærkning eller skæv stikprøve.
3. **Feature selection** – hvilke attributter der observeres.
4. **Proxies** – tilsyneladende neutrale kriterier, der korrelerer med beskyttede grupper.
5. **Bevidst diskrimination** skjult bag data mining.
Frugtmarked-analogien (appelsinerne udsolgt før hylden) illustrerer biased sampling.

## Begreber
- **Datum/data** – enkeltobservation/observationer.
- **Spurious correlation** – tilfældig sammenhæng uden årsag.
- **Disparate impact** – tilsyneladende neutral praksis der rammer en gruppe skævt.
- **Proxy** – variabel der indirekte afspejler følsom egenskab.
- **Data governance** – ansvar, regler og kvalitet for data.

## Eksempler
- Anvendelser: sundhed, sport (Moneyball), smart cities.
- Øvelse: London/NYC open data – hvad findes, hvad mangler, hvad kan vi lære, er det brugbart?
- Rekrutterings-AI trænet på historiske ansættelser reproducerer tidligere skævhed (mekanisme 2 og 4).

## Husk til eksamen
- Når data bruges i en case (fx CRM-data i Grant Thornton): vurder 5 V'er, kvalitet, repræsentativitet og hvad der mangler.
- Skeln kilde/empiri/antagelse/konklusion; vær kritisk over for AI-output.
- Kobling: IT-lederskab (AI-værdi), viden (data→viden), EA (data & information-laget).

## Selvtest
1. Forklar data, information og viden med et eksempel.
2. Nævn de 5 V'er.
3. Hvad er apophenia, og hvorfor er korrelation ikke kausalitet?
4. Hvad siger 90-9-1-reglen om datas repræsentativitet?
5. Beskriv Barocas & Selbsts fem mekanismer.

## Referencer

Kursusfiler:

- 2.3.4 - Critical Big Data Management.pdf (eksempler: sundhed slide 89, Moneyball slide 91; London/NYC-øvelsens slide ikke lokaliseret)
- Barocas, S. Selbst, A. D. (2015). Big Data's Disparate Impact.pdf

Litteratur:

- Barocas, S., & Selbst, A. D. (2015). Big data's disparate impact. (slide 143)
- Boyd, D., & Crawford, K. – som citeret på slide 24 (fuld reference ikke angivet).
- Anderson (2008); Nielsen (2006); MIT Sloan (2010) – som citeret på slide 76, 84–85, 103.
- Eksemplet om rekrutterings-AI under Eksempler er en anvendelse af mekanisme 2 og 4: *forslag* (ikke eksplicit i slides).
