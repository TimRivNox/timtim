# M1 · Les 3 — Computationeel denken
> De AI schrijft de code, maar jij moet het probleem opsplitsen en precies zeggen wat je wil: van een vage vraag naar een uitvoerbare spec.

## Waar gaat deze les over

De centrale vraag van de avond: **"Is vliegen de voorbije eeuw veiliger geworden?"**

Je werkt de hele avond met één open dataset: *Airplane Crashes and Fatalities Since 1908*. Het patroon
van de les: **eerst is de mens de computer, daarna is de AI de computer.**

Computationeel denken is hier geen informatica-theorie, maar de vaardigheid om een AI-agent goed aan
te sturen. Er komt weinig code aan te pas: pseudocode en gewone taal. Python enkel via Claude Code in
het laatste blok.

Achter elke rij in deze dataset zitten echte mensen. We behandelen de data met respect.

## Kernbegrippen

**Computationeel denken**
Niet denken *als* een computer, maar *voor* een computer. Vier denkstappen (pijlers) die elk probleem
hanteerbaar maken:

1. **Decompositie**: een groot probleem opsplitsen in kleine, oplosbare stukken. Splits op tot elk
   blad van je "boom" één bewerking op de data is.
2. **Patroonherkenning**: gelijkenissen zien, in de data of met eerder opgeloste problemen.
   Categorieën liggen niet in de data: jij kiest ze.
3. **Abstractie**: weglaten wat voor jouw vraag niet telt, en het juiste detailniveau kiezen.
4. **Algoritme**: een eenduidige stappenreeks die altijd tot een antwoord leidt. Geen ruimte om te gokken.

**Een computer doet wat je zegt, niet wat je bedoelt**
Een AI vult de gaten in je vraag stilzwijgend zelf in, en jij merkt het niet. Daarom wordt
computationeel denken belangrijker *met* AI, niet minder.

**Het noemerprobleem**
"Minder crashes = veiliger"? Ten opzichte van wat? Om "veiliger" te meten heb je een noemer nodig,
bv. het aantal vluchten. Dat staat nergens in deze dataset.
*Voor wie al programmeert:* je kan perfect tellen per decennium, maar een telling is geen ratio.

**Pseudocode**
Een algoritme in gewone taal, met genummerde stappen, zo concreet dat iemand anders het letterlijk
kan volgen.

**Binair zoeken**
Een slimmer algoritme om in een gesorteerde lijst te zoeken: kijk in het midden en gooi de
verkeerde helft weg. Bij 5 268 rijen blijft er na 13 keer halveren één rij over. Het algoritme doet
meer dan de rekenkracht.

**Prompten is specificeren**
Wat jij niet specificeert, beslist de AI voor jou. Een goede spec zegt: data, weglaten, stappen,
output en controle.

**Beslissingslogboek**
Een tabel waarin je bijhoudt welke keuzes je maakte (en welke AI-voorstellen je verwierp), en waarom.
Het terugkerend instrument van alle projecten en de basis voor elk no-AI gesprek.

## Wat je in de les doet

1. **Opener: de lesgever is een letterlijke computer.** De groep dicteert hoe je de centrale vraag
   beantwoordt; de lesgever voert alles letterlijk uit. Je botst op de plekken waar "gewoon even
   tellen" vastloopt.
2. **De vier pijlers** en het **einddoel**: een dashboard op papier, klaar om te bouwen.
3. **Zes denkstappen** toegepast op de crashdata: decompositie, patroonherkenning, abstractie (metrokaart),
   abstractie (kolommen), algoritme, binair zoeken.
4. **Groepswerk** (3–4 personen, papier en pen of Miro/Excalidraw): jullie dashboard tekenen en beschrijven.
5. **Nu is de AI de computer:** live demo vaag vs. spec, daarna jullie ontwerp omzetten in een prompt.
6. **Afsluiting.**

## Opdrachten

