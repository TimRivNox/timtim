# M1 · Les 1 — Intro & eerste win
> Je leert wat een data scientist doet, hoe het jaar in elkaar zit, en je gaat naar huis met een eigen Streamlit-app op een publieke URL.

## Waar gaat deze les over

Deze eerste les heeft twee doelen:

1. **Situering.** Wat is het beroep van data scientist (en de rollen errond), wat is het doel van de
   opleiding, en hoe is het jaar opgebouwd?
2. **Een eerste win.** Samen, in ongeveer 45 minuten, bouw je met een AI-assistent een kleine
   Streamlit-app en zet je die online. Iedereen gaat naar huis met een URL.

Daarnaast maak je kennis met het **AI-contract** dat de hele opleiding geldt: *alles mag, alles moet
je kunnen uitleggen.*

Module M1 heet "Python & AI Coding Foundations" en draait rond de vraag: **Hoe bouwen we met AI
betrouwbare software?**

## Kernbegrippen

**Data scientist (en verwante rollen)**
Een data professional "heeft het vandaag allemaal een beetje". In de les zie je zes rollen:
- *Data Engineer*: databronnen ontsluiten, pipelines en automatisering, data-infrastructuur.
- *AI Engineer*: AI-systemen en agents bouwen, LLM's in producten integreren, prompt- en context engineering.
- *Analytics Engineer*: data modelleren voor analyse, betrouwbare metrics en definities; de brug tussen engineer en analist.
- *Data Analyst (BI)*: dashboards en rapportering, ad-hoc analyse, besluitvorming ondersteunen.
- *Data Scientist*: modellen bouwen en valideren, statistiek en experimenten, patronen ontdekken.
- *Data Strategist*: strategie uitwerken, stakeholders en business vertalen, project- en verandermanagement.

Welke rol het zwaarst doorweegt, hangt af van de (data)maturiteit van de organisatie.

**CRISP-DM**
De "kaart" van de opleiding: een stappenplan voor dataprojecten, van begrijpen wat het probleem is
tot een oplossing in gebruik. Elke module van jaar 1 volgt een stuk van die kaart:

| Module | Thema | Centrale vraag |
|---|---|---|
| M1 | Foundations | Hoe bouwen we met AI betrouwbare software? |
| M2 | Business understanding (Discover) | Welk probleem lossen we eigenlijk op? |
| M3 | Data understanding (Explore) | Wat vertelt de data ons? |
| M4 | Data preparation (Prepare) | Hoe maken we data bruikbaar? |

Elke module eindigt met een project en een **no-AI gesprek**.

**Vibe coding**
Programmeren samen met een AI als ontwikkelpartner: jij beschrijft wat je wil, de AI schrijft
code, jij stuurt bij. In deze opleiding is AI een *partner, geen vervanger*.

**Het AI-contract**
- **Niet:** "Laat de AI alles maar maken", code die je niet zou kunnen uitleggen als er iets aan verandert.
- **Wel:** AI gebruiken om oplossingen te ontwerpen, AI-output kritisch beoordelen, AI-gegenereerde
  code testen, AI-output verbeteren en refactoren, AI gebruiken voor debugging en documentatie.
- **Alles wat je aflevert, moet je zelf kunnen uitleggen.** Dat wordt getoetst in het no-AI gesprek
  aan het einde van elke module.

**Streamlit**
Een Python-bibliotheek waarmee je met een paar regels code van een script een webapp maakt.
*Voor wie al programmeert:* je schrijft gewoon een Python-script; Streamlit tekent de widgets en
herlaadt het script bij elke interactie (daarover meer in de les over Streamlit en debuggen).

**Streamlit Community Cloud**
Een gratis dienst die een Streamlit-app uit een GitHub-repo online zet, met een eigen publieke URL.

**API**
Een manier om data op te vragen bij een andere dienst via het internet. Idee B van de eerste app
gebruikt een gratis publieke API (zie publicapis.dev).

## Wat je in de les doet

1. **Kennismaking** en afspraken.
2. **Doel van de cursus:** aan het einde ben je junior data scientist, maar ook inzetbaar als junior
   data analist of junior data engineer. Gebruik vooral je eigen business- of studieachtergrond om
   jezelf "interessanter" te maken.
