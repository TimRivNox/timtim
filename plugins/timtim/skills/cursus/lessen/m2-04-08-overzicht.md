# M2 Discover · Lessen 4–8 — overzicht

> **Nog niet uitgewerkt: de inhoud kan nog veranderen.** Dit overzicht komt uit het cursusplan (en voor les 4 uit een eerste lesontwerp). Gebruik het om je voor te bereiden, niet als definitieve lesinhoud.

Module 2 stelt één vraag: *welk probleem lossen we eigenlijk op?* In de eerste drie lessen maakte je een probleemboom, sprak je met stakeholders en maakte je het probleem meetbaar in een projectfiche. De lessen hieronder zoeken waar de data zit, leren je die ophalen met SQL, en eindigen met een businesscase en een pitch.

---

## Les 4 — Verschillende soorten data: waar zit de data?

**Doel.** Voor je eigen project kunnen zeggen in welk soort systeem een databron zit, wie de eigenaar is, hoe fijn en hoe vers de data is, en of er persoonsgegevens in zitten. Je vertrekt met een ingevulde bronneninventaris.

**Kernbegrippen**
- **Databron**: een systeem met een eigen logica (wie voedt het, hoe vaak, met welk doel), niet zomaar een tabel.
- **PLC / SCADA**: de computers die machines sturen en meten. Veel technische "tags" (meetpunten), vaak om de paar minuten een meting.
- **MES** (manufacturing execution system): volgt de productie per gebeurtenis, bv. één rij per lot (begin, einde, tank).
- **ERP**: het bedrijfsbrede systeem voor bestellingen, voorraad en rapportering. Vaak al geaggregeerde cijfers, bv. per maand.
- **Excel-export**: Excel is een uitvoerformaat, geen bron. Bij de volgende export kan een kolomnaam, scheidingsteken of decimaalteken veranderen.
- **Webshop / CRM**: elke klik of bestelling een rij; veel volume en veel persoonsgegevens.
- **Open data**: publiek beschikbare datasets. Vaak geen eigenaar die je kan bellen en geen vast update-ritme, wel een bron die je kan citeren.
- **Eigenaarschap**: de data bestaat, maar mag je ze hebben? De eigenaar is zelden IT.
- **Granulariteit**: hoe fijn is één rij (per 10 minuten, per lot, per maand)?
- **Frequentie**: hoe vaak komt er nieuwe data bij, en hoe snel kan je eraan? Dat is iets anders dan granulariteit.
- **GDPR-reflex**: herkennen wanneer een bron persoonsgegevens bevat, ook als de tabel technisch lijkt (bv. een badge-ID bij een manuele ingreep).

**Wat je waarschijnlijk doet.** Je bekijkt de bestanden van de brouwerij-case als voorbeelden van verschillende soorten bronnen, koppelt granulariteit aan de KPI's uit vorige les, en vult een `bronneninventaris.md` in (bron · systeem · eigenaar · granulariteit · frequentie · bevat persoonsgegevens?) voor de brouwerij of je eigen werkcontext.

**Voorbereiden.** Neem je projectfiche mee: voor elke KPI zoek je de bron. Denk na welke systemen je op je werk kent, en wie ze beheert.

**Hints**
- Vraag bij elke bron drie dingen: wie beheert het systeem, wie mag toegang geven, en wie gebruikt het dagelijks (en corrigeert het misschien stilzwijgend)?
- Fijnere data is niet altijd beter. Een KPI die maandelijks gerapporteerd wordt, heeft geen data per 10 minuten nodig.
- Anonimiseren is meer dan de naam weghalen: denk aan alles waarmee je iemand kan herkennen.

---

## Les 5 — SQL 1: lezen uit een database, AI-assisted

**Doel.** Zelf data ophalen uit een database met SQL, met AI als hulp bij het schrijven van de queries.

**Kernbegrippen**
- **Database**: een georganiseerde verzameling tabellen, beheerd door een databasesysteem.
- **SQL**: de taal waarmee je vragen stelt aan een database.
- **Query**: één vraag aan de database, bv. "geef alle rijen van tabel X waar kolom Y groter is dan 10".
- **Tabel, rij, kolom**: dezelfde begrippen als in een Excel-blad of een pandas-DataFrame.

**Wat je waarschijnlijk doet.** Eenvoudige queries lezen en schrijven, met Claude die helpt, en nagaan of het resultaat klopt.

