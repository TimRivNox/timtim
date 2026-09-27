# M1 · Les 6 — Project 1: de opdracht (eerste bouwavond)
> Pas alles uit M1 toe op één eigen centrale vraag: van ontwerp op papier tot een gedeployde Streamlit-app die je stap voor stap kan uitleggen.

## Waar gaat deze les over

Project 1 loopt over twee bouwavonden en eindigt met de oplevering en het no-AI gesprek. Deze les is
de eerste bouwavond: je kiest je spoor, maakt je ontwerp, en begint te bouwen.

Er zijn drie sporen, met dezelfde opdracht:
1. **Individueel op je eigen data** (werkcontext).
2. **Samen op een zelfgekozen onderwerp.**
3. **De demo-case "Verkeersveiligheid in kaart"**: voor wie liever niet met eigen of privacygevoelige data
   werkt, of nog geen eigen onderwerp heeft. Het onderwerp ligt hier al vast.

Groepsvorm: individueel of duo, jullie keuze. Het terugkerend instrument is het **beslissingslogboek**:
welk AI-voorstel verwierp je, en waarom.

## Kernbegrippen

**Pijplijn van inspecteerbare stappen**
Je bouwt geen dashboard in één keer, maar een reeks stappen die je elk kan controleren. In de
opdrachttekst: `pipeline.py` met pure functies (één per stap, geen Streamlit-imports) en `app.py` dat
elke stap toont in een eigen `st.expander`, met rijen erin en eruit, waarom rijen wegvallen, en een
voorbeeld van de data na de stap.
*Voor wie al programmeert:* dit is de "tech-savvy route" uit de les over Streamlit en debuggen: pure
functies zijn makkelijk te testen met `pytest`.

**Rijen-trechter**
Een tabel bovenaan de app die in één oogopslag toont waar data verdwijnt: hoeveel rijen na elke stap, en waarom.

**Spec-prompt**
Je papieren ontwerp omgezet in een prompt, met de verplichte slotzin: laat Claude eerst vragen stellen op
elke plek waar het een aanname zou maken.

**Beslissingslogboek**
Concreet: niet "we hebben iets aangepast", wel *wat* en *waarom*. Elk antwoord dat je Claude geeft, noteer
je meteen.

**Noemerprobleem**
Meer ongevallen in een gemeente kan gewoon komen door meer inwoners of meer verkeer, niet doordat het er
gevaarlijker is. Zelfde idee als bij de crashes (vluchten) en de treinen (per halte of per rit).

**"Wat test dit niet?"**
Laat de AI tests schrijven, maar vraag jezelf daarna af welke fout die tests niet zouden vangen, en voeg
minstens één test toe die dat gat opvult.

## Wat je in de les doet

1. Spoor kiezen (eigen data, samen, of demo-case) en groepsvorm.
2. Voor de demo-case: de dataset downloaden en de **variabelenlijst** lezen vóór je code schrijft.
3. Je centrale vraag opsplitsen en je dashboard ontwerpen (de vier pijlers).
4. Ontwerp omzetten in een spec-prompt, vragen van Claude beantwoorden, logboek bijhouden.
5. Beginnen bouwen als pijplijn, met een `CLAUDE.md` en git.

## Opdrachten

De opdracht bestaat uit zeven stappen. Ze gelden voor alle sporen; de voorbeelden komen uit de demo-case.

### Opdracht: stap 1 — ontwerp eerst
- **Wat:** pas de vier pijlers toe op je centrale vraag. Teken het dashboard: deelvragen, categorieën,
  kolommen en filters, stappen.
- **Klaar als:** een ander duo het kan uitleggen zonder iets te moeten vragen.
- **Hint 1:** demo-case: "Waar in België gebeuren de zwaarste verkeersongevallen, en is dat sinds 2017
  veranderd?" Splits op in *waar*, *wanneer*, *wie*, *onder welke omstandigheden*, *hoe ernstig*.
- **Hint 2:** lees eerst de variabelenlijst (het bestand met "VAR_LIST" in de naam). Wat staat er
  effectief in de kolommen?
- **Hint 3:** kies per deelvraag het niveau: gewest, provincie of gemeente. Op welk niveau vertelt de kaart
  een eerlijk verhaal? Markeer wat niet in de data zit.
- **Veelgemaakte fouten:** meteen beginnen coderen; gokken wat een kolom betekent; een ontwerp dat enkel
  jij begrijpt.

### Opdracht: stap 2 — vertaal het ontwerp naar een spec-prompt
- **Wat:** zet je ontwerp om in een prompt voor Claude Code, met de verplichte slotzin.
- **Klaar als:** Claude heeft al zijn vragen gesteld, jij hebt ze beantwoord, en elk antwoord staat in het logboek.
- **Hint 1:** gebruik de vijf vragen: data, weglaten, stappen, output, controle.
- **Hint 2:** een foto van je ontwerp mag je rechtstreeks in Claude Code plakken of slepen.
- **Hint 3:** vraagt Claude iets wat je spec had moeten zeggen? Vul dan ook je spec aan.
- **Veelgemaakte fouten:** de slotzin weglaten; antwoorden geven zonder ze te noteren.

