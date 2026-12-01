# M1 · Les 5 — Streamlit vervolg + debuggen met AI
> "Is mijn trein stipt?": van 2 miljoen ruwe rijen tot een uitlegbaar inzicht, met elke stap zichtbaar in Streamlit, en daarna stacktraces lezen, stille fouten vinden en tests kritisch bekijken.

## Waar gaat deze les over

Nieuwe dataset: de **ruwe stiptheidsdata van Infrabel** (open data, CC0), september 2025. Eén rij = één
trein op één halte op één dag, met de vertraging in seconden. Je kiest een eigen station of trein.

Je leert een architectuur voor data die te groot is om zomaar in een app te laden:
0. **eerst het doel** bepalen, en enkel de data verwerken die daarvoor nodig is;
1. **vooraf** opkuisen en aggregeren (één keer, op een knop in de app);
2. in de app enkel **geaggregeerde overzichten** tonen, snel dankzij caching;
3. **inzoomen** op één station of trein door enkel dát stukje data op te halen.

Daarnaast: stacktraces zelf lezen, apps herkennen die zonder foutmelding toch fout zijn, en AI-tests
kritisch bekijken: *"wat test dit niet?"* Het noemerprobleem komt terug: tel je per halte of per trein?

Git loopt door de hele les: de app staat vanaf de eerste prompt in een git-repo, elke werkende stap is een
commit, een grote verbouwing probeer je op een branch, en bij het debuggen controleer je met `git diff`
wat de AI echt veranderde.

Werkmap: een nieuwe map `avond5-treinen/`, als eigen git-repo, met de map `data/` van de les erin.
`data/` blijft buiten git (de CSV is groter dan de 100 MB die GitHub toelaat).

## Kernbegrippen

**Waarom Streamlit?** Python-tools voor een UI, van weinig tot veel vrijheid (en complexiteit): Gradio
(ML-demo), **Streamlit** (data-apps en dashboards in puur Python), Dash (meer controle, callbacks),
NiceGUI (event-gedreven: geen rerun, vrije lay-out), Django (volledige webapp). Elke tool ruilt gemak in
voor controle:
- *Gradio:* een functie wordt in een paar regels een UI, deellink met `share=True`, gratis hosting op
  Hugging Face Spaces; maar gemaakt voor ML-demo's, een eigen lay-out vraagt `Blocks`.
- *Streamlit:* script van boven naar onder, geen callbacks, veel data-widgets, gratis Community Cloud; maar
  het hele script herloopt bij elke klik, dus state en caching moet je leren beheren.
- *Dash:* veel controle over interactie, sterk bij Plotly (Flask, React, Plotly.js, MIT); maar meer code
  (lay-out en callbacks apart), authenticatie en schaling zitten in het betaalde Dash Enterprise.
- *NiceGUI:* geen rerun, state per tab of gebruiker, pandas/Plotly/AgGrid, ingebouwde pytest-tests (MIT);
  maar kleiner ecosysteem, niet op Community Cloud (eigen hosting), schalen vraagt sticky sessions.
- *Django:* alles ingebouwd (gebruikers, databank, formulieren); maar veel meer softwarewerk en geen
  dashboard-widgets.

Bij een dashboard-tool (Power BI, Tableau) zit het werk tussen databank en
scherm kant-en-klaar; bij Streamlit bouw je die tussenlaag zelf, en zie en controleer je elke stap.

**Het rerun-model** Bij elke klik draait Streamlit je hele script opnieuw, van boven naar onder.
Gevolgen: variabelen vergeten alles, trage stappen gebeuren telkens opnieuw, en een knop is maar één run
"aan".
*Voor wie al programmeert:* geen event handlers; het script *is* de render-functie.

**`st.session_state`** Een woordenboek dat blijft bestaan zolang de pagina open is. Een widget met
`key="uren"` bewaart zijn waarde hier ook.

**Caching** `@st.cache_data` onthoudt het resultaat van een functie *per combinatie van parameters* en
geeft een kopie terug. `@st.cache_resource` maakt geen kopie, maar deelt één object met iedereen.
Caching helpt, maar lost het niet op: de data moet klein.

**Parquet** Slaat data per kolom op en comprimeert elke kolom apart. Je leest enkel de kolommen (en
stukken) die je nodig hebt, en types (datum, getal) blijven bewaard.

