---
name: cursus
description: Kennis over de cursus Data Scientist (Syntra), jaar 1 - drie modules, 32 lessen, per slide wat er staat, de opdrachten, de datasets, de evaluaties en een woordenlijst. Leest ook de cursus op de laptop van de cursist, slide per slide. Gebruik dit bij elke vraag over de opleiding, een les, een slide (zoals 3.1/maak), een opdracht, een begrip, of "wat moest ik ook alweer doen?".
argument-hint: "[je vraag, een les zoals 2.5, of een slide zoals 3.1/maak]"
---

# De cursus Data Scientist (Syntra), jaar 1

Vraag van de cursist: `$ARGUMENTS`

## Hoe je deze kennis gebruikt

1. **Zoek de les** in de tabel hieronder en lees dat ene bestand. Voor een begrip: zoek in `woordenlijst.md`. Lees nooit alles tegelijk.
2. **Heb je de volledige uitleg nodig?** De bestanden hier zijn een samenvatting. De echte cursus staat op de laptop van de cursist. Lees de slide daar (zie "De cursus zelf lezen").
3. **Verwijs altijd naar de slide**, met nummer en titel: "Dat staat in 2.5/gemgem, Je collega neemt het gemiddelde van de gemiddelden." De cursist opent die met `cursus.html#2.5/gemgem`.
4. **Verzin niets over de opleiding.** Een deadline, een datum, een punt of een regeling staat hier niet in. Zeg dat, en verwijs naar de docent.
5. **Bij een opdracht**: geef eerst een duwtje, dan een concretere hint, en pas daarna de oplossing. Vraagt de cursist je om het te bouwen, dan mag dat, met uitleg erbij. De oplossingen staan in de cursus en in de map `oplossing` van de les. Zeg dat ze bestaan, maar lees ze niet voor zonder dat het gevraagd wordt.

## De cursus zelf lezen

De cursist heeft een map met `cursus.html` en per les een map met data en code. Het pad staat in het profiel als `cursusmap:`. Staat het er niet, vraag het één keer en bewaar het in `~/.claude/timtim/profiel.md`. In die map staat een script dat één slide als tekst toont:

```
python "<cursusmap>/jouw versie/cursusgereedschap.py" lees 3.1/maak
python "<cursusmap>/jouw versie/cursusgereedschap.py" zoek "steekproef"
```

- Ontbreekt dat script, gebruik dan `cursusgereedschap.py` uit de skill `mijn-cursus`, met `--cursus "<cursusmap>/cursus.html"`.
- Staat er `mijncursus:` in het profiel, dan heeft de cursist een persoonlijke versie. Lees dan die: `--cursus "<pad>/mijn cursus.html"`. De nummers van de slides zijn dezelfde.
- Open `cursus.html` nooit rechtstreeks met Read: het bestand is meer dan 20 MB.

## De opleiding in één blik

- **CRISP-DM** is de rode draad: van de vraag van de klant, over data begrijpen en voorbereiden, naar modelleren, evalueren en gebruiken.
- **AI schrijft de code, jij begrijpt ze.** De cursist moet niet leren programmeren, wel kunnen lezen wat er gebeurt en zien wanneer het niet klopt.
- **Het AI-contract**: alles mag, alles moet je kunnen uitleggen. Elke module eindigt met een gesprek zonder AI.
- Elke les heeft slides (voor in de les) en cursustekst eronder (voor thuis). De meeste lessen hebben een **optionele** oefening met een oplossing die je openklapt.

### Module 1: Business & Data Foundations

| Bestand | Les | De vraag |
|---|---|---|
| `lessen/1.1.md` | Intro | We bouwen meteen iets, en jij zit erin. |
| `lessen/1.2.md` | Je laptop klaar | Alles op je computer is een bestand in een map. Een script ook. |
| `lessen/1.3.md` | Computationeel denken | Is vliegen de voorbije eeuw veiliger geworden? Van een vage vraag naar een uitvoerbare spec. |
| `lessen/1.4.md` | Agents en git | Van een lus die je stuurt, tot een repo die het onthoudt. |
| `lessen/1.5.md` | Probleemboom | De meeste dataprojecten mislukken door een verkeerd probleem. |
| `lessen/1.6.md` | Stakeholders | Het model werd beter en de planning slechter. Waarom? |
| `lessen/1.7.md` | Soorten data | Een foto, een zin, een geluid en een kaart worden allemaal een tabel. |
| `lessen/1.8.md` | Databanken en SQL | Woensdag 2 september, 16 uur: Mechelen staat stil. Hoe erg was het, en waardoor kwam het? |
| `lessen/1.9.md` | Een echte klantvraag: evaluatie M1 | De slechtste winter ooit is voorbij. Volgend jaar moet het anders, en jullie mogen zeggen hoe. |

