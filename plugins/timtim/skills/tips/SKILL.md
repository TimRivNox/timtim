---
name: tips
description: Zet de korte prompttips van TimTim aan of uit. Gebruik dit wanneer de cursist /timtim:tips aan of /timtim:tips uit typt, of vraagt om geen prompttips meer te krijgen.
argument-hint: "[aan|uit]"
disable-model-invocation: true
---

# Prompttips aan- of uitzetten

Gevraagde stand: `$ARGUMENTS` (leeg = toon de huidige stand en vraag wat de cursist wil).

1. Lees `~/.claude/timtim/profiel.md`. Bestaat het niet, maak het dan aan met enkel:
   ```
   # TimTim-profiel
   niveau: beginner
   prompttips: <aan|uit>
   ```
   en zeg dat de cursist later `/timtim:profiel` kan doen voor een volledig profiel.
2. Zet de regel `prompttips:` op `aan` of `uit` (voeg hem toe als hij ontbreekt). Laat de rest
   van het bestand ongemoeid.
3. Bevestig in één zin, en pas het meteen toe in deze sessie:
   - uit: "Prompttips staan uit. Wil je toch feedback op een prompt, typ dan `/timtim:prompt-check`."
   - aan: "Prompttips staan aan. Je krijgt enkel een tip als je prompt duidelijk beter kon."