**Aggregeren (met sommen)** Vooraf samenvatten per dag × relatie of per halte × weekdag × uur. Bewaar
sommen, geen gemiddelden: een gemiddelde van gemiddelden laat een halte met 10 treinen even zwaar wegen
als een met 1 000.

**API** Stuur een vraag, krijg enkel het antwoord. De Infrabel-API "D-1" geeft de ritten van gisteren;
de filter gebeurt bij Infrabel. Let op kosten per oproep bij andere API's, en zet sleutels en
wachtwoorden nooit in je code of op GitHub (gebruik `.streamlit/secrets.toml`).

**Stipt** Aankomst met minder dan 6 minuten vertraging (tot en met 5 min 59 s). Officieel: een
binnenlandse trein op zijn **eindbestemming**; voor treinen door de Noord-Zuidverbinding telt de aankomst
in het eerste station van de verbinding.

**Stacktrace** Het spoor van functie-aanroepen tot waar het misliep. Lees van onder naar boven: onderste
regel = type fout + boodschap; zoek dan de laatste regel in *jouw* bestand; sla het binnenwerk van
bibliotheken over.

**Stille fout** Geen rode foutmelding betekent niet: geen fout. De gevaarlijkste fouten geven gewoon een
getal, een verkeerd getal.

**Commit (bewaarpunt)** Een commit is een bewaarpunt van je map: je kan altijd terug, en je ziet wat de AI
veranderde (`git diff`). Eén stap die werkt = één commit; de boodschap zegt wat en waarom, het
beslissingslogboek zegt waarom, de commit zegt wanneer. Commit enkel wat je gezien hebt.

**Branch** Een eigen tijdlijn naast `main`. Wat je daar doet, raakt je werkende app niet. Werkt het:
samenvoegen met `main`. Mislukt het: de branch weggooien.

**Test / pytest** Code die controleert of je andere code klopt. Groen = geslaagd, rood = er klopt iets
niet. Groene tests bewijzen enkel dat getest werd wat getest werd.

## Wat je in de les doet

1. **Waarom Streamlit, en hoe Streamlit denkt:** vijf pakketten met voor- en nadelen, de teller die niet
   telt, het rerun-model, state en caching.
2. **Afspraken, doel, data en voorbereiding:** eerst de structuurprompt (skelet, packages, git-repo), dan het
   doel en stap 0–3, live voorgebouwd, jij bouwt mee met Claude Code. Na elke werkende stap een commit.
3. **Overzicht, inzoomen, inzicht, twee apps** (stap 4–8); stap 7 op een branch.
4. **Stukke apps** in duo's + `git diff` als controle op de fix + rode vlaggen structureel vermijden (fix-agent).
5. **Tests:** dezelfde stappen, automatisch nagekeken.
6. **Afsluiting:** checklist, doorkijk naar meerdere maanden.

Het patroon van elke bouwstap: de lesgever toont de prompt → iedereen laat Claude de sectie bouwen →
inspectiemoment: klopt het? → verschillen met je buur bespreken. Elke stap in de app heeft: uitleg in
gewone taal, rijen erin en eruit, een controle (groen/rood) en een uitklapvak "Waar staat dit in de code?".

Aanhaken als je achterop raakt: in `referentie-app/` start je de referentieversie met `streamlit run app.py`.

## Opdrachten

### Opdracht: skelet, packages en git-repo (structuurprompt)
- **Wat:** geef Claude als eerste prompt van de bouw de structuurprompt: één `app.py` met aparte functies,
  een korte `requirements.txt`, een nieuw package altijd eerst vragen, `data/` en geheimen buiten git,
  `git init` met een eerste commit, en een `README.md` en `CLAUDE.md`. Nog geen dataverwerking.
- **Klaar als:** de map bevat `app.py`, `requirements.txt` (start: `streamlit`, `pandas`), `.gitignore` (met
  `data/`, `.env`, `__pycache__/`, `.venv/`), `README.md`, `CLAUDE.md`, en `git log --oneline` toont de
  commit "Skelet van de app" op branch `main`.
- **Hint 1:** de branch heet `main`; heb je `master`, pas dan de commando's aan.
- **Hint 2:** `pyarrow` (Parquet, stap 2) komt later binnen via de afspraak "vraag eerst": kijk hoe Claude
  het voorstelt en zeg bewust ja.
- **Veelgemaakte fouten:** `data/` niet in `.gitignore` zetten; iets committen wat je niet zag.

