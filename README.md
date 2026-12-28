# Setup voor de opleiding Data Scientist (Syntra)

Deze pagina brengt je laptop in **8 stappen** klaar voor de opleiding. Reken op 45 à 60 minuten,
vooral wachten op downloads. Doe het thuis, niet op de klaswifi.

Aan het einde heb je: **Git**, **VS Code**, **Anaconda** met de cursus-environment **`syntra-ds`**,
**Claude Code** en je studiecoach **TimTim**.

> **Hoe lees je deze pagina?** Alles in een grijs vak is een commando. Kopieer het (knop
> rechtsboven het vak), plak het in de terminal en druk op Enter. De **Windows**-versie staat
> telkens eerst; de versie voor macOS staat eronder.
>
> **Een terminal openen** — Windows: Start-menu → typ `PowerShell` → Enter.
> macOS: Spotlight (`Cmd+Spatie`) → typ `Terminal` → Enter.

---

## Vooraf: twee accounts

1. **GitHub** — maak een gratis account op [github.com/signup](https://github.com/signup). Kies
   een gebruikersnaam die je wil houden: je gebruikt hem later ook voor je portfolio.
2. **Claude** — Claude Code vraagt een betalend Claude-abonnement (Pro of hoger); het gratis plan
   volstaat niet. Vraag aan Tim hoe dat voor de opleiding geregeld is.

---

## Stap 1 — Git

Git houdt elke versie van je code bij. Claude Code gebruikt het ook om TimTim te installeren.

Windows:
```
winget install --id Git.Git -e
```
macOS:
```
xcode-select --install
```

Sluit daarna de terminal en open een nieuwe. Stel je naam en het e-mailadres van je
GitHub-account in (vervang wat tussen aanhalingstekens staat):
```
git config --global user.name "Voornaam Naam"
git config --global user.email "jij@voorbeeld.be"
```

## Stap 2 — VS Code

De editor waarin je code leest en schrijft, met een terminal ingebouwd.

Windows:
```
winget install --id Microsoft.VisualStudioCode -e
```
macOS: download van [code.visualstudio.com](https://code.visualstudio.com) en sleep de app naar
*Programma's*.

Open VS Code, klik links op het blokjes-icoon (*Extensions*), zoek **Python** (van Microsoft) en
klik *Install*.

## Stap 3 — Anaconda

Anaconda beheert Python en de packages (pandas, streamlit, ...).

1. Download de installer op [anaconda.com/download](https://www.anaconda.com/download).
2. Installeer met de **standaardkeuzes**. Op Windows: kies **Just Me** en laat de map op
   `C:\Users\<jij>\anaconda3` staan.

## Stap 4 — Leer de terminal conda kennen (eenmalig)

Windows, in **PowerShell**, twee commando's na elkaar:
```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
```
& "$env:USERPROFILE\anaconda3\Scripts\conda.exe" init powershell
```
macOS:
```
conda init zsh
```

Sluit de terminal en open een nieuwe. Vooraan je prompt staat nu **`(base)`**.

> Rode melding *"running scripts is disabled"*, of blokkeert je werkgever dit? Gebruik dan de
> **Anaconda PowerShell Prompt** uit het Start-menu voor alles hieronder.

## Stap 5 — De cursus-environment `syntra-ds`

Eén environment met alles wat je de hele opleiding nodig hebt (±2,6 GB, 10 à 20 minuten):
```
conda env create -f https://raw.githubusercontent.com/TimRivNox/timtim/main/setup/environment.yml
```
Controleer: `syntra-ds` staat in de lijst van
```
conda env list
```

> Vraagt conda om de *Terms of Service* te aanvaarden? Typ `a` (accept) en Enter.

## Stap 6 — Claude Code

Windows (PowerShell):
```
irm https://claude.ai/install.ps1 | iex
```
macOS:
```
curl -fsSL https://claude.ai/install.sh | bash
```

Open een **nieuwe** terminal en controleer:
```
claude --version
```
Start Claude Code één keer en meld je aan in de browser die opengaat:
```
claude
```
Sluit daarna af met `/exit`.

## Stap 7 — TimTim, je studiecoach

TimTim is een plugin voor Claude Code: hij legt uit wat hij doet, geeft korte prompttips en kent
de lessen en opdrachten van de opleiding. In de terminal (Windows én macOS):
```
claude plugin marketplace add https://github.com/TimRivNox/timtim.git
```
```
claude plugin install timtim@syntra --scope user
```

## Stap 8 — Alles testen

Dit doe je voortaan **elke keer** dat je begint:
```
conda activate syntra-ds
```
```
claude
```
Typ daarna in Claude Code:
```
/timtim:profiel
```
(6 korte vragen, zodat TimTim zijn uitleg op jou afstemt) en daarna:
```
/timtim:setup-check
```
TimTim toont een tabel met wat in orde is en helpt je met wat nog ontbreekt.

**Klaar!** 🎉

---

## Elke keer dat je begint

1. Open VS Code en je projectmap (*File → Open Folder*).
2. Open de terminal in VS Code: ``Ctrl+` `` (macOS: ``Cmd+` ``).
3. `conda activate syntra-ds` → vooraan staat nu `(syntra-ds)`.
4. `claude`

Kies in VS Code ook één keer de juiste Python: `Ctrl+Shift+P` → *Python: Select Interpreter* →
`syntra-ds`.

## Als iets niet werkt

| Wat je ziet | Wat je doet |
|---|---|
| `winget` wordt niet herkend | Installeer *App Installer* uit de Microsoft Store, of download Git van [git-scm.com](https://git-scm.com/downloads/win) en VS Code van [code.visualstudio.com](https://code.visualstudio.com). |
| `conda` wordt niet herkend | Stap 4 opnieuw, en daarna een **nieuwe** terminal. Of gebruik de Anaconda PowerShell Prompt. |
| `claude` wordt niet herkend | Open een nieuwe terminal. Nog steeds? Zie [de installatiehulp van Claude Code](https://code.claude.com/docs/en/troubleshoot-install). |
| `DLL load failed ... Application Control policy` | Je environment bevat packages van conda-forge. Gebruik `syntra-ds` uit stap 5 (kanaal `defaults`). |
| `ModuleNotFoundError` | `syntra-ds` is niet actief: `/exit`, `conda activate syntra-ds`, `claude`. |
| TimTim waarschuwt voor de environment | Hetzelfde: eerst `conda activate syntra-ds`, dan pas `claude`. |

Vastgelopen? Vraag het aan TimTim (`/timtim:foutmelding`) of aan Tim in de les.

---

## TimTim

**Wat hij vanzelf doet**
- vooraf zeggen wat hij gaat doen, achteraf *wat er gebeurde* en *welke aannames hij maakte*;
- commando's en toestemmingsvragen uitleggen, op jouw niveau;
- af en toe een korte prompttip (💡) als je prompt duidelijk beter kon;
- waarschuwen als `syntra-ds` niet actief is.

**Commando's** (je mag ook gewoon vragen: "leg dit uit", "ik snap deze fout niet")

| Commando | Wat |
|---|---|
| `/timtim:hulp` | wat TimTim doet |
| `/timtim:profiel` | je niveau en voorkeuren instellen |
| `/timtim:tips uit` · `/timtim:tips aan` | korte prompttips uit- of aanzetten |
| `/timtim:prompt-check` | uitgebreide feedback op een prompt |
| `/timtim:leg-uit` | code of de laatste wijziging uitgelegd |
| `/timtim:foutmelding` | samen een foutmelding lezen |
| `/timtim:logboek` | een beslissing in je beslissingslogboek zetten |
| `/timtim:oefen-gesprek` | oefenen voor het no-AI gesprek |
| `/timtim:setup-check` | is je laptop klaar? |
| `/timtim:cursus` | vragen over lessen, slides, opdrachten en begrippen |
| `/timtim:mijn-cursus` | de cursus omzetten naar jouw werk en jouw data |

**Bijwerken** — Tim voegt tijdens het jaar lesinhoud toe:
```
claude plugin update timtim@syntra
```
Of automatisch: typ `/plugin` in Claude Code → *Marketplaces* → `syntra` → *Enable auto-update*.

**Had je `syntra-ds` al van vroeger?** Er kwamen packages bij. Bijwerken, in de cursusmap:
```
conda env update -n syntra-ds -f environment.yml
```

**De cursus over jouw werk.** Maak een map `mijn-cursus` met je data in `data`, start Claude Code daar en
typ `/timtim:mijn-cursus`. TimTim zet de voorbeelden om, les per les, en laat de structuur zoals ze is.
Gebruik enkel data die je mag gebruiken, zonder namen van klanten of collega's.

**Uitzetten of verwijderen**
```
claude plugin disable timtim@syntra
```
```
claude plugin uninstall timtim@syntra
```
Je profiel staat in `C:\Users\<jij>\.claude\timtim\profiel.md` (macOS: `~/.claude/timtim/profiel.md`).

---

<details>
<summary>Opbouw van deze repo (voor wie het wil weten)</summary>

```
.claude-plugin/marketplace.json     de marketplace "syntra"
setup/environment.yml               de cursus-environment syntra-ds
plugins/timtim/
├─ .claude-plugin/plugin.json
├─ output-styles/timtim.md          de coach zelf (altijd actief zolang de plugin aan staat)
├─ hooks/hooks.json                 bij elke start: profiel + conda-check
├─ scripts/session-start.sh
└─ skills/                          de /timtim:...-commando's
   ├─ cursus/                       samenvatting per les en woordenlijst, gemaakt uit cursus.html
   └─ mijn-cursus/                  werkwijze, gids per les en gereedschap voor een persoonlijke versie
```
</details>
