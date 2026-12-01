# Woordenlijst — Data Scientist, jaar 1

Alle begrippen uit het cursusplan (modules 1–4) en de uitgewerkte lessen, alfabetisch. Tussen haakjes staat waar het begrip vooral aan bod komt. Begrippen uit lessen die nog niet uitgewerkt zijn, kunnen nog veranderen.

---

**Aanname / bron / gemeten** (M2)
Drie labels voor elk getal. *Gemeten*: uit de eigen data. *Bron*: uit een externe publicatie, met link. *Aanname*: een inschatting, en zo behandel je het ook.

**Aannamelog** (M2)
Een tabel met al je aannames, met vijf kolommen: aanname · waarom denken we dit? · hoe checken we het? · wat als ze fout is? · status. Zo maak je fouten goedkoop: je ziet ze vroeg.

**Abstractie** (M1)
Weglaten wat er voor jouw vraag niet toe doet, zoals een metrokaart enkel de haltes en lijnen toont. Bij data: enkel de kolommen kiezen die je nodig hebt.

**Adoptie** (M2)
Mensen gebruiken een tool echt, in hun dagelijks werk. Adoptiedrempels ontdek je door mee te kijken, niet door te vragen "zou je dit gebruiken?".

**Advocaat van de duivel** (M2)
Een rol waarin je (of een AI) bewust de zwakste punten van een voorstel zoekt. Een taalmodel is standaard vriendelijk, dus je moet er expliciet om vragen.

**Afweging tussen drie dingen** (M2)
Wachtrij, kost en complexiteit: geen oplossing wint op alle drie.

**Agent** (M1)
Een AI die niet één antwoord geeft, maar in een lus werkt: plannen, een actie uitvoeren, het resultaat bekijken en bijsturen, tot de taak klaar is. Claude Code is een agent.

**Agent-lus** (M1)
De cyclus plan → actie → observatie → bijsturen. Een losse prompt geeft één antwoord; een agent doorloopt die lus meerdere keren.

**Aggregatie** (M1, M2)
Veel rijen samenvatten tot één getal per groep, bv. het aantal crashes per decennium of de stiptheid per dag. Een aggregaat is veel kleiner dan de ruwe data.

**AI-contract** (M1)
De afspraak van de opleiding: alles mag met AI, maar alles moet je kunnen uitleggen.

**Algoritme** (M1)
Een precieze reeks stappen om een probleem op te lossen, ook voor lege of rare waarden. Je kan het eerst in gewone taal of pseudocode opschrijven.

**Anaconda** (M1)
Een Python-distributie met de pakketbeheerder conda. In deze opleiding werk je met Anaconda en de gedeelde omgeving `syntra-ds`.

**Anonimiseren** (M2)
Namen en herleidbare info vervangen vóór je data of tekst deelt of aan een AI-tool geeft. Het is meer dan de naam weghalen: alles waarmee je iemand (of een bedrijf) kan herkennen, moet weg.

**API** (M1, M4)
Een manier waarop programma's met elkaar praten: je vraagt data op via een webadres met parameters. Let op kosten per oproep, en zet sleutels nooit in je code.

**ARINC-scan** (M2)
De boarding-pass-scan aan de ingang van de screening; dat is de data van de luchthaven-case.

**Auth (authenticatie)** (M4)
Bewijzen wie je bent bij een API, meestal met een sleutel of token.

**Baseline** (M2)
Wat er vandaag gebeurt, met de mensen erbij die bijsturen. Een nieuw voorstel moet minstens de huidige werking én een simpele regel verslaan.

**Beïnvloedbare oorzaak** (M2)
De oorzaak in je probleemboom waar je echt iets aan kan veranderen. Die omcirkel je en werk je verder uit.

**Beslisladder / filtervraag** (M2)
Drie vragen in volgorde: kan je het oplossen zonder data (proces, afspraak, communicatie)? Volstaat een simpele regel of een vast dashboard? Is er een complex, veranderend patroon? Pas bij die laatste kies je een methode.

