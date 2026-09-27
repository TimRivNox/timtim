# M4 Prepare — overzicht (lessen 1–8)

> **Nog niet uitgewerkt: de inhoud kan nog veranderen.** Dit overzicht komt uit het cursusplan. Gebruik het om je voor te bereiden, niet als definitieve lesinhoud.

Module 4 stelt één vraag: *hoe maken we data bruikbaar?* In CRISP-DM is dit de fase **Data Preparation**. Je leert datakwaliteit bewaken, data opkuisen, data binnenhalen via API's en bestanden, en een pipeline bouwen die reproduceerbaar in productie kan draaien. De module eindigt met een end-to-end project en het slotmoment van het eerste jaar.

---

## Les 1 — Datakwaliteit: zes dimensies, data contracts, validatie

**Doel.** Datakwaliteit meetbaar maken, en een pipeline laten stoppen wanneer er slechte data binnenkomt.

**Kernbegrippen**
- **Zes dimensies van datakwaliteit**: een vaste lijst van aspecten waarop je data beoordeelt, bv. of ze volledig, juist en tijdig is.
- **Data contract**: een afspraak tussen wie data levert en wie ze gebruikt: welke kolommen, welke types, welke waarden zijn toegelaten.
- **Validatielaag**: code die de data controleert tegen die afspraken, en de pipeline stillegt als ze niet kloppen, in plaats van stil verder te rekenen met slechte data.

**Wat je waarschijnlijk doet.** Regels opstellen waaraan een dataset moet voldoen, en een controle bouwen die faalt als dat niet zo is.

**Voorbereiden.** Denk terug aan de rommel in datasets uit vorige modules (datums als tekst, lege waarden, eenheden die niet klopten).

**Hints**
- Een fout die de pipeline stillegt, is beter dan een fout die niemand ziet.
- Schrijf elke regel op als "wat mag er binnenkomen?", niet als "wat verwacht ik?".

---

## Les 2 — Data cleaning

**Doel.** Data opkuisen met beredeneerde keuzes: ontbrekende waarden, duplicaten, eenheden, fuzzy matching.

**Kernbegrippen**
- **Missing values**: ontbrekende waarden. Vraag eerst *waarom* iets ontbreekt, voor je iets invult.
- **Imputeren**: een ontbrekende waarde invullen met een schatting. Dat is een aanname en hoort in je beslissingslogboek.
- **Duplicaten**: dezelfde waarneming die meer dan één keer voorkomt.
- **Eenheden**: dezelfde grootheid in verschillende eenheden (bv. % tegenover ppm).
- **Fuzzy matching**: waarden koppelen die bijna maar niet exact gelijk zijn (tikfouten, andere schrijfwijze).

**Wat je waarschijnlijk doet.** Een rommelige dataset opkuisen en elke keuze verantwoorden.

**Voorbereiden.** Herlees de aannames die in de brouwerij-case fout bleken (bv. O2 in % die ppm bleek te zijn).

**Hints**
- Een lege waarde is iets anders dan 0.
- Noteer bij elke opkuisstap hoeveel rijen je verandert of verwijdert, en waarom.

---

## Les 3 — API's gebruiken

**Doel.** Data ophalen via een API, veilig en correct.