### Opdracht: stap 3 — bouw als pijplijn van inspecteerbare stappen
- **Wat:** `pipeline.py` (pure functies, één per stap) en `app.py` (elke stap in een `st.expander`, met
  rijen in/uit, reden, voorbeeld), en bovenaan een rijen-trechter.
- **Klaar als:** je voor elk getal op je dashboard kan aanwijzen in welke stap het ontstond.
- **Hint 1:** één stap = één prompt = één controlepunt. Vraag telkens enkel de volgende stap.
- **Hint 2:** zeg in elke prompt dat Claude moet tonen hoeveel rijen wegvallen en waarom.
- **Hint 3:** ontbrekende coördinaten horen als aparte regel in je trechter: aantal én percentage.
- **Veelgemaakte fouten:** Streamlit-code in `pipeline.py`; rijen stil laten verdwijnen (`dropna()` zonder te tellen).

### Opdracht: stap 4 — geef de repo een geheugen
- **Wat:** een `CLAUDE.md` met jullie eigen projectafspraken (bv. hoe je ontbrekende coördinaten behandelt,
  of welke ernstcategorieën je gebruikt).
- **Klaar als:** een nieuwe sessie zich er spontaan aan houdt.
- **Hint 1:** begin met de keuzes uit je logboek die *altijd* moeten gelden.
- **Hint 2:** test in een nieuwe sessie (`/clear`).
- **Hint 3:** categorie-indelingen horen in `CLAUDE.md` of je logboek, niet enkel in je hoofd.
- **Veelgemaakte fouten:** een `CLAUDE.md` met algemene tekst in plaats van concrete afspraken.

### Opdracht: stap 5 — git zoals het hoort
- **Wat:** `init` · `add` · `commit` · push naar GitHub. Werk minstens één keer op een aparte branch die je
  (of de agent, op jullie instructie) terug merget in main.
- **Klaar als:** je repo op GitHub staat, met een zinvolle commit-historiek en minstens één gemergede branch.
- **Hint 1:** commit vóór je de agent iets groots laat doen: dat is je checkpoint.
- **Hint 2:** geef de branch een naam die zegt wat erop gebeurt (bv. een nieuwe grafiek).
- **Hint 3:** laat de agent elk git-commando tonen voor hij het uitvoert.
- **Veelgemaakte fouten:** alles in één commit op het einde; nooit een branch gebruiken.

### Opdracht: stap 6 — laat de AI tests schrijven, en verhoor ze
- **Wat:** `pytest` op de functies in `pipeline.py`. Draai ze, laat ze slagen, en vraag: *wat test dit niet?*
  Zet minstens één test die dat gat opvult.
- **Klaar als:** je minstens één zelf bedachte test hebt die een echte fout zou vangen, en je kan uitleggen welke.
- **Hint 1:** gebruik een paar handgemaakte rijen waarvan jij het juiste antwoord kent.
- **Hint 2:** test randgevallen: een rij zonder coördinaten, een grenswaarde, een lege selectie.
- **Hint 3:** zet bewust een fout in je code (bv. een som vervangen door een gemiddelde). Wordt er iets rood? Zo niet, dan ontbreekt er een test.
- **Veelgemaakte fouten:** groene tests als bewijs nemen.

### Opdracht: stap 7 — deploy
- **Wat:** koppel de GitHub-repo aan Streamlit Community Cloud.
- **Klaar als:** je bij de oplevering een werkende, publieke URL meebrengt, geen `localhost`.
- **Hint 1:** controleer `requirements.txt`: enkel wat de app importeert.
- **Hint 2:** geen lokale paden en geen secrets in de code.
- **Hint 3:** grote databestanden: GitHub weigert bestanden > 100 MB. Bewaar opgekuiste, kleinere versies (bv. Parquet).
- **Veelgemaakte fouten:** het cursusbestand `environment.yml` in de repo; pas op de laatste dag deployen.

## Commando's en prompts uit de les

**Verplichte slotzin van de spec-prompt**
```text
Stel ons eerst een vraag op elke plek waar je zelf een aanname zou maken. Begin pas met bouwen als alle vragen beantwoord zijn.
```

**Beslissingslogboek bijhouden** (uit de les over computationeel denken)
```text
Vat samen welke vragen je ons stelde en wat we telkens kozen.
Voeg dat toe aan beslissingslogboek.md als tabel: vraag | voorstel van Claude | onze keuze | waarom.
Maak het bestand aan als het nog niet bestaat.
```

