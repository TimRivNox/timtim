---
name: profiel
description: Stel het TimTim-profiel van de cursist in of pas het aan (niveau, voorkennis, besturingssysteem, prompttips). Gebruik dit wanneer de cursist /timtim:profiel typt, zijn niveau wil wijzigen, of wanneer er nog geen profiel is en de cursist akkoord gaat om er een te maken.
disable-model-invocation: true
---

# TimTim-profiel instellen

Het profiel staat in `~/.claude/timtim/profiel.md` (op Windows: `C:\Users\<jij>\.claude\timtim\profiel.md`).
De TimTim-hook leest het bij de start van elke sessie, zodat je uitleg past bij de cursist.

## Werkwijze

1. Bestaat het bestand al? Lees het, toon kort wat erin staat en vraag wat de cursist wil
   aanpassen. Stel dan enkel die vragen.
2. Anders: leg in één zin uit waarom je dit vraagt ("zodat ik mijn uitleg op jou kan afstemmen;
   je kan dit altijd aanpassen") en stel deze zes vragen. Gebruik de vraagtool met
   keuzeopties als die beschikbaar is, anders gewoon genummerd in één bericht:
   1. **Programmeerervaring** — geen · een beetje (Excel-formules, wat scripts, een cursus) ·
      ik programmeer regelmatig · professioneel.
   2. **Ervaring met data** — Excel/rapporten · SQL of BI-tools (Power BI, Tableau) · Python/R
      voor analyses · weinig.
   3. **Besturingssysteem** — Windows · macOS · Linux.
   4. **Hoeveel uitleg wil je?** — veel (leg alles uit) · normaal · kort (enkel het nieuwe).
   5. **Wat wil je uit de opleiding halen?** — vrij antwoord, één zin (bv. "data-analyses voor
      mijn werk in de logistiek").
   6. **Waar staat je cursusmap?** Het pad naar de map met `cursus.html`. Weet de cursist het niet,
      zoek dan mee (Dropbox, Documenten, Downloads) of laat het leeg.
3. Leid het niveau af:
   - geen/een beetje programmeerervaring → `beginner` (tenzij de cursist "kort" koos: dan
     `wat ervaring`)
   - regelmatig → `wat ervaring`
   - professioneel → `ervaren`
4. Schrijf het bestand (maak de map `~/.claude/timtim/` aan als die niet bestaat). Leg vooraf
   uit dat Claude Code om toestemming kan vragen omdat het bestand buiten de projectmap staat.
   Behoud `prompttips` als dat al in het profiel stond, anders `aan`. Behoud ook `mijncursus`, het pad
   naar de persoonlijke versie van de cursus, als dat er al stond.

```markdown
# TimTim-profiel
niveau: beginner
programmeerervaring: <antwoord 1>
data-ervaring: <antwoord 2>
besturingssysteem: Windows
uitleg: veel
prompttips: aan
leerdoel: <antwoord 5>
cursusmap: <antwoord 6>
bijgewerkt: <datum van vandaag>
```

5. Bevestig in twee à drie zinnen wat er nu verandert aan hoe je werkt (bv. "Ik leg elk
   commando uit voor ik het uitvoer."). Zeg dat het profiel vanaf de volgende sessie automatisch
   geladen wordt, en dat je het in deze sessie meteen al toepast.

Er zijn geen foute antwoorden. Wees nooit beoordelend over het niveau.
