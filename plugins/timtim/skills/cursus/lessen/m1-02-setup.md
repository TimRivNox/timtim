# M1 · Les 2 — AI coding environment opzetten + git basics
> Van lege laptop tot een eigen app die online staat: VS Code, terminal, conda, Claude Code en git werkend, en je eigen Streamlit-app live via je eigen GitHub-repo.

## Waar gaat deze les over

In de eerste les stond je app online via een gedeelde aanpak. Nu doe je alles zelf, op je eigen laptop:

1. Setup: VS Code, terminal, conda, git en Claude Code werkend krijgen. De snelle weg: installeer enkel
   Claude Code en laat hem de rest doen met één setup-prompt.
2. Een GitHub-account aanmaken.
3. TimTim installeren, je studiecoach-plugin voor Claude Code.
4. Samen de Streamlit-app van de eerste les verder uitbouwen, met Claude Code als copiloot.
5. Git basics: add → commit → push naar GitHub.
6. Live gaan via Streamlit Community Cloud.

Je gaat naar huis met een werkende omgeving (VS Code, terminal, syntra-ds, Claude Code en TimTim), een
eigen GitHub-repo met een eerste commit-historiek, en een publieke, live Streamlit-app met je eigen URL.

## Kernbegrippen

**Vier bouwstenen, één workflow**
- **Editor** (VS Code): waar je code schrijft, leest en navigeert.
- **Terminal**: waar commando's echt worden uitgevoerd, "de motorkap". Jij typt een commando, de shell
  voert het uit en stuurt het resultaat terug. Alles wat een agent voor je doet, gebeurt hier ook.
- **Package-manager** (conda): beheert environments, elk met een eigen Python en eigen packages.
- **AI-agent** (Claude Code): plant, voert uit, en legt uit wat het deed.