**Git en tests**
```powershell
git add .
git commit -m "..."
git push
git switch -c <branchnaam>
git merge <branchnaam>
pytest -v
streamlit run app.py
```

**Check vóór je deployt** (uit de setup-les)
```text
Is deze repo klaar voor Streamlit Community Cloud? Check requirements.txt, het main file (app.py), lokale paden en secrets in de code.
Geef een lijstje van wat nog moet gebeuren — pas zelf niets aan.
```

## Echte cijfers uit de dataset

Demo-case: **Geolocalisatie van de verkeersongevallen 2017–2024** (Statbel en federale politie).

| | |
|---|---|
| Periode | 2017 t.e.m. 2024 |
| Inhoud | enkel ongevallen met minstens één dode of gewonde |
| Locatie | coördinaten (breedte/lengte) per ongeval, waar gekend |
| Ontbrekende coördinaten | rond 15–19 % vóór 2022, nog zo'n 5 % in 2022–2024 |
| Formaat | TXT (in ZIP) of XLSX |
| Licentie | CC BY 4.0: vrij te gebruiken, bronvermelding verplicht |
| Vindplaats | statbel.fgov.be → Open data → "Geolocalisatie van de verkeersongevallen 2017-2024" |

Andere getallen verken je zelf, en je zet ze pas op je dashboard als je ze in de data nagekeken hebt.

## Extra uitleg

**Valkuilen in de demo-case** (je krijgt ze op voorhand mee: het project test of je ze *oplost*):
- **Ontbrekende coördinaten.** Een kaart die dit verzwijgt, liegt. Toon het aantal en het percentage
  uitgesloten rijen expliciet in je trechter.
- **Alleen ongevallen met slachtoffers.** "De gevaarlijkste gemeente" volgens deze data is niet hetzelfde als
  "de gemeente met de meeste ongevallen". Benoem dat verschil op je dashboard.
- **Het noemerprobleem.** Normaliseren (bv. per inwoner, met Statbel-bevolkingscijfers als externe bron) is
  een optionele extra stap. Doe je het niet, benoem de aanname dan expliciet in je logboek.
- **Categorieën zijn een keuze.** Wegtype, weggebruiker, ernst, lichtgesteldheid: leg per grafiek vast welke
  categorieën en welke indeelregel je gebruikt. Gebruik je de ernstindeling van de dataset zelf, of een eigen?

**Waarom deze volgorde?**
Een dashboard dat in één keer gebouwd werd, kan je enkel geloven of niet geloven. Een pijplijn met
inspecteerbare stappen, tests en een logboek kan je **controleren**, en dat is wat je bij de oplevering moet
kunnen.

**Autonomie in een project**
Tijdens het analyseren (welke rijen, welke noemer, welke categorieën) zitten er veel aannames: hou de lus
kort, één agent, jij keurt goed. Staat je analyse vast en bouw je enkel nog de app errond, dan kan je de
agent meer zelfstandig laten werken.

**Analogie**
Je bent de architect, de AI is de aannemer. De aannemer bouwt snel, maar als de klant vraagt waarom de trap
daar staat, antwoord jij, met het plan (ontwerp) en het werfverslag (logboek) in de hand.

## Verdieping (optioneel, thuis)

- Normaliseer per inwoner met Statbel-bevolkingscijfers, en vergelijk de kaart vóór en na.
- Maak een "Gebruikersapp" naast je "Stap voor stap"-weergave, zoals in de treinen-app.
- Voeg tests toe die de getallen uit je app nakijken op de echte data.

## Veelgestelde vragen

**Moet ik de demo-case doen?**
Nee. Je mag ook je eigen data of een zelfgekozen onderwerp nemen. De opdracht en de criteria zijn dezelfde.

**Individueel of in duo?**
Jullie keuze.

**Moet ik `pipeline.py` en `app.py` apart hebben?**
Zo staat het in de opdracht: pure functies in `pipeline.py`, de weergave in `app.py`. Zo kan je de stappen
testen met `pytest` zonder de app te starten.

**Moet ik normaliseren per inwoner?**
Het is optioneel. Doe je het niet, benoem het noemerprobleem dan expliciet als aanname in je logboek.

**Hoeveel moet er in het beslissingslogboek?**
Elke keuze die het resultaat verandert, met *wat* en *waarom*. Ook de AI-voorstellen die je verwierp.

**Wat als mijn getal niet overeenkomt met een officieel cijfer?**
Begrijpen gaat boven exact matchen. Kan je uitleggen hoe jouw getal tot stand kwam en waarom het afwijkt,
dan is dat sterker dan een getal dat toevallig klopt.

**Waar dien ik in?**
Opdrachten indienen gebeurt via Syntra Cloud. Vragen tussendoor: tijdens de les, of via de lesgever.
