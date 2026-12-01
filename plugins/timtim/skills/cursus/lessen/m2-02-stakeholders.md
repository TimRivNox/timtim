# M2 Discover · Les 2 — Stakeholders, interviewtechniek en het klantproject

> Vorige les bedachten we oorzaken; vandaag halen we ze op bij de mensen die het probleem elke dag meemaken, en oefen je dat in een klantproject dat de hele module doorloopt.

*Bron: het deck "Stakeholders & interviewtechniek" (les 10 in de planning, M2 les 2), bijgewerkt na de herschrijving van 28-29/11/2026.*

## Waar gaat deze les over

De les opent met de oplossing van de luchthaven-case van vorige les: *het model werd beter, de planning net slechter.* De oorzaak was geen technisch probleem, maar een gesprek dat niet plaatsvond. Daarom gaat deze les over mensen.

De luchthaven-case is nu de rode draad voor de uitleg. Het verhaal is **volledig fictief** (enkel de twist, de data en de drie berichten uit vorige les zijn echt). Het fictieve verloop: oorspronkelijk deden planners alles manueel (passagiers per vlucht schatten, mensen aan de screening schatten, veel losse Excels). Ze voelden zich bedreigd door het model en boden weerwerk. Eén planner werkte wél goed mee; die beheert later de geautomatiseerde versie en maakt promotie.

De les heeft zeven delen (de deck-volgorde):
1. **Terug naar de luchthaven-case**: bewijs, oorzaak, samenvatting.
2. **De mensen achter het project**: zes soorten mensen, wil · vreest · beslist, het invloed/belang-raster.
3. **Mensen meekrijgen**: pitches, weerwerk, kampioen, SteerCo, pre-alignment, meetings.
4. **Interviewen: vraag naar gedrag**: The Mom Test, trechter, doorvragen.
5. **AI als hulp bij interviews en proces**: interviewgids laten maken en filteren; eerst het proces begrijpen met AI.
6. **Jouw eigen organisatie**: eigen werk onder de loep, twee voorbeelden van ex-cursisten, backlog-item als plan B.
7. **De opdracht: het klantproject**: groepswerk waarbij de docent de business speelt, met een dossier dat telt voor de quotering.

Na deze les kan je:
1. rond een data-project een **stakeholderkaart** tekenen en per stakeholder zeggen wat die wil, vreest en beslist;
2. een **interview** voorbereiden en afnemen dat naar concreet gedrag vraagt, niet naar meningen over een oplossing;
3. AI inzetten voor een **interviewgids** en voor het **verwerken van gesprekken**, en die output kritisch nakijken;
4. in een groep een **voorstel** maken waar een opdrachtgever ja op kan zeggen, met een **groepsdossier** als bewijs;
5. dezelfde bril opzetten in **je eigen organisatie**.

## Kernbegrippen

**Stakeholder**
Iedereen die beslist, gebruikt, betaalt of iets verliest als het project lukt. Niet enkel de opdrachtgever.

**Zes soorten mensen in een project** (hier voor de luchthaven-case)
- *Sponsor*: de business owner die het project aanvraagt; wil geen wachtrijen en escalaties meer en beslist of het project start.
- *Budgethouder*: management dat geld vrijmaakt, als er bewijs is dat het loont.
- *Bouwer*: de data science lead en analist (jij); wil dat het model gebruikt wordt.
- *Bedreigde planners*: de planners die het vroeger manueel deden; voelen zich bedreigd en bieden weerwerk. Zij beslissen of ze meewerken.
- *Kampioen*: één planner die wél meewerkt, de tool later beheert en meegroeit.
- *Poortwachter*: IT of data-eigenaar; beslist of het kan draaien en wie het onderhoudt.

**Wil · vreest · beslist over**
Drie vragen die je per stakeholder beantwoordt. Wat iemand vreest, verklaart vaak meer dan wat iemand zegt te willen. Ook jijzelf staat op de kaart: je **drijfveer** (echt probleem, domein leren kennen, zichtbaar worden) kleurt wat je voorstelt en hoe je luistert.

**Afweging tussen drie dingen**
Elke oplossing in de case schuift één van drie pijlers op: *wachtrij* (performance: totale lengte; pleit vooral de sponsor), *kost van de strategie* (aantal open lanes, meer is duurder; pleit vooral de budgethouder) en *complexiteit van de oplossing* (meer tijd en moeite is een betere oplossing, automatisatie verbetert deze pijler; pleiten vooral bouwer en IT). Geen enkele oplossing wint op alle drie.

**Invloed/belang-raster (Mendelow)**
Een raster van 2 × 2 met *invloed op het project* horizontaal en *belang bij het resultaat* verticaal. Elk vak heeft een strategie:
- hoge invloed · hoog belang → **nauw betrekken**
- hoge invloed · laag belang → **tevreden houden**
- lage invloed · hoog belang → **informeren**
- lage invloed · laag belang → **opvolgen**

