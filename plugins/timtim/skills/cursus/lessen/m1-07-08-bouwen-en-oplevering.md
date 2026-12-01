# M1 · Les 7–8 — Tweede bouwavond, oplevering en no-AI gesprek
> Je werkt project 1 af, levert het op, en toont in een gesprek zonder AI dat je elke stap, elk cijfer en elke keuze van je app kan uitleggen.

## Waar gaat deze les over

Module M1 eindigt met:
- **Les 7: tweede bouwavond.** Je bouwt verder aan project 1 (zie het bestand over project 1 voor de
  volledige opdracht in zeven stappen).
- **Les 8: oplevering + no-AI gesprek.** Het evaluatiemoment van M1.

Het no-AI gesprek toetst het AI-contract uit de eerste les: *alles mag, alles moet je kunnen uitleggen.*
Tijdens het bouwen mag je AI zo veel gebruiken als je wil. In het gesprek zelf niet.

## Kernbegrippen

**Oplevering**
Wat je meebrengt:
- de link naar je GitHub-repo met `pipeline.py`, `app.py`, tests, `CLAUDE.md` en `beslissingslogboek.md`;
- een werkende, publieke Streamlit-URL (geen `localhost`);
- je originele ontwerp uit stap 1 (foto of digitaal bestand).

**No-AI gesprek**
Je loopt samen met de lesgever, zonder AI, door je applicatie. Bij elke stap, elk cijfer en elke keuze moet
je rechtstreeks **vanuit de app zelf** kunnen aanwijzen en uitleggen waarom het er zo uitziet.

**Beslissingslogboek**
Welk AI-voorstel verwierp je, en waarom? Welke keuzes veranderen het resultaat? Het logboek is een
**geheugensteun, geen vervanging**: wat je niet in de applicatie kan tonen, kan je ook niet enkel op papier
verdedigen. Het logboek komt terug in elk project en elk no-AI gesprek van de opleiding.

**Uitlegbaarheid**
Een dashboard dat in één keer gebouwd werd, kan je enkel geloven of niet geloven. Een pijplijn met
inspecteerbare stappen, tests en een logboek kan je controleren. Dat is waar het gesprek over gaat.

## Wat je in de les doet

**Les 7 (bouwen):**
1. Kijk waar je staat in de zeven stappen: ontwerp · spec-prompt · pijplijn · `CLAUDE.md` · git · tests · deploy.
2. Werk de ontbrekende stappen af, telkens met één prompt per stap en een controle.
3. Deploy vroeg, zodat je nog tijd hebt als Streamlit Cloud een fout geeft.
4. Oefen je uitleg: loop je eigen app door alsof je het gesprek al voert.

**Les 8 (oplevering):**
1. Je levert op (repo, URL, ontwerp).
2. No-AI gesprek over je app.

## Opdrachten

### Opdracht: werk project 1 af
- **Wat:** alle zeven stappen van de projectopdracht afgewerkt, met een publieke URL.
- **Klaar als:** je elk evaluatiecriterium hieronder met "ja" kan beantwoorden.
- **Hint 1:** loop de evaluatiecriteria één voor één af en zet een kruisje waar je nog twijfelt.
- **Hint 2:** begin bij wat het zwaarst weegt in het gesprek: kan je elk getal terugvinden in een stap van je app?
- **Hint 3:** vraag Claude om je app te *controleren* tegen de criteria, niet om ontbrekende stukken in één keer bij te bouwen. Laat het een lijstje geven, en werk het zelf stap voor stap af.
- **Veelgemaakte fouten:**
  - Op het laatste moment nog grote stukken laten genereren die je niet meer kan uitleggen.
  - Pas op de laatste dag deployen.
  - Een logboek dat zegt "we hebben iets aangepast" in plaats van *wat* en *waarom*.