**Beslissingslogboek** (alle modules)
Je notities van welke AI-voorstellen je verwierp of aanpaste, en waarom. Het terugkerende instrument van elk project en de basis voor elk no-AI gesprek.

**Bibliotheek** (M2)
Map met alle bronnen over een proces, waar Claude een index van maakt.

**Binair zoeken** (M1)
Zoeken door telkens de helft weg te gooien, zoals bij het raadspel "vroeger of later?". In een gesorteerde lijst van 5 268 elementen vind je zo iets in 13 stappen.

**Branch** (M1)
Een aparte ontwikkellijn in git, zodat je een wijziging kan maken zonder de hoofdversie aan te raken. Later voeg je ze samen (merge).

**Bronneninventaris** (M2)
Tabel met per bron: systeem, eigenaar, granulariteit, frequentie en persoonsgegevens.

**Business Understanding** (M2)
De eerste fase van CRISP-DM: begrijpen welk probleem je oplost, voor wie, en wanneer het project geslaagd is. De fase die het vaakst wordt overgeslagen.

**Businesscase** (M2)
Een onderbouwd voorstel: welk probleem, voor wie, wat het waard is, wat het kost, welke risico's en aannames. In module 2 schrijf je er een over je eigen werkcontext.

**Caching** (M1)
Een resultaat bewaren zodat de computer het niet elke keer opnieuw moet berekenen. In Streamlit doe je dat met `@st.cache_data`, zodat je app snel blijft.

**Capaciteitsdriehoek** (M2)
Capaciteit, eenvoud en levering: je kan er maar twee tegelijk hebben. Voorbeeld uit de brouwerij: weinig tanks + eenvoudige planning → je mist leveringen.

**Claude Code** (M1)
De AI coding agent die je in deze opleiding gebruikt, in de terminal of in VS Code. Start hem pas nadat je `conda activate syntra-ds` deed.

**CLAUDE.md** (M1)
Een bestand in je projectmap met afspraken die Claude Code bij elke sessie opnieuw leest. Zo geef je een repo "geheugen en spelregels".

**COALESCE** (M2)
SQL-functie die NULL vervangt door een waarde.

**Commit** (M1)
Een momentopname van je bestanden in git, met een korte beschrijving. Commits zijn checkpoints waar jij of een agent naar kan teruggaan.

**Computationeel denken** (M1)
Een probleem zo opsplitsen en beschrijven dat een computer (of een AI) het kan uitvoeren. De vier pijlers: decompositie, patroonherkenning, abstractie en algoritme.

**conda** (M1)
De pakketbeheerder van Anaconda. Je maakt er environments mee, activeert ze en installeert pakketten.

**Conda environment** (M1)
Een aparte map met een eigen Python en eigen pakketten, zodat projecten elkaar niet storen. De cursus-environment heet `syntra-ds`: eerst activeren, dan pas coderen.

**Correlatie ≠ causaliteit** (M3)
Twee dingen die samen bewegen, veroorzaken elkaar niet noodzakelijk. Vaak verklaart een derde factor beide.

**COUNT vs. COUNT DISTINCT** (M2, SQL)
`COUNT` telt rijen, `COUNT DISTINCT` telt verschillende waarden. Tien bestellingen van één klant zijn tien rijen, maar één klant.

**CRISP-DM** (alle modules)
Een stappenplan voor data-projecten in zes fases: Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment. Het is de kaart van de opleiding: M2 = fase 1, M3 = fase 2, M4 = fase 3.

**CRM** (M2)
Een systeem om klantgegevens en contacten bij te houden. Veel volume en veel persoonsgegevens.

**Custom command** (M1)
Een zelfgemaakt slash command in Claude Code: een vaste prompt die je met een korte naam oproept.

**Cycle time** (M2)
De tijd tussen twee scans van dezelfde verpakking, inclusief de onzichtbare wachttijd in stock.

**Dashboard** (M1, M3)
Een overzicht van de belangrijkste cijfers en grafieken voor iemand die er een beslissing mee neemt. Een dashboard dat niemand opent, is een klassiek faalpatroon.

**Data contract** (M4)
Een afspraak tussen wie data levert en wie ze gebruikt: welke kolommen, welke types en welke waarden toegelaten zijn.