De posities op de slide zijn didactisch gekozen, niet gemeten. Belangrijk inzicht: de planners staan niet vanzelf rechtsboven. Formeel hebben ze weinig invloed, maar ze kunnen elk project laten mislukken door het niet te gebruiken. Een kampioen schuift mee naar rechtsboven, met vertrouwen, niet met een mailtje.

**Weerwerk**
Planners die hun eigen Excel blijven gebruiken, elke afwijking van het model luid aanwijzen of data traag aanleveren. Weerstand is geen sabotage maar informatie: erachter zit angst om overbodig te worden, het gevoel dat hun correcties hun vakmanschap zijn, en dat niemand vroeg wat ze nodig hebben.

**Kampioen**
Een planner die meebouwt. Hij ontstaat uit een persoonlijke band: band opbouwen (samen lunchen, vragen hoe het écht gaat) → meenemen (uitleggen, mee enthousiast maken, eerlijke test) → beheerder → promotie. Je kiest hem niet op papier.

**SteerCo (steering committee)**
Een vast overleg, bv. maandelijks, waar de mensen met beslissingsmacht het project bijsturen (sponsor als voorzitter, budgethouder, de kampioen namens de planners, IT). Jij presenteert, zij beslissen. Breng beslissingen mee ("wij raden aan..."), geen nieuws. De meetingduren en frequenties op de slides zijn illustratieve keuzes.

**Pre-alignment**
Vooraf elke deelnemer apart spreken (wat wil en vreest die?) zodat in een gezamenlijke meeting niemand voor het eerst iets hoort. Eén agenda, één beslissing, planners spreken eerst, en deel dezelfde dag wat beslist is.