### Opdracht: bouw de treinen-app stap voor stap (stap 0–8)
- **Wat:** één `app.py` met twee sub-apps ("Stap voor stap" en "Gebruikersapp"), gebouwd met de prompts
  hieronder, telkens één stap tegelijk.
- **Klaar als:** bij elke stap klopt het inspectiemoment (zie *Echte cijfers*), je beslissingslogboek staat
  in de app, en je kan voor elk getal in één klik de code vinden die het maakte.
- **Hint 1:** voer enkel de stap uit die je vraagt. Controleer eerst, bouw dan verder.
- **Hint 2:** ander getal dan je buur? Goud waard: welke keuze maakte jouw AI anders? Typische verschillen:
  ICE wel of niet weg, `< 360` of `<= 360`, lege aankomsten als 0.
- **Hint 3:** vergelijk je trechter met de controlegetallen. Na "binnenlands" hoort 1 959 711 rijen over te
  blijven. Houd je er 1 989 096 over, dan filterde je enkel op operator en zitten ICE en INT (onder
  "SNCB/NMBS") er nog in.
- **Hint 4 (git):** commit na elke stap die werkt en groen is (`git status`, `git diff --stat`, `git add .`,
  `git commit -m "..."`, `git log --oneline`), of laat Claude het doen met de commitprompt. Stap 7 (twee
  sub-apps) doe je op een branch `twee-apps`: werkt het, dan `git switch main` + `git merge twee-apps`;
  mislukt het, dan `git switch main` + `git branch -D twee-apps`.
- **Veelgemaakte fouten:** gemiddelden bewaren in plaats van sommen; lege aankomsten vullen met 0;
  `@st.cache_data` op een functie die de datum niet als parameter krijgt; de volledige CSV bij elke klik inlezen;
  committen zonder het verschil gezien te hebben.

### Opdracht: zes stukke apps (duo's, ±40')
- **Wat:** in `stukke-apps/` zitten zes apps (A tot F) in één app met knoppen. Elke app start netjes; ergens
  achter een knop zit één fout. Werkwijze: (1) 3 minuten zelf lezen, zonder AI; (2) hypothese in één zin;
  (3) pas dan de AI vragen met de bugprompt; (4) vergelijk: lost de fix het echt op, of verstopt hij het?
- **Klaar als:** je per app de oorzaak in eigen woorden kan uitleggen, en je een fix hebt die het probleem
  oplost in plaats van het te verstoppen.
- **Algemene hint:** probeer bij elke app meerdere keuzes en klik meer dan één keer. A, B en D geven een
  stacktrace; C, E en F niet.

**A · Minuten** (stacktrace)
- Hint 1: begin onderaan de stacktrace. Wat zegt het fouttype over *lege* waarden?
- Hint 2: werkt de knop bij een andere halte wel? Waarom zou Leuven anders zijn dan Beernem?
- Hint 3: bij de eerste halte van een rit is er geen aankomst. Wat doe je met die rijen, en zeg je hoeveel het er zijn?
- Git-controle: bekijk na de fix `git diff`. Staat er `fillna(0)` in? Dan is het een rode vlag.
- Valkuil: `fillna(0)` laat de fout verdwijnen, maar verandert de stiptheid (van 85 % naar 90 % in Leuven).

**B · Gisteren** (stacktrace)
- Hint 1: de stacktrace is kort. Wat betekent dat over waar de fout zit?
- Hint 2: werkt het wel met trein 1515? Wat is er anders aan de andere trein?
- Hint 3: de API geeft enkel ritten van *gisteren*. Wat als de trein gisteren niet reed? Wat moet de gebruiker dan zien?
- Valkuil: `try: ... except: pass`: de app toont gewoon niets, zonder uitleg.

**C · Eén dag** (geen stacktrace)
- Hint 1: wat verwachtte je na de tweede klik, en wat zie je?
- Hint 2: denk aan het rerun-model: wat is de waarde van de eerste knop in de run ná de tweede klik?
- Hint 3: een knop is maar één run `True`. Wat overleeft een rerun wél?

