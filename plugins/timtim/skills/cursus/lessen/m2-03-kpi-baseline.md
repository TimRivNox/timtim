# M2 Discover · Les 3 — KPI's, baseline en waarde in euro's · scope & aannames

> **NOOT (gecontroleerd op 01/12/2026): dit deck zit nog niet in het huidige cursusmateriaal.** De map `09 kpi & baseline/` (deck, `brouwerij-case/` met apps en `projectfiche.md`) bestaat niet meer in DS1; enkel in oude verwijzingen (o.a. de briefs van `10 soorten data` en `fun-15-minutes/03 modellen`). `09` is nu `09 pitch & evaluatie` (enkel `rubrics.html/.pdf`). De inhoud hieronder is dus onbevestigd en kan sterk veranderen: gebruik ze enkel als achtergrond en beloof cursisten niets (ook de brouwerij-cijfers, apps en prompts-bestanden hieronder zijn niet meer terug te vinden).
>
> Wat er wél is (en waar de onderwerpen nu aan bod komen):
> - Het cursusplan (`01 intro/cursusplan-jaar1.md`) noemt avond 11 nog steeds "Project: KPI's, baseline, waarde in euro's · scope & aannames expliciet maken". Het stakeholders-deck eindigt met de brug "Volgende keer maken we het meetbaar: KPI's, baseline, en wat het waard is in euro's; scope en aannames expliciet maken".
> - In het stakeholders-klantproject (les 10) zit al een eerste versie: `voorstel.md` vraagt het probleem in één zin met een eerste waarde, afbakening (wat zit er niet in), aannames en risico's met controle, een snel meetbare eerste stap, en kost en opbrengst met een scenario "tegenvallend" (terugverdientijd). `logboek.md` houdt aannames bij die nog niet bevestigd zijn. Het deck laat ook de afweging zien tussen wachtrij (performance), kost en complexiteit.
> - Het businesscase-deck (zie `m2-07-businesscase.md`) behandelt het probleem in euro's en uren (illustratieve schatting), afbakening, risico's en een eerste stap.
> - De rubric (`09 pitch & evaluatie`) beoordeelt onder meer "probleemomschrijving: wat is het waard?" en "kwaliteit van de businesscase: afbakening, risico's en een eerste stap".
> - Er is geen apart materiaal gevonden voor KPI's (drie lagen, tegengewicht), baseline (huidige werking met mensen, simpele regel) of aannamelog.

> Wanneer is dit project geslaagd? Maak pijn meetbaar: kies KPI's, leg de baseline vast, schat de waarde in euro's en schrijf je scope en aannames op.

## Waar gaat deze les over

Vorige les haalde je de pijn op bij mensen. Vandaag zet je er getallen op. Het faalpatroon uit de probleemboom-les staat centraal: *geen duidelijk succescriterium*.

Rode draad is een Belgische brouwerij (echte data, geanonimiseerd: de bieren heten *Bier A, B, C…*). Twee invalshoeken:
1. **Capaciteit van de gisttanks**: genoeg tanks om altijd te kunnen leveren, zonder miljoenen in staal te steken.
2. **CO2-recuperatie en O2-meting**: tijdens de gisting komt CO2 vrij die je kan opvangen, als je op het juiste moment omschakelt.

De les volgt vijf stappen: **KPI's → baseline → waarde in € → scope & aannames → projectfiche**. Elk getal op de slides krijgt een label: **gemeten** (uit de data van de brouwerij), **bron** (uit een externe bron, met link) of **aanname** (een inschatting, en zo behandel je het ook).

De les is semi hands-on: de data, twee Streamlit-apps en de prompts staan in de werkmap `brouwerij-case/`. Draaien mag, maar hoeft niet. Je vertrekt met een ingevulde `projectfiche.md`, de basis voor je businesscase en je pitch aan het einde van de module.

## Kernbegrippen

**Metriek**
Alles wat je kan meten, bv. de gemiddelde temperatuur in tank 7 of het aantal metingen per dag.

**KPI (key performance indicator)**
Een metriek waarop iemand een beslissing neemt, met een doel. Bv. het aandeel brouwsels dat op tijd een vrije tank vindt, doel 98 %. De test: *wie verandert wat als dit getal morgen slechter is?* Niemand? Dan is het een metriek, geen KPI.