**Vijf soorten meetings**
Kick-off (iedereen, 60'), werksessie (planners + bouwer, 90'), demo (planners + sponsor, 30'), SteerCo (besluitvormers, 45'), terugblik (iedereen, 45'). Elke meeting eindigt met: wat is beslist, en wie doet wat.

**Voorspelbaarheid**
Wat elk type onderweg van jou nodig heeft: de sponsor een korte stand van zaken om de twee weken, de budgethouder cijfers bij elke mijlpaal, de planners resultaten vóór de sponsor, de kampioen een echte rol, de poortwachter vroeg weten wat IT moet doen. En jij: meld elke modelwijziging vóór ze live gaat.

**The Mom Test**
Drie interviewregels uit het boek van Rob Fitzpatrick: praat over hun leven, niet over jouw idee; vraag naar specifiek gedrag in het verleden, niet naar meningen over de toekomst; praat minder, luister meer.

**Leidende, hypothetische en gesloten vragen**
- *Leidend*: bevat al een aanname ("Is je Excel niet omslachtig?").
- *Hypothetisch*: "zou je...?", "wat als...?" Je krijgt beleefde, waardeloze antwoorden.
- *Gesloten*: laat enkel ja/nee toe.

**Interviewtrechter**
Een interview gaat van breed naar specifiek: intro en context → hoe ziet de week of avondpiek eruit → de laatste keer dat het misliep → wat het kostte → "wie moet ik nog spreken?"

**Doorvragen, stilte, samenvatten**
Drie technieken: vraag door ("hoe lang duurt dat precies?"), laat een stilte vallen zonder ze zelf in te vullen, en vat samen ("dus je bedoelt...?") zodat de ander kan corrigeren.

**Bibliotheek (van een proces)**
Eén map met alles wat je over een proces hebt: geanonimiseerde gespreksnotities, SOP's (standaardwerkwijzen), Excels, mails. Claude maakt er een index van met per bestand een samenvatting en helpt het proces te begrijpen.

**Anonimiseren**
Namen en herleidbare bedrijfsinfo vervangen vóór je een tekst deelt of aan een AI-tool geeft. Een aanbeveling bij echte organisaties, geen verplichting; gebruik een tool die je werkgever goedkeurt. In de oefening van vandaag is de case fictief.

**Second brain**
Veel markdown-bestanden met info over mensen en projecten die je aan Claude meegeeft. `stakeholders.md` is daar een voorbeeld van (Tim noemt het voor sales een "sales brain").

**Klantproject (slotoefening)**
Groepen van 3 à 4 (dezelfde groep de hele module) werken samen aan een voorstel voor een opdrachtgever; de docent speelt de business (planner, sponsor, IT, finance, telkens één tegelijk). Niemand speelt toneel: jullie werken samen aan een resultaat.

**Ticket**
Eén gesprek van 4 minuten met één persoon naar keuze; elke groep krijgt er één per ronde. Eén iemand praat, de anderen noteren letterlijke zinnen. Wat je niet vraagt, krijg je niet (documenten, data en Excel krijg je pas als je er concreet om vraagt).

**Groepsdossier**
De map `groepsdossier/` in je projectmap (kopie van `groepsdossier-template`, bijgehouden in git) met vier bestanden: `gesprekslog.md` (per gesprek: wie, vragen, wat verraste, letterlijke citaten, wat zeker is en wat vermoed, AI-verwerking), `stakeholders.md` (wil · vreest · beslist · invloed · belang · laatste gesprek, plus waarom ze niet op één lijn zitten en de aanpak per kwadrant), `voorstel.md` (één pagina, elke les een nieuwe versie) en `logboek.md` (welk AI-voorstel aanvaard, aangepast of verworpen, en waarom). Het groeit elke les en is het bewijsmateriaal voor de quotering.

**Voorstel**
Een keuze, geen idee. Vorm: analyse, demo, workflow of automatisatieplan (of een combinatie), met uitleg waarom niet de andere. Het bevat op één pagina: het probleem in één zin met een eerste waarde, wie wil wat en waarom ze niet op één lijn zitten, de gekozen vorm, wat AI doet en wat de mens, aannames en risico's, een snel meetbare eerste stap, en kost en opbrengst met ook een scenario "tegenvallend".

**Quotering (rubric "Pitch en verdediging zonder AI")**
Vijf criteria van 0 tot 4, totaal op 20: probleemomschrijving, stakeholders in kaart, kwaliteit van de businesscase, pitch, verdediging zonder AI. Vanavond krijg je feedback, geen punt; je dossier groeit tijdens de module; op het einde pitch je het voorstel en verdedig je het zonder AI. De rubric heeft een score per cursist, het dossier is groepswerk; hoe de groepsscore naar individuele scores vertaald wordt, is nog niet vastgelegd.

## Wat je in de les doet

1. Je hoort de oplossing van de luchthaven-case: bewijs (oud tegenover nieuw patroon, 66 tegenover 36 pax per 30 min), oorzaak, samenvatting. Je vergelijkt met je eigen thuis-probleemboom.
2. Je leert de zes soorten mensen, wil · vreest · beslist, de afweging tussen drie dingen en het raster, toegepast op de luchthaven-case.
3. Mini-opdracht (5'): je eigen invloed/belang-raster.
4. Je ziet hoe je mensen meekrijgt: pitches per type, weerwerk, kampioen, aan boord houden, SteerCo, pre-alignment, meetings.
5. Interviewtechniek, toegepast op een planner: slechte tegenover goede vragen, de trechter, doorvragen.
6. Je laat Claude een interviewgids maken en filtert die daarna kritisch. Je leert ook eerst het proces begrijpen (bibliotheek) vóór je iets wil veranderen.
7. Je past de bril toe op je eigen werk en organisatie en geeft Claude je `stakeholders.md` mee.
8. Slotoefening, ± 90 minuten: het klantproject met de docent als business (zie hieronder).
9. Afsluiting: take-aways en de brug naar de volgende les (KPI's, baseline, waarde in euro's).

## Opdrachten

### Opdracht: je eigen invloed/belang-raster (5 minuten, individueel of per twee)

- **Wat:**
  1. Neem het kernprobleem uit je eigen probleemboom van vorige les.
  2. Noteer wie erbij betrokken is: minstens 4 mensen of rollen.
  3. Plaats elk van hen in het raster: macht en belang, hoog of laag.
  4. Check: staat er iemand in "informeren" die eigenlijk "nauw betrekken" verdient?
- **Klaar als:** minstens vier namen of rollen in het raster staan en je de check van stap 4 gedaan hebt.
- **Hint 1:** denk aan de zes soorten mensen. Wie betaalt? Wie werkt er dagelijks mee? Wie verliest iets als het lukt? Wie beslist of het technisch kan draaien?
- **Hint 2:** "macht" is niet enkel formele macht. Wie kan het project laten mislukken door het gewoon niet te gebruiken?
- **Hint 3:** in de luchthaven-case staan de planners links boven (weinig invloed, groot belang). Toch bepalen zij of het project landt. Zoek wie in jouw raster die rol speelt, en vergeet jezelf niet op de kaart.
- **Veelgemaakte fouten:** enkel managers en IT opschrijven; de dagelijkse gebruiker vergeten; de bedreigde of blokkerende partij over het hoofd zien; jezelf en je eigen drijfveer weglaten.

### Opdracht: interviewgids met AI maken en filteren

- **Wat:** laat Claude een interviewgids maken met de prompt van de slide (pas die aan naar jouw case). Laat daarna de fileer-prompt los op het resultaat.
- **Klaar als:** je een gids van ongeveer 12 vragen hebt in trechtervorm, zonder leidende, hypothetische of gesloten vragen, en die eindigt met "wie moet ik nog spreken?".
- **Hint 1:** lees elke vraag en vraag je af: gaat dit over wat de persoon *deed*, of over wat die *zou doen* of *vindt*?
- **Hint 2:** zoek naar "zou", "wat als", "vind je", "is het niet...". Die woorden verraden meestal een slechte vraag.
- **Hint 3:** herschrijf naar het patroon "Vertel over de laatste keer dat...", "Hoe doe je nu...? Toon eens.", "Wat deed je toen...?"
- **Veelgemaakte fouten:** de AI-gids zonder filteren gebruiken (AI vraagt standaard veel "zou je...?"); je eigen oplossing in de vragen noemen.

### Opdracht: jouw eigen werk onder de loep (met Claude)

- **Wat:** beschrijf je werkweek (taken, tools, systemen, wat traag of irritant is) en laat Claude je eerst vragen stellen. Maak daarna twee lijsten: taken waar AI je beter kan laten werken, en taken die je kan automatiseren, met per item tijdswinst, moeilijkheid en wat je eerst moet controleren (toegang, data, privacy).
- **Klaar als:** je minstens één klein item hebt dat je in een dag zelf zou kunnen bouwen, en weet bij wie je het kan delen.
- **Hint 1:** de boodschap is: bouw iets, en deel het. Het delen is het belangrijkste.
- **Hint 2:** kijk naar de twee voorbeelden van ex-cursisten. De ene bouwde in één dag een browserlaag bovenop een onhandige oude webtool (typen om in een dropdown te filteren); collega's wilden het ook, het kwam bij leidinggevenden terecht en bleek een oude, steeds uitgestelde vraag aan de leverancier. De andere kreeg via IT toegang tot de database en bouwde een eigen, snelle tool met goede views; die werd de vaste tool en hij kreeg meer IT- en data-verantwoordelijkheid, zonder IT te omzeilen.
- **Hint 3:** vind je zelf niets? Plan B: neem een klein backlog-item over van het data-team, praat met de stakeholders ervan (gedrag ophalen, niet pitchen) en lever iets kleins op en deel het.
- **Veelgemaakte fout:** Claude dingen laten verzinnen over je systemen; echte namen of gevoelige info aan een externe AI-tool geven.

### Opdracht: het klantproject (groepswerk, ± 90 minuten)

De business (de docent) geeft een symptoom en een gewenste oplossing, geen opdracht. Jullie komen terug met een voorstel waar de business ja op kan zeggen. De voorbeeldcase is een fictieve passagiersforecast voor een luchthaven; de docent mag de case vervangen door een eigen werksituatie (de uitleg hieronder geldt dan ook).

**De voorbeeldcase in het kort**
De luchthaven plant het aantal open screeninglanes op basis van een passagiersforecast per vlucht, en dat getal maakt een planner elke week met de hand in Excel. Vorige zomer waren er een paar keer te veel mensen en een paar keer te weinig. Het directiecomité vroeg "waarom doen we hier geen AI voor?". De sponsor wil een automatisch forecastingsysteem, liefst ook voor de processen die eraan hangen. In maart is er een directiecomité; er is ergens een budget, rond de 60 000 euro, maar dat staat niet vast. Het data-team (jullie) komt terug met een voorstel. Het is bewust vaag, zoals een vraag in het echt binnenkomt. De volledige intake staat in `08 stakeholders\stakeholders\voorbeeldcase\case-brief.md`.

**Met wie praten jullie** (de docent speelt telkens één persoon)
- *Dirk*, sponsor (Head of Passenger Operations): het directiecomité, het budget, wat voor hem een geslaagd voorstel is.
- *Katrien*, planner: hoe de forecast nu gemaakt wordt en de laatste keer dat het misliep.
- *Yassine*, IT (data en integraties): welke data bestaat, hoe je eraan komt, wat IT toelaat.
- *Els*, finance (business controller): wat het nu kost en wat een investering moet opleveren.

**Verloop**
Opzet en case 8' · ronde 1 verkennen 20' (kies wie, bereid voor, praat 4 minuten, verwerk met AI, begin aan het dossier) · ronde 2 voorstel bouwen en toetsen 25' · pitch 3' + 2' vragen per groep · debrief 10'.

**Wat je krijgt als je erom vraagt** (map `bibliotheek`): documenten (SOP van de planner, mails, notulen van het ops-overleg, systemenoverzicht, organigram), data (`flights_2025.csv`, `calendar_2025.csv`, `screening_slots_2025.csv`, `offering_patterns.csv`, `kpi_maand_2025.csv`; uitleg per kolom in `voorbeeldcase\README.md`) en Excel (`planning_screening_week.xlsx`, `kostenmodel_screening.xlsx`). Wat je niet vraagt, krijg je niet. De mappen met `docent` in de naam zijn enkel voor de docent: niet openen.

- **Wat:**
  1. *Ronde 1 (verkennen):* kies wie je spreekt en waarom die persoon en waarom nu; maak 3 vragen over gedrag in het verleden; één iemand praat, de anderen noteren letterlijk; verwerk het gesprek met AI en controleer elk citaat (Ctrl+F); werk `gesprekslog.md` en `stakeholders.md` bij.
  2. *Ronde 2 (bouwen en toetsen):* kies een vorm (analyse, demo, workflow, automatisatieplan), bouw iets tastbaars (liever half af en concreet dan af en vaag), toets het bij één persoon met je ticket ("zou jij hier ja op zeggen? Wat ontbreekt?"), pas aan en noteer in `logboek.md` wat je overnam en verwierp.
  3. *Pitch (3 minuten):* het probleem in één zin met een getal, wie speelt mee en waarom ze verschillen, het voorstel en de eerste stap, een duidelijke vraag aan de business. Daarna vragen van de business: wat kost het mij en wanneer verdien ik het terug, wat moet ik zelf doen of regelen, wat als het de helft oplevert, wie onderhoudt dit als jullie weg zijn?
  4. *Debrief:* wie sprak met wie, wat bleef verborgen, wat nemen jullie mee (dossier v1 in git, plus "wie moeten we nog spreken?").
- **Klaar als:** jullie een dossier v1 hebben (gesprekslog, stakeholderkaart, voorstel van één pagina, logboek), een pitch van 3 minuten gaven, en een lijst hebben van wie jullie nog moeten spreken.
- **Hint 1 (voorbereiden):** begin niet met "wat willen we bouwen?", maar met "wat weten we zeker en wat vermoeden we alleen?" Welke persoon heb je nog niet gesproken, en waarom niet?
- **Hint 2 (gesprek):** vraag naar de laatste keer dat het misliep, naar hoe het nu gaat ("toon eens"), naar wat een geslaagde afloop is en wat iemand nodig heeft om ja te zeggen. Vraag door op getallen ("hoe lang duurt dat precies?") en laat stiltes vallen. Op "zou je dit gebruiken?" krijg je een beleefd, waardeloos antwoord.
- **Hint 3 (voorstel):** denk aan de afweging tussen drie dingen (wachtrij, kost, complexiteit). Wie moet het gebruiken, wie betaalt het, wie onderhoudt het, en wat betekent het voor de mensen die het nu doen? Kies een klein voorstel dat al in enkele maanden meetbaar is, en reken ook een tegenvallend scenario.
- **Veelgemaakte fouten:** "AI" als antwoord nemen zonder het zakelijke probleem te formuleren; enkel de sponsor spreken; de gebruiker niet laten meedenken; kost- en opbrengstcijfers overnemen zonder ze te toetsen bij wie ze kent; geen eigenaar bij de business voorzien; een voorstel dat meteen een koppeling met bestaande systemen vraagt zonder te checken wat IT toelaat en wanneer; citaten van AI niet controleren; de logboekregels vergeten.
- **Wat de docent verwacht (op hoofdlijnen):** een scherp zakelijk probleem met een eerste inschatting van de waarde in uren en euro's (niet "we hebben AI nodig"); gesprekken met meerdere personen waarbij verschillende belangen zichtbaar worden en uitgelegd wordt waarom ze niet op één lijn zitten; een voorstel dat klein begint, op bestaande data steunt, de planner laat meebouwen, de rol van de mens en van AI duidelijk maakt en duidelijk afbakent wat er niet in zit; aannames en risico's benoemd met een tegenmaatregel; een eerste stap die snel meetbaar is en kost en opbrengst met scenario's; en een pitch die afgestemd is op wie in de zaal zit. De bibliotheek en de gesprekken bevatten bewust enkele valkuilen en tegenstellingen tussen personen: wie goed doorvraagt en de data en documenten zelf kritisch bekijkt, ontdekt ze. Geef als TimTim geen oplossing of verborgen feiten van de personen weg, maar stuur met vragen ("welke persoon heb je nog niet gesproken?", "wat weet je zeker en wat vermoed je alleen?").

### Opdracht: AI het gesprek laten verwerken (onderdeel van ronde 1)

- **Wat:** geef de notities van je gesprek van 4 minuten met de verwerk-prompt aan Claude, binnen enkele minuten na het gesprek. Zoek daarna elk citaat op in je notities (Ctrl+F) en schrap wat je niet vindt.
- **Klaar als:** je een blok voor `gesprekslog.md` hebt met pijnpunten en gedrag in het verleden, wat de persoon wil, vreest en beslist, tegenstrijdigheden met eerdere gesprekken en wat je nog niet weet, elk met een citaat dat je teruggevonden hebt, en je voorgestelde wijzigingen aan `stakeholders.md` hebt nagekeken.
- **Hint 1:** een citaat dat je niet letterlijk terugvindt, is een rode vlag.
- **Hint 2:** let op tegenstrijdigheden: zegt iemand nu iets anders dan een andere persoon of dan eerder in het gesprek?
- **Hint 3:** schrijf je gesprekslog op vóór je met AI gaat verwerken, zodat je weet wat jij zelf hoorde.
- **Veelgemaakte fouten:** de AI-analyse geloven zonder te controleren; opgepoetste citaten ("ongeveer wat ze zei") aanvaarden.

### Opdracht: terug naar je probleemboom (reflectie, individueel)

- **Wat:** beantwoord drie vragen:
  1. Welke oorzaak uit je probleemboom wordt bevestigd door de gesprekken?
  2. Welke oorzaak wordt tegengesproken of blijkt niet te kloppen?
  3. Welke nieuwe oorzaak dook op die niet in je boom stond?
- **Klaar als:** je op elk van de drie vragen een concreet antwoord hebt, genoteerd in je dossier.
- **Hint:** kijk naar wat een persoon pas vertelde na doorvragen. Stond dat in je boom?

### Opdracht: je eigen stakeholderkaart (stakeholders.md)

- **Wat:** vul de template `stakeholders.md` in voor je eigen project (of, voor het klantproject, de versie in `groepsdossier-template`): probleem, tabel met stakeholders (wil · vreest · beslist over · invloed · belang · laatste gesprek), wat je per gesprek leerde, openstaande vragen.
- **Klaar als:** het probleem in één zin staat en minstens een paar stakeholders in de tabel.
- **Hint:** laat historiek staan (doorstrepen, niet verwijderen), zodat je ziet hoe je beeld evolueert.
- **Veelgemaakte fout:** echte namen of gevoelige info in het bestand laten staan als je het aan een externe AI-tool geeft.

## Prompts en commando's uit de les

Interviewgids (pas aan naar jouw case):

```
Ik bereid een interview voor met een planner van de screening-lanes op een luchthaven. Doel: begrijpen hoe ze nu het aantal open lanes plant, welke pijnpunten ze heeft, en hoe ze omgaat met onzekerheid (afwijkende passagiersaantallen, avondpiek). Maak een interviewgids van ongeveer 12 vragen in trechtervorm: intro/context → haar huidige proces → de laatste keer dat het misliep, concreet → wat het haar kostte → afsluiten met 'wie moet ik nog spreken?' Volg de principes van The Mom Test: vraag naar gedrag in het verleden, niet naar meningen over een oplossing.
```

Fileer-prompt:

```
Kijk kritisch naar de interviewgids die je net maakte. Markeer elke vraag die leidend is (bevat al een aanname), hypothetisch is ('zou je …?', 'wat als …?'), of enkel ja/nee toelaat. Herschrijf elke gemarkeerde vraag naar een vraag die peilt naar concreet gedrag in het verleden.
```

Bibliotheek-prompt (eerst het proces begrijpen):

```
Je krijgt de map bibliotheek/ met gespreksnotities, SOP's en Excelbestanden over het plannen van de screening-lanes. Doe nog géén verbetervoorstellen. (1) Lees alles en maak bibliotheek/index.md met per bestand een korte samenvatting. (2) Open elke Excel: beschrijf de tabs, invoercellen, formules en macro's en hoe ze samen een proces vormen. (3) Beschrijf het proces in genummerde stappen: wie doet wat, met welke bron, wanneer — met bron per stap (bestand/tab/cel) en wat je zeker weet versus vermoedt. (4) Lijst tegenstrijdigheden en open vragen op voor de planners.
```

Vier stappen: bibliotheek bouwen, Claude laten begrijpen, toetsen bij de planners (zij corrigeren Claude, niet omgekeerd), pas dan verbeteren.

Eigen werk onder de loep:

```
Ik beschrijf je mijn werkweek: [taken, tools, systemen, wat traag of irritant is]. Stel me eerst vragen tot je mijn werk begrijpt. Maak dan twee lijsten: (1) taken waar AI me beter kan laten werken, (2) taken die ik kan automatiseren. Geef per item de tijdswinst, de moeilijkheid (klein, middel, groot), wat ik zelf in een dag zou kunnen bouwen en wat ik eerst moet vragen of controleren (toegang, data, privacy). Verzin niets over mijn systemen.
```

stakeholders.md bijwerken:

```
Ik heb net een gesprek gehad met [naam/rol]. Hier zijn mijn ruwe notities of het transcript: [plak hier]. Werk mijn stakeholders.md bij: voeg deze persoon toe of update de rij in de tabel, voeg een sectie 'Wat ik heb geleerd' toe met het belangrijkste inzicht en een letterlijk citaat, en stel voor welke openstaande vragen ik nog heb. Verzin niets dat niet in mijn notities staat.
```

Klantproject, gesprek voorbereiden:

```
Wij zijn een data-team en praten 4 minuten met [naam, rol] over [de case]. Dit weten we al: [plak onze gesprekslog.md en stakeholders.md]. Wat willen we van deze persoon weten dat we nog niet weten? Geef 5 vragen die peilen naar concreet gedrag in het verleden (geen 'zou je …?') en 1 slotvraag. Zeg ook welke vraag het meest riskant is om te stellen, en waarom.
```

Klantproject, gesprek verwerken:

```
Hier zijn onze notities van een gesprek van 4 minuten met [naam, rol]: [plak]. Haal eruit: (1) pijnpunten en gedrag in het verleden, (2) wat deze persoon wil, vreest en beslist, (3) tegenstrijdigheden met wat we eerder hoorden, (4) wat we nog niet weten en bij wie we het kunnen halen. Geef bij elk punt een letterlijk citaat uit onze notities en verzin niets. Maak een blok voor gesprekslog.md en stel wijzigingen voor in stakeholders.md.
```

Klantproject, voorstel v1 schrijven:

```
Lees gesprekslog.md en stakeholders.md. Schrijf een voorstel v1 volgens voorstel.md. Kies de vorm [analyse / demo / workflow / automatisatieplan], leg uit waarom niet de andere, benoem aannames en risico's, een eerste stap die in twee maanden meetbaar is en een kost- en opbrengstinschatting met een scenario 'tegenvallend'. Stel me eerst een vraag op elke plek waar je een aanname zou maken.
```

Paden (Windows, relatief aan de DS1-map; kopieerbare chips in de slides):

```
08 stakeholders\stakeholders\voorbeeldcase\case-brief.md
08 stakeholders\stakeholders\voorbeeldcase\README.md
08 stakeholders\stakeholders\voorbeeldcase\bibliotheek
08 stakeholders\stakeholders\groepsdossier-template
08 stakeholders\stakeholders\groepsdossier-template\voorstel.md
```

Je kopieert `groepsdossier-template` naar je eigen projectmap als `groepsdossier\` en commit na elke les in git.

## Echte cijfers uit de case

**Luchthaven-case van vorige les (echte data):**
- Het model werd geüpdatet en accurater: de fit-fout ten opzichte van de echte scans daalde van 66 naar 36 passagiers per 30 minuten (03/03/2022, oud tegenover nieuw patroon).
- De planning had zich stil aangepast aan de fouten van het oude model, en niemand had gecommuniceerd dat het model gewijzigd was: beter model plus oude correctie gaf een planning die misliep.
- Business telde "actual" vanaf de metaaldetector, data science vanaf de ARINC-scan: twee kloktijden voor hetzelfde woord. Ook een correcte workload-inschatting krijgt nog een shiftplanninglaag bovenop, waar het ook mis kan lopen.

**Fictief verloop (geen feiten):** de verhaallijn met planners, kampioen, SteerCo en de meetingduren (60/90/30/45/45 minuten) is door de docent verzonnen als didactisch voorbeeld. Het voorbeeld "een uurtje misschien" wordt bij doorvragen "eigenlijk meer drie uur" is een fictief fragment.

**Voorbeeldcase klantproject (volledig fictief, gegenereerd met een vaste seed):**
- Decor: een grote Belgische luchthaven; personen, systemen, vluchtprogramma's, passagiersaantallen en kosten zijn verzonnen.
- Data in `bibliotheek\data`: 53 027 vertrekkende vluchten in 2025 (`flights_2025.csv`, `;`-gescheiden) en 14 235 slots van 30 minuten (`screening_slots_2025.csv`).
- Budget volgens de sponsor: "ergens rond de zestigduizend euro", niet vast. Boven 50 000 euro beslist het directiecomité na advies van Controlling (organigram).
- Aannames in de simulatie van de slots: één lane verwerkt 150 passagiers per uur (75 per slot); de planner plant `ceil(verwachte aankomsten / 75)` met minimum 2 lanes; operations opent tot 3 extra lanes zodra er een rij staat.
- Randvoorwaarden voor nieuwe oplossingen (systemenoverzicht): een nieuwe cloud- of SaaS-oplossing vraagt een security review van ± 8 weken; een koppeling met de vluchtendatabase vraagt IT-capaciteit pas vanaf Q3; scan-data wordt na 90 dagen overschreven; elk systeem in productie heeft een eigenaar bij de business en een beheerder bij IT.

## Extra uitleg

**De luchthaven-case: waarom een beter model een slechter resultaat gaf**
De output van een model komt altijd terecht in een systeem van mensen. De planners corrigeerden al manueel voor de bekende fouten van het oude model. Toen het model verbeterde, klopten die correcties niet meer, en niemand wist het. Symptoom: wachtrijen in de avondpiek. Voor de hand liggende vraag: "is het model niet accuraat genoeg?" Echte oorzaak: data science en planning spraken niet met elkaar. Een typische valkuil is dat iedereen in de thuis-probleemboom "het model" omcirkelt, en niet de communicatie.

**Waarom de planners "bedreigd" zijn**
Wie jarenlang zelf schatte, ziet een model als een oordeel over zijn werk, niet als hulp. Een model dat dit overneemt raakt eerst de mensen, pas dan het proces. Een planner die zich bedreigd voelt, luistert niet naar je uitleg maar zoekt een fout in je model. Vraag wat ze vrezen en toon wat ze erbij winnen.

**Eén voorstel, vijf pitches**
Draagvlak en geld komen uit hun drijfveer en hun hoek van de afweging, niet uit jouw enthousiasme. Sponsor: minder escalaties en wachtrijen in de avondpiek. Budgethouder: wat een mislukte avondpiek kost (extra lanes, klachten) tegenover wat het project kost. Planners: hulp bij het schatwerk, en zij houden de eindbeslissing. Kampioen: hij bouwt mee en leert het hele proces beheren. Poortwachter: klein, gedocumenteerd, met een eigenaar bij de planning.

**Slecht vs. goed, toegepast op de planner**

| Slecht | Goed |
|---|---|
| Zou een beter model je helpen? | Hoe zou dit proces er voor jou idealiter uitzien, waar zitten volgens jou nu de grootste pijnpunten en waarom? |
| Is je Excel niet omslachtig? | Hoe schat je nu het aantal passagiers per vlucht? Toon eens. |
| Wat als je elke dag een voorspelling kreeg? | Wat deed je toen je voorspelling er helemaal naast zat? |

Let op: de eerste "goede" vraag is een bewuste keuze van Tim en wijkt iets af van de strikte Mom Test, die liever naar concreet gedrag in het verleden vraagt.

**Zo manoeuvreer je jezelf richting data (in je eigen organisatie)**
Ga zelf bij teams langs: wie zit in welke rol, wie beslist, wie heeft de data, wie zit met een probleem waar niemand naar vraagt. Beste route: zelf iets vinden, bouwen en delen. Vind je niets, neem dan een klein backlog-item van het data-team over, praat met de stakeholders van die case en lever iets kleins op. Zo bouw je vertrouwen en een netwerk op.

**Eerst begrijpen, dan laten valideren, dan pas veranderen**
De echte workflow zit vaak verstopt in een Excel. Laat Claude de Excel dissecteren, leg de beschrijving voor aan de planners (zij corrigeren Claude, niet omgekeerd) en bespreek pas daarna knelpunten en opties. Anders los je het verkeerde proces op.

## Verdieping (optioneel, thuis)

- Lees de samenvatting van *The Mom Test* op momtestbook.com, en de uitleg over stakeholder-analyse (Mendelow) bij MindTools.
- Lees de bibliotheek van de voorbeeldcase door en probeer zelf, vóór je Claude gebruikt, het proces van de planner stap voor stap te beschrijven. Vergelijk daarna met wat Claude vond.
- Voer thuis een echt kort gesprek met iemand uit je werkomgeving over je probleem, en werk je `stakeholders.md` bij.
- Werk je groepsdossier bij na elke les; je moet alles zonder AI kunnen uitleggen.

## Veelgestelde vragen

**Waarom mag ik niet gewoon vragen of iemand mijn tool zou gebruiken?**
Omdat je dan een beleefd, weinig waardevol antwoord krijgt ("tuurlijk, waarom niet"). Wat iemand vroeger deed, zegt veel meer dan wat die zegt te zullen doen.

**De planners hebben weinig invloed. Waarom moet ik ze dan nauw betrekken?**
Omdat zij beslissen of de tool echt gebruikt wordt. Zonder adoptie door de gebruiker landt geen enkel project.

**Wat is een kampioen en hoe vind ik die?**
Een gebruiker die meebouwt en later de tool beheert. Je kiest hem niet op papier; hij ontstaat uit een persoonlijke band en vertrouwen. Win-win: jouw project krijgt een eigenaar, zijn werk wordt interessanter.

**Wat is het verschil tussen een SteerCo en een statusrapport?**
Een SteerCo is er om beslissingen te nemen. Breng een voorstel mee en de gevolgen als ze niet kiezen, geen nieuws.

**Mogen we AI gebruiken in het klantproject?**
Ja, overal om voor te bereiden, te verwerken en te bouwen, zolang je alles kan uitleggen. In de verdediging op het einde van de module werk je zonder AI. Noteer in `logboek.md` wat AI voorstelde, wat je overnam en waarom.

**Hoeveel gesprekken mogen we voeren?**
Elke groep heeft één ticket van 4 minuten per ronde. Documenten, data of een kijkje in de Excel krijg je enkel als je er concreet naar vraagt.

**Telt vanavond mee voor de quotering?**
Nee, vanavond krijg je feedback, geen punt. Wel groeit je dossier tijdens de module en is het je bewijs op het einde (rubric "Pitch en verdediging zonder AI", vijf criteria van 0 tot 4, totaal op 20).

**Claude gaf een citaat dat ik niet terugvind. Wat nu?**
Dan is het verzonnen of opgepoetst. Schrap het of zoek het juiste citaat. AI versnelt voorbereiding en analyse, maar verzint vlot citaten.

**Mag ik een echt gesprek aan Claude geven?**
Anonimiseer eerst (namen, bedrijfsinfo) en gebruik een tool die je werkgever goedkeurde. Dat is een aanbeveling; vandaag is de case fictief, maar oefen de reflex.

**Wat als mijn interviewgids van AI er goed uitziet?**
Laat toch de fileer-prompt lopen. AI schrijft vlot, maar vraagt standaard naar meningen. Jij bent de filter.

**Hoe begin ik in mijn eigen organisatie als ik nog geen data-rol heb?**
Klein: zoek zelf iets in je werk, bouw het en deel het. Lukt dat niet, neem dan een klein backlog-item van het data-team over, praat met de stakeholders ervan en lever iets kleins op.

**Wat komt er volgende les?**
Dan maken we het meetbaar: KPI's, baseline en wat het project waard is in euro's, met scope en aannames expliciet.