**Voorbereiden.** Frisse je begrip van tabellen op: wat is één rij in de datasets die je al kent (een crash, een trein per halte, een gistlot)?

**Hints**
- Vraag bij elke query: hoeveel rijen verwacht ik terug te krijgen? Klopt dat met wat er terugkomt?
- Laat AI de query uitleggen in gewone taal, en check of dat overeenkomt met wat je bedoelde.

---

## Les 6 — SQL 2: joins & aggregaties, klassieke valkuilen

**Doel.** Tabellen combineren (joins) en samenvatten (aggregaties), en de klassieke fouten herkennen.

**Kernbegrippen**
- **Join**: twee tabellen koppelen via een gemeenschappelijke kolom, bv. bestellingen aan klanten.
- **Aggregatie**: veel rijen samenvatten tot één getal per groep (tellen, optellen, gemiddelde).
- **Fan-out**: na een join heb je plots meer rijen dan verwacht, omdat één rij aan meerdere rijen gekoppeld werd. Sommen en tellingen worden dan te groot.
- **COUNT vs. COUNT DISTINCT**: rijen tellen tegenover *verschillende* waarden tellen. Tien bestellingen van dezelfde klant zijn tien rijen, maar één klant.
- **NULL**: een ontbrekende waarde. NULL is niet hetzelfde als 0 en telt in veel berekeningen niet mee.

**Wat je waarschijnlijk doet.** Queries met joins en aggregaties schrijven (met AI), en controleren of het resultaat klopt.

**Voorbereiden.** Denk terug aan het noemerprobleem en aan lege waarden uit module 1 (bv. waarom `fillna(0)` een gemiddelde vertekent).

**Hints**
- Tel het aantal rijen vóór en na elke join. Stijgt het onverwacht? Dan heb je waarschijnlijk fan-out.
- Vraag je bij elke telling af: tel ik rijen, of tel ik dingen?

---

## Les 7 — Businesscase schrijven (eigen werkcontext)

**Doel.** Individueel een businesscase schrijven over een probleem uit je eigen werkcontext, met AI als sparringpartner én als advocaat van de duivel.

**Kernbegrippen**
- **Businesscase**: een onderbouwd voorstel: welk probleem, voor wie, wat het waard is, wat het kost, welke risico's en aannames.
- **Sparringpartner**: AI die helpt je gedachten te ordenen en vragen stelt.
- **Advocaat van de duivel**: AI die bewust je zwakste punten zoekt.

**Wat je waarschijnlijk doet.** Je bouwt verder op wat je in deze module al maakte: probleemboom, stakeholderkaart, projectfiche (KPI's, baseline, waarde, scope, aannames) en bronneninventaris.

**Voorbereiden.** Hou je probleemboom, `stakeholders.md`, `projectfiche.md` en bronneninventaris bij de hand. Zorg dat elk getal gelabeld is als gemeten, bron of aanname.

**Hints**
- Een sterke businesscase vertrekt van een beslissing die anders zal verlopen, niet van een technologie.
- Laat AI je eerst aanvallen, niet bevestigen. Een taalmodel is standaard vriendelijk: vraag expliciet om tegenspraak.

---

## Les 8 — Pitch aan het "directiecomité" + no-AI verdediging (evaluatiemoment)

**Doel.** Je businesscase pitchen voor een fictief directiecomité, en daarna zonder AI uitleggen en verdedigen. Dit is het evaluatiemoment van module 2.

**Kernbegrippen**
- **Pitch**: een korte, overtuigende presentatie van je voorstel.
- **No-AI gesprek / verdediging**: een gesprek zonder AI-hulp waarin je toont dat je je eigen werk begrijpt en kan verantwoorden.
- **Beslissingslogboek**: je notities van welke AI-voorstellen je verwierp en waarom; de basis voor elk no-AI gesprek.

**Wat je waarschijnlijk doet.** Je presenteert je businesscase en beantwoordt vragen over je keuzes, cijfers en aannames.

**Voorbereiden.** Oefen je pitch hardop. Zorg dat je elk getal kan verantwoorden (waar komt het vandaan?) en dat je beslissingslogboek up-to-date is.

**Hints**
- Het AI-contract geldt: alles mag, alles moet je kunnen uitleggen.
- Bereid je voor op vragen als: "waarom is een simpelere oplossing niet genoeg?", "wat als je grootste aanname fout is?", "wie gebruikt dit morgen?".