**Kernbegrippen**
- **API**: een manier waarop programma's met elkaar praten; je vraagt data op via een webadres met parameters.
- **REST**: een veelgebruikte stijl van web-API's.
- **JSON**: een tekstformaat voor gestructureerde data, veel gebruikt door API's.
- **Auth (authenticatie)**: bewijzen wie je bent, vaak met een sleutel of token.
- **Rate limit**: een grens aan het aantal oproepen per tijdseenheid.
- **Paginering**: grote resultaten komen in stukken (pagina's) die je een voor een ophaalt.
- **Secrets**: sleutels en wachtwoorden. Die horen nooit in je code of in git.

**Wat je waarschijnlijk doet.** Een API aanspreken, de JSON-antwoorden verwerken, en je sleutels veilig bewaren.

**Voorbereiden.** Herinner je hoe je in module 1 live data ophaalde en waar je secrets bewaart (bv. `.streamlit/secrets.toml`, nooit op GitHub).

**Hints**
- Kijk altijd of een API kosten per oproep heeft.
- Heb je minder resultaten dan verwacht? Controleer of er paginering is.

---

## Les 4 — Data binnenhalen: bestanden, scraping, PLC-tijdreeksen

**Doel.** Data uit verschillende soorten bronnen binnenhalen en bewaren in een geschikt formaat.

**Kernbegrippen**
- **Parquet**: een compact, snel bestandsformaat voor tabellen, dat ook de datatypes bewaart.
- **Scraping**: data automatisch van webpagina's halen. Vraag eerst: mag het?
- **Tijdreeks**: metingen die in de tijd geordend zijn, bv. PLC-data per 10 minuten.

**Wat je waarschijnlijk doet.** Bestanden inlezen en omzetten, nadenken over scraping, en werken met tijdreeksen uit een PLC.

**Voorbereiden.** Bekijk het Parquet-bestand van de brouwerij-case en de manier waarop je er in Python mee werkt.

**Hints**
- Controleer bij tijdreeksen: zijn de tijdstippen regelmatig, en wat gebeurt er met gaten?
- Bij scraping: kijk naar de gebruiksvoorwaarden van de website.

---

## Les 5 — Voorbeeld van operationalisering met Step7

**Doel.** Zien hoe een pipeline in productie draait op PLC-data: hoe ruwe sensordata in de praktijk tot een dashboard of model komt.

**Kernbegrippen**
- **Operationaliseren**: een analyse of model zo inrichten dat het elke dag betrouwbaar draait, niet enkel één keer op je laptop.
- **PLC / Step7**: de computer die de installatie stuurt, en de Siemens-software waarmee die geprogrammeerd wordt.

**Wat je waarschijnlijk doet.** Een concreet praktijkvoorbeeld volgen, met PLC-data uit een brouwerij.

**Voorbereiden.** Herlees de CO2- en O2-case uit module 2 (baseline = PLC + operatoren).

**Hints**
- Let op de stappen tussen de sensor en het dashboard: waar kan het misgaan, en wie merkt het?

---

## Les 6 — Pipelines & reproduceerbaarheid

**Doel.** Van een notebook naar een script naar een pipeline die elke keer hetzelfde resultaat geeft.

**Kernbegrippen**
- **Pipeline**: een vaste reeks stappen die data van de bron tot het eindresultaat brengt.
- **Reproduceerbaarheid**: iemand anders (of jij later) krijgt met dezelfde input hetzelfde resultaat.
- **Idempotentie**: een stap twee keer uitvoeren geeft hetzelfde resultaat als één keer (bv. geen dubbele rijen als je hem opnieuw draait).
- **Logging**: bijhouden wat de pipeline deed, wanneer, en wat er misliep.
- **Scheduling**: de pipeline automatisch laten draaien op vaste momenten.

**Wat je waarschijnlijk doet.** Een analyse omzetten naar een script of pipeline, met logging, en nadenken over automatisch plannen.

**Voorbereiden.** Herinner je de architectuur van de treinen-app uit module 1: één keer voorbereiden, daarna enkel de aggregaten gebruiken.

**Hints**
- Vraag bij elke stap: wat gebeurt er als ik hem twee keer draai?
- Log genoeg om achteraf te weten wat er gebeurde, zonder secrets te loggen.

---

## Les 7 — Project: end-to-end

**Doel.** Een technisch project van begin tot einde: bron → pipeline → opslag → dashboard, met scheduling en monitoring. Als afsluiter mogelijk één eenvoudig model op je eigen opgeschoonde data, als opstap naar het tweede jaar. De case brengt Tim, de lesgever, aan.

**Wat je waarschijnlijk doet.** In duo of individueel een volledige pipeline bouwen, en je keuzes bijhouden in het beslissingslogboek.

**Voorbereiden.** Zorg dat je omgeving, repo en Claude Code werken. Herhaal de lessen over datakwaliteit, cleaning en pipelines.

**Hints**
- Veel autonomie voor een agent loont vooral bij software met een vaste architectuur. Bij analyses en modellen: korte lus, jij keurt goed.
- Bouw de validatie vroeg in, niet op het einde.

---

## Les 8 — Oplevering + no-AI gesprek + vooruitblik jaar 2 (evaluatiemoment)

**Doel.** Je project opleveren, zonder AI verdedigen, en vooruitkijken naar het tweede jaar. Dit is het slotmoment van jaar 1.

**Kernbegrippen**
- **No-AI gesprek**: je toont zonder AI-hulp dat je je werk begrijpt.
- **Beslissingslogboek**: de basis voor dat gesprek.

**Voorbereiden.** Loop je beslissingslogboek en je pipeline door. Kan je elke stap uitleggen, en wat er gebeurt als de data slecht is?

**Hints**
- Het AI-contract geldt: alles mag, alles moet je kunnen uitleggen.
