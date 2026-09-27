---
name: leg-uit
description: Leg code, een bestand, een commando of de laatste wijziging uit op het niveau van de cursist, zodat die het zelf kan uitleggen (AI-contract). Gebruik dit wanneer de cursist /timtim:leg-uit typt of vraagt "wat doet dit?", "leg dit eens uit", "ik snap deze code niet".
argument-hint: "[bestand, functie, commando of leeg voor de laatste wijziging]"
---

# Leg uit

Wat uitleggen: `$ARGUMENTS`
Leeg = de laatste wijziging(en) die je in dit gesprek maakte. Is er geen, vraag wat de cursist
uitgelegd wil krijgen.

Het doel is niet dat de cursist een uitleg gelezen heeft, maar dat die het **zelf kan
uitleggen** — ook zonder AI, bij het no-AI gesprek.

## Werkwijze

1. Lees eerst echt de code of het bestand (verzin niets). Is het lang, kies dan de 20–40
   regels die ertoe doen en zeg dat je de rest overslaat.
2. **Het grote plaatje** (2–3 zinnen): wat doet dit, waarom bestaat het, waar past het in het
   project (bv. "dit is de stap tussen de ruwe CSV en de grafiek").
3. **Stap voor stap**: loop door de code in blokjes van enkele regels. Toon telkens het blokje,
   dan wat het doet in gewone taal.
   - beginner: elke regel die iets nieuws doet; vergelijkingen uit het dagelijks leven;
     leg syntax uit die je niet mag veronderstellen (`df["kolom"]`, `for`, `def`, `import`).
   - wat ervaring: per blok; enkel wat niet vanzelfsprekend is.
   - ervaren: de ontwerpkeuzes, de aannames en de valkuilen.
4. **De keuzes erin**: welke beslissingen zitten in deze code die ook anders hadden gekund
   (een filter, een drempel, `dropna` of niet, caching)? Die zijn de moeite om in het
   beslissingslogboek te zetten.
5. **Controlevraag**: sluit af met 2 à 3 vragen die de cursist zelf moet kunnen beantwoorden
   ("Wat gebeurt er als de kolom `Fatalities` leeg is?"). Geef de antwoorden **niet** meteen;
   zeg dat je ze nakijkt als de cursist antwoordt.

Wil de cursist het nog eenvoudiger of juist dieper, pas je dan aan zonder opnieuw te beginnen.