3. **Situering van het beroep:** de rollen hierboven, en "probeer door de container te kijken".
4. **Brainstorm:** hoe zou data science er in een echt bedrijf uitzien?
5. **Opbouw van het jaar en praktische zaken** (modules, eindproef, waar je wat vindt).
6. **Onze eerste app, samen**, in vier stappen: idee → code (AI-assisted) → Streamlit-app → live op het net.

## Opdrachten

### Opdracht: je eerste app, van idee tot URL
- **Wat:** kies één van twee ideeën (A: foto-voorstelling, B: app met een publieke API), laat Claude
  eerst een plan voorstellen, laat bouwen, draai de app lokaal, en zet ze op Streamlit Community Cloud.
- **Klaar als:** je app draait lokaal zonder foutmelding, staat online op een publieke URL, en je kan in
  gewone taal uitleggen wat de belangrijkste drie regels van `app.py` doen.
- **Hint 1 (duwtje):** begin bij wat je wil *zien*, niet bij de code. Wat staat er op het scherm als de
  app klaar is?
- **Hint 2 (concreter):** laat Claude altijd eerst een plan uitleggen en wacht met bouwen tot jij
  akkoord geeft. Beide startprompts eindigen daarom met "wacht op mijn akkoord" of "bouw nog niets".
- **Hint 3 (bijna de oplossing):** loopt de deploy vast, controleer dan eerst of `requirements.txt`
  alle pakketten bevat die je app importeert, en of je code op GitHub staat. Gebruik de deploy-prompt
  en zeg telkens "klaar" als een stap gelukt is.
- **Veelgemaakte fouten:**
  - Een foutmelding samenvatten in plaats van ze letterlijk terug te plakken in Claude.
  - Meteen laten bouwen zonder plan, waardoor Claude zelf keuzes maakt die je niet wou.
  - Een app online zetten die je niet kan uitleggen (tegen het AI-contract).
  - Geen GitHub-account hebben: dat heb je nodig voor Streamlit Community Cloud.

### Opdracht: denk na over je eindproef (lange termijn)
- **Wat:** het onderwerp van je eindproef mag nu al ontstaan. Voorwaarden: individueel, eigen
  (bedrijfs)data of publieke data volgens GDPR (NDA mogelijk), externe beoordeling, duidelijke
  milestones met focus op (business) value, vooraf af te stemmen met de lesgever.
