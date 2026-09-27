# M3 Explore — overzicht (lessen 1–8)

> **Nog niet uitgewerkt: de inhoud kan nog veranderen.** Dit overzicht komt uit het cursusplan. Gebruik het om je voor te bereiden, niet als definitieve lesinhoud.

Module 3 stelt één vraag: *wat vertelt de data ons?* In CRISP-DM is dit de fase **Data Understanding**. Je leert data verkennen, de statistiek die je echt nodig hebt, eerlijke grafieken maken, een dashboard bouwen voor iemand die een beslissing moet nemen, en een verhaal vertellen met data. De module eindigt met een project in duo (dashboard + datastory) en een no-AI gesprek.

---

## Les 1 — Datatypes & meetniveaus, tidy data

**Doel.** Weten welk soort gegeven je voor je hebt, en daaruit afleiden wat je mag berekenen en welke grafiek past.

**Kernbegrippen**
- **Datatype**: hoe de computer een waarde opslaat (tekst, geheel getal, kommagetal, datum, ja/nee).
- **Meetniveau**: wat een waarde betekent. *Nominaal*: categorieën zonder volgorde (biersoort). *Ordinaal*: categorieën met volgorde (laag/midden/hoog). *Interval/ratio*: getallen waarmee je kan rekenen (temperatuur, aantal passagiers).
- **Wat mag je berekenen?** Een gemiddelde van postcodes of van categorienummers heeft geen betekenis, ook al lukt de berekening.
- **Tidy data**: een nette tabelvorm waarin elke kolom één variabele is, elke rij één waarneming en elke cel één waarde.

**Wat je waarschijnlijk doet.** Kolommen van een dataset indelen per meetniveau, en een rommelige tabel herschikken naar tidy data.

**Voorbereiden.** Denk terug aan de datasets uit de vorige modules: wat was één rij (een crash, een trein per halte, een gistlot)?

**Hints**
- Een getal in een kolom is niet automatisch iets om mee te rekenen. Vraag je af wat het betekent.
- Staat dezelfde soort informatie verspreid over meerdere kolommen (bv. één kolom per maand)? Dan is je tabel waarschijnlijk nog niet tidy.

---

## Les 2 — EDA met pandas, AI-assisted

**Doel.** Een dataset systematisch verkennen met een vast recept, en een door AI gegenereerd verkenningsrapport kritisch nalezen.

**Kernbegrippen**
- **EDA (exploratory data analysis)**: de data verkennen vóór je conclusies trekt: vorm, ontbrekende waarden, verdelingen, uitschieters, verbanden.
- **pandas**: de Python-bibliotheek om met tabellen (DataFrames) te werken.
- **Vast EDA-recept**: elke keer dezelfde stappen, zodat je niets vergeet.

**Wat je waarschijnlijk doet.** Met Claude Code een dataset verkennen en het resultaat nalezen: klopt wat de AI beweert?

**Voorbereiden.** Zorg dat je omgeving `syntra-ds` werkt en je Claude Code kan starten in een projectmap.

**Hints**
- Vraag bij elke bewering in een AI-rapport: hoe kan ik dit zelf nagaan?
- Tel altijd het aantal rijen en ontbrekende waarden per kolom, voor je iets anders doet.

---

## Les 3 — Statistiek die je écht nodig hebt

**Doel.** De statistische valkuilen herkennen waar analyses het vaakst op mislopen.

**Kernbegrippen**
- **Mediaan vs. gemiddelde**: de mediaan is de middelste waarde. Ze is minder gevoelig voor uitschieters dan het gemiddelde.
- **Correlatie ≠ causaliteit**: twee dingen die samen bewegen, veroorzaken elkaar niet noodzakelijk.
- **Simpson's paradox**: een verband dat je ziet in de totale groep kan verdwijnen of omkeren als je de subgroepen apart bekijkt.
- **Survivorship bias**: je kijkt enkel naar wat "overleefd" heeft (bv. enkel de bedrijven die nog bestaan) en trekt daardoor verkeerde conclusies.
- **Onzekerheid**: elk cijfer uit data heeft een marge. Een klein aantal waarnemingen geeft een onbetrouwbaar percentage.

**Wat je waarschijnlijk doet.** Voorbeelden van deze valkuilen herkennen en uitleggen.