**Data storytelling** (M3)
Een analyse vertellen als verhaal in vier stappen: situatie → complicatie → vraag → antwoord.

**Databron** (M2)
Een systeem met zijn eigen logica (wie voedt het, hoe vaak, met welk doel), niet zomaar een tabel. Voorbeelden: PLC/SCADA, MES, ERP, Excel-export, webshop/CRM, open data.

**Datakwaliteit** (M4)
Hoe bruikbaar data is voor je doel. In module 4 beoordeel je ze volgens zes dimensies en bouw je een validatielaag.

**Datatype** (M3)
Hoe de computer een waarde opslaat: tekst, geheel getal, kommagetal, datum, ja/nee. Een datum die als tekst is opgeslagen, sorteert verkeerd.

**Decompositie** (M1)
Een grote vraag opsplitsen in kleinere deelvragen, tot elk blad één bewerking op de data is. Zo wordt een vage vraag bouwbaar.

**Deployen** (M1)
Een app online zetten zodat anderen ze kunnen gebruiken, bv. via Streamlit Community Cloud.

**Doorvragen** (M2)
In een interview niet meteen naar de volgende vraag springen, maar dieper ingaan op een antwoord ("hoe lang duurt dat precies?"). Samen met stilte laten vallen en samenvatten.

**Duplicaten** (M4)
Dezelfde waarneming die meer dan één keer in je data staat. Ze vertekenen tellingen en sommen.

**EDA (exploratory data analysis)** (M3)
Data verkennen vóór je conclusies trekt: vorm, ontbrekende waarden, verdelingen, uitschieters, verbanden. Met een vast recept, zodat je niets vergeet.

**Eigenaarschap** (M2)
Wie beheert een databron, en wie mag toegang geven? Dat de data bestaat, betekent niet dat je ze mag gebruiken. De eigenaar is zelden IT.

**environment.yml** (M1)
Het bestand dat beschrijft welke pakketten in een conda-environment horen. De cursus heeft er één voor `syntra-ds`; die hoort niet in je app-repo.

**ERP** (M2)
Het bedrijfsbrede systeem voor bestellingen, voorraad, productie en rapportering (bv. SAP). Data is er vaak al geaggregeerd, bv. per maand.

**ETL** (M2)
Job die de analytische database vult uit het operationele systeem.

**Excel-export** (M2)
Excel is een uitvoerformaat, geen bron. Bij een volgende export kunnen kolomnaam, scheidingsteken of decimaalteken veranderen.

**Explain-back** (M2)
Je legt in eigen woorden uit waarom het resultaat klopt.

**Extrapoleren** (M2)
Voorspellen buiten het bereik van de trainingsdata. Machine learning doet dat slecht, een fysisch model wel.

**Fan-out** (M2, SQL)
Na een join heb je meer rijen dan verwacht, omdat één rij aan meerdere rijen gekoppeld werd. Sommen en tellingen worden dan te groot.

**Feedback-lus** (M2)
Een oorzaak die zichzelf versterkt, een vicieuze cirkel. Voorbeeld: meer voorraad → langere gemeten doorlooptijd → nog meer besteld.

**Fix-agent** (M1)
Een gespecialiseerde agent (een bestand in `.claude/agents/`) die je laat helpen bij het debuggen volgens vaste regels.

**Frequentie** (M2)
Hoe vaak er nieuwe data bijkomt en hoe snel je eraan kan. Niet hetzelfde als granulariteit: fijne data kan traag beschikbaar zijn.

**Function calling / tools** (M1)
De manier waarop een agent acties uitvoert: een tool oproepen met een vast schema (bestand lezen, commando draaien). Geen tool = geen actie, hoe goed de prompt ook is.

**Fuzzy matching** (M4)
Waarden koppelen die bijna, maar niet exact gelijk zijn: tikfouten, andere schrijfwijzen.

**Fysisch model** (M2)
Een model dat een proces beschrijft met gekende natuurwetten, bv. hoe snel gist suiker omzet bij een bepaalde temperatuur. Werkt met weinig data en kan ook buiten de gemeten omstandigheden rekenen.