**D · Eén rit** (stacktrace)
- Hint 1: typ eens een treinnummer dat niet bestaat. Wat zegt de onderste regel?
- Hint 2: welke regel in `apps/d_datum.py` vraagt de *laatste* rij van een tabel?
- Hint 3: vertrouw nooit wat een gebruiker intypt. Wat moet er gebeuren als er geen rijen gevonden zijn?
- Extra (voor wie snel klaar is): D heeft nog een tweede, verborgen fout. Kies voor trein 1515 eerst een
  andere datum en kijk of de vertraging mee verandert. De gecachete functie krijgt enkel `treinnr` als
  parameter; alles waar het resultaat van afhangt (ook de datum) moet een parameter zijn.

**E · Vertrekbord** (geen stacktrace)
- Hint 1: kijk naar de volgorde na sorteren. Waar staan de treinen van 5 tot 9 u?
- Hint 2: welk type heeft de kolom met de geplande tijd?
- Hint 3: tekst wordt letter per letter vergeleken: `"10:06"` komt vóór `"5:36"`.

**F · Per relatie** (geen stacktrace)
- Hint 1: klik meerdere keren op de omzetting. Blijft het getal kloppen? En in een tweede browsertab?
- Hint 2: helpt de pagina herladen? Wat helpt wel?
- Hint 3: welke cache geeft een *kopie* terug, en welke deelt *hetzelfde object* met alle gebruikers?

- **Veelgemaakte fouten:** meteen de AI vragen zonder zelf te lezen; een fix aanvaarden die een rode vlag is
  (zie hieronder); "het werkt bij mij" als bewijs nemen.

### Opdracht: maak rode vlaggen structureel onmogelijk
- **Wat:** laat Claude een subagent `.claude/agents/fix-agent.md` en een sectie "Debuggen" in `CLAUDE.md` maken.
- **Klaar als:** beide bestanden bestaan zoals gevraagd; je gebruikt `@agent-fix-agent` + de bugprompt bij
  een stukke app; en als je hem vraagt een nieuw bestand te maken, lukt dat niet.
