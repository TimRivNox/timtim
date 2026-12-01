# M2 Discover · Les 1 — Waarom data-projecten mislukken & de probleemboom

> Leer een vaag probleem ("het loopt niet lekker met X") herleiden tot een kernprobleem met oorzaken en gevolgen, en vraag je vóór elke oplossing af: heb ik hier echt data of ML voor nodig, of iets anders?

## Waar gaat deze les over

In module 1 was de vraag: *kunnen we het bouwen?* Je bouwde een werkende Streamlit-app met AI en moest kunnen uitleggen wat je bouwde. Vanaf nu draait de vraag om: *moeten we het wel bouwen, en wat precies?* Niemand heeft namelijk al gevraagd of dat het juiste ding was om te bouwen.

Deze les zoomt in op de eerste fase van CRISP-DM, **Business Understanding**. Die fase wordt het vaakst overgeslagen en is het vaakst de reden dat de rest van een project mislukt. Het is een bewust rustige les: geen code, geen laptop nodig (hooguit om een boom digitaal te tekenen). De les is op 24/11/2026 (4 lesuren, les 9 in de totale planning) en gebruikt één herkenbare case, de verpakkingscase, als rode draad door het hele blok.

De les heeft zes blokken:
1. Opener: van "kunnen we bouwen" naar "moeten we bouwen".
2. Waarom mislukken data-projecten? Vier patronen.
3. De probleemboom: kernprobleem, oorzaken, gevolgen.
4. Groepswerk: bouw je eigen probleemboom.
5. De filtervraag: welke aanpak past hier? Een ladder met drie vragen en vijf methodes.
6. Terugkoppeling, en de luchthaven-case als thuisopdracht.

## Kernbegrippen

**CRISP-DM**
Een stappenplan voor data-projecten in zes fases: Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment. Het is de "kaart" van de hele opleiding. Deze module gaat over fase 1.

**Business Understanding**
De eerste fase: begrijpen welk probleem je oplost, voor wie, en wanneer het project geslaagd is. Nog vóór je naar data kijkt.

**Probleemdefinitie-fout**
De meeste data-projecten mislukken niet door een slecht model, maar doordat het probleem verkeerd of te vaag gedefinieerd was. Het model kan perfect werken en het project toch mislukken.

**Probleemboom**
Een tekening met drie delen, zoals een boom:
- **Stam** = het kernprobleem, in één neutrale, concrete zin (niet "we hebben geen model").
- **Wortels** (onderaan) = de oorzaken, in lagen: directe oorzaken en daaronder hún oorzaken. Blijf "waarom?" vragen tot je iets vindt dat je echt kan aanpakken.
- **Kruin** (bovenaan) = de gevolgen: wat het kost, wie er last van heeft.

Een probleemboom is **geen oplossingenboom**: geen enkele tak begint met "we zouden een model kunnen bouwen dat...". Oplossingen komen pas later.

Het voorbeeld in de les is de **verpakkingscase** (herbruikbare verpakkingen): stam "de voorraad herbruikbare verpakkingen stijgt explosief"; kruin: kapitaal zit vast in stilstaande verpakkingen en het magazijn raakt vol (extra opslag nodig); wortels: de bestelhoeveelheid = cycle time × gemiddelde vraag, en de berekende cycle time is veel langer dan de echte, doordat er enkel gescand wordt bij vertrek naar het veld en niet bij terugkomst.

**Cycle time (verpakkingscase)**
De tijd tussen twee scans van dezelfde verpakking. De verpakking gaat van het magazijn naar het veld, dan naar herstel & reiniging en terug naar het magazijn, maar enkel bij vertrek wordt gescand. De wachttijd in stock is dus onzichtbaar en zit toch in de gemeten cycle time. Een data-project dat dit niet weet, rekent een veel te lange cycle time uit.

**Symptoom vs. oorzaak**
Een symptoom is wat je ziet (lange wachtrijen, volle magazijnen). Een oorzaak is waarom het gebeurt. Wie het symptoom bestrijdt, lost het probleem zelden op.

**Beïnvloedbare oorzaak**
De oorzaak waar je iets aan kan veranderen. Die omcirkel je in je boom: dat wordt de focus om verder mee te werken.

**Feedback-lus (vicieuze cirkel)**
Een oorzaak die zichzelf versterkt: A veroorzaakt B, en B maakt A weer groter. Een probleemboom heeft normaal geen lussen, maar in de praktijk zit de kern van het probleem vaak net in zo'n lus.