**GDPR-reflex** (M2)
Herkennen wanneer een bron persoonsgegevens bevat, ook als de tabel technisch lijkt. De volledige GDPR-module komt in jaar 2.

**Git** (M1)
Een systeem voor versiebeheer: het houdt elke versie van je bestanden bij. Basiscommando's: `init`, `add`, `commit`, `push`, `pull`.

**git diff** (M1)
Toont regel per regel wat de AI veranderde.

**GitHub** (M1)
Een website waar je git-repo's online bewaart en deelt. Streamlit Community Cloud haalt je app daar op.

**Goodhart, wet van** (M2)
Zodra een cijfer een doel wordt, meet het niet meer goed. Daarom geef je elke KPI een tegengewicht.

**Granulariteit** (M1, M2)
Hoe fijn één rij in je data is: per meting, per lot, per dag, per maand. Hoe granulairder, hoe meer je zelf kan uitrekenen, en hoe meer werk.

**Groepsdossier** (M2)
Gesprekslog, stakeholders, voorstel en logboek van je groep, bijgehouden in git.

**Hooks** (M1)
In Claude Code: commando's die automatisch draaien op vaste momenten in een sessie.

**Idempotentie** (M4)
Een stap twee keer uitvoeren geeft hetzelfde resultaat als één keer. Bv. een pipeline die bij opnieuw draaien geen dubbele rijen toevoegt.

**Imputeren** (M4)
Een ontbrekende waarde invullen met een schatting. Vraag eerst waarom ze ontbreekt; imputeren is een aanname.

**Integratie** (M2)
Een tool rechtstreeks koppelen aan een bedrijfssysteem zoals een ERP, in plaats van met uploads te werken. Duur in IT-capaciteit, beveiliging en onderhoud; pas verantwoord met genoeg gebruikers.

**Interviewtrechter** (M2)
De opbouw van een goed interview: intro → hoe ziet je week eruit → de laatste keer dat het misliep → wat het kostte → "wie moet ik nog spreken?".

**Join** (M2, SQL)
Twee tabellen koppelen via een gemeenschappelijke kolom, bv. bestellingen aan klanten.

**JSON** (M4)
Een tekstformaat voor gestructureerde data, veel gebruikt door API's.

**Kampioen** (M2)
Een gebruiker die meebouwt en later de tool beheert, ontstaan uit een persoonlijke band.

**Knapsack** (M2)
Een OR-probleem met beslissing, doel en beperking, zoals zendingen in een wagen van 24 ton laden.

**KPI (key performance indicator)** (M2)
Een getal waarop iemand een beslissing neemt, met een doel. De test: wie verandert wat als dit getal morgen slechter is? Kies KPI's op drie lagen: model, operationeel, business.

**Leidende / hypothetische / gesloten vraag** (M2)
Drie soorten slechte interviewvragen. Leidend: bevat een aanname. Hypothetisch: "zou je…?". Gesloten: enkel ja of nee.