**Evaluatiecriteria** (uit de projectopdracht):
- Kan je voor **elk getal** op je dashboard aanwijzen in welke stap het ontstond?
- Toont de app hoeveel rijen er bij elke stap wegvallen, en **waarom**?
- Staan de aannames (bv. ontbrekende coördinaten, geen noemer, categorie-keuzes) expliciet op het dashboard of in het logboek?
- Heeft de repo een `CLAUDE.md` met jullie eigen afspraken?
- Is er minstens één branch gebruikt en terug gemerged?
- Hebben jullie zelf onderzocht wat de AI-tests **niet** testen, en er iets aan gedaan?
- Is het beslissingslogboek concreet?

Deze zeven criteria komen uit de projectopdracht van M1. De opleiding heeft ook twee algemene evaluatiebladen (rubrics, vijf criteria van 0 tot 4, totaal op 20); zie `m1-evaluatie-rubrics.md`. Voor M1 zelf bestaat er in het lesmateriaal geen apart rubricblad: vraag bij Tim hoe de quotering van M1 precies verloopt.

### Opdracht: bereid je no-AI gesprek voor
- **Wat:** oefen je app uit te leggen zonder AI, vanuit de app zelf.
- **Klaar als:** je zonder hulp, van boven naar onder, door je app kan lopen en bij elke stap kan zeggen:
  wat gebeurt hier, hoeveel rijen gaan erin en eruit, waarom, en welke keuze zat erachter.
- **Hint 1:** kies drie getallen op je dashboard. Kan je voor elk tonen uit welke stap het komt?
- **Hint 2:** kies twee keuzes uit je logboek. Kan je uitleggen wat er zou veranderen als je anders had gekozen?
- **Hint 3:** laat een medecursist (of iemand thuis) "waarom?"-vragen stellen bij elke stap. Waar je
  hapert, zit een stuk dat je nog niet begrijpt: open dan de code achter die stap en lees ze na.
- **Veelgemaakte fouten:**
  - Het logboek voorlezen in plaats van in de app te tonen.
  - Code in je repo die je nooit gelezen hebt.
  - Niet weten welke tests er zijn en wat ze niet testen.

## Commando's en prompts uit de les

Voor deze lessen bestaat geen deck. De eerste twee prompts zijn **voorstellen van de coach** (niet uit
de les), gebaseerd op de evaluatiecriteria. Ze zijn bedoeld om te controleren en te oefenen, niet om het
werk over te nemen.

**Zelfcontrole tegen de criteria** (voorstel)
```text
Loop mijn repo en app na tegen deze criteria: (1) kan je voor elk getal op het dashboard aanwijzen in welke stap het ontstond, (2) toont de app per stap hoeveel rijen wegvallen en waarom, (3) staan de aannames expliciet op het dashboard of in het logboek, (4) is er een CLAUDE.md met eigen afspraken, (5) is er minstens één branch gemerged, (6) is er een test die iets opvangt wat de AI-tests niet testten, (7) is het beslissingslogboek concreet. Geef per criterium ja/nee en wat er ontbreekt. Pas zelf niets aan.
```

**Oefengesprek** (voorstel)
```text
Speel de lesgever in mijn no-AI gesprek. Stel me één voor één vragen over mijn app: waarom deze stap, waar komt dit getal vandaan, wat gebeurt er met lege waarden, waarom deze keuze in het logboek. Geef zelf geen antwoorden en geen hints. Wacht na elke vraag op mijn antwoord.
```

**Check vóór je deployt** (uit de setup-les)
```text
Is deze repo klaar voor Streamlit Community Cloud? Check requirements.txt, het main file (app.py), lokale paden en secrets in de code.
Geef een lijstje van wat nog moet gebeuren — pas zelf niets aan.
```

**Wat test dit niet?**
```powershell
pytest -v
```
Vraag daarna bij elke test: welke fout zou deze test vangen? Kan je er geen bedenken, dan test hij niets.

## Echte cijfers uit de dataset

Geen nieuwe dataset: je werkt op je eigen projectdata of de demo-case (zie het bestand over project 1).
Zet enkel getallen op je dashboard die je zelf in de data hebt nagekeken, en die je kan terugvinden in een stap van je app.