**Drie lagen van KPI's**
- *Model*: hoe goed voorspelt het? (fout op de voorspelde gistduur, in uren; kijkt: de data scientist)
- *Operationeel*: loopt de brouwerij beter? (aandeel brouwsels dat op tijd een vrije tank vindt; kijkt: brouwmeester, planner)
- *Business*: wat levert het op? (gemiste verkoop door lege voorraad, in €; kijkt: directie)

Een model dat 2 uur nauwkeuriger wordt, is pas waardevol als de planning daardoor verandert.

**Capaciteitsdriehoek**
Capaciteit (genoeg tanks), eenvoud (vaste tanks per bier) en levering (elk bier altijd op voorraad): kies er twee. Weinig tanks + eenvoud → je mist leveringen. Weinig tanks + levering → een complexe planning.

**Tegengewicht-KPI**
Een tweede KPI die bewaakt wat niet slechter mag worden. Stuur je enkel op bezetting van de tanks, dan verdwijnt je buffer; daarom zet je er "dagen zonder voorraad" tegenover.

**Wet van Goodhart**
Zodra een cijfer een doel wordt, meet het niet meer goed. Beloon je 95 % bezetting, dan verdwijnt de buffer die je nodig hebt voor de piek.

**Baseline**
Wat er vandaag gebeurt, *met de mensen erbij*. Niet "zonder model", maar de huidige werking. In de brouwerij: de PLC schakelt standaard om, en bij storingen nemen operatoren over. Die ingrepen horen bij de baseline.

**Drie mogelijke baselines**
- *Vandaag*: de huidige werking (hier: PLC + operatoren met 4 gedeelde meters).
- *Simpele regel*: bv. "schakel per bier om na een vaste tijd". Kost niets, soms verrassend goed.
- *Perfecte meting*: het plafond, meer kan je nooit winnen.

Een voorstel moet minstens de eerste twee verslaan. Het verschil tussen "vandaag" en "perfect" is de maximale winst.

**PLC**
De computer die een installatie stuurt (hier: Siemens Step7).

**ppm**
Deeltjes per miljoen: de eenheid van de O2-metingen.

**Waardeboom**
Waarde per jaar = verbetering × volume × prijs per eenheid. Splits verder tot elk blad een getal is dat je kan checken.

**Drie scenario's**
Pessimistisch, realistisch, optimistisch: dezelfde waardeboom met andere aannames. Eerlijker dan één getal.

**Terugverdientijd**
Kost gedeeld door waarde per jaar: na hoeveel jaar is de investering terugverdiend?

**Scope**
Wat je wél en vooral wat je níet doet. Ook: waar stopt het systeem en neemt een mens over?

**Aannamelog**
Een tabel met vijf kolommen: aanname · waarom denken we dit? · hoe checken we het? · wat als ze fout is? · status. Zelfde idee als het beslissingslogboek van je project.

**Projectfiche**
Het template `projectfiche.md` met zes secties: probleem, KPI's, baseline, waarde in euro's, scope, aannamelog.

**Voor wie al programmeert:** de bezettingsgrafiek telt per uur hoeveel *verschillende* tanks bezet zijn (gisting + lagering). Lots die over de rand van de export lopen, ontbreken; daarom wordt enkel de stabiele periode 15/06–15/08 gebruikt.

## Wat je in de les doet

