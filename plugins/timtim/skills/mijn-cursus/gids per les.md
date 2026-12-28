# Gids per les

Per les: wat het voorbeeld doet, wat jouw data moet kunnen, en waar je op let. "Origineel laten" betekent: het voorbeeld is algemeen, of de data hoort bij de uitleg. Een zin die de brug legt naar de eigen context mag altijd.

## Module 1

**1.1 Intro.** Kennismaken, vier cases, brainstorm over een brouwerij. Vervang de brouwerij door het eigen bedrijf: zes stappen in het proces, met per stap een idee. Kies van de vier cases er hoogstens twee uit de eigen sector. De foto-app, het AI-contract, CRISP-DM en de eindproef laten.

**1.2 Je laptop klaar.** Origineel laten. Enkel de ideeën voor een eigen app mogen uit de context komen.

**1.3 Computationeel denken.** Eén dataset en één grote, vage vraag ("Is vliegen veiliger geworden?") die je opsplitst tot een spec. Nodig: vijf jaar of langer aan rijen met een datum, een categorie die jij zelf moet indelen, een tekstveld als het kan, en een **noemer die ontbreekt** (crashes zonder aantal vluchten). Dat laatste draagt de les: klachten zonder aantal klanten, ongevallen zonder gewerkte uren. Hier leg je de dataset grondig uit. Dit is de beste plaats voor je hoofddataset.

**1.4 Agents en git.** Bouwt verder op 1.3 en gebruikt dezelfde data in voorbeelden. Pas de prompts, bestandsnamen en CLAUDE.md aan. Alles over Claude Code en git blijft.

**1.5 Probleemboom.** Van een klacht naar de oorzaak, en dan kiezen tussen model, optimalisatie, simulatie of een afspraak. Nodig: een probleem uit het eigen werk dat eerst op een dataprobleem lijkt en het niet is. De wachtrij is een simulatie: elke rij van mensen, dossiers of paletten past. Laat de formules staan, verander de aankomsten.

**1.6 Stakeholders.** Een model dat beter werd terwijl het resultaat slechter werd, omdat niemand met de gebruiker praatte. Nodig: een rol zoals de planner in dit verhaal. Is het verhaal niet echt gebeurd bij de cursist, zeg dan dat het bedacht is, of laat het origineel staan. De kaart, de gesprekstechniek en het rollenspel blijven.

**1.7 Soorten data.** Foto, tekst, geluid, kaart en netwerk worden een tabel. Elk stuk heeft eigen data en een eigen demo. Vervang enkel wat de cursist echt heeft: vaak de tekst (verslagen, klachten) voor TF-IDF en k-means, en soms foto's. Beeld, geluid en provincies laten.

**1.8 Databanken en SQL.** Een databank die in de pagina draait, met een feitentabel en tabellen eromheen. Nodig: gebeurtenissen (bestellingen, ritten, afspraken) met minstens drie dingen eromheen, en **rijen zonder partner**, want anders toont de JOIN niets. Maak een nieuwe SQLite van hoogstens enkele MB, met dezelfde opbouw. Reken elke uitkomst in de les na met de nieuwe databank.

**1.9 Een echte klantvraag.** Dit is de evaluatie van module 1. **Origineel laten**, zodat iedereen op hetzelfde beoordeeld wordt.

## Module 2

**2.1 Functies en modules.** Kleine voorbeelden. Vervang de voorbeeldfunctie door een berekening uit het werk (btw, bezettingsgraad, marge). De valkuilen blijven.

**2.2 Data inlezen.** Bestanden met een echt probleem: een puntkomma, een komma als decimaal, een nummer dat zijn nul verliest, zes bestanden die samen horen. Zoek die in de eigen data. Ze zitten er bijna altijd in.

**2.3 Numpy.** Foto's als getallen. Laat het zo: een eigen foto kan al in de les. Enkel de kasticketten bij "stelsel" mogen uit de context komen.

**2.4 Pandas: de basis.** Eén dag, een paar honderd rijen, vier of vijf kolommen: naam, soort, plaats en een getal, met enkele lege vakjes die iets betekenen. Neem een dag uit de hoofddataset.

**2.5 Combineren en groeperen.** Zeven bestanden die samen horen, plus een kleine tabel die je eraan koppelt en waar **één dubbele rij** in zit. Nodig: groepen die sterk in grootte verschillen, zodat het gemiddelde van de gemiddelden echt fout is. Reken na dat het verschil zichtbaar is.

**2.6 Datums en tekst.** Rommelige datums, adressen en vrije tekst, met een zoekwoord dat te veel vindt. Nodig: een tekstkolom van een zin of meer. Geen vrije tekst? Laat dat deel origineel en vervang enkel de datums.

**2.7 SQL en API's.** Zelfde databank als 1.8. Zoek een open API die bij de sector past, liefst zonder sleutel, en probeer elke aanroep uit. Verzin nooit een adres.

**2.8 Web scraping.** De oefensite in de map laten. Kies enkel een nieuw idee voor het project, en kijk eerst na of scrapen daar mag.

