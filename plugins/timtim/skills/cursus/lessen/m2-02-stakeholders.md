# M2 Discover · Les 2 — Stakeholders & interviewtechniek

> Vorige les bedachten we oorzaken; vandaag halen we ze op bij de mensen die het probleem elke dag meemaken.

## Waar gaat deze les over

De les opent met de oplossing van de luchthaven-case: *het model werd beter, de planning net slechter.* De oorzaak was geen technisch probleem, maar een gesprek dat niet plaatsvond. Daarom gaat deze les over mensen.

Rode draad is een echt project bij een grote halfgeleiderfabriek (nooit bij naam genoemd): een Monte-Carlo-simulatietool die een productiestartplan doorrekent, met een Streamlit-app erbovenop. Niet het technische verhaal, wel het mensenverhaal: wie moest overtuigd worden, wie gebruikt het, wie betaalt, wie wil het overnemen, en wanneer is het groot genoeg voor een echte integratie. De namen in de case zijn verzonnen.

Na deze les kan je:
1. rond een data-project een **stakeholderkaart** tekenen, en per stakeholder zeggen wat die wil, vreest en beslist;
2. een **interview** voorbereiden en afnemen dat naar concreet gedrag vraagt, niet naar meningen over een oplossing;
3. AI inzetten voor een **interviewgids** en een **transcriptanalyse**, en die output kritisch nakijken;
4. dezelfde bril opzetten in **je eigen organisatie**.

## Kernbegrippen

**Stakeholder**
Iedereen die beslist, gebruikt, betaalt of iets verliest als het project lukt. Niet enkel de opdrachtgever.

**Vijf rollen**
- *Sponsor*: beslist en betaalt (in de case: Hans, manager planning).
- *Gebruiker*: werkt er dagelijks mee (Inge, senior planner).
- *Expert*: kent het proces of de data (de planners zelf, en PhD-onderzoek).
- *Bouwer*: bouwt de tool (twee externe ontwikkelaars).
- *Concurrent / blokkeerder*: verliest iets als het lukt (een consultancybureau, of een planner die zijn Excel kwijtraakt).

**Wil · vreest · beslist over**
Drie vragen die je per stakeholder beantwoordt. Wat iemand vreest, verklaart vaak meer dan wat iemand zegt te willen.

**Mendelow-raster (invloed/belang-raster)**
Een raster van 2 × 2 met *macht* horizontaal en *belang* verticaal. Elk vak heeft een strategie:
- hoog macht · hoog belang → **nauw betrekken**
- hoog macht · laag belang → **tevreden houden**
- laag macht · hoog belang → **informeren**
- laag macht · laag belang → **opvolgen**

**The Mom Test**
Drie interviewregels uit het boek van Rob Fitzpatrick: praat over hun leven, niet over jouw idee; vraag naar specifiek gedrag in het verleden, niet naar meningen over de toekomst; praat minder, luister meer.

**Leidende, hypothetische en gesloten vragen**
- *Leidend*: bevat al een aanname ("Is je Excel niet omslachtig?").
- *Hypothetisch*: "zou je...?", "wat als...?" Je krijgt beleefde, waardeloze antwoorden.
- *Gesloten*: laat enkel ja/nee toe.

**Interviewtrechter**
Een interview gaat van breed naar specifiek: intro en context → hoe ziet de week eruit → de laatste keer dat het misliep → wat het kostte → "wie moet ik nog spreken?"

**Doorvragen, stilte, samenvatten**
Drie technieken: vraag door ("hoe lang duurt dat precies?"), laat een stilte vallen zonder ze zelf in te vullen, en vat samen ("dus je bedoelt...?") zodat de ander kan corrigeren.

**Transcript**
De uitgeschreven tekst van een gesprek. In het rollenspel typt de observator mee; optioneel neem je het gesprek op en laat je het uitschrijven.

**Anonimiseren**
Namen en herleidbare bedrijfsinfo vervangen vóór je een tekst deelt of aan een AI-tool geeft. Gebruik bij echte gesprekken een tool die je werkgever goedkeurde.

**Adoptie**
Mensen gebruiken de tool echt. Adoptiedrempels ontdek je door mee te kijken, niet door te vragen "zou je dit gebruiken?".