**LLM-agent** (M2)
Een systeem waarin een taalmodel vrije tekst (PDF's, mails, notities) interpreteert en zelf de volgende stap of tool kiest. Laat het bronnen vermelden, zodat een mens kan nalezen.

**Logging** (M4)
Bijhouden wat een programma of pipeline deed, wanneer, en wat er misliep.

**Machine learning (ML)** (M2)
Een model dat een patroon leert uit veel historische voorbeelden en het herkent in nieuwe gevallen. Het voorspelt enkel betrouwbaar binnen wat het al gezien heeft.

**Marketplace / plugin** (M1)
De bron (`syntra`) waaruit je de plugin `timtim` installeert met `claude plugin marketplace add`.

**MCP (Model Context Protocol)** (M1)
Een standaard om een agent te koppelen aan externe diensten en data, zoals je mailbox of een kaartendienst. Een MCP-server geeft de agent extra tools.

**Mediaan** (M2, M3)
De middelste waarde als je alles sorteert. Minder gevoelig voor uitschieters dan het gemiddelde.

**Meetniveau** (M3)
Wat een waarde betekent: nominaal (categorieën zonder volgorde), ordinaal (met volgorde) of interval/ratio (getallen om mee te rekenen). Het bepaalt wat je mag berekenen en welke grafiek past.

**Mendelow-raster** (M2)
Een 2 × 2-raster met invloed op het project (niet meer "macht") en belang bij het resultaat. De vier strategieën: nauw betrekken, tevreden houden, informeren, opvolgen.

**Merge conflict** (M1)
Git kan twee wijzigingen niet automatisch samenvoegen, omdat ze dezelfde regel aanpassen. Jij (of de agent, met jouw goedkeuring) kiest welke versie blijft.

**MES (manufacturing execution system)** (M2)
Het systeem dat de productie volgt per gebeurtenis, bv. één rij per lot met begin, einde en tank.

**Metriek** (M2)
Alles wat je kan meten. Pas als iemand erop beslist, met een doel, wordt het een KPI.

**Missing values** (M1, M4)
Ontbrekende waarden. Een lege waarde is niet hetzelfde als 0: wie ze met 0 opvult, vertekent gemiddelden.

**Monte-Carlo-simulatie** (M2)
Een simulatie die een scenario heel vaak doorrekent met willekeurige variatie, om te zien wat er gemiddeld en in slechte gevallen gebeurt.

**Multi-agent / squads** (M1)
Meerdere agents met elk een vaste rol, bv. een plan-agent, code-agents en een review-agent. Nuttig bij complexe software; bij analyses is een korte lus met één agent en een mens die goedkeurt meestal beter.

**NiceGUI** (M1)
Event-gedreven Python-UI-pakket zonder rerun, een alternatief voor Streamlit.

**No-AI gesprek** (alle modules)
Het evaluatiemoment aan het einde van elke module: zonder AI-hulp uitleggen en verdedigen wat je gebouwd hebt en waarom.

**Noemerprobleem** (M1)
Een aantal zegt weinig zonder "ten opzichte van wat?". Minder crashes betekent niet veiliger als je niet weet hoeveel vluchten er waren.

**NULL** (M2, SQL)
De SQL-term voor een ontbrekende waarde. NULL is geen 0 en telt in veel berekeningen niet mee.

**Offering pattern** (M2)
In de luchthaven-case: het model dat voorspelt welk deel van de passagiers van een vlucht in elk blok van 10 minuten vóór vertrek aan de screening komt, per segment × gate-zone × vertrekuur, in een oude en een nieuwe versie.

**Open data** (M2)
Publiek beschikbare datasets. Vaak geen eigenaar die je kan bellen en geen vast update-ritme, wel een bron die je moet vermelden.

**Operationaliseren** (M4)
Een analyse of model zo inrichten dat het elke dag betrouwbaar draait, niet enkel één keer op je laptop.

**Operations research (OR)** (M2)
Rekenen naar de beste keuze gegeven een doel en beperkingen, bv. de optimale bestelhoeveelheid. OR voorspelt niet, het optimaliseert.

**Paginering** (M4)
Een API geeft grote resultaten in stukken (pagina's) die je een voor een ophaalt.

**pandas** (M1, M3)
De Python-bibliotheek om met tabellen (DataFrames) te werken: inlezen, filteren, groeperen, samenvatten.

**Parquet** (M1, M4)
Een compact en snel bestandsformaat voor tabellen, dat ook de datatypes bewaart. Dezelfde data is als Parquet veel kleiner en sneller in te lezen dan als CSV.

**Patroonherkenning** (M1)
Gelijkenissen zien en in categorieën indelen, bv. crash-oorzaken uit vrije tekst. De categorieën zijn een keuze die je vastlegt.

**Permissiemodus (Shift+Tab)** (M1)
Live schakelaar voor hoeveel vrijheid de agent heeft: Manual, Accept edits, Plan of Auto.

**Permissions** (M1)
In Claude Code: wat de agent zelfstandig mag doen en waarvoor hij toestemming moet vragen.

**Pipeline** (M1, M4)
Een vaste reeks stappen die data van de ruwe bron tot het eindresultaat brengt, waarbij elke stap te controleren is.

**Pitch** (M2)
Een korte, overtuigende presentatie van je voorstel, bv. voor een (fictief) directiecomité.

**PLC / SCADA** (M2, M4)
De computers die machines sturen en meten. Ze leveren veel technische meetpunten ("tags"), vaak om de paar minuten een meting.

**Poortwachter** (M2)
IT of data-eigenaar die beslist of het kan draaien en wie het onderhoudt.

**ppm** (M2)
Deeltjes per miljoen: een eenheid voor kleine concentraties, bv. zuurstof in gas.

**Pre-alignment** (M2)
Elke deelnemer vooraf apart spreken, zodat niemand in de gezamenlijke meeting verrast wordt.

**Primary key / foreign key** (M2)
Het nummer van een rij, en een verwijzing naar dat nummer in een andere tabel.

**Probleemboom** (M2)
Een tekening met het kernprobleem als stam, de oorzaken als wortels (in lagen) en de gevolgen als kruin. Er staan geen oplossingen in.

**Probleemdefinitie-fout** (M2)
De meest voorkomende reden waarom data-projecten mislukken: niet het model, maar een verkeerd of vaag probleem.

**Projectfiche** (M2)
Het template `projectfiche.md`: probleem, KPI's, baseline, waarde in euro's, scope en aannamelog. De basis voor je businesscase en pitch.

**Prompt** (M1)
De opdracht die je aan een AI geeft. Een goede prompt is een specificatie: zo precies dat de AI weinig moet gokken.

**Pseudocode** (M1)
De stappen van een algoritme in gewone taal, in de vorm van code maar zonder echte programmeertaal.

**Pull request (PR)** (M1)
Een voorstel om de wijzigingen van een branch samen te voegen met de hoofdversie, zodat iemand ze eerst kan nakijken.

**pytest** (M1)
Een Python-tool om automatische tests te draaien. Groene tests zijn geen bewijs dat alles klopt: vraag altijd "wat test dit niet?".

**Rate limit** (M4)
Een grens aan het aantal API-oproepen per tijdseenheid.

**Repo (repository)** (M1)
Een projectmap onder git-versiebeheer, lokaal en/of op GitHub.

**Reproduceerbaarheid** (M4)
Met dezelfde input krijgt iemand anders (of jij later) hetzelfde resultaat.

**requirements.txt** (M1)
Een lijst van de pakketten die één app nodig heeft. Streamlit Community Cloud gebruikt ze om je app online te installeren.

**Rerun (Streamlit)** (M1)
Bij elke klik voert Streamlit je script opnieuw van boven naar onder uit. Wat moet blijven bestaan, bewaar je bewust.

**REST** (M4)
Een veelgebruikte stijl van web-API's: je vraagt gegevens op via webadressen.

**Rubric** (M1)
Beoordelingsblad met 5 criteria, elk gescoord van 0 tot 4.

**Scheduling** (M4)
Een script of pipeline automatisch laten draaien op vaste momenten.

**Scope** (M2)
Wat je wél en vooral wat je níet doet in een project, en waar het systeem stopt en een mens overneemt.

**Scraping** (M4)
Data automatisch van webpagina's halen. Vraag altijd eerst of het mag.

**Second brain** (M2)
Markdown-bestanden over mensen en projecten die je aan Claude meegeeft.

**Secrets** (M1, M4)
Sleutels en wachtwoorden. Nooit in je code of op GitHub; in Streamlit bv. in `.streamlit/secrets.toml`.

**Simpson's paradox** (M3)
Een verband in de totale groep kan verdwijnen of omkeren als je de subgroepen apart bekijkt.

**Simulatie** (M2)
Een vereenvoudigd model van een systeem waarmee je "wat als?"-scenario's afspeelt. Valideer eerst tegen wat er echt gebeurde, simuleer pas dan het alternatief.

**Skill** (M1)
Een benoembaar, herbruikbaar instructiepakket dat een agent zelf oproept wanneer het past, bv. een vast rapport op een dataset.

**Slash command** (M1)
Een commando in Claude Code dat met `/` begint, bv. `/clear` (gesprek wissen), `/init` of `/help`.

**Spec (specificatie)** (M1)
Een precieze beschrijving van wat je wil laten bouwen: lay-out, elementen, data, filters, stappen en controle. Hoe preciezer, hoe minder de AI zelf invult.

**SQL** (M2)
De taal waarmee je vragen stelt aan een database.

**Stacktrace** (M1)
Het foutbericht van Python met de reeks functie-oproepen die tot de fout leidde. De laatste regels vertellen meestal welk soort fout het is en waar.

**Stakeholder** (M2)
Iedereen die beslist, gebruikt, betaalt of iets verliest als het project lukt. Vijf rollen: sponsor, gebruiker, expert, bouwer, concurrent/blokkeerder.

**stakeholders.md** (M2)
Een bestand in je projectmap met je stakeholderkaart. Je kan het aan Claude meegeven als context voor een volgende interviewgids of mail.

**SteerCo** (M2)
Vast overleg van beslissers dat het project bijstuurt.

**Step7** (M2, M4)
De Siemens-software waarmee PLC's geprogrammeerd worden, bv. in de brouwerij-case.

**Sterschema** (M2)
Eén feit-tabel omringd door dimensietabellen.

**Streamlit** (M1)
Een Python-bibliotheek om snel een web-app of dashboard te bouwen. Streamlit Community Cloud zet zo'n app online vanuit een GitHub-repo.

**Survivorship bias** (M3)
Enkel kijken naar wat "overleefd" heeft, en daardoor verkeerde conclusies trekken.

**Symptoom vs. oorzaak** (M2)
Een symptoom is wat je ziet (lange wachtrijen), een oorzaak is waarom het gebeurt. Wie het symptoom bestrijdt, lost het probleem zelden op.

**syntra-ds** (M1)
De gedeelde conda-environment van de cursus. Vaste volgorde: terminal openen → `conda activate syntra-ds` → pas dan coderen of `claude` starten.

**Tegengewicht-KPI** (M2)
Een tweede KPI die bewaakt wat niet slechter mag worden als je op de eerste stuurt.

**Terminal** (M1)
Het venster waarin je commando's typt. Op Windows gebruik je PowerShell, bv. in VS Code.

**Terugverdientijd** (M2)
Na hoeveel jaar een investering terugverdiend is: kost gedeeld door waarde per jaar.

**Test** (M1)
Code die automatisch nagaat of een stap doet wat hij moet doen. Een juist getal bewijst niet dat je methode juist is.

**Ticket** (M2)
Eén gesprek van 4 minuten met één persoon, één per groep per ronde (klantproject).

**Tidy data** (M3)
Een nette tabelvorm: elke kolom één variabele, elke rij één waarneming, elke cel één waarde.

**Tijdreeks** (M4)
Metingen die in de tijd geordend zijn, bv. PLC-data per 10 minuten.

**TimTim** (M1)
Studiecoach-plugin voor Claude Code die uitlegt wat hij doet en de opleiding kent.

**Transcript** (M2)
De uitgeschreven tekst van een gesprek. Controleer elk citaat dat een AI eruit haalt.

**Validatielaag** (M4)
Code die binnenkomende data controleert tegen afspraken en de pipeline stillegt bij slechte data.

**Virtual environment (venv)** (M1)
De standaardmanier van Python om een aparte omgeving per project te maken. In software-ontwikkeling gebruikelijk; in deze cursus werk je met een gedeelde conda-environment.

**Voorstel** (M2)
Een keuze (analyse, demo, workflow of automatisatieplan) op één pagina.

**VS Code** (M1)
De code-editor van de opleiding, met ingebouwde terminal.

**Waardeboom** (M2)
Waarde per jaar = verbetering × volume × prijs per eenheid, verder opgesplitst tot elk blad een getal is dat je kan checken. Reken met drie scenario's.

**winget** (M1)
De pakketbeheerder van Windows, waarmee je onder meer git installeert.

**Zes soorten mensen** (M2)
Sponsor, budgethouder, bouwer, bedreigde planners, kampioen en poortwachter: wie er rond een project staat.
