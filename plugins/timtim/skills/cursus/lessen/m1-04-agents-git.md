# M1 · Les 4 — Agents & git
> Van een lus die je stuurt tot een repo die het onthoudt: wat een agent is, hoe je een repo geheugen en spelregels geeft, wanneer een team van agents zinvol is, en waarom git je vangnet is.

## Waar gaat deze les over

Dezelfde dataset en dezelfde vraag als in de vorige les: *"Is vliegen de voorbije eeuw veiliger
geworden?"* Tot nu toe voerde de AI één spec in één stap uit. Nu zet de agent zelf de volgende stap,
en hou jij de teugels.

De avond in zeven blokken:
1. Wat is een agent, en welke tools en toelatingen krijgt die?
2. Een repo geheugen geven: markdown, `CLAUDE.md`, commands, hooks, permissions.
3. Skills: laat de AI vastleggen wat je net samen deed, herbruikbaar.
4. Een team van agents: rollen, eigen geheugen, een coördinator.
5. MCP: de agent verbinden met de buitenwereld (kaarten, mail).
6. Git: wat het is, waarom het bestaat, branches en statussen.
7. Praktijk: branches en een merge conflict, via de agent.

Je werkt verder in je crashes-project (de map met de CSV uit de vorige les). De toon: geen hype.
De nadruk ligt op controle en spelregels, niet op autonomie als doel.

## Kernbegrippen

**Agent**
Een AI die vier stappen herhaalt tot het doel bereikt is: **plan** (wat is de eerstvolgende kleine
stap?) → **actie** (één tool-call) → **observatie** (wat kwam er terug?) → **bijsturen** (terug naar
plan, met nieuwe info). Computationeel denken in een lus.

**Tools & function calling**
Elke actie van een agent is één aanroep van een tool, met een vast schema (tool, input, output).
Een agent kan enkel doen waar een tool voor bestaat. Omgekeerd: welke tools je een agent níet geeft,
bepaalt wat hij níet kan. Typische tools: bestand lezen/schrijven, terminal-commando, code doorzoeken
(grep/glob), web doorzoeken.

**Least privilege**
Minimale toelatingen per agent. Eén agent met alle toelatingen (alle data lezen én mails versturen) is
een datalek: één slimme of kwaadwillige zin in een mail of document kan de klantenlijst naar buiten
sturen. Splits lezen en versturen, en zet een mens op de grens.

**Slash commands**
Commando's die je in Claude Code typt met een `/` ervoor, bv. `/clear` (nieuw gesprek) of `/init`
(eerste `CLAUDE.md`). Typ `/` voor de volledige lijst. `/clear` wist het gesprek, niet wat in de repo staat.

**Markdown**
Platte tekst met net genoeg structuur: `#` = titel, `-` = opsomming, `**` = vet. Leesbaar voor mens én
model, weinig tokens, en elke wijziging is zichtbaar in git. `CLAUDE.md`, commands, skills en agents
zijn allemaal `.md`-bestanden.

**`CLAUDE.md`**
Projectafspraken die elke nieuwe sessie in die map automatisch worden ingelezen.