1. Opener: een brouwerij, 43 tanks en één vraag: wanneer zijn we geslaagd?
2. KPI's en de capaciteitsdriehoek, met een echte bezettingsgrafiek en een uitsnede uit de tanksimulator. Klasgesprek: welke drie KPI's geef jij de brouwmeester?
3. Baseline: het CO2-proces, gedeelde O2-meters, en waarom de operatoren bij de baseline horen.
4. Waarde in euro's: samen rekenen op een bierkaartje, kosten, drie scenario's, en de grootste aanname.
5. Scope en aannames: wat je niet doet, waar de operator overneemt, vier aannames die fout bleken, het aannamelog, Claude als advocaat van de duivel.
6. Projectwerk in groepjes van 3–4 (50'): vul de projectfiche in.
7. Afsluiting: elk groepje één getal.

## Opdrachten

### Opdracht: welke drie KPI's geef jij de brouwmeester? (klasgesprek, 5')

- **Wat:** kies één KPI per laag (model, operationeel, business), geef elke KPI een tegengewicht, en zeg wie er met elke KPI een beslissing neemt, en welke.
- **Klaar als:** je drie KPI's hebt, elk met tegengewicht en een beslisser.
- **Hint 1:** stel bij elke KPI de test: wie verandert wat als dit getal morgen slechter is?
- **Hint 2:** bekijk de drie hoeken van de driehoek. Als je KPI één hoek beloont, welke hoek betaalt dan?
- **Hint 3:** de slides geven per hoek een paar: bezetting (%) ↔ dagen zonder voorraad; wissels van bier per tank per maand ↔ aantal extra tanks nodig; leveringsgraad (%) ↔ voorraad bier in €.
- **Veelgemaakte fout:** een KPI die niemand gebruikt. *Betrapt? Schrap hem.*

### Opdracht: de projectfiche invullen (projectwerk, groepjes van 3–4)

- **Wat:** kies een invalshoek en vul `projectfiche.md` in. Het menu:
  - *Tanks*: hoeveel tanks, vast of gedeeld? (data + app)
  - *CO2 en O2*: meer meters, een model, of een simpele regel? (data + app)
  - *Etiketten en kapsules*: beperkte edities; te veel besteld is afval, te weinig is gemiste verkoop. (enkel de case)
  - *Bottellijn*: welk bier wanneer bottelen, met zo weinig omstellingen als mogelijk? (enkel de case)
  - *Je eigen probleem*: de probleemboom en stakeholders van de vorige lessen. Een aanrader, want deze fiche wordt je businesscase en je pitch.

  Beantwoord vijf vragen: welke beslissing verandert er, en wie neemt ze? Welke KPI's, op drie niveaus, met tegengewicht? Wat is de baseline, systeem én mensen? Wat is het waard, in drie scenario's? Wat is de scope, en welke aannames zijn het riskantst?
- **Klaar als:** alle zes secties van de fiche ingevuld zijn en elk getal gemarkeerd is als **(gemeten)**, **(bron: …)** of **(aanname)**.
- **Hint 1:** begin bij sectie 1: wie beslist er iets anders als dit project slaagt? Zonder antwoord daarop heb je nog geen KPI.
- **Hint 2:** bij de baseline: beschrijf niet enkel het systeem, maar ook wie er vandaag manueel bijstuurt. En zoek een simpele regel die elk voorstel minstens moet verslaan.
- **Hint 3:** bij de waarde: vul eerst de tabel voor het realistische scenario (verbetering × volume × prijs), en varieer dan één input tegelijk voor het pessimistische en optimistische scenario. Zet de kost ernaast en reken de terugverdientijd uit. Laat prompt 3 uit `prompts.md` je eerst bevragen vóór Claude de fiche invult.
- **Veelgemaakte fouten:**
  - Een modelscore als enige KPI.
  - Een baseline "zonder model" in plaats van de huidige werking met de mensen erbij.
  - Eén getal in plaats van drie scenario's.
  - Getallen zonder label: dan weet niemand wat gemeten is en wat gegokt.
  - Een scope zonder "níet".

### Opdracht: Claude als advocaat van de duivel

- **Wat:** plak je projectfiche onder de advocaat-van-de-duivel-prompt en laat Claude je drie zwakste aannames zoeken.
- **Klaar als:** je voor elke aanname weet hoe je ze deze week goedkoop kan checken, en ze in je aannamelog staat.
- **Hint 1:** een taalmodel is standaard vriendelijk. Vraag expliciet om tegenspraak.
- **Hint 2:** sorteer je aannamelog op "wat als ze fout is?" en check de bovenste eerst.
- **Hint 3:** in de CO2-case is de grootste aanname de laatste stap: opgevangen CO2 is enkel geld waard als de brouwerij anders CO2 koopt of kan verkopen.
- **Veelgemaakte fout:** Claude laten cijfers verzinnen. De prompt vraagt het expliciet: vraag het als je een getal nodig hebt.

## Prompts en commando's uit de les

Alle prompts staan ook in `brouwerij-case/prompts.md`. Kopieer ze naar Claude Code, in de map `brouwerij-case/` (of je eigen projectmap).

1. Reken de waardeboom na:

```
Ik schat de waarde van een project in een brouwerij. Waarde per jaar = volume gebrouwen (hL per jaar) × CO2 per hL (kg) × extra aandeel gerecupereerd × prijs per kg CO2. Inputs: 889 080 hL per jaar (gemeten), 4 kg CO2 per hL (bron: Atlas Copco), +10 procentpunt recuperatie (aanname), 0,27 euro per kg CO2 (aanname op basis van IMARC). Kost: 33 extra O2-analyzers van 15 000 euro (aanname). Reken de waarde per jaar en de terugverdientijd uit, stap voor stap zodat ik het kan narekenen. Maak daarna een tabel met een pessimistisch, realistisch en optimistisch scenario, en zeg welke input het resultaat het sterkst beïnvloedt.
```

2. Advocaat van de duivel:

```
Hieronder staat mijn projectfiche. Speel advocaat van de duivel: zoek de drie aannames die het project het hardst raken als ze fout blijken. Geef per aanname waarom ze twijfelachtig is, hoe ik ze deze week goedkoop kan checken, en wat er met de waarde in euro's gebeurt als ze fout is. Verzin geen cijfers: vraag het als je een getal nodig hebt dat niet in de fiche staat.

[plak hier projectfiche.md]
```

3. Vul de projectfiche in met Claude als sparringpartner:

```
Help me projectfiche.md invullen voor dit probleem: [één zin uit je probleemboom]. Stel me eerst één voor één vragen over: wie met de KPI een beslissing neemt, hoe het vandaag loopt (inclusief wie manueel bijstuurt), en welke volumes en prijzen ik ken. Vul pas daarna de fiche in, en markeer elk getal als gemeten, bron of aanname.
```

4. (Optioneel) Reken de tankbezetting zelf na:

```
In data/gisting.csv en data/lagering.csv (scheidingsteken ;) staat per lot de tank (CCT_tank), het begin en het einde. Bereken per uur tussen 1 juni en 1 september 2026 hoeveel verschillende tanks bezet zijn, en maak daar een lijngrafiek van. Geef het gemiddelde, het 95e percentiel en het maximum, en per tank het percentage van de tijd dat hij bezet is. Leg uit hoe je lots behandelt die over de periodegrens lopen.
```

De apps draaien (optioneel, in de omgeving `syntra-ds`, vanuit de map `brouwerij-case`). Tanksimulator:

```
cd apps\tanksimulator
streamlit run app.py
```

CO2-model (de eerste berekening duurt enkele minuten; klik in de zijbalk op *Start berekening*):

```
cd apps\co2-model
streamlit run streamlit_app.py
```

Het CO2-model heeft `scipy` nodig. Ontbreekt het, installeer het dan:

```
conda install -n syntra-ds scipy
```

Of werk je omgeving bij met het nieuwe `environment.yml`:

```
conda env update -f environment.yml --prune
```

Data inlezen in Python (uit de README van de case):

```python
import pandas as pd
lots = pd.read_csv("data/gisting.csv", sep=";", parse_dates=["begin_time", "end_time"])
pi = pd.read_parquet("data/co2_tanks.parquet")
```

## Echte cijfers uit de case

**Gemeten (data van de brouwerij):**
- Gebrouwen in 2025: **889 080 hL** (maandcijfers tussen 55 333 en 87 185 hL).
- **43** cilindrisch-conische tanks (CCT) voor gisting en lagering; **37** krijgen gistingen.
- Juni – augustus 2026: **305** gistlots en **206** lagerlots.
- Gistduur (mediaan): hoofdbier (Bier H) 2,8 dagen; de meeste bieren 2,5–3,5 dagen; twee bieren ± 7 dagen. Lagerduur: 5 tot 29 dagen.
- Bezetting 15/06–15/08: gemiddeld **33,2 tanks (77 %)** tegelijk bezet, in 5 % van de uren 37 of meer, piek **39 van 43** (4 tanks vrij), minimum 27.
- **4 O2-meters** voor 37 gisttanks, in groepen van 9, 10, 6 en 12 tanks.
- Tank 1, gisting van 8 juni 2026: mediaan **30 min** tussen twee metingen van die tank, soms **3 u 40**. De meter meet tot ± 5 160 ppm.
- Volgens de brouwerij: ± 25 metingen per tank per dag.

**Bron (extern):**
- ± **4 kg CO2 per hL** bier bij ± 5 % alcohol (sterker bier: meer); ± 3 kg/hL nodig om te carboneren (Atlas Copco).
- CO2-prijs Europa ± 0,30 USD per kg in 2026 (IMARC), volatiel.
- In 2022 moesten door een CO2-tekort in Europa verschillende brouwerijen stilvallen (inside.beer, 18/09/2022).

**Aanname:**
- O2-meter ± €15 000; gisttank ± €1 000 000; vandaag ± 50 % van de CO2 opgevangen; CO2 ± €270 per ton.

**Het bierkaartje (realistisch scenario):**
889 080 hL × 4 kg = ± 3 556 ton CO2 per jaar → × 10 procentpunt extra opgevangen = ± 356 ton → × ± €270 per ton = **± €96 000 per jaar**.
Kost optie A: 33 extra meters × €15 000 = **€495 000** → terugverdientijd **± 5,2 jaar** (zonder installatie, kalibratie en onderhoud).

**Drie scenario's:**

| | Pessimistisch | Realistisch | Optimistisch |
|---|---|---|---|
| CO2 per hL | 4 kg | 4 kg | 6 kg (sterk bier) |
| Extra opgevangen | + 5 pp | + 10 pp | + 20 pp |
| Prijs per ton | € 200 | € 270 | € 320 |
| Waarde per jaar | € 35 600 | € 96 000 | € 341 400 |
| Terugverdientijd meters | 13,9 jaar | 5,2 jaar | 1,5 jaar |

pp = procentpunt. Van € 36 000 tot € 341 000 per jaar: een factor 10. Dat is de eerlijke boodschap aan de directie.

## Extra uitleg

**Het CO2-proces in drie stappen**
1. De gisting start: het gas bovenin de tank bevat nog lucht, dus zuurstof (O2).
2. Zolang er te veel O2 in zit, is het gas onbruikbaar en gaat het naar buiten.
3. Genoeg CO2: de O2 valt abrupt. Vanaf dan gaat het gas naar de CO2-recuperatie.

Eén O2-meter bedient tot 12 tanks om beurten. Valt de O2 net na een meting, dan merk je het pas bij de volgende, en al die tijd gaat CO2 de lucht in.

**Waarom de operatoren bij de baseline horen**
Denk aan de luchthaven-case: de planners corrigeerden al manueel voor het oude model. Meet je een nieuw model enkel tegen de PLC, dan vergelijk je met iets dat vandaag niet bestaat. En elke keer dat een operator overneemt, is gratis informatie over waar het systeem faalt.

**Een KPI zonder meting van vandaag is een wens**

| KPI (CO2-case) | Vandaag meetbaar? |
|---|---|
| Vertraging tussen O2-val en omschakelen (min) | Deels: de meter kijkt niet altijd |
| Aandeel CO2 dat opgevangen wordt (%) | Nee: nu een inschatting van ± 50 % |
| Aantal keer dat een operator overneemt | Ja, als die ingrepen gelogd worden |
| Aangekochte CO2 per jaar (€) | Ja: facturen van de leverancier |

Kan je het niet meten? Dan is de eerste stap van het project: meten.

**Vast, gedeeld of hybride (tanksimulator, vier bieren, tien tanks, fictieve vraag)**
- Vast per bier: eenvoudige planning, maar een piek van één bier kan nergens heen.
- Volledig gedeeld: minste tanks nodig, maar elke dag puzzelen met reinigen en volgorde.
- Hybride: enkele vaste tanks en een gedeelde buffer, vaak het beste compromis.

**Kost: ook na de oplevering**
Optie B, een model (voorspel wanneer de O2 valt en laat de meter dan net die tank meten), vraagt weinig hardware. Maar je moet het bouwen, testen op elk bier, onderhouden als recepten veranderen, en operatoren leren vertrouwen op een signaal. De kost van een model zit niet in de bouw, maar in de jaren erna.

**De grootste aanname zit in de laatste stap**
Koopt de brouwerij CO2 bij? Dan bespaart elke opgevangen ton aankoop. Vangt ze al genoeg op? Dan is extra CO2 niets waard, tenzij je ze kan verkopen; de waarde verschuift dan naar duurzaamheid en leveringszekerheid. Reken die apart, niet verstopt in de € per ton.

**Scope-voorbeeld: een model dat voorspelt wanneer de O2 valt**
- Wel: het moment van de O2-val voorspellen, per tank; een signaal "meet nu tank 7"; testen op de data van juni–augustus.
- Niet: de PLC-code (Step7) vervangen; de planning van de brouwsels aanpassen; nieuwe meters kopen of plaatsen.
- Drie vragen over de mens: wie beslist (schakelt het model zelf, of geeft het een signaal)? Wie ziet wat (ziet de operator wáárom het model "nu meten" zegt)? Wie wint (wat als model en operator het oneens zijn, en wordt dat gelogd)?

**Vier aannames die in dit project fout bleken**

| We dachten | Het bleek | Hoe we het ontdekten |
|---|---|---|
| O2 staat in % | Het is ppm | Nagevraagd bij de brouwerij |
| Pieken boven 5 000 zijn foutcodes | Het zijn echte metingen | Nagevraagd bij de brouwerij |
| −624 is een meting | Een defecte meter van één groep | Enkel de allereerste waarde, identiek voor 10 tanks, bevestigd |
| De O2 valt terug tot ≤ 20 ppm | Eerst een plateau van 500–700 ppm | Elke gisting apart bekeken, niet enkel gemiddelden |

Niemand deed iets fout: de fout was de aanname niet opschrijven en niet checken.

## Verdieping (optioneel, thuis)

- Draai de tanksimulator en vergelijk vaste met gedeelde toewijzing. Lees de grafiek: linksboven is beter (hoge fill rate met weinig voorraad).
- Draai het CO2-model en bekijk voor een paar gistingen wanneer de O2 valt.
- Laat Claude met prompt 4 de tankbezetting narekenen, en vergelijk met de cijfers hierboven. Let op hoe het lots over de periodegrens behandelt.
- Reken het bierkaartje zelf na met de hand of in Python: AI rekent vlot, maar niet altijd juist.

## Veelgestelde vragen

**Wat is het verschil tussen een metriek en een KPI?**
Een KPI is een metriek waarop iemand een beslissing neemt, met een doel. Kan niemand zeggen wat die zou veranderen als het getal slechter wordt, dan is het gewoon een metriek.

**Waarom is 77 % bezetting geen goed nieuws?**
Omdat het een gemiddelde is. Op de piek zijn 39 van de 43 tanks bezet: dan is er nauwelijks ruimte.

**Mijn baseline is "er is nog geen model". Is dat goed?**
Nee. De baseline is wat er vandaag gebeurt, inclusief de mensen die bijsturen. Voeg ook een simpele regel toe die elk voorstel minstens moet verslaan.

**Waarom drie scenario's en niet gewoon één schatting?**
Omdat je inputs vaak aannames zijn. Het bereik (hier een factor 10) is eerlijker en toont welke aanname het zwaarst weegt.

**Welk label geef ik een getal dat ik van een collega kreeg?**
Is het gemeten in de data, dan "gemeten". Is het een inschatting, dan "aanname", ook als het van een expert komt. Een externe publicatie is "bron".

**Moet ik de apps draaien?**
Nee, dat is optioneel. De opdracht is de projectfiche.

**Mag ik mijn eigen probleem nemen in plaats van de brouwerij?**
Ja, en dat is een aanrader: de fiche wordt je businesscase en je pitch aan het einde van de module.

**Wat hoort er in "scope: níet"?**
Alles wat iemand redelijkerwijs zou verwachten dat je doet, maar wat je bewust niet doet. Zo weet iedereen (ook wie een bestaand systeem verdedigt) dat je niet op zijn terrein komt.
