# M2 Discover · Les 4 — Soorten data: waar zit de data?

> Voor je eigen project kunnen zeggen in welk soort systeem een databron zit, wie de eigenaar is, hoe fijn en hoe vers de data is, en of er persoonsgegevens in zitten. Je vertrekt met een ingevulde bronneninventaris.

Planning (onder voorbehoud): les 12 van de opleiding, 15/12/2026.

## Waar gaat deze les over

Vorige les koos je KPI's en een baseline. Vandaag zoek je **waar** die KPI's effectief gemeten worden, van wie die data is, en hoe fijn en vers ze is. Volgende les haal je voor het eerst zelf data op, met SQL.

De rode draad is de brouwerij uit de vorige les (echte data, geanonimiseerd: de bieren heten *Bier A, B, C...*), aangevuld met twee losse voorbeelden voor bronnen die in een brouwerij niet voorkomen: webshop/CRM en open data (de crashdataset van module 1).

Het lesontwerp bestaat uit twee delen:
- **Deel 1: soorten data als formaten** (tabel, relationele databank, beeld, tekst, audio, kaart, bestandsformaten, paden). Een herwerking van het oude hoofdstuk "Working with data in Python".
- **Deel 2: waar zit de data in een bedrijf** (bronsystemen, eigenaarschap, granulariteit, frequentie, GDPR-reflex, bronneninventaris).

Opmerking: het tijdsbudget van beide delen samen is nog niet definitief vastgelegd (deel 2 vult al bijna de hele avond). Vraag Tim wat er precies in de les zit.