- **Klaar als:** je hebt een eerste idee dat je kan aftoetsen bij de lesgever.
- **Hint 1:** welke vraag uit je eigen werk of interesse zou je graag met data beantwoorden?
- **Hint 2:** is er data voor, en mag je die gebruiken (privacy, NDA)?
- **Hint 3:** schrijf het idee op als één centrale vraag, zoals de vragen in de lessen ("Is vliegen de
  voorbije eeuw veiliger geworden?").
- **Veelgemaakte fouten:** een onderwerp kiezen zonder na te gaan of de data beschikbaar en bruikbaar is.

## Commando's en prompts uit de les

**Stap 1–2 · Idee → code. Kies één van beide.**

Idee A — foto-voorstelling:
```text
Bouw een Streamlit-app die alle foto's in de map pictures/ één voor één als voorstelling toont, met een knop "volgende" en de bestandsnaam als onderschrift.
Maak het grappig: willekeurige filters en een verzonnen "AI-analyse" bij elke foto.
Leg eerst kort je plan uit en wacht op mijn akkoord.
```

Idee B — publieke API:
```text
Ik wil een Streamlit-app bouwen met data van een gratis publieke API (bv. via publicapis.dev) over: [jouw onderwerp].
Stel 3 geschikte API's zonder API-key voor, en zeg wat we met elk zouden kunnen tonen.
Bouw nog niets — ik kies eerst.
```

**Stap 3 · Lokaal draaien**
```text
Hoe start ik deze app lokaal? Maak een requirements.txt en geef me het exacte commando voor de terminal.
Start de app daarna zelf en controleer of er foutmeldingen zijn.
```

**AI-contract · kan je het uitleggen?**
```text
Leg de code van app.py uit alsof ik nog nooit geprogrammeerd heb: wat doet elk blok, in gewone taal?
Welke 3 regels moet ik begrijpen om de app zelf aan te passen?
```

**Stap 4 · Live op het net**
```text
Help me deze app op Streamlit Community Cloud te zetten.
Controleer eerst of requirements.txt compleet is.
Ga daarna stap voor stap: zeg telkens wat ik moet doen, of welk commando je gaat uitvoeren, en wacht tot ik "klaar" zeg.
```

Een Streamlit-app start je lokaal met (in de map van je app):
```powershell
streamlit run app.py
```

## Echte cijfers uit de dataset

Deze les gebruikt nog geen vaste dataset. De rode draad van de volgende lessen (vliegtuigcrashes
1908–2009) komt aan bod vanaf de les over computationeel denken.

## Extra uitleg

**Waarom eerst een plan laten maken?**
Een AI die meteen begint te bouwen, vult zelf alle gaten in je vraag in: welke bibliotheek, welke
lay-out, wat er gebeurt als een foto niet laadt... Als je eerst een plan vraagt, zie je die keuzes
*voor* ze in de code zitten. Jij stuurt, de AI voert uit.

**Waarom een foutmelding letterlijk kopiëren?**
De exacte tekst zegt waar het misloopt: welk bestand, welke regel, welk type fout. "Hij doet het
niet" of een samenvatting laat dat allemaal weg. Plak ze dus volledig terug in Claude.

**Van laptop naar URL, in gewone taal**
- Op je laptop draait de app enkel voor jou (`localhost`).
- Om ze te delen, moet de code ergens online staan: dat is **GitHub**.
- **Streamlit Community Cloud** leest je code van GitHub, installeert de pakketten uit
  `requirements.txt`, en start de app op een publieke URL.
- In de volgende les doe je dit zelf, stap voor stap, met git.

**Analogie voor het AI-contract**
Zie de AI als een erg snelle stagiair. Je mag alles laten doen, maar jij tekent het eindrapport.
Als de klant vraagt "waarom staat dit hier?", moet jij het antwoord kennen, niet de stagiair.

## Verdieping (optioneel, thuis)

- Bekijk publicapis.dev en zoek een API over een onderwerp dat je interesseert.
- Laat Claude een tweede versie van je app maken met één extra functie, en leg daarna zelf uit wat er
  veranderde.
- Zoek op wat de zes fasen van CRISP-DM zijn en probeer te raden welke module bij welke fase hoort.

## Veelgestelde vragen

**Moet ik al kunnen programmeren?**
Nee. De groep is een mix van mensen met en zonder programmeerervaring. De lessen focussen op
concepten, workflow en projectwerk; code lezen in de diepte is optionele verdieping thuis.

**Mag ik AI gebruiken voor opdrachten?**
Ja, alles mag. Maar alles wat je aflevert, moet je zelf kunnen uitleggen. Dat wordt getoetst in het
no-AI gesprek aan het einde van elke module.

**Wat is het no-AI gesprek?**
Een gesprek aan het einde van een module waarin je zonder AI je werk toelicht: je toont je app en legt
uit waarom elke stap, elk cijfer en elke keuze er zo uitziet.

**Waar vind ik het cursusmateriaal en waar dien ik opdrachten in?**
Opdrachten indienen gebeurt via Syntra Cloud (leeromgeving.syntra.be). Het cursusmateriaal en de
dingen van de les worden via een gedeelde map verspreid.

**Wat als ik te laat ben of niet kan komen?**
Verwittig de lesgever. Deadlines tellen: er is één herkansing, met puntenverlies.

**Wat heb ik nodig op mijn laptop?**
Je werkt op je eigen laptop, met Anaconda. De volledige installatie (VS Code, conda, Claude Code,
GitHub) gebeurt in de volgende les.

**Mijn app werkt lokaal, maar niet online. Hoe komt dat?**
Meestal ontbreekt een pakket in `requirements.txt`. Vraag Claude om `requirements.txt` te controleren
op basis van de imports in je code, en plak de foutmelding van Streamlit Cloud letterlijk terug.