### Opdracht: teken en beschrijf jullie dashboard
- **Wat:** één dashboard dat de centrale vraag beantwoordt, volledig op papier uitgetekend en beschreven,
  in vier stappen (één per pijler):
  1. *Decompositie:* splits de centrale vraag op. Elk blad wordt een grafiek of KPI.
  2. *Patroonherkenning:* categorieën nodig? Leg ze vast (max. 6), samen met de regel om in te delen.
  3. *Abstractie:* per element: welke kolommen, welke filters, wat laat je weg?
  4. *Algoritme:* per element: welke stappen? En wat bij lege of rare waarden?
- **Klaar als:** een ander groepje jullie dashboard kan uitleggen zonder iets te vragen. Teken de
  lay-out, en schrijf bij elk element de specificaties.
- **Hint 1 (duwtje):** begin met de boom. Wat moet je weten om "veiliger" te kunnen zeggen?
- **Hint 2 (concreter):** markeer in je boom de bladeren die je *niet* uit de data kan halen. Dat
  ontdekken is de helft van het werk.
- **Hint 3 (bijna de oplossing):** loop je ontwerp na met de vijf vragen: data (welk bestand, welke
  kolommen, welk formaat?), weglaten (welke rijen of details tellen niet mee?), stappen (in welke
  volgorde, wat bij lege of rare waarden?), output (welke grafieken en KPI's, waar, voor wie?),
  controle (hoe weet je dat het resultaat klopt?).
- **Veelgemaakte fouten:**
  - "Tel per jaar" schrijven terwijl er geen jaarkolom is: `Date` is tekst in Amerikaans formaat (`09/17/1908`).
  - "De doden" zonder te zeggen of je `Fatalities`, `Ground` of beide bedoelt.
  - Minder crashes gelijkstellen aan veiliger (noemerprobleem).
  - Categorieën voor oorzaken zonder indeelregel: wat doe je met "Mechanical failure *or possibly* shot down"?
  - Niets zeggen over militaire vluchten, of over lege waarden.

### Opdracht (optioneel): controleer je spec met Claude Design
- **Wat:** geef Claude enkel jullie geschreven specs (zonder foto), laat er een mockup van maken, en leg
  die naast jullie eigen schets.
- **Klaar als:** jullie een lijst hebben van de verschillen tussen mockup en schets.
- **Hint 1:** eerst zelf tekenen: jullie denken na en beslissen, daar draait de oefening om.
- **Hint 2:** vraag Claude om elke plek te markeren waar het zelf iets moest invullen.
- **Hint 3:** elk verschil = een gat in jullie spec. Vul de spec aan, niet de tekening.
- **Veelgemaakte fouten:** Claude Design gebruiken om het ontwerp te *maken* in plaats van te *controleren*.

### Opdracht: laat Claude vragen stellen in plaats van gokken
- **Wat:** in een **aparte map** met de crash-CSV (los van je Streamlit-repo): maak een foto van jullie
  ontwerp, zet ontwerp + specificaties om in een prompt, sluit af met de verplichte slotzin, beantwoord
  Claudes vragen, laat pas dan bouwen, en noteer je keuzes in het beslissingslogboek.
- **Klaar als:** Claude heeft een app gebouwd na al jullie antwoorden, en `beslissingslogboek.md` bevat
  een tabel *vraag | voorstel van Claude | onze keuze | waarom*.
- **Hint 1:** de foto kan je rechtstreeks in Claude Code plakken of slepen. Zorg dat de tekst leesbaar is.
- **Hint 2:** de slotzin is verplicht: "Stel ons eerst een vraag op elke plek waar je zelf een aanname
  zou maken. Begin pas met bouwen als alle vragen beantwoord zijn."
- **Hint 3:** vergelijk de vragen van Claude met jullie checklist. Vraagt Claude iets wat jullie spec al
  had moeten zeggen? Dan hoort het antwoord ook in het logboek.
- **Veelgemaakte fouten:**
  - De slotzin weglaten, waardoor Claude meteen begint te bouwen en zelf gokt.
  - Antwoorden geven maar ze niet noteren.
  - In de map van je Streamlit-app van de vorige les werken.

## Commando's en prompts uit de les

**Vaag** (live demo):
```text
Maak een grafiek over vliegtuigcrashes.
```

**Spec** (live demo):
```text
Bouw een Streamlit-app op basis van Airplane_Crashes_and_Fatalities_Since_1908.csv.
- Data: lees de crash-CSV; jaar = laatste 4 tekens van Date.
- Weglaten: rijen waar Operator begint met "Military".
- Stappen: per decennium het aantal crashes en de som van Fatalities.
- Output: twee staafgrafieken naast elkaar.
- Controle: toon hoeveel rijen werden uitgesloten.
```
Vraag bij de vage prompt: wat heeft de AI zelf ingevuld? Klopt dat met wat jij wou?

**Prompt · sjabloon** (met jullie foto erbij):
```text
Bijgevoegd: ons dashboardontwerp (foto).
Bouw dit als Streamlit-app op basis van Airplane_Crashes_and_Fatalities_Since_1908.csv.
[ jullie specificaties per element ]

Stel ons eerst een vraag op elke plek waar je zelf een aanname zou maken. Begin pas met bouwen als alle vragen beantwoord zijn.
```

**Na het bouwen · beslissingslogboek**
```text
Vat samen welke vragen je ons stelde en wat we telkens kozen.
Voeg dat toe aan beslissingslogboek.md als tabel: vraag | voorstel van Claude | onze keuze | waarom.
Maak het bestand aan als het nog niet bestaat.
```

**Claude Design · als controle**
```text
Hieronder staan onze geschreven specificaties voor een dashboard. Maak er een mockup van.
Markeer duidelijk elke plek waar je zelf iets moest invullen, omdat onze specificaties het niet zeiden.

[plak hier jullie specificaties]
```

**Pseudocode uit de les · aantal crashes per decennium**
```text
1. Open het CSV-bestand
2. Voor elke rij:
   2a. neem de laatste 4 tekens van Date
   2b. zet ze om naar een getal: jaar
   2c. decennium = jaar // 10 × 10
   2d. tel 1 op bij dat decennium
3. Sorteer de decennia van oud naar nieuw
4. Toon decennium en aantal
```

## Echte cijfers uit de dataset

Bestand: `Airplane_Crashes_and_Fatalities_Since_1908.csv` (volledige versie).

| | |
|---|---|
| Crashes (rijen) | 5 268 |
| Periode | 17/09/1908 – 08/06/2009 (101 jaar) |
| Kolommen | 14: index, Date, Time, Location, Operator, Flight #, Route, Type, Registration, cn/In, Aboard, Fatalities, Ground, Summary |
| Doden (`Fatalities`) | 105 479 |
| Lege `Time`-waarden | 2 219 van 5 268 |
| Militaire vluchten (`Military - ...`) | ±15 % van de rijen |
| Crashes jaren '70 / '80 / '90 | 837 / 717 / 775 |
| Binair zoeken | 13 stappen in plaats van 5 268 |

- `Time` is niet eenduidig: `c: 1:00`, `12'20`, `18.40`.
- Vrije tekst is zelden proper: "Near Jambol, Bulgeria" (met typfout).
- `data/locations.csv` bevat gegeocodeerde coördinaten voor 756 crashes (koppelen via `id` = `index`),
  enkel als optionele uitbreiding.
- Het aantal crashes per decennium blijft rond 700–840 tussen 1970 en 2000, terwijl het aantal vluchten
  sterk steeg. Een ingekorte versie van de dataset (tot 1991) toont een valse daling in de jaren '80;
  die wordt daarom niet gebruikt.

## Extra uitleg

**Decompositie als boom**
```text
# Is vliegen veiliger geworden?
- Hoeveel crashes per decennium?
  - Hoe haal ik het jaar uit Date?
  - Tellen we militaire vluchten mee?
- Hoeveel doden per decennium?
  - Fatalities, Ground, of beide?
- Hoeveel vluchten per decennium?
  - → staat niet in onze data!
```
Elk blad van je boom wordt één grafiek of één KPI op je dashboard.

**Abstractie: de metrokaart van Londen (1931)**
Harry Beck gooide afstanden en bochten overboord en hield enkel stations, lijnen en overstappen over.
Geografisch "fout", en net daarom bruikbaar. Hetzelfde met `Location`: vrije tekst ("Near Jambol,
Bulgeria"), land (Bulgaria) of coördinaten (42.48, 26.50). "Welk continent?" vraagt geen coördinaten.
"Crashes bij luchthavens?" wel.

**Abstractie op kolommen**
Voor de deelvraag "Sterven er per decennium minder mensen per crash?" volstaan vier van de veertien
kolommen: `Date`, `Operator`, `Aboard`, `Fatalities`. Minder kolommen = minder om te controleren = minder
om fout te doen.

**Patroonherkenning: categorieën zijn een keuze**
Echte `Summary`-teksten: "Crashed on approach. Icing." · "Shot down by a surface-to-air missile." ·
"Crashed shortly after takeoff. Mechanical failure or possibly shot down." Twee groepjes, twee
indelingen: beide kunnen kloppen. Belangrijk is dat je de indeelregel opschrijft.

**Algoritme: waar loopt het vast?**
Twee crashes met evenveel doden? Een lege `Fatalities`? Schrijf op wat er dan moet gebeuren. Een
algoritme laat geen ruimte om te gokken.

**Analogie**
Een recept voor iemand die nog nooit gekookt heeft: "een snuifje zout" werkt niet, "2 gram zout" wel.
Een AI is die kok: zeer snel, maar hij vult "een snuifje" zelf in.

**Meer lezen**
- BBC Bitesize, Introduction to computational thinking (https://www.bbc.co.uk/bitesize/guides/zp92mp3/revision/1)
- Wikipedia, Tube map (https://en.wikipedia.org/wiki/Tube_map)
- Wikipedia, Binary search (https://en.wikipedia.org/wiki/Binary_search_algorithm)

## Verdieping (optioneel, thuis)

- Maak een tweede tak van je boom uit (bv. doden per crash) tot op het niveau van pseudocode.
- Deel 20 willekeurige `Summary`-teksten in in max. 6 oorzaak-categorieën. Schrijf de indeelregel op en
  laat iemand anders dezelfde teksten indelen met jouw regel. Komen jullie op hetzelfde uit?
- Koppel `data/locations.csv` aan de crashes en bedenk wat je op een kaart zou willen tonen.

## Veelgestelde vragen

**Waarom op papier, als de AI toch de code schrijft?**
Omdat de AI enkel kan bouwen wat jij specificeert. Op papier zie je sneller waar je spec gaten heeft.

**Is vliegen nu veiliger geworden of niet?**
Met deze dataset alleen kan je dat niet eerlijk zeggen: het aantal vluchten (de noemer) ontbreekt. Het
aantal crashes daalt nauwelijks, terwijl het aantal vluchten explodeerde.

**Moeten we militaire vluchten weglaten?**
Dat is een keuze, geen vaste regel. Beslis het, schrijf het op in je spec en je logboek, en toon in de
app hoeveel rijen je uitsloot.

**Hoe haal ik het jaar uit `Date`?**
`Date` is tekst in het formaat `MM/DD/YYYY`. In de voorbeeldspec: de laatste 4 tekens. Schrijf het
expliciet in je spec, anders kiest de AI zelf.

**Mogen we Miro of Excalidraw gebruiken in plaats van papier?**
Ja. Excalidraw (gratis, geen account), draw.io, tldraw of Miro/FigJam werken ook. Tip: een tekstexport
(JSON bij Excalidraw, XML bij draw.io) geeft Claude de exacte labels.

**Wat als Claude te veel vragen stelt?**
Goed nieuws: elke vraag is een plek waar Claude anders had gegokt. Beantwoord ze, en noteer de antwoorden.

**Wat komt er hierna?**
In de volgende les komen agents aan bod: computationeel denken in een lus. Je werkt verder in dezelfde
map met dezelfde crash-CSV, dus hou die bij.