**`.claude/` en `.github/`**
Het geheugen van je repo. `.claude/` is voor Claude Code (`settings.json`, `commands/`, `skills/`,
`agents/`); `.github/` voor Copilot en GitHub zelf (`copilot-instructions.md`, `workflows/` voor
GitHub Actions). Wie de repo kloont, krijgt de spelregels mee. Hetzelfde kan ook persoonlijk
(`C:\Users\<jij>\.claude\`, op macOS/Linux `~/.claude/`) en op organisatieniveau (managed settings).

**Custom command**
Een vaste taak onder één `/woord`: `.claude/commands/<naam>.md`, de bestandsnaam wordt het commando.
Commands zijn intussen opgegaan in skills: die werken ook als `/commando`, en de agent kan ze zelf kiezen.

**Hook**
Een actie die *altijd* gebeurt, gekoppeld aan een moment (bv. vóór of na een tool-call), in
`.claude/settings.json`. Een hook-script dat stopt met exit code 2 blokkeert de actie.

**Permissions**
In `.claude/settings.json`: `allow` (zonder vragen), `ask` (altijd eerst vragen), `deny` (nooit).
`settings.json` deel je via git met je team; `settings.local.json` is enkel voor jou.

**Permissiemodi (Shift+Tab)**
De live tegenhanger van de permissions in `settings.json`: per moment, tijdens het gesprek, in plaats van
per project. Met Shift+Tab doorloop je de modi: *Manual* (default, vraagt telkens toestemming voor een
bestand wijzigen of commando uitvoeren) → *Accept edits* (bestandswijzigingen automatisch, risicovollere
commando's vraagt hij nog) → *Plan* (enkel lezen, zoeken en plannen, er verandert niets) → *Auto* /
*bypass permissions* (geen vragen meer; afhankelijk van je abonnement en organisatie-instellingen, enkel
verantwoord in een sandbox).

**Handige sneltoetsen**
Esc onderbreekt het antwoord · Esc Esc wist de invoer of springt terug naar een eerder checkpoint ·
Ctrl+B stuurt een lang commando naar de achtergrond · Alt+P wisselt van model · Alt+O zet fast mode
aan of uit.

**Skill**
Een benoembaar, herbruikbaar instructiepakket dat de agent zelf oproept wanneer het past. Een map
`.claude/skills/<naam>/SKILL.md` (+ eventueel scripts, sjablonen). Enkel de korte beschrijving zit altijd
in context; de rest leest de agent pas als het nodig is.

**Subagent / multi-agent**
Aparte agents met één rol, elk in een eigen, leeg contextvenster, die enkel hun resultaat teruggeven.
Bv. plan-agent (enkel lezen), analyse-agent (code schrijven en draaien), review-agent (enkel lezen en
oordelen). Een **coördinator** bewaart het overzicht en stuurt de anderen aan. Een **squad** = een vast
team met een vaste rolverdeling.

**MCP (Model Context Protocol)**
Eén standaard om agents met externe diensten te verbinden. Een MCP-server is een klein programma dat de
tools van een dienst aanbiedt. Eén keer installeren, daarna ziet de agent extra tools, met dezelfde
spelregels voor toelatingen.

**Git, branch, merge conflict**
Git bewaart elke versie van je project (commits = foto's van je map, met wie, wat en waarom). Een
**branch** is een zijspoor naast `main`. Een **merge** voegt een branch terug in main. Twee keer dezelfde
regel gewijzigd? Dan krijg je een **merge conflict** en kies jij.
*Voor wie al programmeert:* commits zijn checkpoints waar een agent (of jij) naar terug kan.

## Wat je in de les doet

1. Live illustratie: de agent lost een blad uit de decompositieboom ("hoeveel crashes per decennium,
   gecorrigeerd voor militaire vluchten?") zelfstandig op; daarna ontleed je het transcript per tool-call.
2. Agent-types met verschillende toelatingen, en het datalek-voorbeeld.
3. Hands-on in je crashes-project: `CLAUDE.md`, command, hook, permissions (en live met Shift+Tab, plus
   enkele sneltoetsen), skill, agents.
4. MCP (OpenStreetMap, Microsoft 365), daarna git: wat, waarom, drie zones, branching, undo-knop.
5. In duo's: branches en een merge conflict, via de agent.
6. Afsluiting: de checklist "een repo die een AI-agent kan vertrouwen" (zie hieronder).

## Opdrachten

### Opdracht: geef je crashes-project een `CLAUDE.md`
- **Wat:** laat Claude een `CLAUDE.md` maken met jullie afspraken uit de vorige les (ruwe CSV nooit
  wijzigen, militaire vluchten uitsluiten tenzij anders gevraagd, altijd melden hoeveel rijen je uitsloot).
- **Klaar als:** in een nieuwe sessie (`/clear`) past Claude de regel spontaan toe bij de vraag "crashes
  per decennium?", zonder dat je de regel herhaalt.
- **Hint 1:** `/init` maakt een eerste versie op basis van je code; je kan ook de prompt van de slide gebruiken.
- **Hint 2:** hou het kort (max. 30 regels). Enkel afspraken die elke sessie moeten gelden.
- **Hint 3:** test echt in een nieuwe sessie. In dezelfde sessie "weet" Claude het nog uit het gesprek.
- **Veelgemaakte fouten:** testen zonder `/clear`; een `CLAUDE.md` vol algemene tekst in plaats van concrete regels.

### Opdracht: command, hook en permissions
- **Wat:** maak een custom command `/decennium`, een PreToolUse-hook die de ruwe CSV beschermt, en
  permissions (allow/ask/deny).
- **Klaar als:** `/decennium Aeroflot` geeft een tabel; een poging om de CSV aan te passen wordt
  geblokkeerd; `git push` vraagt eerst toestemming.
- **Hint 1:** een command is gewoon een `.md`-bestand in `.claude/commands/`; `$ARGUMENTS` is wat je na
  het commando typt.
- **Hint 2:** een hook blokkeert met exit code 2 en legt uit via stderr. Test het door Claude te vragen de CSV aan te passen.
- **Hint 3:** bekijk en wijzig alle toelatingen met `/permissions`. Live, tijdens het gesprek, wissel je
  van permissiemodus met Shift+Tab (Manual → Accept edits → Plan → Auto/bypass).
- **Veelgemaakte fouten:** vergeten te testen of de hook echt blokkeert; `settings.local.json` en
  `settings.json` door elkaar halen.

### Opdracht: maak een skill van wat je net deed
- **Wat:** na een analyse in je sessie: laat Claude er een skill van maken (stappen die werkten +
  valkuilen en jouw correcties).
- **Klaar als:** in een nieuwe sessie pakt Claude de skill er zelf bij bij een gelijkaardige vraag.
- **Hint 1:** de description beslist wanneer de skill gebruikt wordt. Schrijf ze zo dat je ze later herkent.
- **Hint 2:** laat Claude eerst het voorstel tonen voor het iets wegschrijft.
- **Hint 3:** vergelijk met het voorbeeld `crashes-per-periode`: stappen, en een sectie "Valkuilen (uit onze sessie)".
- **Veelgemaakte fouten:** een skill maken voor iets wat je maar één keer doet; valkuilen weglaten.

### Opdracht: drie agents en een coördinator
- **Wat:** maak een planner, een analist en een reviewer in `.claude/agents/`, elk met enkel de tools die
  ze nodig hebben; optioneel een eigen geheugen en een coördinator.
- **Klaar als:** de planner splitst "is vliegen veiliger geworden?" op, de analist beantwoordt één tak,
  en de reviewer controleert (valt het noemerprobleem op?).
- **Hint 1:** begin met één agent; voeg er pas een toe als het nodig is.
- **Hint 2:** bekijk en pas aan met `/agents`. Laat de coördinator stoppen na het plan: jij keurt goed.
- **Hint 3:** commit vóór je een team loslaat: git is je vangnet.
- **Veelgemaakte fouten:** de planner schrijfrechten geven; een team gebruiken voor een taak van 5 minuten;
  enkel het eindresultaat lezen en geen steekproef van de tussenstappen.

### Opdracht (optioneel): MCP-servers
- **Wat:** installeer de OpenStreetMap-MCP en zet de 50 dodelijkste crashes op een kaart; of installeer
  de Microsoft 365-MCP en laat een concept-mail maken (niet versturen).
- **Klaar als:** `/mcp` toont de server; `data/clean/locaties.csv` en `kaart.html` bestaan (OSM), of er staat
  een concept in Outlook (M365).
- **Hint 1:** klein beginnen: 50 rijen, niet 5 268. Elke opzoeking is een tool-call en publieke servers hebben limieten.
- **Hint 2:** op Windows start je `npx` via `cmd /c`. Node.js nodig? `winget install OpenJS.NodeJS.LTS`.
- **Hint 3:** voor mail: variant A (enkel lezen) of variant B (concepten) + `deny` op versturen.
- **Veelgemaakte fouten:** lezen én versturen in één agent (het datalek-scenario).

### Opdracht: laat de agent het git-werk doen (duo's)
- **Wat:** in duo's, een nieuwe, eigen repo, **geen handmatige git-commando's**: jullie geven enkel instructies.
  1. Maak samen een nieuwe repo aan: laat de agent `init`/`add`/`commit` uitvoeren.
  2. Elk lid laat de agent op een eigen branch dezelfde regel wijzigen.
  3. Merge de twee branches: laat de agent het conflict oplossen, en leg uit welke versie jullie kozen.
  4. Laat de agent bewust iets fout doen, en laat hem zelf teruggaan naar een vorige commit.
- **Klaar als:** jullie een merge conflict opgelost hebben, kunnen uitleggen welke versie jullie kozen en
  waarom (in het beslissingslogboek), en de agent terugging naar een vorige commit.
- **Hint 1:** vraag de agent na elke stap `git status` te tonen: in welke zone zit elk bestand?
- **Hint 2:** een conflict ontstaat enkel als beide branches *dezelfde regel* anders wijzigen.
- **Hint 3:** "ga terug naar de vorige commit" werkt enkel als er een commit is van de werkende versie.
  Commit dus vóór je de agent iets riskants laat doen.
- **Veelgemaakte fouten:** zelf git-commando's typen; het conflict laten oplossen zonder te kunnen uitleggen welke versie bleef.

## Commando's en prompts uit de les

**Meest gebruikte slash commands**
Sessie & context: `/clear` · `/compact` · `/context` · `/resume` · `/rewind`
Project & spelregels: `/init` · `/memory` · `/permissions` · `/hooks` · `/agents`
Instellingen & hulp: `/help` · `/model` · `/mcp` · `/config` · `/exit`

**`CLAUDE.md` maken**
```text
Maak een CLAUDE.md in de root van dit project. Bekijk eerst de CSV en de bestaande bestanden. Leg vast: (1) de ruwe CSV wordt nooit gewijzigd, opgekuiste data gaat naar data/clean/; (2) rijen met Operator die begint met "Military" worden uitgesloten tenzij ik anders vraag; (3) vermeld altijd hoeveel rijen je uitsloot en waarom; (4) Python + pandas, herbruikbare functies in src/. Houd het kort: max. 30 regels.
```

**Custom command**
```text
Maak een custom slash command in .claude/commands/decennium.md. Het moet per decennium het aantal crashes en doden tonen als tabel, de afspraken uit CLAUDE.md volgen, en een optioneel filter (land of operator) aannemen via $ARGUMENTS. Voeg een description en argument-hint toe in de frontmatter. Sluit af met twee zinnen interpretatie en het aantal uitgesloten rijen.
```
Gebruik: `/decennium Aeroflot`

**Hook**
```text
Maak een PreToolUse-hook in .claude/settings.json voor Edit en Write. Die roept een Python-script .claude/hooks/bescherm_csv.py aan dat de tool-input (JSON via stdin) leest en de actie blokkeert (exit code 2, met uitleg op stderr) als het doelbestand airplane_Crashes_with_index.csv is. Test daarna of het werkt door te proberen de CSV aan te passen.
```

**Permissions**
```text
Stel permissions in via .claude/settings.json: python-scripts en git status/diff mogen zonder vragen; git push moet je altijd eerst vragen; het .env-bestand lezen en de ruwe CSV aanpassen zijn nooit toegestaan. Leg daarna kort uit wat elke regel doet.
```
Resultaat op de slide: `allow` voor `Bash(python *)`, `Bash(git status)`, `Bash(git diff *)`;
`ask` voor `Bash(git push *)`; `deny` voor `Read(./.env)` en `Edit(./airplane_Crashes_with_index.csv)`.

**Skill uit de sessie**
```text
Kijk terug naar wat we in deze sessie net samen gedaan hebben en maak er een herbruikbare skill van in .claude/skills/<korte-naam>/SKILL.md. Beschrijf: (1) in de description wanneer de skill gebruikt moet worden, zodat je hem later zelf herkent; (2) de stappen die werkten, in volgorde; (3) een sectie Valkuilen met wat onderweg misliep en hoe we het oplosten, inclusief mijn correcties. Zet vaste code (bv. een laadfunctie) in een apart bestand in dezelfde map. Toon mij eerst je voorstel voor je iets wegschrijft.
```

**Drie agents**
```text
Maak een subagent in .claude/agents/planner.md. Rol: splitst een onderzoeksvraag over de crashdata op in deelvragen en een stappenplan. Tools: enkel Read, Grep en Glob, dus geen Edit, Write of Bash. Hij schrijft zelf geen code.
```
```text
Maak een subagent in .claude/agents/analist.md. Rol: beantwoordt één deelvraag met pandas, volgens CLAUDE.md. Tools: Read, Write, Edit en Bash(python *). Geeft een tabel, de gebruikte code en het aantal uitgesloten rijen terug.
```
```text
Maak een subagent in .claude/agents/reviewer.md. Rol: controleert analyses kritisch op denkfouten (noemerprobleem, uitgesloten rijen, ontbrekende jaren). Tools: enkel Read en Grep. Geeft een lijst bevindingen, herschrijft niets.
```
Gebruiken:
```text
Gebruik de planner om "is vliegen veiliger geworden?" op te splitsen, laat daarna de analist tak 1 uitvoeren en de reviewer checken.
```

**Eigen geheugen per agent**
```text
Geef elke agent in .claude/agents/ een eigen geheugen: voeg memory: project toe aan de frontmatter en schrijf in de instructies dat de agent bij de start zijn MEMORY.md leest en na zijn taak kort noteert wat hij leerde (valkuilen in de data, afspraken, fouten die hij vond). Houd elk geheugen onder de 50 regels.
```

**Coördinator**
```text
Maak een coördinator-agent in .claude/agents/coordinator.md. Hij krijgt een brede onderzoeksvraag, laat de planner die opsplitsen, geeft elke deelvraag aan de analist, laat elk resultaat door de reviewer controleren en schrijft een eindrapport naar rapport.md. Hij houdt in zijn eigen geheugen de status per deelvraag bij. Hij schrijft zelf geen analysecode. Vraag mij om goedkeuring na het plan, vóór de analyses starten.
```
Starten als hoofd-agent:
```powershell
claude --agent coordinator
```

**OpenStreetMap-MCP**
uv installeren (levert `uvx`), Windows PowerShell:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
macOS/Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Server toevoegen (op elk systeem hetzelfde), daarna in een nieuw terminalvenster controleren met `/mcp`:
```powershell
claude mcp add osm -- uvx osm-mcp-server
```
```text
Gebruik de OpenStreetMap-MCP-server om de kolom Location van de 50 dodelijkste crashes om te zetten naar coördinaten (geocode_address). Bewaar het resultaat in data/clean/locaties.csv met kolommen Location, lat, lon. Vermeld welke locaties niet gevonden werden. Maak daarna een folium-kaart kaart.html met een marker per crash (popup: datum, operator, aantal doden).
```

**Microsoft 365-MCP** (Windows; kies één variant)
A · enkel mail lezen:
```powershell
claude mcp add ms365 -- cmd /c npx -y @softeria/ms-365-mcp-server --preset mail --read-only
```
B · mail lezen én concepten maken:
```powershell
claude mcp add ms365 -- cmd /c npx -y @softeria/ms-365-mcp-server --preset mail
```
macOS/Linux (zoals in de README): hetzelfde commando zonder `cmd /c`, bv.
```bash
claude mcp add ms365 -- npx -y @softeria/ms-365-mcp-server --preset mail
```
Voeg `--org-mode` toe voor een werk- of schoolaccount. Node.js (Windows): `winget install OpenJS.NodeJS.LTS`
(macOS/Linux: installer van nodejs.org). Aanmelden, daarna controleren met `/mcp`:
```powershell
npx -y @softeria/ms-365-mcp-server --login
```
Versturen blokkeren in `.claude/settings.json`:
```json
{
  "permissions": {
    "deny": [
      "mcp__ms365__send-mail",
      "mcp__ms365__send-draft-message"
    ]
  }
}
```
Wisselen van variant: `claude mcp remove ms365` en daarna de andere installeren.

**Git** (de agent voert ze uit, jij moet ze begrijpen): `git status` · `git add .` · `git commit -m "..."` ·
`git push` · `git pull` · `git switch -c kaart-feature` · `git merge kaart-feature`

## Echte cijfers uit de dataset

- Volledige crashdataset: 5 268 crashes, 1908–2009 (101 jaar), 14 kolommen, 105 479 doden.
- Voorbeeldskill op `airplane_Crashes_with_index.csv` (de volledige dataset, 5 268 rijen): 764 rijen
  met een Operator die begint met "Military" uitgesloten; 12 rijen zonder `Fatalities` (niet als 0
  tellen); 18 rijen zonder `Operator` (niet uitsluiten).
- Tokenverbruik (richtwaarden uit het Anthropic-artikel over hun multi-agent research system; hangt
  sterk af van de taak): gewone chat 1×, één agent ≈ 4×, multi-agent ≈ 15×.

## Extra uitleg

**Losse prompt vs. `CLAUDE.md`-regel vs. skill**
- *Losse prompt:* elke keer opnieuw uittypen, niets blijft hangen.
- *`CLAUDE.md`-regel:* geldt altijd, voor het hele project, maar is algemeen.
- *Skill:* benoembaar, herbruikbaar pakket; de agent roept het zelf op wanneer het past.

**Een regel vs. een slot**
Een regel in `CLAUDE.md` is een afspraak: de AI leest ze, maar kan ze nog negeren. Een permission of een
tool die een agent niet heeft, is een slot. Voor wat echt nooit mag (de ruwe CSV aanpassen, mails
versturen), gebruik je een slot.

**Wanneer veel autonomie, wanneer weinig?**
- *Analyses, nieuwe modellen, een PoC:* overal aannames (welke rijen, welke noemer, wat telt als
  "militair"). Een team agents werkt een verkeerde aanname netjes en overtuigend verder uit. Hou de lus
  kort: één agent, jij keurt elke stap goed.
- *Een app bouwen rond een klare PoC:* de analyses liggen vast; wat mist is software (front-end,
  back-end, tests). Met een vaste architectuur waar elke agent zich aan houdt, kan een squad grotendeels
  zelfstandig bouwen.
- Het kantelpunt: PoC klaar en architectuur vast.

**Git in drie zones**
Werkmap (untracked/modified) → `git add` → staging (staged) → `git commit` → lokale repo (committed)
→ `git push` → GitHub (gepusht). `git pull` haalt wijzigingen van anderen op. Je hoeft deze commando's
niet te typen (de agent doet het), maar je moet begrijpen wat hij doet.

**Git als undo-knop**
Commit 1 = werkende versie (checkpoint). Commit 2 = de agent probeert iets nieuws, op een branch.
Commit 3 = het gaat mis. "Ga terug naar de vorige commit": zonder git moet je dat manueel herstellen.

**Analogie**
`CLAUDE.md` is het huisreglement aan de muur. Permissions zijn de sleutels die je wel of niet geeft.
Git is het fotoalbum waarin je altijd kan terugbladeren.

**Checklist: een repo die een AI-agent kan vertrouwen** (afsluiting)
- `CLAUDE.md` met de belangrijkste afspraken.
- Permissions en hooks: wat de agent mag, moet vragen, en nooit mag.
- Elke agent enkel de toelatingen die hij nodig heeft; een mens tussen lezen en versturen.
- Git: committen vóór je een agent loslaat, branches zodra er meer schrijvers zijn.
- Weten wanneer één agent volstaat, en wanneer een team de tokens waard is.

**Verder leren over Claude Code**
- Programming with Mosh, *Claude Code Tutorial: Build Apps 10x Faster with AI* (YouTube, gratis)
  (https://www.youtube.com/watch?v=IuyVVtr1uhY)
- Maximilian Schwarzmüller (Academind), *Claude Code: The Practical Guide* (cursus, betalend)
  (https://pro.academind.com/p/claude-code-the-practical-guide)

**Meer lezen**
- HuggingFace Agents Course (https://huggingface.co/learn/agents-course/unit1/agent-steps-and-structure)
- Anthropic, Tool use (https://docs.claude.com/en/docs/build-with-claude/tool-use)
- Anthropic, How we built our multi-agent research system (https://www.anthropic.com/engineering/multi-agent-research-system)
- Model Context Protocol, Introduction (https://modelcontextprotocol.io/introduction)
- Atlassian, merge conflicts (https://www.atlassian.com/git/tutorials/using-branches/merge-conflicts)
- OpenStreetMap-MCP (https://github.com/jagan-shanmugam/open-streetmap-mcp)
- Microsoft 365-MCP (https://github.com/softeria/ms-365-mcp-server)

## Verdieping (optioneel, thuis)

- De uitgebreide git-slides in `git-extra-info/`: configuratie (`git config --global user.name ...`),
  klonen, `.gitignore`, `git diff`, `git log`, dingen ongedaan maken (`git restore`), remotes, tags,
  aliases, branching en merge conflicts. Gratis boek: https://git-scm.com/book/en/v2
- Een werkwijze met feature branches en pull requests: vanuit `main` eerst `git pull`, dan een feature
  branch (`git checkout -b <feature_branch>`), implementeren, een pull request op GitHub, code review,
  mergen, en de feature branch verwijderen als je hem niet meer nodig hebt.
- Bouw zelf een hook "na elke Edit: de tests draaien" of "melding als de agent klaar is".

## Veelgestelde vragen

**Wat is het verschil tussen een prompt en een agent?**
Een prompt wordt één keer uitgevoerd. Een agent herhaalt plan → actie → observatie → bijsturen tot het
doel bereikt is, of tot jij ingrijpt.

**Wist `/clear` ook mijn `CLAUDE.md`?**
Nee. `/clear` wist het gesprek, niet wat in de repo staat. Daarom leggen we afspraken vast in bestanden.

**Mijn nieuwe agent verschijnt niet.**
Bekijk `/agents`. Werd de map `.claude/agents/` net aangemaakt, herstart dan Claude Code.

**Waarom `cmd /c` voor `npx` op Windows?**
Dat is nodig om `npx` op Windows te starten. Op macOS/Linux (en in de README) laat je het weg.

**Is multi-agent altijd beter?**
Nee. Meer agents = meer tokens en minder zicht. Een fout vroeg in de keten wordt door elke volgende agent
netjes verder uitgewerkt. Begin met één agent.

**Waarom git als de agent toch alles kan?**
Juist daarom: een agent kan een verkeerde afslag nemen. Commits zijn checkpoints om naar terug te gaan, en
branches laten iets riskants proberen zonder `main` te breken.

**Hoe los ik een merge conflict op?**
In het bestand zie je beide versies naast elkaar. Je vervangt dat hele stuk door wat het moet worden.
Laat de agent een voorstel doen, maar jij beslist en noteert waarom.