**Integratie (bv. met SAP)**
De tool rechtstreeks koppelen aan een bedrijfssysteem (ERP) in plaats van met Excel-uploads te werken. Dat kost IT-capaciteit, beveiliging, onderhoud en eigenaarschap. Pas verantwoord met een voldoende grote gebruikersbasis.

**stakeholders.md**
Een bestand in je projectmap met je stakeholderkaart (wie, rol, wil/vreest, laatste gesprek). Je kan het aan Claude meegeven als context voor een volgende interviewgids of mail.

## Wat je in de les doet

1. Je hoort de oplossing van de luchthaven-case en vergelijkt ze met je eigen thuis-probleemboom.
2. Je leert de vijf rollen en het Mendelow-raster, toegepast op de halfgeleidercase.
3. Mini-opdracht (5'): je eigen invloed/belang-raster.
4. Tim, de lesgever, vertelt het traject van de case in 7 fases, met geanonimiseerde screenshots van de app.
5. Interviewtechniek, toegepast op Inge: slechte tegenover goede vragen, de trechter, doorvragen.
6. Je laat Claude een interviewgids maken en filtert die daarna kritisch.
7. Rollenspel in trio's (interviewer · stakeholder · observator), met rolkaarten.
8. Je laat AI het transcript analyseren en controleert elk citaat.
9. Je past de stakeholderbril toe op je eigen organisatie.

## Opdrachten

### Opdracht: je eigen invloed/belang-raster (5 minuten)

- **Wat:**
  1. Neem het kernprobleem uit je eigen probleemboom van vorige les.
  2. Noteer wie erbij betrokken is: minstens 4 mensen of rollen.
  3. Plaats elk van hen in het raster: macht en belang, hoog of laag.
  4. Check: staat er iemand in "informeren" die eigenlijk "nauw betrekken" verdient?
- **Klaar als:** minstens vier namen of rollen in het raster staan en je de check van stap 4 gedaan hebt.
- **Hint 1:** denk aan de vijf rollen. Wie betaalt? Wie werkt er dagelijks mee? Wie verliest iets als het lukt?
- **Hint 2:** "macht" is niet enkel formele macht. Wie kan het project laten mislukken door het gewoon niet te gebruiken?
- **Hint 3:** in de case staat Inge (gebruiker) in "informeren": ze heeft formeel weinig macht. Maar zonder haar geen adoptie. Daarom behandel je haar als "nauw betrekken". Zoek wie in jouw raster die rol speelt.
- **Veelgemaakte fouten:** enkel managers en IT opschrijven; de dagelijkse gebruiker vergeten; de "blokkeerder" over het hoofd zien.

### Opdracht: interviewgids met AI maken en filteren

- **Wat:** laat Claude een interviewgids maken met de prompt van de slide (pas die aan naar jouw case). Laat daarna de fileer-prompt los op het resultaat.
- **Klaar als:** je een gids van ongeveer 12 vragen hebt in trechtervorm, zonder leidende, hypothetische of gesloten vragen, en die eindigt met "wie moet ik nog spreken?".
- **Hint 1:** lees elke vraag en vraag je af: gaat dit over wat de persoon *deed*, of over wat die *zou doen* of *vindt*?
- **Hint 2:** zoek naar "zou", "wat als", "vind je", "is het niet...". Die woorden verraden meestal een slechte vraag.
- **Hint 3:** herschrijf naar het patroon "Vertel over de laatste keer dat...", "Hoe doe je nu...? Toon eens.", "Wat deed je toen...?"
- **Veelgemaakte fouten:** de AI-gids zonder filteren gebruiken (AI vraagt standaard veel "zou je...?"); je eigen oplossing in de vragen noemen.

### Opdracht: rollenspel in trio's

- **Wat:** drie rollen:
  - *Interviewer*: gebruikt de AI-gids, vraagt door, laat stiltes vallen.
  - *Stakeholder*: leest een rolkaart, speelt de publieke kant en onthult de verborgen kant pas bij goed doorvragen.
  - *Observator*: typt zo letterlijk mogelijk mee (dat wordt het transcript) en turft leidende vragen.

  Timing: ronde 1 (18') · rollen wisselen · ronde 2 (18') · nabespreking in het trio (9'). Kies Inge voor ronde 1. Optioneel neem je het gesprek ook op (gsm, Teams of Word Dictate → Transcribe), enkel met toestemming van iedereen in het trio.
- **Klaar als:** er een transcript is, en je in de nabespreking kan zeggen wat er uit het gesprek kwam dat niet op de voorkant van de rolkaart stond.
- **Hint 1 (interviewer):** kom je niet verder dan korte antwoorden? Vraag naar een concrete, recente situatie.
- **Hint 2 (interviewer):** vraag de stakeholder om je mee te nemen door een gewone week of dag, stap voor stap.
- **Hint 3 (interviewer):** als je een getal hoort ("een uurtje misschien"), vraag dan door naar de exacte duur, van begin tot einde, en laat daarna een stilte vallen.
- **Veelgemaakte fouten:** je oplossing pitchen; na een kort antwoord meteen naar de volgende vraag springen; als stakeholder de verborgen kant te snel prijsgeven.
- **Let op (voor de coach):** de verborgen kant van elke rolkaart is enkel voor wie de rol speelt. Verklap ze niet aan een interviewer.

### Opdracht: AI analyseert het transcript

- **Wat:** geef het transcript met de analyse-prompt aan Claude. Zoek daarna elk citaat op in het transcript (Ctrl+F). Wie ook een opname heeft, laat de vergelijk-prompt lopen op beide versies. Te weinig tekst uit je eigen rollenspel? In de werkmap staan twee fictieve vangnet-transcripten (Inge en Hans).
- **Klaar als:** je een lijst hebt met pijnpunten, huidig gedrag en workarounds, tegenstrijdigheden en open vragen, elk met een citaat dat je teruggevonden hebt.
- **Hint 1:** een citaat dat je niet letterlijk terugvindt, is een rode vlag.
- **Hint 2:** let op tegenstrijdigheden: zegt iemand eerst iets anders dan later in het gesprek?
- **Hint 3:** in het vangnet-transcript van Inge zegt ze eerst "een uurtje misschien" en na doorvragen iets heel anders. Dat soort verschil moet je analyse opvangen.
- **Veelgemaakte fouten:** de AI-analyse geloven zonder te controleren; opgepoetste citaten ("ongeveer wat ze zei") aanvaarden.

### Opdracht: terug naar je probleemboom (reflectie, individueel)

- **Wat:** beantwoord drie vragen:
  1. Welke oorzaak uit je probleemboom wordt bevestigd door dit interview?
  2. Welke oorzaak wordt tegengesproken of blijkt niet te kloppen?
  3. Welke nieuwe oorzaak dook op die niet in je boom stond?
- **Klaar als:** je op elk van de drie vragen een concreet antwoord hebt.
- **Hint:** kijk naar de verborgen kant die bovenkwam. Stond die in je boom?

### Opdracht: je eigen stakeholderkaart (stakeholders.md)

- **Wat:** vul de template `stakeholders.md` in voor je eigen project: probleem, tabel met stakeholders (wil · vreest · beslist over · invloed · belang · laatste gesprek), wat je per gesprek leerde, openstaande vragen.
- **Klaar als:** het probleem in één zin staat en minstens een paar stakeholders in de tabel.
- **Hint:** laat historiek staan (doorstrepen, niet verwijderen), zodat je ziet hoe je beeld evolueert.
- **Veelgemaakte fout:** echte namen of gevoelige info in het bestand laten staan als je het aan een externe AI-tool geeft.

## Prompts en commando's uit de les

Interviewgids (pas aan naar jouw case):

```
Ik bereid een interview voor met Inge, senior planner bij een grote halfgeleiderfabriek. Doel: begrijpen hoe ze nu een productiestartplan maakt, welke pijnpunten ze heeft, en hoe ze omgaat met onzekerheid (rework, leverbetrouwbaarheid). Maak een interviewgids van ongeveer 12 vragen in trechtervorm: intro/context → haar huidige proces → de laatste keer dat het misliep, concreet → wat het haar kostte → afsluiten met 'wie moet ik nog spreken?' Volg de principes van The Mom Test: vraag naar gedrag in het verleden, niet naar meningen over een oplossing.
```

Fileer-prompt:

```
Kijk kritisch naar de interviewgids die je net maakte. Markeer elke vraag die leidend is (bevat al een aanname), hypothetisch is ('zou je …?', 'wat als …?'), of enkel ja/nee toelaat. Herschrijf elke gemarkeerde vraag naar een vraag die peilt naar concreet gedrag in het verleden.
```

Analyse-prompt:

```
Hier is een transcript van een interview met [naam/rol]: [plak transcript]. Haal eruit: (1) pijnpunten, (2) huidig gedrag en workarounds, (3) tegenstrijdigheden in wat de persoon zegt, (4) open vragen voor een volgend gesprek. Geef bij elk punt een letterlijk citaat uit het transcript — verzin niets dat er niet letterlijk staat.
```

Vergelijk-prompt (enkel als je ook een opname hebt):

```
Ik heb twee versies van hetzelfde interview: notities die live zijn meegetypt, en een transcript van een opname. Vergelijk ze: wat staat enkel in de opname (letterlijke woorden, twijfels, tussenzinnen), en wat staat enkel in de notities (interpretatie, non-verbale indrukken)?
```

stakeholders.md bijwerken:

```
Ik heb net een gesprek gehad met [naam/rol]. Hier zijn mijn ruwe notities of het transcript: [plak hier]. Werk mijn stakeholders.md bij: voeg deze persoon toe of update de rij in de tabel, voeg een sectie 'Wat ik heb geleerd' toe met het belangrijkste inzicht en een letterlijk citaat, en stel voor welke openstaande vragen ik nog heb. Verzin niets dat niet in mijn notities staat.
```

## Echte cijfers uit de case

- Het kernteam: 5 vaste medewerkers, 2 externen, 6 PhD-studenten en enkele masterstudenten. Voor niemand in dat team is IT de hoofdbezigheid.
- Een review van de eerste versie van de app leverde **20 opmerkingen** op. Vier letterlijke citaten en wat ermee gebeurde:
  - *"Switching between tabs seems to erase results / clean the window."* → een echte bug, opgelost.
  - *"Why would we show 'Select demand sheet', 'Product column', etc.?"* → UI vereenvoudigd.
  - *"Backlog should be shown on a negative y-axis."* → grafiek aangepast.
  - *"Let's go over naming once together … 'Network', 'Benches'."* → bewust uitgesteld: daar is een gesprek voor nodig.
- Adoptiedrempel: de planners konden geen Python installeren, dus werd de app verpakt als Windows-.exe.
- Luchthaven-case (oplossing): het model werd geüpdatet en accurater, maar de planning had zich stil aangepast aan de fouten van het oude model, en niemand had gecommuniceerd dat het model gewijzigd was.

## Extra uitleg

**De luchthaven-case: waarom een beter model een slechter resultaat gaf**
De output van een model komt altijd terecht in een systeem van mensen. De planners corrigeerden al manueel voor de bekende fouten van het oude model. Toen het model verbeterde, klopten die correcties niet meer, en niemand wist het. Symptoom: wachtrijen in de avondpiek. Voor de hand liggende vraag: "is het model niet accuraat genoeg?" Echte oorzaak: data science en planning spraken niet met elkaar. Een typische valkuil is dat iedereen in de thuis-probleemboom "het model" omcirkelt, en niet de communicatie.

**Het traject van de halfgeleidercase in 7 fases**
1. *Overtuigen* (management + planners): luisteren, geen demo. Niet "zou een simulatietool helpen?", wel "vertel over de laatste keer dat het plan niet haalbaar bleek".
2. *Masterproef* onderzoekt het concept: goedkope, grondige verkenning. Maar studenten willen afstuderen of publiceren, planners willen morgen een plan: maak verwachtingen expliciet.
3. *Klein bouwen*, met één planner ernaast: simulatiemodel + Streamlit-app. Consultancy biedt aan het "even professioneel" te doen.
4. *Adoptie*: je ziet ze pas als je meekijkt (vandaar de .exe).
5. *Verfijnen* op basis van gesprekken (de 20 opmerkingen), daarna optimalisatie bovenop de simulatie.
6. *Uitbreiden* naar andere planners: Bram heeft een ander proces (meerdere terugkeerpunten voor rework). Een tweede afdeling verdient dezelfde discovery als de eerste; kopieer niet enkel de oplossing.
7. *Integratie*: een Excel-upload is prima voor één team; een koppeling met SAP verdien je met een voldoende grote gebruikersbasis. Karin (IT-productowner SAP) wordt overtuigd door bewijs van gebruikers, niet door een mooie demo.

**Consultancy als stakeholder**
Geen vijand, wel een stakeholder met een agenda. Ze duiken op bij budget en tijdsdruk (fase 3 en 7). Vraag naar concrete technische onderbouwing, niet enkel snelheid en schaal, en zet ze op het raster zoals elke andere stakeholder.

**Slecht vs. goed, toegepast op Inge**

| Slecht | Goed |
|---|---|
| Zou een simulatietool je helpen? | Vertel over de laatste keer dat het startplan niet haalbaar bleek. |
| Is je Excel niet omslachtig? | Hoe maak je nu een startplan? Toon eens. |
| Wat als je elke week een service level kreeg? | Wat deed je toen een module te laat was? |

**Per stakeholder één kernvraag**
- Hans: "Wat gebeurde er de laatste keer dat je cijfer niet klopte?"
- Bram: "Toon me hoe jouw proces er in detail uitziet."
- Karin: "Wat zou jij nodig hebben om hier ja tegen te zeggen?"

**Zo manoeuvreer je jezelf richting data (in je eigen organisatie)**
Ga zelf bij teams langs: wie zit in welke rol, wie beslist, wie heeft de data, wie zit met een probleem waar niemand naar vraagt. Neem daarna een klein backlog-item van het data-team over, praat met de stakeholders van die case, en lever iets kleins op. Zo bouw je vertrouwen en een netwerk op.

## Verdieping (optioneel, thuis)

- Lees de samenvatting van *The Mom Test* op momtestbook.com, en de uitleg over stakeholder-analyse (Mendelow) bij MindTools.
- Neem de twee vangnet-transcripten uit de werkmap en analyseer ze zelf, vóór je de analyse-prompt gebruikt. Vergelijk daarna met wat Claude vond.
- Voer thuis een echt kort gesprek met iemand uit je werkomgeving over je probleem, en werk je `stakeholders.md` bij.

## Veelgestelde vragen

**Waarom mag ik niet gewoon vragen of iemand mijn tool zou gebruiken?**
Omdat je dan een beleefd, weinig waardevol antwoord krijgt ("tuurlijk, waarom niet"). Wat iemand vroeger deed, zegt veel meer dan wat die zegt te zullen doen.

**Inge heeft weinig macht. Waarom moet ik haar dan nauw betrekken?**
Omdat zij beslist of de app echt gebruikt wordt. Zonder adoptie door de gebruiker landt geen enkel project.

**Moet ik het gesprek opnemen?**
Nee, dat is optioneel, en enkel met toestemming van iedereen. Wie wel opneemt, kan meetypen en opnemen vergelijken: wat mis je bij elk?

**Mag ik een echt transcript aan Claude geven?**
Anonimiseer eerst (namen, bedrijfsinfo) en gebruik een tool die je werkgever goedkeurde. De rollenspel-transcripten zijn fictief, maar oefen de reflex alsof ze echt waren.

**Claude gaf een citaat dat ik niet terugvind. Wat nu?**
Dan is het verzonnen of opgepoetst. Schrap het of zoek het juiste citaat. AI versnelt voorbereiding en analyse, maar verzint vlot citaten.

**Wat als mijn interviewgids van AI er goed uitziet?**
Laat toch de fileer-prompt lopen. AI schrijft vlot, maar vraagt standaard naar meningen. Jij bent de filter.

**Hoe begin ik in mijn eigen organisatie als ik nog geen data-rol heb?**
Klein: ga bij teams langs, neem een klein backlog-item van het data-team over, praat met de stakeholders ervan en lever iets kleins op.
