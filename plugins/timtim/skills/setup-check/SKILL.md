---
name: setup-check
description: Controleer of de laptop van de cursist klaar is voor de opleiding (conda-environment syntra-ds, Python, git, VS Code, streamlit, node, GitHub CLI) en leg uit hoe je ontbrekende zaken oplost, zonder iets te installeren zonder toestemming. Gebruik dit wanneer de cursist /timtim:setup-check typt of vraagt of zijn setup in orde is.
disable-model-invocation: true
---

# Setup-check

**Installeer of wijzig niets zonder het eerst te vragen.** Deze check leest enkel.

## Controleer

Voer de controles uit en toon het resultaat als tabel: tool · gevonden versie · ok/probleem.
Leg voor een beginner kort uit wat elke tool doet (één zin).

| Tool | Hoe controleren | Waarvoor |
|---|---|---|
| conda-environment | `echo $CONDA_DEFAULT_ENV` (Bash) of `$env:CONDA_DEFAULT_ENV` (PowerShell) → moet `syntra-ds` zijn | de cursus-environment |
| Python | `python --version` en `python -c "import sys; print(sys.executable)"` → pad moet `...\envs\syntra-ds\...` bevatten, Python 3.13 | code uitvoeren |
| packages | `python -c "import streamlit, pandas, plotly, sklearn, geopandas, seaborn; print(streamlit.__version__, pandas.__version__)"` | apps en analyses |
| git | `git --version`, `git config user.name`, `git config user.email` | versiebeheer |
| GitHub CLI (optioneel) | `gh --version` | GitHub vanuit de terminal |
| VS Code | `code --version` | editor |
| cursusmap | staat `cursusmap:` in het profiel, en staat daar `cursus.html`? | de cursus lezen, scripts draaien |
| Node.js | `node --version` (zit in syntra-ds) | MCP-servers met `npx` |

## Veelvoorkomende problemen en de oplossing (Windows eerst)

- **Geen of een andere environment actief** → Claude Code afsluiten (`/exit`), dan in de
  terminal:
  ```
  conda activate syntra-ds
  claude
  ```
  Claude Code erft de environment van de terminal waaruit je het start.
- **`ModuleNotFoundError` voor sklearn, geopandas of seaborn** → een oudere versie van de environment.
  Bijwerken, in de cursusmap:
  ```
  conda env update -n syntra-ds -f environment.yml
  ```
- **`syntra-ds` bestaat nog niet** (`conda env list` toont hem niet) → in de map met
  `environment.yml` van de opleiding:
  ```
  conda env create -f environment.yml
  ```
  (±2,6 GB; doe dit thuis, niet op een trage wifi.)
- **PowerShell in VS Code kent `conda` niet** → eenmalig, in PowerShell:
  ```
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  & "$env:USERPROFILE\anaconda3\Scripts\conda.exe" init powershell
  ```
  en open daarna een nieuwe terminal: je ziet `(base)` vooraan. Op een bedrijfslaptop waar de
  policy vergrendeld is: gebruik de **Anaconda PowerShell Prompt**.
  macOS/Linux: `conda init zsh` (of `bash`) en een nieuwe terminal.
- **VS Code gebruikt een andere Python** → `Ctrl+Shift+P` → *Python: Select Interpreter* →
  kies `syntra-ds`.
- **`DLL load failed ... Application Control policy`** → er zitten conda-forge-packages in de
  environment. De cursus gebruikt bewust kanaal `defaults` (ondertekende bestanden voor Smart App
  Control).
- **git kent geen naam/e-mail** →
  ```
  git config --global user.name "Voornaam Naam"
  git config --global user.email "jij@voorbeeld.be"
  ```
  (gebruik het e-mailadres van je GitHub-account).

Sluit af met: wat in orde is, wat nog moet (in volgorde), en bied aan om het samen op te lossen.