**De filtervraag / beslisladder**
Drie vragen, in deze volgorde:
1. Kan je dit oplossen zonder data: proces, afspraak, communicatie? → Doe dat eerst. Voorbeeld: de afspraak dat de chauffeur de verpakking ook bij ontvangst in het magazijn scant; het meetgat is dicht, zonder model.
2. Volstaat een simpele regel of een vast dashboard? → Geen ML nodig. Voorbeeld: bestelhoeveelheid = cycle time × vraag + buffer. Prima als de vraag gelijk over het jaar verdeeld is; bij seizoenspieken is simulatie beter.
3. Is er een complex patroon dat voortdurend verandert? → Kies een methode (zie hieronder).

**De vijf methodes (trede 3 betekent niet automatisch "ML")**
- **Fysisch model**: je beschrijft het proces met natuurwetten die je al kent, en stelt de parameters af met enkele metingen. Past bij: gekende wetten, weinig data, voorspellen buiten wat je al gemeten hebt. Voorbeeld: de gisting van bier (gist zet suiker om in alcohol en CO₂, sneller bij hogere temperatuur): metingen bij 20 °C, daarna reken je ook door voor 14 en 10 °C. Het model is een eerste-orde model, S(t) = S_eind + (S0 − S_eind)·e^(−k·t), met k(T) = k20 · 2^((T−20)/10); de cijfers zijn illustratief.
- **Machine learning (ML)**: leert een patroon uit veel historische voorbeelden en herkent dat in nieuwe gevallen. Past bij: genoeg data, een patroon te complex voor een regel, je wil voorspellen of classificeren (niet de beste keuze berekenen), en wat je wil voorspellen lijkt op de data waaruit het model leert. Voorbeeld: het verbruik van een EV tegen de buitentemperatuur (zie "Echte cijfers").
- **Operations research (OR)**: berekent de beste keuze, gegeven een doel (bv. minimale kost) en beperkingen (capaciteit, tijd, budget). Past bij: de regels zijn gekend en je zoekt de beste keuze, geen voorspelling. Voorbeeld: een vrachtwagen laden als **knapsack**.
- **LLM-agents**: tekst in (PDF's, mails, notities), een taalmodel dat begrijpt en zelf de volgende stap kiest, tekst uit. Past bij: vrije tekst, meerdere stappen of tools, interpretatie nodig. Voorbeeld: de transportbonnen (PDF) lezen, klant, aantal en datum eruit halen, het klantnummer in het ERP controleren en per feit een rij schrijven mét bron (bestand en pagina). Je kan op de bron klikken en de PDF opent op die plek; een mens blijft nalezen. De voorbeeld-PDF's in de les zijn verzonnen.
- **Simulatie**: je bouwt een vereenvoudigd model van het systeem en speelt "wat als?"-scenario's af. Drie stappen: analyseer de huidige situatie, valideer het model tegen wat er echt gebeurde, pas dan simuleer je het alternatief. Voorbeeld: maandsimulatie van de verpakkingsvoorraad over twee jaar met een zomerpiek in de vraag, oude versus nieuwe formule (illustratief model, geen echte cijfers).

Voor wie al programmeert: ML *extrapoleert* slecht. Buiten het bereik van de trainingsdata geeft een model nog altijd een antwoord, vol vertrouwen, zonder ooit "dat weet ik niet" te zeggen.

**Knapsack (OR)**
Een optimalisatieprobleem met drie onderdelen: een beslissing (x_i ∈ {0, 1}: zending i gaat mee of blijft staan), een doel (maximaliseer Σ straf_i · x_i, met straf = hoe erg het is dat zending i te laat komt, in k€) en een beperking (Σ gewicht_i · x_i ≤ 24 ton). Een solver (`scipy.optimize.milp`) vindt meteen de beste van de 2⁸ = 256 combinaties.

**Extrapoleren (buiten je data voorspellen)**
Een voorspelling maken voor waarden die buiten het bereik van de trainingsdata liggen. ML doet dat slecht en zegt het niet; een fysisch model kan het wél, omdat het de wet kent.

**Offering pattern** (luchthaven-case)
Het model achter de planning aan de screening: per vlucht het aandeel passagiers dat in een blok van 10 minuten vóór vertrek aan de screening aankomt (cumulatief: het aandeel dat al door is). Er is één curve per segment × gate-zone × vertrekuur, in twee versies: oud en nieuw. De planning rekent: verwachte drukte in een half uur = Σ over alle vluchten van passagiers × aandeel in dat half uur.

**ARINC-scan / boarding-pass-scan** (luchthaven-case)
Een passagier wordt twee keer gescand voor hij instapt: een scan aan de ingang van de screening (ARINC-gate, tijdstip + vlucht; dat is de data van de case) en een scan aan de gate. Het pad: check-in, scan ingang, wachtrij, metaaldetector, scan gate, instappen.

## Wat je in de les doet

- Je herkent vier faalpatronen en zegt of je er zelf al een meemaakte.
- De docent loopt de verpakkingscase door: de probleemboom (stam, wortels, kruin) en een netwerktekening (magazijn → veld → herstel & reiniging → magazijn, met de scan enkel bij vertrek), zodat je ziet dat de wachttijd in stock in de gemeten cycle time zit.
- In groepjes van 3–4 bouw je een eigen probleemboom, op papier of in Miro/Excalidraw. Kies de verpakkingscase of een probleem uit je eigen werk (dat laatste is een aanrader: het bereidt je businesscase later in de module voor).
- Je legt de omcirkelde oorzaak langs de beslisladder en kiest welke methode in theorie zou passen. Daarvoor krijg je de vijf methodes met elk een voorbeeld (fysisch model, ML met echte EV-data, OR als knapsack, LLM-agent met bronverwijzing, simulatie).
- Twee à drie groepjes pitchen hun boom kort (± 2 minuten: kernprobleem, sterkste oorzaak, plaats op de ladder).
- De screening-case: eerst het pad van een passagier, de drie berichten met dashboards en de data. Je krijgt ze mee als thuisopdracht: zoek in de data uit wat het echte probleem is.

## Opdrachten

### Opdracht: bouw jullie eigen probleemboom (groepswerk)

- **Wat:** in vier stappen:
  1. **Formuleer** het kernprobleem in één neutrale zin, zonder oplossing erin.
  2. **Oorzaken:** minstens 2 lagen (directe oorzaken, en daaronder hún oorzaken).
  3. **Gevolgen:** minstens 1 laag (wat het kost, wie er last van heeft).
  4. **Kies:** omcirkel de oorzaak die het meest beïnvloedbaar lijkt.
- **Klaar als:** de stam één neutrale zin is, er twee lagen oorzaken en één laag gevolgen staan, er geen enkele oplossing in de boom staat, en er één oorzaak omcirkeld is.
- **Hint 1 (duwtje):** lees je kernprobleem hardop. Hoor je er een oplossing in ("we hebben geen dashboard", "er is geen model")? Dan is het nog geen probleem.
- **Hint 2 (concreter):** vraag bij elke oorzaak "waarom gebeurt dat?". Het antwoord wordt een wortel één laag dieper. Stop pas als je bij iets komt waar iemand concreet iets aan kan doen.
- **Hint 3 (bijna de oplossing):** kijk naar het voorbeeld uit de les. Kernprobleem: "De voorraad herbruikbare verpakkingen stijgt explosief". Directe oorzaken: "bestelhoeveelheid = cycle time × gemiddelde vraag" en "de berekende cycle time is veel langer dan de echte". Eén laag dieper: "enkel een scan bij vertrek naar het veld, niet bij terugkomst" en "de tijd in stock zit dus mee in de cycle time". Gevolgen: kapitaal zit vast in stilstaande verpakkingen, het magazijn raakt vol (extra opslag nodig). Bouw je eigen boom met dezelfde structuur.
- **Veelgemaakte fouten:**
  - Een oplossing als tak ("een dashboard" is geen oorzaak). *Betrapt op een oplossing in je boom? Herschrijf hem als oorzaak.*
  - Een kernprobleem dat zelf een oplossing verstopt ("we hebben geen forecasting-model").
  - Maar één laag oorzaken: wie het probleem goed kent, slaat de "waarom?"-vraag vaak te snel over.
  - Gevolgen en oorzaken door elkaar halen.

### Opdracht: waar op de ladder zit jullie oorzaak?

- **Wat:** leg de oorzaak die je omcirkelde langs de drie vragen van de beslisladder. Kom je op trede 3, kies dan welke van de vijf methodes zou passen, en waarom.
- **Klaar als:** je kan uitleggen waarom een simpelere trede níet volstaat, én waarom deze methode en geen andere.
- **Hint 1:** begin altijd bij trede 1. Zou een afspraak, een proceswijziging of een gesprek het probleem al (deels) oplossen?
- **Hint 2:** zoek je een *voorspelling* (ML, fysisch model), de *beste keuze* (OR), een *verwerking van vrije tekst* (LLM-agent) of een *test vooraf van een alternatief* (simulatie)?
- **Hint 3:** bij het verpakkingsvoorbeeld uit de les ligt de oplossing op trede 1: een afspraak om de verpakking ook bij ontvangst te scannen, zodat het meetgat dicht is. Volstaat een regel (cycle time × vraag + buffer), dan zit je op trede 2; bij seizoenspieken is simulatie beter. Wil je vooraf aantonen dat de nieuwe formule werkt, dan is dat simulatie. Een optimale keuze onder beperkingen (zoals zendingen in een vrachtwagen) is OR.
- **Veelgemaakte fouten:** trede 3 automatisch gelijkstellen aan ML; ML kiezen voor een vraag buiten de data waaruit het model leert.

### Opdracht (thuis): probleemboom op de luchthaven-case

- **Wat:** maak thuis een probleemboom op de screening-case. Zoek in de data uit wat het echte probleem is en wat volgens jou de kernoorzaak is. Code schrijven op de aangeleverde data (zelf of met Claude Code) mag zeker. Alle data en een README met uitleg per bestand en kolom staan in de projectmap `07 probleemboom\luchthaven-case`. In de volgende les toets je je boom aan wat er echt gebeurde.
- **Klaar als:** je een boom hebt met een neutraal kernprobleem, minstens twee lagen oorzaken, gevolgen, en één omcirkelde kernoorzaak die je kan verdedigen.
- **Hint 1:** lees de drie berichten opnieuw. Wie schrijft naar wie? Wie wordt er níet aangeschreven?
- **Hint 2:** de keten heeft drie stappen: forecast (hoeveel passagiers) → offering pattern (wanneer ze komen, het model) → planning (hoeveel lanes open). Waar in die keten kan het misgaan? En wat kan er buiten die keten misgaan? Op de dashboards zie je dat het werkelijke aantal rond 19:30 boven de forecast ligt: welke stap in de keten verklaart dat, en welke niet?
- **Hint 3:** er zijn twee versies van de offering patterns, een oude en een nieuwe. Vraag je af: wat verandert er voor de mensen die plannen als het model verandert? Wisten zij dat?
- **Veelgemaakte fouten:** meteen "het model is niet accuraat genoeg" omcirkelen zonder te kijken naar de mensen en het proces rond het model.
- **Let op (voor de coach):** de oplossing van deze case wordt pas aan het begin van de volgende les besproken. Verklap ze niet; help de cursist zelf oorzaken te zoeken.

## Prompts en commando's uit de les

Deze les heeft geen prompts of terminalcommando's (enkel de verwijzing `scipy.optimize.milp` bij de knapsack-slide). De map met de case-data:

```
07 probleemboom\luchthaven-case
```

Inlezen in Python (uit de README van de case, vanuit de map `luchthaven-case`; de CSV's gebruiken `;` als scheidingsteken):

```python
import pandas as pd
pax = pd.read_csv("data/pax_flight/2022-03-03.csv", sep=";")
pat = pd.read_excel("data/offering_patterns/new_offering_patterns.xlsx", sheet_name="BUS_A")
```

De drie berichten, letterlijk (Engels):

```
Business owner → Data Science Lead:
"Important message regarding the evening peak at screening! We had a big mismatch which led to long waiting times. Luckily we had done some manual adjustments which avoided the complete bloodbath, but can you check this for coming days?"
```

```
Data Science Lead → Data analyst:
"Again the evening peaks… Can you look into this after your holiday?"
```

```
Business owner → Data analyst:
"Don't want to nag, but just want to supply some additional information. Yesterday we again noticed a significant mismatch in the evening peak, not as bad as last week but still significant. It feels like the right end of the evening peak falls off too quickly. Yesterday we had to close lanes in the eyes of some waiting passengers, a bit of a tragedy."
```

## Echte cijfers uit de case

Luchthaven-case, twee donderdagen: 03/03/2022 en 10/03/2022.

| Bron | 03/03/2022 | 10/03/2022 |
|---|---|---|
| Boarding-pass-scans aan de screening | 12 778 | 13 317 |
| Vluchten in `pax_flight` | 152 | 157 |
| Passagiers werkelijk vs. voorspeld | 13 017 vs. 11 941 | 13 563 vs. 12 507 |

- Segmenten: `BUS` (business), `LEI` (leisure), `LOW` (low-cost), `GEN` (algemeen). Gate-zones: A, B, T.
- Offering patterns: cumulatief aandeel per 10 minuten vóór vertrek (0–230 min), per segment × gate-zone × uur van vertrek. De oude versie heeft één werkblad (uren 0–6 en 21–23 samengenomen), de nieuwe één werkblad per segment × gate-zone (bv. `BUS_A`, kolommen 0–23).
- Voorbeeld nieuw patroon, `BUS_A`, vertrek tussen 18 en 19 u: de piek is 11 % van de passagiers in het blok 100–90 min vóór vertrek; 35 % is al door op 120 min, 92 % op 60 min.
- Rekenvoorbeeld: een vlucht van 18:30 op 03/03/2022, business, zone A, 110 voorspelde passagiers → 11 % → ± 12 passagiers tussen 16:50 en 17:00. De drukte in een half uur (bv. 17:00–17:30) is de som over alle vluchten van passagiers × aandeel in dat half uur; de les toont dat met 5 voorbeeldvluchten (illustratieve passagiersaantallen, zelfde patroon voor elke vlucht; de aandelen komen uit het echte nieuwe patroon BUS_A, 18–19 u).
- Op het dashboard van 03/03 (paarse staven = forecast, zwarte lijn = werkelijk) ligt het werkelijke aantal rond 19:30 ver boven de forecast; op 10/03 is de kloof kleiner, maar rond 19:30–20:00 nog steeds zichtbaar. De drie berichten staan elk op een eigen slide, met het dashboard van 03/03 bij bericht 1 en 2 en dat van 10/03 bij bericht 3.

Echte data bij de ML-slide (EV-verbruik tegen temperatuur):

- 84 stad-maanden (7 Chinese steden × 12 maanden), Zhan et al. (2025), Zenodo 13852045, CC BY 4.0.
- Een 3e-graads polynoom wordt gefit op enkel de 68 punten boven 10 °C; de 16 koudere houden we achter en de kromme wordt doorgetrokken (niet gefit).
- Bij −4,6 °C voorspelt de kromme 25,2 kWh/100 km, terwijl het echte verbruik 24,2 is. Gemiddelde fout: 0,6 boven 10 °C en 1,0 eronder, dus bijna twee keer zo groot (titel: "Buiten de data is de fout bijna dubbel zo groot"). Zonder die achtergehouden punten weet je dat niet.
- Valkuil: bij een grens van 15 °C (in plaats van 10 °C) loopt dezelfde fit volledig uit de bocht (voorspelling ± 80 bij −4,6 °C).

Cijfers bij OR (knapsack, illustratief): 8 zendingen, laadvermogen 24 ton. De vuistregel "hoogste straf per ton eerst" vermijdt 116 k€ te-laat-straf, het optimum (solver) 134 k€, dus 18 k€ meer. De vuistregel laat zending A (38 k€ straf) staan.

## Extra uitleg

**Vier patronen waarom data-projecten mislukken**
1. *Oplossing zoekt probleem*: er is data, dus "bouwen we er een model op", zonder dat iemand een beslissing kan aanwijzen die daardoor anders verloopt.
2. *Geen succescriterium*: niemand kan zeggen wanneer het project geslaagd is, dus het loopt door tot het budget op is.
3. *Niemand handelt ernaar*: het model is accuraat, maar de voorspelling verdwijnt in een dashboard dat niemand opent.
4. *Symptoom, niet oorzaak*: een "voorraadprobleem" oplossen met een beter model, terwijl de oorzaak een trage bestelprocedure is.

Geen van deze vier heeft met het model te maken.

**Het uitgewerkte voorbeeld: verpakkingsmateriaal dat explodeert**
Een bedrijf bestelt herbruikbare verpakkingen met de formule *bestelhoeveelheid = cycle time × gemiddelde vraag*. Maar de verpakking wordt enkel gescand bij vertrek naar het veld, niet bij terugkomst, dus de gemeten cycle time (van scan tot volgende scan) telt ook de tijd dat de verpakkingen in stock liggen te wachten. Meer voorraad → langere gemeten cycle time → meer bestellen → nog meer voorraad. Een vicieuze cirkel (feedback-lus).
1. Formuleer: "De voorraad herbruikbare verpakkingen stijgt explosief."
2. Oorzaken: de bestelformule en een te lange berekende cycle time, door het ontbrekende scanmoment bij terugkomst.
3. Gevolgen: kapitaal vast in stilstaande verpakkingen, magazijn vol (extra opslag nodig).
4. Kies: het meetgat dichten (scan ook bij ontvangst) of de cycle time herdefiniëren zonder de wachttijd in stock doorbreekt de cirkel.
De les gebruikt deze ene case door het hele blok: boom, netwerktekening, ladder (trede 1 en 2), simulatie (oude formule nabootsen, dan de nieuwe) en de agent (terugkeermoment uit PDF's halen).

**ML voorspelt enkel binnen wat het al gezien heeft**
Dit staat niet meer als aparte slide in de les; de EV-slide ("Buiten de data is de fout bijna dubbel zo groot", zie Echte cijfers) toont het met echte data. De brouwerij-kaart (een eerste lager bij ± 10 °C, nooit gezien) is geschrapt. De brug blijft: buiten je data? Verzamel daar eerst data, of kies een fysisch model: dat kent de temperatuurwet wél.

**LLM-agent, typisch voorbeeld**
De vraag "Wanneer kwam elk verpakkingslot terug bij de klant?" wordt beantwoord door transportbonnen (PDF) te lezen, klant, aantal en datum eruit te halen, het klantnummer in het ERP te controleren en per feit een rij te schrijven met de bron (bestand en pagina). Die bronverwijzing maakt nalezen door een mens mogelijk.

**De AI-contract-lijn**
Net zoals "AI mag alles, als je het kan uitleggen", geldt hier: een model mag, als je kan uitleggen waarom een simpelere oplossing niet volstaat, én waarom deze methode en geen andere.

## Verdieping (optioneel, thuis)

- Lees over probleemboom-analyse (problem tree analysis) bij ODI, en over de CRISP-DM-fases in de IBM-documentatie.
- Neem je eigen boom en teken expliciet of er een feedback-lus in zit. Zo ja: waar zou je de cirkel doorbreken?
- Luchthaven-case: laad de passagiersdata en vergelijk per segment of gate-zone het werkelijke met het voorspelde aantal. Vergelijk daarna de oude met de nieuwe offering patterns voor de avonduren. Noteer wat je opvalt, zonder al conclusies te trekken.

## Veelgestelde vragen

**Moet ik de verpakkingscase gebruiken, of mag het mijn eigen probleem zijn?**
Allebei mag. Een eigen werkprobleem is een aanrader: het wordt later in de module je businesscase.

**Mijn boom heeft een lus. Mag dat?**
Ja. Normaal is een probleemboom een boom zonder lussen, maar een zichzelf versterkende oorzaak is vaak net de kern van het probleem. Teken de pijl terug expliciet.

**Hoe weet ik of mijn kernprobleem "neutraal" is?**
Er staat geen oplossing in, en het is concreet en liefst meetbaar ("16 % van de bestellingen komt te laat aan" of "de voorraad herbruikbare verpakkingen stijgt explosief", niet "we hebben geen model").

**Is een dashboard dan nooit een goede oplossing?**
Wel, maar het is een oplossing, geen oorzaak. Het hoort niet in je boom. Op de ladder zit een dashboard op trede 2.

**Wat is het verschil tussen ML en OR?**
ML leert een patroon uit data om te voorspellen. OR berekent de beste keuze wanneer de regels en beperkingen al gekend zijn. "Hoeveel gaan we verkopen?" is ML; "welke zendingen laden we vandaag nog in de wagen (24 ton), zodat zo weinig mogelijk te laat komt?" is OR.

**Mag ik voor de luchthaven-case code schrijven?**
Ja, zelf of met Claude Code. Maar de opdracht blijft een probleemboom: code helpt je oorzaken te checken, ze vervangt het denkwerk niet.

**Wat is de oplossing van de luchthaven-case?**
Die komt aan het begin van de volgende les. Maak eerst zelf je boom; zo kan je hem daarna toetsen aan wat er echt gebeurde.