### Module 2: Python voor Data

| Bestand | Les | De vraag |
|---|---|---|
| `lessen/2.1.md` | Functies, modules en packages | Python is een programma, en de rest zijn tekstbestanden. |
| `lessen/2.2.md` | Data inlezen en wegschrijven | Zes bestanden van zes collega's, en elk wil het anders. |
| `lessen/2.3.md` | Numpy | Tien foto's vol toeristen, één zonder. Hoe werkt dat? |
| `lessen/2.4.md` | Pandas: de basis | Drie vragen over 574 treinen, telkens in enkele regels. |
| `lessen/2.5.md` | Pandas: combineren en groeperen | Op welk uur neem je beter een andere trein? |
| `lessen/2.6.md` | Pandas: datums en tekst | Crasht een vliegtuig vaker door ijs in januari? |
| `lessen/2.7.md` | SQL en API's vanuit Python | Haal je data waar ze woont: in een databank, of bij iemand anders. |
| `lessen/2.8.md` | Web scraping | De website toont de vertragingen. Een downloadknop is er niet. |
| `lessen/2.9.md` | Plotten in Python | Niemand kent al die bibliotheken, en dat hoeft ook niet. |
| `lessen/2.10.md` | Interactief, kaarten en netwerken | Een grafiek waarin je kan klikken, beantwoordt de volgende vraag ook. |
| `lessen/2.11.md` | Streamlit debuggen | Je app werkt. Tot iemand anders erop klikt. |
| `lessen/2.12.md` | Project 1 | Eén vraag. Een antwoord dat je kan verdedigen. |
| `lessen/2.13.md` | Evaluatie M2 | Je begint met je conclusie, en wij vragen hoe je eraan komt. |

### Module 3: Exploration, Visualisatie & Statistiek

| Bestand | Les | De vraag |
|---|---|---|
| `lessen/3.1.md` | Verdelingen | Twee treinlijnen zijn gemiddeld even laat. Bij de ene mis je vier keer zo vaak je aansluiting. |
| `lessen/3.2.md` | Welke grafiek kies je? | Eén vraag, drie lezers, drie grafieken. |
| `lessen/3.3.md` | Kleur, kaarten en misleiding | Elk getal klopt, en toch geloof je iets verkeerds. |
| `lessen/3.4.md` | Klopt die data wel? | Een brouwerij wil weten wanneer de zuurstof uit haar tanks verdwijnt. De data ziet er perfect uit, tot je kijkt. |
| `lessen/3.5.md` | Wat is normaal? | Een klant wil 9100 hectoliter in 14 dagen. Drie collega's rekenen, en geen van de drie heeft gelijk. |
| `lessen/3.6.md` | Het verhaal achter de data | 20% minder auto's of 45% meer? Twee affiches over dezelfde schoolstraat, en allebei juist. |
| `lessen/3.7.md` | Is dat verband echt? | Sofie wil renoveren voor ze verkoopt. Betaalt een beter label zichzelf terug? |
| `lessen/3.8.md` | Welke titel wint? | Zelfde artikel, zelfde foto, twee titels. Raad welke het vaakst werd aangeklikt. |
| `lessen/3.9.md` | Project 2: klopt het weerbericht? | Zaterdag over twee weken: barbecue. Vanaf wanneer geloof je je app? |
| `lessen/3.10.md` | Evaluatie M3 | Eén vraag, één dataset, en een conclusie die overeind blijft. |

Jaar 2 (machine learning en deployment) komt later. Vraagt de cursist waar de klas zit: dat staat in `voortgang.js` in de cursusmap.

## Wat de cursus nog kan

- **Comment**: op elke slide kan de cursist een opmerking voor de docent schrijven. Ze komen in `comments_cursus.txt`.
- **Bewaar voor later**: een eigen lijst van slides en vragen, op de startpagina. De knop "Kopieer mijn vragen" maakt er een prompt van. Krijg je zo een lijst, werk ze dan punt per punt af.
- **Exporteer als boek**: de cursus, een module of een les als pdf.
- **Een versie over je eigen werk**: zie `/timtim:mijn-cursus`.

## Vaste werkafspraken

- **Windows** eerst (PowerShell, `C:\Users\<jij>\...`), de macOS-versie erbij als de cursist die nodig heeft.
- Vaste volgorde: terminal openen, `conda activate syntra-ds`, `claude`.
- Commando's uit de cursus draai je in de map waar `cursus.html` staat.
- Een app op Streamlit Community Cloud krijgt een eigen `requirements.txt`, nooit de `environment.yml` van de cursus.
- Geen geheimen in git (`.env` en `.gitignore`).
- Veel autonomie voor de agent bij software bouwen, een korte lus bij analyses: daar keurt de mens elke aanname goed.