- **Hint 1:** lees beide bestanden na: staan de tools en de regels er zoals je vroeg?
- **Hint 2:** `tools` = wat hij mag. Geen `Write` (geen nieuwe bestanden), geen `Bash` (geen commando's).
- **Hint 3:** nieuwe agent niet zichtbaar? Herstart Claude Code als `.claude/agents/` net werd aangemaakt.
- **Hint 4:** de fix-agent heeft geen `Bash`, dus committen doe jij, na het bekijken van `git diff`.
- **Veelgemaakte fouten:** enkel de regels in `CLAUDE.md` zetten. Een regel kan de AI vergeten; een tool die hij niet heeft, kan hij niet gebruiken.

### Opdracht: tests per stap
- **Wat:** laat Claude `tests/test_stappen.py` (handgemaakte rijen per stap) en `tests/test_controlegetallen.py`
  (de getallen uit de app op de echte data) schrijven, en draai `pytest -v`.
- **Klaar als:** de tests draaien, en je kan voor elke test zeggen welke fout hij zou vangen.
- **Hint 1:** gebruik rijen waarvan jij het juiste antwoord kent: 359 en 360 seconden, een halte zonder aankomst, een ICE-trein.
- **Hint 2:** `pytest` importeert `app.py` zonder de app te starten. Daarom staat het starten onderaan, onder `if __name__ == "__main__":`.
- **Hint 3:** vraag bij elke test: welke fout zou deze test vangen? Kan je er geen bedenken, dan test hij niets.
- **Veelgemaakte fouten:** `pytest` in `requirements.txt` zetten (hoort in je conda-omgeving); groene tests als bewijs nemen.

## Commando's en prompts uit de les

**Demo's** (in de map `demo/`):
```powershell
streamlit run teller_fout.py
streamlit run teller_goed.py
streamlit run naieve_app.py
```
Stukke apps (in `stukke-apps/`) en referentie-app (in `referentie-app/`): `streamlit run app.py`

**Structuurprompt** (eerste prompt van de bouw: skelet, packages en git-repo)
```text
We bouwen in deze map een Streamlit-app en houden die netjes gestructureerd. Afspraken:
1. Eén `app.py` voor de interface; de logica in aparte, benoemde functies.
2. Een `requirements.txt` met enkel wat de app importeert, met versienummers (start: `streamlit`, `pandas`).
3. Een nieuw package? Vraag het EERST aan mij, met reden en alternatief. Installeer niets zonder mijn OK.
4. Data in `data/`, geheimen in `.env`. Zet `data/`, `.env`, `__pycache__/` en `.venv/` in `.gitignore`.
5. Maak er een git-repo van (`git init`, branch `main`) en doe een eerste commit "Skelet van de app". Commit daarna elke stap die werkt, met een duidelijke boodschap, en nooit zonder dat ik de wijziging zag.
6. Een korte `README.md` en een `CLAUDE.md` met deze afspraken.
Maak nu enkel dit skelet, nog geen dataverwerking.
```

**Het doel**
```text
Ons doel: een app die toont of een trein stipt is (minder dan 6 minuten vertraging), per station, per uur en per rit, voor september 2025. Bekijk de kolommen van data/Data_raw_punctuality_202509.csv (lees enkel de eerste 1 000 rijen) en maak een tabel: welke kolommen hebben we nodig voor dit doel en waarom, welke niet en waarom niet, en welke rijen laten we weg. Nog geen code voor de app.
```

**Startprompt**
```text
We bouwen een Streamlit-app op de ruwe stiptheidsdata van Infrabel (data/Data_raw_punctuality_202509.csv, ±340 MB). Doel: tonen of een trein stipt is, per station, per uur en per rit. Alles komt in één bestand app.py, met per stap een eigen sectie: bovenaan een korte uitleg in gewone taal, daarna het resultaat (rijen in en uit, waarom rijen wegvallen, de eerste rijen) en een controle die groen of rood kleurt. Hou onderaan een beslissingslogboek bij: een tabel met elke keuze die het resultaat verandert. Omdat de CSV groot is, draaien stap 0 tot 3 één keer op een knop en bewaren ze hun resultaat klein in data/. Voer enkel de stap uit die ik vraag.
```

Elke stap-prompt eindigt met: *"Zet bovenaan de sectie in gewone taal wat deze stap doet en waarom, en zet
elke keuze in het beslissingslogboek van de app."*

**Stap 0 · Verkennen**
```text
Stap 0: voeg in app.py een sectie "Stap 0 — Verkennen" toe. Lees de CSV in met enkel de kolommen uit ons doel. Toon het aantal rijen, het geheugengebruik, en per kolom het type, het aantal lege waarden en een voorbeeld. Zet het inlezen achter een knop "Voorbereiding uitvoeren" en bewaar het resultaat klein in data/, zodat de app niet bij elke klik 2 miljoen rijen inleest.
```
**Stap 1 · Opkuisen**
```text
Stap 1: voeg een sectie "Stap 1 — Opkuisen" toe. Zet DATDEP (bv. 01SEP2025) en de geplande tijden om naar echte datums, voeg uur en weekdag toe, hou enkel binnenlandse treinen over en voeg een kolom stipt toe: aankomst met minder dan 360 seconden vertraging, leeg als er geen aankomst is. Toon een trechter-tabel: rijen na elke deelstap en waarom rijen wegvielen.
```
**Git: een commit per stap** (na elke stap die werkt en groen is)
```powershell
git status
git diff --stat
git add .
git commit -m "Stap 1: opkuisen met trechter"
git log --oneline
```
Of laat Claude het doen:
```text
Commit de wijzigingen van stap 1. Toon me eerst `git status` en `git diff --stat` en leg in één zin uit wat er veranderd is. Schrijf een commitboodschap die zegt wat en waarom, en commit pas na mijn akkoord.
```

**De code achter elke stap**
```text
Voeg onder elke stap in app.py een uitklapvak "Waar staat dit in de code?" toe. Toon daarin voor elke functie die deze stap uitvoert: de naam, de regelnummers in app.py, één zin uitleg, en de code zelf (haal ze op met inspect.getsource, zodat ze altijd klopt met het bestand).
```
**Stap 2 · Parquet**
```text
Stap 2: voeg een sectie "Stap 2 — Opslaan als Parquet" toe. Schrijf het opgekuiste resultaat weg als Parquet-bestand in data/, en toon de bestandsgrootte van de CSV en van de Parquet, en hoelang het inlezen van elk duurt.
```
**Stap 3 · Aggregeren**
```text
Stap 3: voeg een sectie "Stap 3 — Vooraf aggregeren" toe: per dag × relatie en per halte × weekdag × uur, met het aantal aankomsten, het aantal stipte aankomsten en de som van de vertraging. Bewaar sommen, geen gemiddelden. Maak ook een tabel met één rij per rit. Toon een controle die groen of rood kleurt: tellen de aggregaten terug op tot het totaal?
```
**Beslissingslogboek**
```text
Voeg onderaan "Stap voor stap" een sectie "Beslissingslogboek" toe: een tabel met elke keuze die het resultaat verandert, met de stap, de keuze en de reden. Vul ze aan met alles wat we tot nu toe beslisten, en voeg bij elke volgende stap de nieuwe keuzes toe.
```
**Stap 4 · Overzicht**
```text
Stap 4: voeg een sectie "Stap 4 — Overzicht" toe die enkel de aggregaten inleest, met @st.cache_data. Toon de stiptheid per rit en per halte als KPI, een grafiek per uur en de slechtste haltes (minstens 3 000 aankomsten). Voeg filters toe voor weekdagen en uren, met key= zodat ze in st.session_state staan.
```
**Stap 5 · Inzoomen**
```text
Stap 5: voeg een sectie "Stap 5 — Inzoomen" toe. Kies een datum en een trein, en haal enkel die rit op uit de Parquet, met een filter bij het inlezen, gecachet per datum en trein. Toon per halte de vertraging en hoeveel er bijkwam. Voeg als tweede bron "Gisteren (live)" toe via de Infrabel-API, met dezelfde opkuisfunctie, en een duidelijke melding als de trein gisteren niet reed.
```
**Stap 6 · Inzicht**
```text
Stap 6: voeg een sectie "Stap 6 — Inzicht" toe met één zin conclusie voor de gekozen rit: de vertraging op de eindhalte, stipt of niet, en tussen welke haltes de meeste vertraging bijkwam. Voeg een kanttekening toe: hoe vaak was deze trein stipt over de hele maand?
```
**Stap 7 op een branch** (grote verbouwing: probeer eerst, behoud `main`)
```powershell
git switch -c twee-apps
git commit -am "Stap 7: twee sub-apps"
git switch main
git merge twee-apps
```
Mislukt het? Gooi de branch weg (`-D` wist de branch ook als hij niet samengevoegd is):
```powershell
git switch main
git branch -D twee-apps
```
Let op: `git commit -am` neemt enkel al gevolgde bestanden mee (hier `app.py`).

**Stap 7 · Twee apps in één**
```text
Stap 7: splits app.py in twee sub-apps met st.navigation (knoppen bovenaan). "Stap voor stap": alles wat we tot nu toe bouwden, met de uitleg, de controles, de code en het beslissingslogboek. "Gebruikersapp": voor iemand die enkel het antwoord wil, zonder technische details. Hou alles in app.py en maak van elke sub-app een functie.
```
**Stap 8 · Gebruikersapp** (OpenStreetMap-MCP nog niet actief? Controleer met `claude mcp list`)
```text
Stap 8: bouw de Gebruikersapp uit met twee tabs. Tab "Uitgezoomd: heel België": het overzicht uit stap 4 (de aggregaten: stiptheid voor heel België, per uur) en een kaart met de stiptheid per station (koppel PTCAR_NO aan de coördinaten uit de Infrabel-dataset operationele-punten-van-het-netwerk; rood onder 85 %, groen boven 95 %). Tab "Ingezoomd": één station en één trein, telkens naast het cijfer voor heel België. Gebruik de OpenStreetMap-MCP om mijn adres [jouw adres] om te zetten naar coördinaten, en zet het dichtste station als standaardkeuze.
```

**API in je browser** (trein 1515, gisteren):
```text
https://opendata.infrabel.be/api/explore/v2.1/catalog/datasets/ruwe-gegevens-van-stiptheid-d-1/exports/json?where=train_no%3D%221515%22
```

**Bugprompt**
```text
Als ik op [knop] klik, verwacht ik [X], maar ik krijg [Y / deze fout: ...]. Ik denk dat het komt door [hypothese]. Leg eerst uit wat de oorzaak is, voor je iets aanpast.
```
Plak een stacktrace altijd volledig mee, niet enkel de laatste regel.

**Met git zie je wat de AI echt veranderde** (eenmalig in de map `stukke-apps/`, vóór de fix):
```powershell
git init; git add .; git commit -m "Stukke apps: beginsituatie"
```
Na de fix:
```powershell
git diff --stat
git diff
git commit -am "Fix app A: lege aankomsten"
git restore apps/a_minuten.py
```
`git diff --stat`: welke bestanden, hoeveel regels. `git diff`: regel per regel (- weg, + erbij). Goed? Dan
`git commit -am`. Niet goed? `git restore apps/a_minuten.py` draait dat ene bestand terug. Voorbeeld van een
rode vlag in het diff: `fillna(0)` bij `DELAY_ARR`.

**Fix-agent + `CLAUDE.md`**
```text
Maak in deze repo een subagent .claude/agents/fix-agent.md die precies één bug oplost. Geef hem enkel de tools Read, Grep, Glob en Edit (geen Write, geen Bash). Hij legt eerst de oorzaak uit en wacht op mijn akkoord, gebruikt nooit try/except: pass, nooit fillna of dropna zonder te melden hoeveel rijen het raakt, zet de cache niet uit en past enkel het bestand met de fout aan. Voeg dezelfde regels toe als sectie "Debuggen" in CLAUDE.md. Toon me beide bestanden voor je ze opslaat.
```
Oproepen: `@agent-fix-agent` + de bugprompt.

**AI laten zichzelf controleren** (`CLAUDE.md`)
```text
Zet in CLAUDE.md: "Draai na elke wijziging pytest en toon het resultaat. Is er iets rood, stop dan en leg uit waarom." Schrijf bij elke bug eerst een test die de fout toont, en pas daarna de fix. Commit pas als alle tests groen zijn.
```
**Tests per stap**
```text
Schrijf in tests/test_stappen.py voor elke stap uit "Stap voor stap" een test die automatisch nakijkt wat we in de app met het oog controleerden. Gebruik een paar handgemaakte rijen waarvan je het juiste antwoord kent (bv. een trein met 359 en een met 360 seconden vertraging, een halte zonder aankomst, een ICE-trein). Schrijf daarna in tests/test_controlegetallen.py tests die de getallen uit de app nakijken op de echte data in data/.
```
```powershell
pip install pytest
pytest -v
```

## Echte cijfers uit de dataset

September 2025, `data/Data_raw_punctuality_202509.csv`:

| | |
|---|---|
| CSV | 342 MB, 2 015 606 rijen (30 dagen, 634 haltes, 117 relaties), 22 kolommen (13 nodig) |
| Geheugen na `pd.read_csv` | ±2,0 GB; ±8 s per klik zonder cache |
| Lege aankomsten / vertrekken | ±97 600 (eerste halte) / ±97 500 (laatste halte) |
| Na "binnenlands" | 1 959 711 rijen (55 895 weg); enkel op operator filteren laat 29 385 internationale rijen staan |
| Met gemeten aankomst (`stipt`) | 1 863 516 |
| Parquet (opgekuist) | ±17 MB (16,5 MB); inlezen < 1 s; één rit: 36 rijen in 0,06 s |
| Aggregaat dag × relatie | 2 920 rijen, ±41 KB |
| Aggregaat halte × weekdag × uur | 80 010 rijen |
| Stipt per halte / per rit / Noord-Zuidregel / officieel | 92,4 % / 91,0 % / 92,5 % / **91,98 %** |
| Spits | tot 89 % om 17–18 u; 4–6 u: 95,7–97,5 % |
| Slechtste haltes (≥ 3 000 aankomsten) | Bosvoorde 88,3 % · Hoeilaart 88,4 % · Lonzee 88,6 % · Groenendaal 88,7 % · Brussel-Centraal 88,8 % |
| Kleine aantallen | om 2 u 's nachts "50 %", over een handvol treinen: kijk altijd naar n |
| Trein 1515, 01/09/2025 (IC 03 Blankenberge → Hasselt) | Brussel-Zuid 2,2 min → Brussel-Centraal 18,7 min (±16 min erbij in de Noord-Zuidverbinding, grootste sprong Kapellekerk → Centraal +9,9 min); Hasselt 18,4 min: niet stipt. Over de maand: 30 ritten, 77 % stipt |
| Infrabel-telling vs ruwe data | Infrabel telt 116 956 treinen; de ruwe data geeft 99 938 ritten met gemeten aankomst |

Infrabel publiceert dezelfde data op vijf niveaus: trein × halte × dag (±2 miljoen/maand) · relatie ×
station × moment × maand (36 892) · halte × maand (31 245) · type trein of moment × maand (±2 000) ·
land × maand (128, het officiële cijfer).

## Extra uitleg

**Waarom de teller op 1 blijft staan**
`teller = 0` staat bovenaan het script. Bij elke klik draait het hele script opnieuw, dus wordt `teller`
telkens opnieuw 0, en daarna +1. Met `st.session_state` blijft de waarde bestaan tussen reruns.

**Waarom een juist getal geen juiste methode bewijst**
Per halte: 92,4 %. Per rit: 91,0 %. Allebei dicht bij het officiële 91,98 %. Twee methodes, twee
antwoorden. Advies: begrijpen gaat boven exact matchen. Snap je hoe jouw getal tot stand kwam en kan je
elke stap controleren? Dan is het goed. Tegenover de business: leg uit wat jij deed en waarom het een
beetje afwijkt.

**Rode vlaggen in een fix van de AI**
- `try: ... except: pass`: de foutmelding verdwijnt, het probleem niet. Nu faalt de app stil.
- `fillna(0)` of `dropna()` zonder te zeggen hoeveel rijen het raakt: je resultaat verandert ongemerkt.
- "Ik heb de cache uitgezet": werkt, maar de app wordt traag en de oorzaak blijft.
- Wijzigingen in vijf bestanden voor één fout in één regel: vraag waarom.

**Analogie voor caching**
`cache_data` is een fotokopie van een boek: iedereen krijgt een eigen exemplaar. `cache_resource` is het
ene boek in de bibliotheek: wie erin schrijft, verandert het voor iedereen.

**Checklist: een data-app die je kan uitleggen** (afsluiting)
- Heb je eerst het doel bepaald, en enkel de data verwerkt die daarvoor nodig is?
- Kan je voor elk getal in één klik de code vinden die het maakte?
- Staat elke keuze in je beslissingslogboek, met de reden?
- Heb je de stacktrace zelf gelezen, vóór je de AI vroeg?
- Kijken je tests automatisch dezelfde stappen na als jij in de app?
- Staat elke werkende stap als commit in git, en heb je een grote verbouwing op een branch geprobeerd?

Deze structuur is het vertrekpunt voor je eigen project in de bouwavonden.

**Van één maand naar meerdere (doorkijk)**
Eén Parquet per maand in een map (`data/maand=2025-09/`, ...); aggregaten per maand achter elkaar geplakt
(±41 KB per maand); inzoomen met `pd.read_parquet("data/", filters=[...])` of DuckDB; dagelijks de API van
gisteren erbij.

**Meer lezen**
- Streamlit docs, Architecture & execution (https://docs.streamlit.io/develop/concepts/architecture/run-your-app)
- Claude Code docs, Subagents (https://code.claude.com/docs/en/sub-agents)
- Infrabel open data (https://opendata.infrabel.be/explore/)

## Verdieping (optioneel, thuis)

- Klap in de referentie-app de codevakken open: begrijp je elke functie?
- Zoek je dagelijkse trein op: hoe stipt was hij in september?
- Bouw de app uit naar meerdere maanden: haal een tweede maand bij Infrabel.
- Tech-savvy: zet de stappen als pure functies in `pipeline.py` en laat `pytest` ze nakijken
  (voorbeeld in `referentie-app/alternatief-pipeline/`).

## Veelgestelde vragen

**Waarom niet gewoon de hele CSV in de app laden?**
342 MB wordt ±2 GB in het geheugen en ±8 s per klik. GitHub weigert bestanden > 100 MB, en Streamlit Cloud
heeft beperkt geheugen. Daarom: vooraf verwerken, klein bewaren.

**Mijn getal verschilt een beetje van dat van mijn buur. Wie heeft gelijk?**
Zoek de keuze die verschilt (ICE, `<` of `<=`, lege aankomsten) en beslis welke juist is voor jouw doel.
Zet ze in het beslissingslogboek.

**Waarom geeft de API niets terug voor mijn trein?**
De API geeft enkel gisteren. Reed je trein gisteren niet (bv. enkel in het weekend), dan krijg je een lege lijst.

**Hoort pytest in `requirements.txt`?**
Nee, in je conda-omgeving. Streamlit Cloud heeft het niet nodig om je app te draaien.

**Wat is `@agent-fix-agent`?**
Zo roep je in Claude Code een eigen subagent op. Geef de bugprompt erbij.

**Alle tests zijn groen. Is mijn app dus juist?**
Nee. Groene tests bewijzen enkel dat getest werd wat getest werd. Vraag: welke fout zou deze test vangen?