**2.9 Plotten in Python.** Dezelfde cijfers in veel bibliotheken. Nodig: een tabel per groep en per uur of per maand. De geschiedenis van de bibliotheken blijft.

**2.10 Interactief, kaarten, netwerken.** Nodig: plaatsen met coördinaten en verbindingen ertussen (filialen, magazijnen, routes). Heeft de cursist geen plaatsen, laat dan de treinen staan.

**2.11 Streamlit debuggen.** Een app op een groot bestand, met zes apps die elk een echte fout hebben. Nodig: een groot bestand en een grens die een definitie is ("te laat vanaf zes minuten"). De kapotte apps mag je omzetten, maar **elke fout moet precies dezelfde soort fout blijven**. Draai ze allemaal. Dit is een van de zwaarste lessen om om te zetten: reken op een volledige app, een twintigtal tests en drie schermafdrukken. Een grens die je zelf koos, noem je ook zo, met de vraag wie ze moet bevestigen.

**2.12 Project 1.** De opdracht blijft. Het uitgewerkte voorbeeld mag uit de eigen sector komen: twee tabellen, één getal, een marge, en een aanval op je eigen antwoord. Is dat te veel, laat het dan staan.

**2.13 Evaluatie M2.** **Origineel laten.**

## Module 3

**3.1 Verdelingen.** Nodig zijn verschillende vormen: iets met **twee bergen** (de geiser), iets met een lange staart, iets dat bijna een klok is, aantallen per dag voor Poisson en een verdeling waar weinig dingen het meeste gewicht hebben. Zoek ze elk apart in de eigen data met een histogram. Vind je geen twee bergen, laat dan de geiser staan: een goed voorbeeld is hier meer waard dan een eigen voorbeeld.

**3.2 Welke grafiek kies je?** Eén dataset, drie lezers, en een atlas van alle grafieksoorten. Vervang de treinen door de hoofddataset en kies drie lezers uit het bedrijf. In de atlas moet elke soort nog echt passen: geen kaarsgrafiek zonder begin, einde, hoogste en laagste.

**3.3 Kleur en kaarten.** Een wereldkaart van crashes. Nodig: een getal per land, provincie of gemeente, én een noemer. Zonder plaatsen: origineel laten en enkel de voorbeelden van misleiding omzetten.

**3.4 Klopt die data wel?** Een sensor die er perfect uitziet en het niet is. Nodig: een reeks in de tijd met **verborgen gaten, een waarde die blijft hangen en een uitschieter die echt is**. Kassa's, tellers en tijdsregistratie hebben dat ook. Zoek de fouten eerst zelf, en laat ze bevestigen door de cursist. Zet er nooit zelf fouten in zonder dat te zeggen.

**3.5 Wat is normaal?** Twee fabrieken, vijf jaar dagcijfers. Nodig: twee vergelijkbare plaatsen of ploegen met minstens een jaar dagcijfers, waarvan de ene meer schommelt. De centrale limietstelling, Bayes en de simulatie blijven, met nieuwe getallen.

**3.6 Het verhaal achter de data.** Een maatregel, een voor en na, en een controlegroep. Nodig: een verandering met een datum, en een plaats of groep waar **niets** veranderde. Zonder controlegroep werkt de les niet.

**3.7 Is dat verband echt?** Wat brengt een renovatie op? Nodig: een prijs of resultaat, een kenmerk waar iedereen van denkt dat het telt, en een derde kenmerk dat beide stuurt. Minstens enkele honderden rijen. Controleer met een regressie dat het verband krimpt als je de derde factor meeneemt.

**3.8 Welke titel wint?** Echte tests met loting. Bijna niemand heeft die. Heeft het bedrijf nooit geloot, laat Upworthy dan staan en zet de oefening om: "Welke test zou jij hier opzetten?" Noem een vergelijking zonder loting nooit een A/B-test.

**3.9 Klopt het weerbericht?** Voorspellingen vergelijken met wat er gebeurde en met een simpele gok. Heeft het bedrijf een forecast (verkoop, volume, bezetting) **met de datum waarop ze gemaakt is**, dan is dat het mooiste voorbeeld van de cursus. Anders: het weer laten, en de beslissing met de tent omzetten naar een eigen beslissing.

**3.10 Evaluatie M3.** **Origineel laten.**

## Welke bestanden zijn het meeste waard?

Heb je maar tijd voor drie, neem dan:

1. **Gebeurtenissen met datum en tijd**: bestellingen, ritten, tickets, afspraken. Dekt 1.3, 1.8, 2.4 tot 2.7, 2.11, 3.1 en 3.2.
2. **Een reeks in de tijd**: dagcijfers, een sensor, bezetting. Dekt 3.4, 3.5 en vaak 3.6.
3. **Een lijst van dingen met een prijs of resultaat en vijf kenmerken**: producten, dossiers, panden. Dekt 3.7 en delen van 3.1 en 3.2.
