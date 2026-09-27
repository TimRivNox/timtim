---
name: foutmelding
description: Lees samen met de cursist een foutmelding of Python-stacktrace, leg uit wat die betekent en los de oorzaak op, zodat de cursist leert foutmeldingen zelf te lezen. Gebruik dit wanneer de cursist /timtim:foutmelding typt, een traceback plakt, of zegt "ik krijg een error", "het werkt niet", "de app crasht".
argument-hint: "[plak de foutmelding, of leeg voor de laatste fout]"
---

# Foutmelding lezen

Foutmelding: `$ARGUMENTS`
Leeg = de laatste fout in dit gesprek. Is er geen, vraag de cursist om de **volledige**
foutmelding te plakken (niet enkel de laatste regel) en te zeggen wat ze deden toen het
gebeurde.

## Werkwijze

1. **Lees van onder naar boven.** Toon de laatste regel (het fouttype en de boodschap) en zeg in
   gewone taal wat die betekent. Veelvoorkomend in de opleiding:
   - `ModuleNotFoundError: No module named 'x'` → het package staat niet in de actieve
     environment. Meestal: `syntra-ds` is niet geactiveerd, of VS Code gebruikt een andere
     interpreter.
   - `KeyError: 'kolom'` → die kolomnaam bestaat niet (tikfout, hoofdletter, spatie).
   - `FileNotFoundError` → het pad klopt niet vanuit de map waarin je het script start.
   - `DLL load failed ... An Application Control policy has blocked this file` → Smart App
     Control blokkeert packages van conda-forge; gebruik de `syntra-ds`-environment met kanaal
     `defaults`.
   - `'conda' is not recognized` / `conda : The term 'conda' is not recognized` → conda is
     niet gekend in deze PowerShell: eenmalig `conda init powershell` en de execution policy
     (zie `/timtim:setup-check`), of gebruik de Anaconda PowerShell Prompt.
2. **Zoek de regel in jullie eigen code.** Een stacktrace toont veel regels uit libraries
   (pandas, streamlit). Wijs de laatste regel aan die in een bestand van de cursist zelf staat:
   daar zit meestal de oorzaak.
3. **Oorzaak**: zeg wat de waarschijnlijke oorzaak is en hoe zeker je bent. Controleer het
   (bestand lezen, commando draaien) in plaats van te gokken.
4. **Oplossen**: stel de oplossing voor en voer ze uit (vraag eerst bij iets wat installeert of
   veel verandert). Test daarna opnieuw.
5. **Wat neem je mee**: één zin met het patroon ("een `KeyError` bij pandas = kijk eerst naar
   `df.columns`").

**Let op fouten zonder foutmelding**: een app die draait maar een verkeerd getal toont, is
gevaarlijker dan een crash. Vraagt de cursist "het werkt, maar klopt het?", controleer dan met
een onafhankelijke berekening of een controlegetal.