## Extra uitleg

**Wat je in het gesprek kan verwachten**
Samen door je applicatie lopen, zonder AI. Vragen in de geest van:
- "Waar komt dit getal vandaan? Toon me de stap."
- "Hoeveel rijen vallen hier weg, en waarom?"
- "Wat gebeurt er met ontbrekende waarden?"
- "Waarom deze categorieën, en waarom deze indeelregel?"
- "Welk voorstel van de AI heb je niet gevolgd, en waarom?"
- "Wat testen je tests niet?"

Het gaat niet om perfecte code, maar om begrip: kan je uitleggen wat je app doet en waarom.

**Waarom "vanuit de app zelf"?**
In de treinen-app zag je het principe: elke stap toont uitleg, rijen in en uit, een controle en de code
erachter. Een app die zo gebouwd is, helpt je in het gesprek: je hoeft niets uit het hoofd te kennen, je
toont het. Een app die in één keer gegenereerd werd, kan je enkel verdedigen met "de AI heeft dat zo gedaan",
en dat is net wat het AI-contract uitsluit.

**Veel of weinig autonomie in de laatste rechte lijn?**
Veel autonomie loont bij software engineering met een vaste architectuur: een UI rond een analyse die al
vastligt. Bij de analyse zelf zitten veel aannames: hou daar de lus kort en keur elke stap goed. Laat dus
gerust meer werk doen aan de opmaak, maar niet aan wat je getallen bepaalt.

**Analogie**
Het no-AI gesprek is een rondleiding in je eigen huis. Je hoeft niet te weten hoe elke buis gelegd werd,
maar je moet wel kunnen zeggen waar de meterkast zit, waarom de keuken daar staat, en wat je aan het
oorspronkelijke plan veranderde.

**Na M1**
Het beslissingslogboek en het no-AI gesprek komen terug in elke module: M2 eindigt met een pitch en een
no-AI verdediging, M3 en M4 met een oplevering en een no-AI gesprek. De rubrics voor
de pitch en de verdediging staan in `m1-evaluatie-rubrics.md`.

## Verdieping (optioneel, thuis)

- Lees de code achter elke stap van je eigen app en schrijf per functie één zin uitleg in je eigen woorden.
- Zet bewust een fout in `pipeline.py` en kijk welke tests rood worden. Blijft alles groen? Schrijf dan de ontbrekende test.
- Voeg aan je logboek per keuze toe wat er zou veranderen als je anders had gekozen.

## Veelgestelde vragen

**Mag ik tijdens het gesprek mijn logboek gebruiken?**
Het logboek is een geheugensteun, geen vervanging. Wat je niet in de applicatie kan tonen, kan je ook niet
enkel op papier verdedigen.

**Moet ik elke regel code kunnen uitleggen?**
Je moet elke stap, elk cijfer en elke keuze kunnen uitleggen vanuit de app. Code lezen in de diepte is
verdieping; begrijpen wat een stap doet en waarom, is de kern.

**Wat als mijn app online niet werkt op de dag van de oplevering?**
Deploy daarom al tijdens de bouwavond. Je moet een werkende, publieke URL meebrengen.

**Doen we het gesprek alleen of in duo?**
Het project zelf mag individueel of in duo. Hoe het gesprek precies verloopt, staat niet vast in het
lesmateriaal: vraag het na bij de lesgever. Bereid je in elk geval voor alsof jij alleen de hele app moet
uitleggen.

**Wat als ik een deadline mis?**
Deadlines tellen: er is één herkansing, met puntenverlies. Verwittig de lesgever als je niet kan komen.

**Mag ik AI gebruiken om me voor te bereiden?**
Ja: bv. met de oefengesprek-prompt hierboven. In het gesprek zelf niet.

**Wat als ik een vraag niet kan beantwoorden?**
Zeg wat je wél weet en in welke stap van je app je het zou nakijken. Een van de afspraken van de
opleiding is "liever een fout antwoord dan geen antwoord". Oefen daarom vooraf met "waarom?"-vragen.
