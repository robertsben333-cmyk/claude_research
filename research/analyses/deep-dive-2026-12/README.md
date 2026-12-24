# Deep-dive december 2026: werkt het Amerikaanse panel, en wat maakt het beter?

*24 december 2026. Onderzoek op openbare informatie, geen beleggingsadvies.*

## De korte versie

1. **Het voordeel van het panel is niet bewezen.** Leenbare namen met een score van 80 of hoger verdienden sinds 29 oktober gemiddeld ongeveer +3,2% bruto (68 namen). In december was dat +2,75%, met een marge van −6,5 tot +10,1 (19 namen).
2. **De inzet is te groot voor wat we weten.** De live regel zet tot 50% van de rekening op één naam. Is er geen echt voordeel, dan halveert die regel de rekening binnen 250 handelsdagen in ongeveer 62 tot 73% van de simulaties. Met maximaal 10% per naam is dat 5 tot 11%.
3. **De meeste verbeterideeën sneuvelden in december.** Het beste idee dat overbleef: alleen de 12 namen die de sweep bovenaan zet, zijn het onderzoeken waard.
4. **Meer modellen of andere prompts leveren weinig op.** De vier beoordelaars denken vrijwel hetzelfde. De v3b-prompts doen het tot nu toe slechter dan de huidige.
5. **Er zijn fouten gevonden die geld of cijfers raken**, waaronder een klokfout in het dashboard sinds 2 november en twee risico's in de live ordercode.

## Hoe hard is dit?

Het onderzoek stopte op de gebruikslimiet, vlak voor de controleronde.

| Onderdeel | Status |
|---|---|
| 12 data-analyses | klaar, niet door een tweede agent gecontroleerd |
| Decembertoets van de belangrijkste vastgelegde ideeën | zelf gedaan, met eigen code (`december_tests.py`), één keer gedraaid |
| 7 literatuuronderzoeken | klaar, maar vrijwel alleen op zoekfragmenten; bronnen niet gecontroleerd |
| Audit meetvensters en live orders | rapport klaar; de klokfout en twee ordercodefouten zelf nagelopen, de rest niet |
| Audit stage H en v3b | niet af, alleen een script |
| Nieuwste Opus en Sonnet over 549 namen | klaar |
| Nieuwste Fable | 13 van 38 dagen; december ontbreekt |
| Herhaalde Opus-run (ruismeting) | niet gedraaid |

Rendementen zijn bruto en gelden voor het handelsvenster (in om 13:30 New York). Marges zijn 95%, tenzij anders vermeld. December telt 164 namen op 14 dagen: te weinig om iets te bewijzen, genoeg om een omgeslagen teken te zien.

## Wat overeind bleef en wat sneuvelde

Verschil in rendement per naam tussen twee groepen, in procentpunten. "Tot 30 november" is de periode waarin het idee is gevonden.

| Idee | Tot 30 november | December | Oordeel |
|---|---|---|---|
| Top 12 van de sweep tegen de rest | +4,3 [+1,2, +7,3] | **+4,1 [−0,3, +9,5]** | beste aanwijzing |
| Zoeker en panel wijzen dezelfde kant op | +3,8 [+1,0, +7,1] | +3,1 [−2,4, +8,8] | zelfde teken, zwak |
| Geen technologie (score ≥ 60) | +6,0 [+1,5, +10,9] | +4,4 [−5,8, +10,0] | zelfde teken, zwak |
| Hoogstens 7 bevindingen (≥ 60) | +6,0 [+0,3, +11,5] | +3,0 [−5,1, +10,5] | zelfde teken, zwak |
| Score ≥ 70 tegen lager | +4,1 [+1,0, +7,6] | +0,9 [−6,5, +6,7] | niet bevestigd |
| Score ≥ 80 tegen 70-79 | −1,0 [−7,1, +5,2] | +5,6 [−3,2, +19,2] | onbeslist |
| Stage H bevestigt de keuze (≥ 60) | +6,9 [+0,3, +12,4] | −1,0 [−8,0, +6,2] | gesneuveld |
| Beurswaarde $0,3-10 mld (≥ 60) | +3,6 [−1,7, +9,1] | −2,4 [−6,6, +1,5] | gesneuveld |
| Mee met de koers van de laatste week (≥ 60) | +4,4 [−1,9, +10,3] | −0,8 [−7,2, +6,5] | gesneuveld |
| Longs in de meest beweeglijke namen vermijden | −7,7 [−13,8, −2,4] | +0,8 [−7,2, +12,3] | gesneuveld |

De eerdere conclusies over welk soort bewijs het meest waard is (A tot en met F uit `us-panel-v3-information`) hielden volgens de replicatie ook geen stand op 321 nieuwe namen.

## Inzet: het duidelijkste verbeterpunt

Nagebootste boeken, na 0,5% kosten per transactie, per handelsdag. Het "live" boek laat de bijkoopregels voor dunne dagen weg.

| Boek | Tot 30 nov: gemiddeld / schommeling | Slechtste dag | December: gemiddeld / schommeling | Slechtste dag |
|---|---|---|---|---|
| Live-achtig: ≥ 80, max 50% | +2,39 / 10,1 | −31,8% | +0,51 / 6,8 | −14,8% |
| ≥ 70, gelijk, max 20% | +2,39 / 5,5 | −7,4% | −0,13 / 5,2 | −9,9% |
| ≥ 70, gelijk, max 10% | +1,21 / 2,9 | −3,7% | +0,06 / 2,8 | −5,0% |