Opbouw van deel 2:
1. Opener: van KPI naar "waar leeft dat getal?" (10')
2. Zes soorten bronnen (40')
3. Eigenaarschap (20')
4. Granulariteit en frequentie (35')
5. Eerste GDPR-reflex (12', bewust kort)
6. Oefening: bronneninventaris (45', individueel of duo)
7. Afsluiting en brug naar SQL (10')

## Kernbegrippen

**Databron**
Een systeem met een eigen logica (wie voedt het, hoe vaak, met welk doel), niet zomaar een tabel. Dat bepaalt hoe betrouwbaar, vers en gestructureerd de data is.

**PLC / SCADA**
De computers die machines sturen en meten. Veel technische "tags" (meetpunten), vaak om de paar minuten een meting. In de brouwerij: 489 tags met technische namen rechtstreeks uit Step7 (bv. `CO2_HARVESTING.CCT1.Druk_boven`), leesbaar voor instrumentatie, niet voor een brouwmeester.

**MES (manufacturing execution system)**
Volgt de productie per gebeurtenis. In de brouwerij: één rij per gistlot (begin, einde, tank, biersoort), niet per meting.

**ERP**
Het bedrijfsbrede systeem voor bestellingen, voorraad en rapportering. Vaak al geaggregeerde cijfers, bv. per maand. Elke aggregatie is al een keuze: iemand besliste wat meetelt in "gebrouwen" vóór jij de data zag.

**Excel-export**
Excel is een uitvoerformaat, geen bron. De echte bron is het systeem erachter. Bij de volgende export kan een kolomnaam, het scheidingsteken of het decimaalteken veranderen. Voorbeeld: `volumes_2025.csv` is puntkomma-gescheiden met Europese notatie, typisch voor een export uit een Belgisch of Europees systeem.

**Webshop / CRM**
Elke klik of bestelling is een rij: klanten, orders, sessies, kliks, winkelmandjes, retours. Hoog volume, weinig proceskennis nodig om te starten, maar veel meer persoonsgegevens by design (naam, adres, e-mail, gedrag). Zelden rechtstreeks toegankelijk zonder API.

**Open data**
Publiek beschikbare datasets. Meestal geen eigenaar die je kan bellen, geen update-ritme, geen versiehistoriek, geen gestandaardiseerd datamodel: een eenmalige download, bevroren op het moment van downloaden. Wel een bron die je kan citeren.

**Eigenaarschap**
De data bestaat, maar mag je ze gebruiken? Technisch bestaan is iets anders dan organisatorische toegang. De eigenaar is zelden IT: een PLC-tag wordt beheerd door instrumentatie of productie, IT beheert hooguit het netwerk en de servers erheen.

**Drie vragen voor je een bron aanraakt**
1. Wie beheert dit systeem, en wie ken je daar?
2. Wie mag mij toegang geven, en wie beslist dat echt?
3. Wie gebruikt dit dagelijks, en corrigeert het misschien stilzwijgend?

**Granulariteit**
Hoe fijn is één rij? Dezelfde brouwerij heeft vier korrels: 10 minuten (sensor, PLC), per lot met een mediane duur van 2,8 dagen (MES), per maand (ERP), eenmalig (open data).

**Frequentie**
Hoe vaak komt er nieuwe data bij, en hoe snel kan je eraan? Dat is iets anders dan granulariteit: seconde-data die pas de volgende dag via een batch-export beschikbaar komt, is fijn maar traag ontsloten.

**Snapshot versus live**
Een dataset zonder tijdstempel liegt over hoe vers ze is. Vraag per bron: is dit een live verbinding, een dagelijkse export, of een eenmalige download die niemand meer bijwerkt?

**GDPR-reflex**
Herkennen wanneer een bron persoonsgegevens bevat, ook als de tabel technisch lijkt: een badge-ID of naam bij een PLC-override is een persoonsgegeven. Dit is bewust enkel een korte reflex; de volledige GDPR-stof zit in een aparte, verplichte online cursus (en komt later in de opleiding terug).

**Bronneninventaris**
Een tabel met één rij per bron en de kolommen: bron, systeem, eigenaar, granulariteit, frequentie, bevat persoonsgegevens? Het vertrekpunt voor de SQL-lessen en voor je businesscase.

### Deel 1: soorten data als formaten

**Formaat = structuur**
Elk formaat impliceert een andere structuur: tabel (CSV, Excel), relationeel (SQL), boom (JSON, MongoDB, HTML), tekst (TXT), binair (JPG, MP4), code (PY). Je herkent een formaat meestal aan de extensie. Elk formaat maakt een andere afweging tussen leesbaarheid, grootte en snelheid. Er bestaan er veel meer dan tien: Parquet, XML, YAML, pickle, HDF5, GeoJSON, ...

**Tabulaire data**
Rijen en kolommen: elke rij is één ding (bv. een passagier in de Titanic-dataset op Kaggle), elke kolom één eigenschap.

**Relationele databank, primary key, foreign key**
Een databank knipt tabellen op om dubbels te vermijden ("geen data dupliceren"). Elke tabel heeft een primary key; een foreign key verwijst ernaar vanuit een andere tabel. Het ERD (entity-relationship diagram) tekent dat. SQL 1 en 2 gaan hier dieper op in.

**Beeld**
Een foto is ook een tabel, met duizenden kolommen: elke pixel is een getal (of drie: rood, groen, blauw). Daarom kan een Convolutional Neural Network (CNN) beeld verwerken (komt pas veel later in de opleiding).

**Tekst en NLP**
Geen vaste kolommen, geen vaste lengte, en betekenis hangt af van context: "niet slecht" en "niet goed" hebben bijna dezelfde woorden maar een ander gevoel. Het vakgebied heet Natural Language Processing (NLP).

**Audio**
Geluid is een golf, opgeslagen als getallen: 44 100 metingen per seconde is een gangbare standaard (cd-kwaliteit).

**Geografische data**
Een landkaart is ook data: elke gemeente is een polygoon, de kleur is een gemeten waarde erbovenop (voorbeeld: familienaam.be).

**Pad: relatief en absoluut**
Een pad is het adres van een bestand. Absoluut: het volledige adres, anders op elke computer. Relatief: t.o.v. je huidige map, werkt overal waar je de hele projectmap deelt. Gebruik `pathlib`; het oude `os`-pakket kom je nog tegen in bestaande code.

## Wat je in de les doet

- Je krijgt een eerste beeld van tien bestandsformaten en wat elk voor structuur impliceert (deel 1).
- Je bekijkt de bestanden van de brouwerij-case als voorbeelden van verschillende soorten bronnen.
- In een klasgesprek (5') zeg je welke van de zes soorten bronnen je uit je eigen werk kent, en welke ontbreken.
- Klassikale koppeloefening (10'): welke granulariteit heeft elke KPI uit de vorige les nodig?
- Je vult individueel of in duo (45') een bronneninventaris in voor de brouwerij of voor je eigen werkcontext.

## Opdrachten

### Opdracht: koppel de juiste granulariteit aan je KPI (klassikaal, 10')

- **Wat:** neem "vertraging van de O2-val" en "% CO2 gerecupereerd per maand" uit de vorige les. Welke granulariteit en frequentie heeft elke KPI nodig, en in welke bron zit die?
- **Klaar als:** je per KPI kan zeggen welke korrel volstaat (en welke te grof is), en waarom.
- **Hint 1 (duwtje):** kijk naar het woord in de KPI: "per maand" of "bij de val"? Hoe fijn moet één rij minstens zijn om dat te berekenen?
- **Hint 2 (concreter):** leg de vier korrels naast elkaar: 10 minuten, per lot, per maand, eenmalig. Welke is de grofste die de KPI nog kan berekenen?
- **Hint 3 (bijna de oplossing):** "% CO2 gerecupereerd per maand" heeft geen data per 10 minuten nodig, maandcijfers volstaan. "Vertraging bij de O2-val" faalt zonder de sensordata van elke 10 minuten.
- **Veelgemaakte fouten:** denken dat fijnere data altijd beter is (het kost opslag en verwerking, en een maand-KPI heeft geen 10-minuutdata nodig); granulariteit en frequentie door elkaar halen.

### Opdracht: vul de bronneninventaris in voor jouw case (individueel of duo, 45')

- **Wat:** kies de brouwerij (tanks of CO2/O2, zoals vorige les) of je eigen werkcontext. Vul per bron een rij in: bron, systeem, eigenaar, granulariteit, frequentie, bevat persoonsgegevens? Werkbestand: `bronneninventaris.md`. Voor de brouwerij: open zelf de bestanden in `brouwerij-case\data\` om kolommen en tags te herkennen.
- **Klaar als:** elke KPI uit je projectfiche een bron heeft, en per bron alle zes kolommen ingevuld zijn (of expliciet "nog uit te zoeken, bij wie").
- **Hint 1 (duwtje):** begin bij je projectfiche: voor elke KPI zoek je de bron. In welk systeem leeft dat getal?
- **Hint 2 (concreter):** stel bij elke bron de drie vragen: wie beheert het systeem, wie mag toegang geven, wie gebruikt het dagelijks (en corrigeert het misschien stilzwijgend)? Vul de eigenaar nooit in met "IT" zonder te checken.
- **Hint 3 (bijna de oplossing):** voor de brouwerij: de tags uit `tag_metadata.csv` en `co2_tanks.parquet` zijn PLC/SCADA met een meting om de 10 minuten (eigenaar: instrumentatie/productie); `gisting.csv` is MES-niveau, één rij per lot; `volumes_2025.csv` is ERP/rapportering, één rij per maand, al geaggregeerd. De operator die het PLC overrulet is zelf ook een databron, en een badge-ID of naam bij een override is een persoonsgegeven.
- **Veelgemaakte fouten:** een Excel-bestand als bron noteren in plaats van het systeem erachter; eigenaar invullen met "IT"; persoonsgegevens enkel zoeken in kolommen met een naam, terwijl een badge-ID bij een ingreep ook telt; anonimiseren beperken tot de naam weghalen (denk aan alles waarmee je iemand kan herkennen).

## Prompts en commando's uit de les

**Bronnen en eigenaars achterhalen** (voorbereiding op een gesprek met een stakeholder)
```text
Help me een korte vragenlijst opstellen voor een gesprek met een stakeholder over een data-project. Ik wil per mogelijke databron achterhalen: welk systeem het is, wie het beheert, wie er dagelijks in werkt, en of er stilzwijgend handmatig gecorrigeerd wordt. Maximaal 8 vragen, in het Nederlands, klaar om te stellen tijdens een interview van 30 minuten.
```

**Eerste GDPR-check op je bronnenlijst** (geen juridisch advies, wel een snelle scan)
```text
Hier is mijn lijst met databronnen voor een project: [plak je bronneninventaris]. Welke van deze bronnen bevatten wellicht persoonsgegevens, en waarom? Geef geen juridisch advies, ik wil enkel weten waar ik extra voorzichtig moet zijn en wie ik daarover moet contacteren.
```

**Paden met `pathlib`** (deel 1)
```python
from pathlib import Path

data_dir = Path("data")
bestand = data_dir / "crashes.csv"

bestand.exists()
bestand.parent
```

## Echte cijfers uit de data

**Brouwerij** (nagekeken met pandas door de lesontwerper, 27/09/2026):
- `tag_metadata.csv`: **489** PLC/SCADA-tags (kolommen `tag`, `kind`, `unit_or_tank`, `measure`, `dtype`).
- `co2_tanks.parquet`: PI-historian-data, om de **10 minuten** een meting per tag (juni tot augustus 2026).
- `gisting.csv`: **305** rijen, één per gistlot (`lot_ID`, `begin_time`, `end_time`, `Lot_Quantity`, `CCT_tank`, `biersoort`); een gisting duurt mediaan **2,8 dagen**.
- `volumes_2025.csv`: **12** rijen, één per maand (`jaar`, `maand`, `gebrouwen_hl`, `gefilterd_hl`, `bottellijn1_hl`, `bottellijn2_hl`, `vat_hl`), puntkomma-gescheiden met Europese notatie.

**Open data: de crashdataset** (`airplane_Crashes_with_index.csv`):
- **5 268** rijen, 14 kolommen, 17/09/1908 tot 08/06/2009.
- `Route` ontbreekt in 1 707 rijen (**32,4 %**), `Time` in 42,1 %, `Fatalities` in 12 rijen.
- 781 rijen (14,8 %) hebben "Military" in `Operator`: geen aparte vlag, tekst waarin je zelf moet zoeken.

## Extra uitleg

**Waarom is een bron een systeem en geen tabel?**
Dezelfde KPI kan uit een PLC, een MES of een ERP komen, en elk systeem heeft zijn eigen logica: wie voedt het, hoe vaak, met welk doel. Een sensor meet elke 10 minuten, een MES registreert enkel begin en einde van een lot, een ERP rapporteert per maand. Je kan dus niet zomaar "de data" opvragen.

**"De data staat er wel, maar ik mag er niet aan"**
Een zin die je in bijna elk data-project hoort. Een project vertraagt vaak niet omdat de data niet bestaat, maar omdat niemand weet wie er toestemming voor moet geven. Vraag het vroeg, niet in week drie.

**De operator als databron**
De baseline van de brouwerij is "Step7 + operatoren": de PLC schakelt standaard om, en bij storingen nemen operatoren over. Wie het PLC overrulet, weet iets wat nergens gelogd staat. Die kennis is ook eigendom van iemand, en die persoon moet je net zo goed vinden als een systeembeheerder.

## Verdieping (optioneel, thuis)

- Zoek oefendata op Kaggle (`kaggle.com/datasets`), de overheidsportalen (`data.gov.be`, `opendata.vlaanderen.be`) of via GitHub met de zoekterm "awesome public datasets".
- Neem de bronnen van je eigen werk en schrijf per bron op: wie belt je als de data raar is? Zo niemand: wat betekent dat voor je project?

## Veelgestelde vragen

**Is Excel een bron?**
Nee, een uitvoerformaat. De bron is het systeem dat het bestand maakte. Een volgende export kan een andere kolomnaam, ander scheidingsteken of ander decimaalteken hebben.

**Is fijnere data altijd beter?**
Nee. Het kost opslag en verwerking, en een KPI die maandelijks gerapporteerd wordt heeft geen 10-minuutdata nodig. Omgekeerd faalt een KPI zoals "vertraging bij de O2-val" zonder de fijne sensordata.

**Wat is het verschil tussen granulariteit en frequentie?**
Granulariteit is hoe fijn één rij is (per 10 minuten, per lot, per maand). Frequentie is hoe vaak er nieuwe data bijkomt en hoe snel je eraan kan.

**Moet ik hier de volledige GDPR kennen?**
Nee. Er is een aparte, verplichte online cursus. In deze les leer je enkel hoe je vroeg genoeg een risico herkent: mag ik dit gebruiken, hoelang mag ik het bewaren, wie mag het zien, kan ik het herleiden tot een persoon?

**Wat doe ik als ik de eigenaar niet vind?**
Zet "nog uit te zoeken" in je inventaris en schrijf erbij wie je gaat vragen. Gebruik eventueel de prompt voor de vragenlijst om een gesprek voor te bereiden.
