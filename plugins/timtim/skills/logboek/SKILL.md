---
name: logboek
description: Noteer een beslissing in het beslissingslogboek van het project (welk AI-voorstel aanvaard, aangepast of verworpen en waarom). Gebruik dit wanneer de cursist /timtim:logboek typt, of wanneer er een belangrijke keuze of aanname gemaakt werd en de cursist akkoord gaat om ze te noteren.
argument-hint: "[korte omschrijving van de beslissing, of leeg om de laatste keuzes voor te stellen]"
---

# Beslissingslogboek

In de projecten van de opleiding houdt elke cursist (of elk duo) een **beslissingslogboek**
bij: welk AI-voorstel je aanvaardde, aanpaste of verwierp, en **waarom**. Het is de basis voor
het **no-AI gesprek** bij de oplevering: daar moet je je keuzes kunnen uitleggen zonder AI.

Beslissing: `$ARGUMENTS`

## Werkwijze

1. Zoek `beslissingslogboek.md` in de hoofdmap van het project (de git-root of de huidige map).
   Bestaat het niet, stel voor om het aan te maken met deze kop:
   ```markdown
   # Beslissingslogboek — <projectnaam>

   | # | Datum | Beslissing | Voorstel van de AI | Wat ik deed | Waarom | Alternatief dat ik overwoog |
   |---|---|---|---|---|---|---|
   ```
2. Is `$ARGUMENTS` leeg: stel de 1 à 3 belangrijkste keuzes of aannames uit dit gesprek voor
   (filters, drempels, hoe lege waarden behandeld werden, een verworpen aanpak) en laat de
   cursist kiezen welke erin komen.
3. **Het waarom komt van de cursist.** Vul "Waarom" niet zelf in. Vraag het: "Waarom koos je
   hiervoor?" Help hooguit met formuleren. Een logboek dat de AI zelf verzint, helpt niet bij
   het no-AI gesprek.
4. Voeg de regel(s) toe met een oplopend nummer en de datum van vandaag. Toon het resultaat.
5. Stel eventueel voor om het logboek mee te committen.

Kolom "Wat ik deed": `aanvaard` · `aangepast: ...` · `verworpen`.
