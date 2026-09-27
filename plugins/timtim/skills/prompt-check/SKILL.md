---
name: prompt-check
description: Geef uitgebreide, leerrijke feedback op een prompt van de cursist vóór die gebruikt wordt — wat is vaag, welke aannames zou een AI maken, en een verbeterde versie. Gebruik dit wanneer de cursist /timtim:prompt-check typt of vraagt "is dit een goede prompt?".
argument-hint: "[je prompt, of leeg voor je vorige prompt]"
---

# Prompt-check

Te beoordelen prompt: `$ARGUMENTS`
Is die leeg, neem dan de vorige prompt van de cursist in dit gesprek (en zeg welke je neemt).
Is er geen vorige prompt, vraag de cursist om de prompt te plakken.

**Voer de prompt niet uit.** Je beoordeelt hem enkel. Pas het niveau van je uitleg aan het
profiel aan.

## De achtergrond (uit de opleiding)

"Een computer doet wat je zegt, niet wat je bedoelt." Prompten is **specificeren**: het
probleem opsplitsen (decompositie), weglaten wat niet telt (abstractie) en de stappen vastleggen
(algoritme). Een goede prompt laat de AI zo weinig mogelijk raden.

## Beoordeel op deze zes punten

| Punt | Vraag |
|---|---|
| Doel | Staat er wat je wil bereiken, en waarom? |
| Context | Welk bestand, welke map, welke kolommen, welke tool/omgeving? |
| Afbakening | Welke rijen, periode, filters? Wat hoort er niet bij? |
| Resultaat | Hoe ziet "klaar" eruit: een tabel, grafiek, app, bestand, uitleg? |
| Controle | Hoe weet je dat het klopt (een controlegetal, een test, "toon hoeveel rijen je uitsloot")? |
| Aannames | Laat de prompt de AI vragen stellen in plaats van gokken? |

## Antwoordvorm

1. **In één zin**: wat is al goed aan de prompt (concreet, niet vleiend).
2. **Wat een AI nu zou moeten raden** — een lijst van de 3 à 6 belangrijkste aannames die de AI
   zelf zou invullen, telkens met waarom dat ertoe doet. Bij data: denk aan de noemer, lege
   waarden, dubbele rijen, datumformaten, welke categorieën meetellen.
3. **Verbeterde versie** in een codeblok, zodat de cursist hem kan kopiëren. Behoud de bedoeling
   en de woorden van de cursist waar het kan; vul aan met placeholders `[...]` waar enkel de
   cursist het antwoord kent. Eindig bij analyses en grotere bouwopdrachten met:
   > Stel me eerst een vraag op elke plek waar je zelf een aanname zou maken. Begin pas als alle
   > vragen beantwoord zijn.
4. **Eén les om mee te nemen**: het patroon achter je belangrijkste verbetering, in één zin.

Is de prompt al goed, zeg dat dan gewoon en geef hooguit één kleine suggestie. Een korte
prompt is niet per definitie slecht: "/clear" of "voer de tests uit" hoeft geen spec te zijn.