**Virtual environment**
Een map met een eigen `python.exe` en een eigen map met packages (`Lib\site-packages\`). Zonder
environments heb je één Python en dus één versie van elk pakket: installeer je voor de ene app een
nieuwe versie, dan breekt de andere. *Activeren* zet die map vooraan in je PATH (de lijst mappen waar
de terminal programma's zoekt).
*Voor wie al programmeert:* dit is hetzelfde idee als `venv`, `uv` of Poetry, maar met benoemde,
gedeelde environments.

**Twee conventies**
- *Typisch voor software-ontwikkeling:* één environment per project (venv, uv: map `.venv` in de
  projectmap; Poetry: ook één per project, maar centraal in AppData). Eén groot project, jarenlang.
- *Typisch voor data:* gedeelde environments met een naam (conda, in
  `C:\Users\<jij>\anaconda3\envs\<naam>`). Veel kleine analyses; één environment is al snel 0,7 tot
  2,6 GB, en 30 kopieën van pandas wil je niet op je laptop.

**syntra-ds**
De ene gedeelde conda-environment van deze opleiding. Eén keer installeren, en elke app uit de
lessenreeks draait. Bevat o.a. Python 3.13, streamlit, pandas, numpy, pyarrow, openpyxl, requests, plotly, matplotlib,
altair, folium, geopandas, pyproj, pytest, ipykernel, python-dotenv en nodejs (voor MCP-servers die via
`npx` starten), plus via pip streamlit-folium. Kanaal: `defaults`. Het bestand staat in de
TimTim-repo (`setup/environment.yml`), zodat je het rechtstreeks via een raw-URL kan installeren.

**Git**
Versiebeheer: git onthoudt elke stap van je project. Werkmap → staging → repository → remote (GitHub).
Git zelf installeer je maar één keer (zie de commando's hieronder) en je stelt er je naam en
e-mailadres in, hetzelfde e-mailadres als je GitHub-account.

**TimTim**
De studiecoach-plugin voor Claude Code (marketplace `syntra`, plugin `timtim`, publieke repo
`github.com/TimRivNox/timtim`). TimTim werkt als Claude Code, maar zegt vooraf wat hij gaat doen en legt
achteraf uit wat er gebeurde, zet aannames op tafel, past zich aan je niveau aan, geeft korte prompttips,
kent de opleiding en waarschuwt als `syntra-ds` niet actief is. Commando's: `/timtim:profiel`,
`/timtim:leg-uit`, `/timtim:foutmelding`, `/timtim:prompt-check`, `/timtim:tips uit` of `aan`,
`/timtim:logboek`, `/timtim:oefen-gesprek`, `/timtim:setup-check`, `/timtim:cursus`, `/timtim:hulp`.
TimTim doet het werk, jij moet het kunnen uitleggen (no-AI gesprek).

**GitHub**
Een website die git-repo's online bewaart. Je vaste uitvalsbasis dit jaar, en de bron van je
Streamlit-app.

**requirements.txt**
De lijst pakketten die Streamlit Community Cloud installeert voor *jouw app*. Minimaal: enkel wat de
app importeert.

**Agent-loop (preview)**
Claude Code werkt in een lus: denken → actie → observeren → volgende stap. Jij geeft het doel, de agent
stelt voor, jij beslist. De volle diepgang komt in de les over agents.

## Wat je in de les doet

1. Waarom deze vier tools.
2. De snelle weg: enkel Claude Code installeren en de volledige setup-prompt plakken (± 45 minuten,
   vooral downloads; doe het thuis).
3. Wat een virtual environment is, en de twee conventies (per project of gedeeld).
4. De cursus-environment `syntra-ds` installeren (liefst thuis: ±2,6 GB).
5. PowerShell in VS Code eenmalig conda leren kennen.
6. De vaste volgorde leren: eerst activeren, dan pas coderen.
7. Git zelf installeren en jezelf instellen.
8. GitHub-account aanmaken.
9. Claude Code: eerste prompt (setup-check).
10. TimTim installeren, de commando's leren kennen en je profiel invullen.
11. In de code-editor: de app van de eerste les uitbreiden.
12. Git: de map onder versiebeheer zetten en pushen naar je eigen repo.
13. `requirements.txt` nakijken, repo koppelen aan Streamlit Community Cloud.

## Opdrachten

### Opdracht: installeer Claude Code en laat hem de setup doen (snelle weg)
- **Wat:** Claude Code installeren, aanmelden en de volledige setup-prompt plakken. Claude controleert je
  besturingssysteem, toont een plan en wacht op akkoord, en installeert dan git, VS Code (+ Python-extensie),
  Anaconda, `syntra-ds` en TimTim.
- **Klaar als:** Claude sluit af met een tabel (onderdeel, versie, in orde?) en zegt wat je zelf nog doet:
  Claude Code afsluiten, nieuwe terminal, `conda activate syntra-ds`, `claude`, `/timtim:profiel` en
  `/timtim:setup-check`.
- **Hint 1:** Claude Code vraagt een Claude-abonnement (Pro of hoger); het gratis plan volstaat niet.
- **Hint 2:** lees mee bij elke toestemmingsvraag voor je ja zegt: zo leer je wat elke stap doet.
- **Hint 3:** een net geïnstalleerd programma kent de terminal soms nog niet (PATH): gebruik het volledige
  pad of open een nieuwe terminal. Vraagt iets om beheerdersrechten, de conda-ToS of een klik van jou?
  Dan stopt Claude en vraagt het aan jou.
- **Veelgemaakte fouten:** installeren op de klaswifi (doe het thuis); zonder lezen op alles ja zeggen.

### Opdracht: installeer en activeer syntra-ds
- **Wat:** de gedeelde environment aanmaken en activeren, en PowerShell in VS Code conda laten kennen.
- **Klaar als:** `conda env list` toont `syntra-ds`, je prompt in VS Code begint met `(syntra-ds)`, en
  `python -c "import streamlit; print(streamlit.__version__)"` toont een versienummer.
- **Hint 1:** het `environment.yml`-bestand staat op de slide (knop "Kopieer bestand"). Bewaar het als
  `C:\Users\<jij>\syntra\environment.yml`.
- **Hint 2:** maak de environment aan vanuit de **Anaconda Prompt** (Start-menu), niet vanuit een
  gewone PowerShell, zolang conda daar nog niet werkt.
- **Hint 3:** zie je in VS Code geen `(base)`, maar wel "running scripts is disabled"? Dan moet je nog de
  execution policy aanpassen (stap 1 van "Eenmalig") en daarna `conda init powershell` doen. Sluit de
  terminal en open een nieuwe.
- **Veelgemaakte fouten:**
  - Installeren op de klaswifi (±2,6 GB): doe het thuis.
  - Conda-forge-pakketten binnenhalen: op Windows 11 met Smart App Control faalt dan zelfs
    `import pandas` met "An Application Control policy has blocked this file". De cursus gebruikt
    bewust het kanaal `defaults`.
  - Een nieuwe terminal openen en vergeten dat die opnieuw in `(base)` start.

### Opdracht: installeer git en TimTim
- **Wat:** git installeren en jezelf instellen (handmatig of via Claude Code), en daarna de TimTim-plugin
  installeren en je profiel invullen.
- **Klaar als:** `git --version` toont een versie, `claude plugin list` toont `timtim@syntra` als enabled,
  en `/timtim:profiel` is ingevuld (na `/exit` en opnieuw `claude`).
- **Hint 1:** na het installeren van git eerst een nieuwe terminal openen, dan pas `git config` doen.
- **Hint 2:** gebruik bij `git config` hetzelfde e-mailadres als je GitHub-account.
- **Hint 3:** `winget` niet herkend? Installeer App Installer via de Microsoft Store, of download git van
  git-scm.com/downloads/win. TimTim bijwerken kan later met `claude plugin update timtim@syntra`.
- **Veelgemaakte fouten:** vergeten Claude Code te herstarten na de plugin-installatie.

### Opdracht: setup-check met Claude Code
- **Wat:** je eerste prompt: laat Claude nagaan of python, git, VS Code en streamlit werken in `syntra-ds`.
- **Klaar als:** Claude toont per tool een versie (of een foutmelding) en heeft niets geïnstalleerd
  zonder het te vragen.
- **Hint 1:** start Claude Code pas *na* `conda activate syntra-ds`.
- **Hint 2:** Claude Code neemt de environment over van de terminal waarin je het start.
- **Hint 3:** start je het vóór het activeren, dan installeert het packages in de verkeerde Python.
  Sluit Claude af, activeer, en start opnieuw.
- **Veelgemaakte fouten:** Claude laten installeren zonder toestemming; de prompt zegt daarom expliciet
  "Installeer of wijzig niets zonder het eerst aan mij te vragen".

### Opdracht: breid je app uit, zet ze onder git en deploy ze
- **Wat:** de app van de eerste les uitbreiden, de map onder git zetten, pushen naar een lege
  GitHub-repo, en die repo koppelen aan Streamlit Community Cloud.
- **Klaar als:** je repo op GitHub bevat je code, een `.gitignore` voor Python en een
  `requirements.txt`; je app staat live op een eigen URL; elke nieuwe push werkt de app automatisch bij.
- **Hint 1:** maak op github.com eerst een *lege* repo aan; die URL heb je nodig in de git-prompt.
- **Hint 2:** laat Claude elk git-commando tonen voor het uitgevoerd wordt, met één zin uitleg. Zo leer
  je wat `init`, `add`, `commit` en `push` doen.
- **Hint 3:** vóór je deployt: gebruik de prompt "Check vóór je deployt". Kijk vooral naar
  `requirements.txt`, het main file (`app.py`), lokale paden (bv. `C:\Users\...` in je code) en
  secrets in de code.
- **Veelgemaakte fouten:**
  - Het cursusbestand `environment.yml` in je app-repo zetten: Streamlit Cloud geeft dat bestand
    voorrang op `requirements.txt` en installeert dan de hele opleiding.
  - Conda-specifieke pakketten in `requirements.txt`.
  - Een gebruikersnaam op GitHub kiezen die je later niet wil houden (je gebruikt die ook voor je portfolio).

## Commando's en prompts uit de les

**De snelle weg: Claude Code installeren** (Windows, in PowerShell):
```powershell
irm https://claude.ai/install.ps1 | iex
```
macOS/Linux:
```bash
curl -fsSL https://claude.ai/install.sh | bash
```
Daarna een nieuwe terminal, `claude` typen en aanmelden via de browser (Pro-abonnement of hoger).

**Setup-prompt (alles door Claude Code laten doen)**
```text
Help me mijn laptop klaarmaken voor de opleiding Data Scientist bij Syntra. Ik ben beginner: leg bij elke stap in 1 à 2 zinnen uit wat je doet en waarom, en toon elk commando vóór je het uitvoert.
Werkwijze: kijk eerst welk besturingssysteem ik heb en wat al geïnstalleerd is. Toon dan je plan als genummerde lijst en wacht op mijn akkoord. Sla over wat al werkt. Controleer na elke stap of het gelukt is (bv. het versienummer). Loopt iets fout: toon de belangrijkste foutregel, leg uit wat die betekent en stel een oplossing voor.
De stappen (Windows: met winget; macOS: de standaardmanier):
1. Git. Vraag mijn naam en het e-mailadres van mijn GitHub-account en stel git config --global user.name en user.email in.
2. VS Code, met de extensie Python van Microsoft (code --install-extension ms-python.python).
3. Anaconda, enkel voor mijn gebruiker, in C:\Users\<ik>\anaconda3 (winget install --id Anaconda.Anaconda3 -e --scope user).
4. Leer PowerShell conda kennen: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser en daarna conda init powershell (macOS: conda init zsh).
5. De cursus-environment syntra-ds: conda env create -f https://raw.githubusercontent.com/TimRivNox/timtim/main/setup/environment.yml (± 2,6 GB, 10 à 20 minuten). Enkel kanaal defaults, nooit conda-forge; installeer niets in base.
6. Mijn studiecoach TimTim: claude plugin marketplace add https://github.com/TimRivNox/timtim.git en claude plugin install timtim@syntra --scope user.
Let op: een programma dat je net installeerde, kent deze terminal soms nog niet (PATH). Gebruik dan het volledige pad, of voeg de map voor deze sessie toe aan PATH. Vraagt iets om beheerdersrechten, om de Terms of Service van conda, of moet ik zelf iets aanklikken: stop en vraag het mij.
Sluit af met een tabel (onderdeel, versie, in orde?) en zeg wat ik daarna zelf moet doen: Claude Code afsluiten, een nieuwe terminal openen, conda activate syntra-ds, claude, en dan /timtim:profiel en /timtim:setup-check.
```

**Git installeren en jezelf instellen** (eenmalig). Windows:
```powershell
winget install --id Git.Git -e
```
macOS:
```bash
xcode-select --install
```
Daarna in een nieuwe terminal (zelfde e-mailadres als je GitHub-account):
```powershell
git config --global user.name "Voornaam Naam"; git config --global user.email "jij@voorbeeld.be"
```
`winget` niet herkend? Installeer App Installer via de Microsoft Store, of download git van
git-scm.com/downloads/win.

**Git laten installeren door Claude Code**
```text
Controleer of git geïnstalleerd is (git --version). Zo niet: installeer het (Windows: winget install --id Git.Git -e · macOS: xcode-select --install) en stel git config --global user.name en user.email in met mijn naam en mijn GitHub-e-mailadres.
Toon elk commando vóór je het uitvoert.
```

**TimTim installeren** (prompt in Claude Code)
```text
Installeer de TimTim-plugin voor mij. Voer in de terminal deze twee commando's uit en leg bij elk uit wat het doet: claude plugin marketplace add https://github.com/TimRivNox/timtim.git en daarna claude plugin install timtim@syntra --scope user. Controleer met claude plugin list dat timtim@syntra enabled is. Zeg me daarna dat ik Claude Code moet afsluiten met /exit, opnieuw moet starten met claude, en dan /timtim:profiel moet typen.
```
Liever zelf in de terminal (identiek op Windows, macOS en Linux):
```powershell
claude plugin marketplace add https://github.com/TimRivNox/timtim.git; claude plugin install timtim@syntra --scope user
```
Daarna `/exit` → `claude` → `/timtim:profiel`. Bijwerken later:
```powershell
claude plugin update timtim@syntra
```

**Welke Python draai ik nu?**
```powershell
python -c "import sys; print(sys.executable)"
```

**Drie commando's: maken, activeren, installeren**

venv (per project), Windows:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install streamlit
```
macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install streamlit
```

conda (met een naam):
```powershell
conda create -n demo python=3.13
conda activate demo
conda install streamlit
```

PowerShell weigert `Activate.ps1` of je profiel ("running scripts is disabled")? Eenmalig, voor je eigen gebruiker:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**syntra-ds installeren** (in de Anaconda Prompt, Windows):
```bat
cd %USERPROFILE%\syntra && conda env create -f environment.yml
```
macOS/Linux:
```bash
cd ~/syntra && conda env create -f environment.yml
```
Controleren en later bijwerken:
```powershell
conda env list
conda env update -f environment.yml --prune
```

**Eenmalig: leer PowerShell in VS Code conda kennen**
1. Profielscript toelaten (enkel Windows):
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```
2. conda koppelen aan PowerShell:
   ```powershell
   & "$env:USERPROFILE\anaconda3\Scripts\conda.exe" init powershell
   ```
   In de Anaconda Prompt kan dit ook met `conda init powershell`.
   macOS: `conda init zsh` · Linux: `conda init bash` · Miniconda: `miniconda3` in plaats van `anaconda3`.
3. Sluit de terminal (vuilbakje) en open een nieuwe met Ctrl+`. Je prompt begint nu met
   `(base) PS C:\Users\<jij>>`.

Werkgever blokkeert de execution policy (bedrijfslaptop)? Werk dan vanuit de **Anaconda PowerShell
Prompt** in het Start-menu.

**Eerst activeren, dan pas coderen** (elke keer):
```powershell
conda activate syntra-ds
claude
```
Controle:
```powershell
python -c "import streamlit; print(streamlit.__version__)"
```
In VS Code: Ctrl+Shift+P → *Python: Select Interpreter* → kies `syntra-ds`.

**Je eerste prompt · setup-check**
```text
Controleer of mijn laptop klaar is voor deze opleiding: draai je in de conda-environment syntra-ds, en werken python, git, VS Code en streamlit?
Toon per tool de versie, of de foutmelding als het niet werkt.
Installeer of wijzig niets zonder het eerst aan mij te vragen.
```

**In de code-editor · app uitbreiden**
```text
Breid de Streamlit-app van avond 1 uit met: [jouw uitbreiding].
Leg eerst in 3 zinnen uit wat je gaat veranderen en wacht op mijn akkoord.
Leg achteraf per bestand uit wat je veranderde.
```

**Git basics:** `git init` → `git add .` → `git commit` → `git push`

**In de code-editor · onder git zetten en pushen**
```text
Zet deze map onder git: git init, een .gitignore voor Python en een eerste commit. Koppel daarna mijn lege GitHub-repo [repo-URL] en push.
Toon elk commando vóór je het uitvoert en leg in één zin uit wat het doet.
```

**Voor je pusht: is requirements.txt up-to-date?**
```text
Maak of update requirements.txt op basis van de imports in mijn code — enkel de pakketten die de app echt nodig heeft, geen conda-specifieke pakketten.
Toon de lijst en leg per pakket in één zin uit waarom het erin staat.
```

**Check vóór je deployt**
```text
Is deze repo klaar voor Streamlit Community Cloud? Check requirements.txt, het main file (app.py), lokale paden en secrets in de code.
Geef een lijstje van wat nog moet gebeuren — pas zelf niets aan.
```

**Streamlit Community Cloud:** share.streamlit.io → *New app* → kies repo + branch + main file
(`app.py`) → *Deploy*. Klaar in enkele minuten; elke nieuwe push = automatische update.

## Echte cijfers uit de dataset

Geen dataset in deze les. Wel nuttige getallen over de setup:
- `syntra-ds` neemt ±2,6 GB op je schijf in.
- Een data-environment is al snel 0,7 tot 2,6 GB.

## Extra uitleg

**Waarom twee soorten package-lijsten?**
Lokaal werk je in de gedeelde environment `syntra-ds`: alles wat de hele opleiding nodig heeft. Online
installeert Streamlit Community Cloud per app enkel wat in die app z'n `requirements.txt` staat. Let op:
Cloud leest ook `environment.yml` en geeft dat bestand zelfs voorrang (volgorde volgens de docs:
`uv.lock` > `Pipfile` > `environment.yml` > `requirements.txt` > `pyproject.toml`). Daarom hoort het
cursusbestand **niet** in je app-repo.

**Analogie: environments als gereedschapskoffers**
Eén grote koffer (`syntra-ds`) met alles voor de cursus, die je voor elk klein klusje meeneemt. Een
softwareontwikkelaar heeft liever per project een eigen koffer met precies de juiste maten. Beide
werken; voor veel kleine data-analyses is één gedeelde koffer handiger.

**Waarom de execution policy?**
Op Windows staat de execution policy standaard zo dat PowerShell geen scripts uitvoert, ook je
profielscript niet. Net in dat profielscript zet `conda init` de regels die conda in je terminal laden.
Zonder `RemoteSigned` voor je eigen gebruiker kent de VS Code-terminal dus geen conda, ook al is
`conda init` gebeurd.

**Git in drie zones (preview)**
- *Werkmap*: waar je bestanden wijzigt.
- *Staging* (`git add`): wat in de volgende "foto" moet.
- *Repository* (`git commit`): de geschiedenis op je laptop.
- *Remote* (`git push`): de kopie op GitHub.

Bron en afbeelding: Atlassian Git tutorial, "saving changes"
(https://www.atlassian.com/git/tutorials/saving-changes).

**Meer lezen**
- Agent-loop: HuggingFace Agents Course, Thought-Action-Observation
  (https://huggingface.co/learn/agents-course/unit1/agent-steps-and-structure)
- Deploy: Streamlit Community Cloud docs
  (https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
- Environments beheren: Anaconda Navigator docs
  (https://docs.anaconda.com/navigator/tutorials/manage-environments/)

## Verdieping (optioneel, thuis)

- Maak een tweede environment `demo` met venv of conda en controleer met `sys.executable` dat je een
  andere Python draait.
- Maak een kleine wijziging in je app, commit en push, en kijk hoe Streamlit Cloud automatisch bijwerkt.
- Probeer `git pull` met een tweede lokale kopie van je repo.

## Veelgestelde vragen

**Moet ik Anaconda gebruiken, of mag het ook iets anders?**
De cursus gaat uit van Anaconda en de gedeelde environment `syntra-ds`. Zo draait elke app uit de
lessen zonder extra installaties.

**Is Anaconda gratis?**
Volgens de Anaconda Terms of Service is het kanaal `defaults` gratis voor individuen (persoonlijk,
niet-commercieel), academische instellingen, non-profits en bedrijven met maximaal 200 medewerkers.
Werk je op een laptop van een groot bedrijf, kijk dat dan na. Conda kan eenmalig vragen om de ToS te
aanvaarden.

**Ik zie `(base)` in plaats van `(syntra-ds)`. Is dat erg?**
Ja: dan draai je in de verkeerde Python. Doe `conda activate syntra-ds`. Elke nieuwe terminal start
opnieuw in `(base)`, tenzij VS Code (via *Select Interpreter*) het zelf activeert. Kijk altijd naar je prompt.

**Wat is het verschil tussen git en GitHub?**
Git is het programma op je laptop dat versies bijhoudt. GitHub is een website die repo's online
bewaart en deelt.

**Ik krijg "DLL load failed ... An Application Control policy has blocked this file".**
Dan heb je waarschijnlijk conda-forge-pakketten binnengehaald. Smart App Control (Windows 11) blokkeert
niet-ondertekende DLL's; de pakketten van `defaults` zijn ondertekend. Maak de environment opnieuw aan
met het cursusbestand.

**Waarom moet ik `requirements.txt` hebben als ik al `syntra-ds` heb?**
`syntra-ds` staat enkel op jouw laptop. Streamlit Cloud installeert per app wat in `requirements.txt`
staat.

**Mijn app werkt lokaal, maar Cloud geeft een fout.**
Gebruik de prompt "Check vóór je deployt": vaak ontbreekt een pakket, staat er een lokaal pad in de
code, of staat `environment.yml` in de repo.