**Voorbereiden.** Herinner je het noemerprobleem uit module 1 ("minder crashes = veiliger?"): ook dat is zo'n valkuil.

**Hints**
- Zie je een opvallend verband? Vraag: kan een derde factor beide verklaren?
- Zie je een extreem percentage? Vraag: over hoeveel gevallen gaat het?

---

## Les 4 — Visualisatie: welke grafiek bij welke vraag

**Doel.** De juiste grafiek kiezen voor de vraag die je beantwoordt, en herkennen hoe je met een grafiek kan misleiden.

**Kernbegrippen**
- **Grafiektype bij de vraag**: vergelijken, verloop in de tijd, verdeling, verband, of deel van het geheel vragen elk een ander type.
- **Liegen met een grafiek**: bv. een y-as die niet bij nul begint, een ongelijke schaal, of een weggelaten context.

**Wat je waarschijnlijk doet.** Grafieken beoordelen en verbeteren, en zelf grafieken maken voor concrete vragen.

**Voorbereiden.** Formuleer voor een dataset die je kent twee of drie vragen die je met een grafiek zou willen beantwoorden.

**Hints**
- Begin bij de vraag, niet bij het grafiektype.
- Vraag je bij elke grafiek af: wat moet de lezer in drie seconden zien?

---

## Les 5 — Dashboard bouwen voor een gebruiker die beslist

**Doel.** Een dashboard ontwerpen voor een concrete gebruiker en een concrete beslissing.

**Kernbegrippen**
- **Dashboard**: een overzicht van de belangrijkste cijfers en grafieken, voor iemand die er iets mee moet doen.
- **Gebruiker en beslissing**: wie kijkt ernaar, en wat beslist die op basis ervan? (zelfde test als bij een KPI).

**Wat je waarschijnlijk doet.** Een dashboard ontwerpen en bouwen, vertrekkend van een gebruiker en een beslissing.

**Voorbereiden.** Herlees je KPI's uit module 2 en de dashboardoefening uit de les over computationeel denken.

**Hints**
- Een dashboard dat niemand opent, is een faalpatroon uit module 2. Begin bij de gebruiker.
- Minder is meer: elk element moet een beslissing ondersteunen.

---

## Les 6 — Data storytelling

**Doel.** Een analyse vertellen als verhaal: situatie → complicatie → vraag → antwoord.

**Kernbegrippen**
- **Situatie**: wat iedereen al weet.
- **Complicatie**: wat er verandert of misloopt.
- **Vraag**: de vraag die daaruit volgt.
- **Antwoord**: wat de data zegt, en wat je voorstelt.

**Wat je waarschijnlijk doet.** Een eigen analyse herschrijven in deze vier stappen.

**Voorbereiden.** Kies een inzicht dat je al eens uit data haalde, en probeer het in vier zinnen te vertellen.

**Hints**
- Begin niet met je methode, maar met de situatie van je publiek.
- Eén boodschap per verhaal.

---

## Les 7 — Project (bouwavond)

**Doel.** In duo werken aan het project van de module: een dashboard en een datastory, op een case die Tim, de lesgever, aanbrengt.

**Wat je waarschijnlijk doet.** Bouwen, verkennen, grafieken kiezen, het verhaal opbouwen, en je keuzes bijhouden in het beslissingslogboek.

**Voorbereiden.** Zorg dat je repo, omgeving en Claude Code werken. Spreek met je duo-partner af wie wat doet.

**Hints**
- Noteer elk AI-voorstel dat je verwerpt, en waarom, in je beslissingslogboek.
- Bij analyses zitten veel aannames: werk in korte stappen en keur zelf elke stap goed.

---

## Les 8 — Oplevering + no-AI gesprek (evaluatiemoment)

**Doel.** Je dashboard en datastory opleveren, en zonder AI uitleggen hoe je tot je conclusies kwam.

**Kernbegrippen**
- **No-AI gesprek**: een gesprek zonder AI-hulp waarin je toont dat je je eigen werk begrijpt.
- **Beslissingslogboek**: de basis voor dat gesprek.

**Voorbereiden.** Loop je beslissingslogboek door. Kan je elke grafiek en elk cijfer verantwoorden?

**Hints**
- Het AI-contract geldt: alles mag, alles moet je kunnen uitleggen.
- Bereid je voor op vragen over valkuilen: noemer, Simpson, correlatie vs. causaliteit.