Spreiden verlaagde in beide periodes het risico. Een hoger rendement is niet aangetoond. De verliesdag van −31,8% kwam vooral van één short (AMBR, +75%).

De echte handelskosten vallen mee: live hooguit ongeveer 0,6% per transactie, gemeten over 15 boeken. Wel weigert Alpaca ongeveer een derde van de sterke shorts.

## Modellen en prompts

**Nieuwe modellen op hetzelfde bewijs, 538 namen.** De rangcorrelatie loopt van −1 tot +1; 0 is geen signaal. Marges hier 90%.

| Beoordelaar | Rangcorrelatie per dag | Sterkste 20%, gemiddeld |
|---|---|---|
| Huidig panel | +0,08 | +3,3% |
| Nieuwste Opus | +0,09 | +4,9% |
| Nieuwste Sonnet | +0,06 | +1,3% |

- **Opus** is niet aantoonbaar beter: het verschil in rangcorrelatie is +0,01 [−0,02, +0,04].
- **Fable** leek op 254 namen beter dan het panel (+0,18 tegen +0,14; sterkste 20% +6,8% tegen +3,7%). December ontbreekt, en juist daar zakte alles weg. Dit is de herbeoordeling die het afmaken waard is.
- **Vier beoordelaars tellen als iets meer dan één.** Hun scores hangen 0,82 samen. Eén weglaten kost geen meetbare kwaliteit.
- **v3b ligt achter.** Bij de eerste geregistreerde lezing (23 dagen) is het verschil −0,09 [90%: −0,17, −0,02]. De beslissing valt bij 30 dagen. Een uitkomst "v3b is beter" is dan vrijwel onhaalbaar.

## Fouten die geld of cijfers raken

| Wat | Gevolg | Zelf nagelopen |
|---|---|---|
| Vaste zomertijd in `edge_exit.py:52` en `build_ledger.py:50` | Uurkolommen en `mv_open` zitten sinds 2 november een uur fout. `mv_strategy` en `mv_close` kloppen, op 6 rijen na | ja: 493 van 500 rijen |
| Mislukt een tweede rekeningopvraag, dan rekent `build_plan` met $100.000 | Eén live positie kan boven 100% van de rekening uitkomen. Nog niet gebeurd | code gelezen |
| `verify --fix` controleert niet of een positie bij de oude order hoort | Kan een nieuwe positie verdubbelen als een ticker terugkomt. Nog niet gebeurd | code gelezen |
| Halve beursdagen: E-P start om 13:06, de beurs sluit om 13:00 | Niets gekocht, en een bmo-positie blijft liggen. Gebeurd op 27 november | nee |
| Europese orderserver onbereikbaar op 15 van 30 verkoopmomenten | Posities blijven dagen te lang open | deels: 22 december en de open positie |
| 21 oktober telt mee als handelsdag | De scores kwamen na sluiting, dus die trades konden niet | nee |

De Europese live regel verdiende bruto +0,1% per naam [−3,2, +2,4] op 107 namen. Dat onderbouwt geen echt geld.

**Hersteld op 24 december, op deze branch:** de klokfout, de twee ordercodefouten en het zichtbare rekeningnummer. Ook een mislukte positie-opvraag stopt nu de order in plaats van als "niets in bezit" te tellen. Niet hersteld: halve beursdagen, de onbereikbare Europese server en de meetelling van 21 oktober. De dashboardcijfers kloppen pas na een nieuwe opbouw vanaf `main`.

## Aanbevelingen, op volgorde

1. **Zet het herstel van de klokfout en de ordercodefouten op `main`.** Trek daarna pas nieuwe conclusies over uitstapmomenten.
2. **Verlaag het maximum per naam** van 50% naar 10 tot 20%, tot een voordeel is aangetoond. *Besluit van de operator op 24 december: de inzet blijft zoals hij is.*
3. **Pauzeer live handel in Europa** tot de server betrouwbaar verkoopt.
4. **Test de top 12 vooraf geregistreerd.** Werkt het, dan vervalt tot 40% van de zoekopdrachten.
5. **Leg na elke publicatie vast** wat omzet, winst en verwachting waren tegenover consensus. Dan is te zien of het panel de cijfers of de reactie verkeerd inschat.
6. **Stop met schaven** aan prompttekst, weging van bewijs, extra beoordelaars, opties en andere uitstaptijden. Daar is niets gevonden.

Geduld hoort erbij: een voordeel van 1% netto per transactie is pas na ongeveer 210 handelsdagen aan te tonen, 2% na ongeveer 50.

## Bestanden

- `tracks/<onderwerp>/report.md`: de twaalf analyses, in het Engels
- `literature/`, `audit/`: literatuur en code-audit
- `rejudge/results.txt`, `december_results.txt`: de twee eigen metingen, met hun scripts
- `build_dataset.py`, `data/`: de gedeelde dataset. `mv_open` en `ret_open` hierin bevatten de klokfout
