# Stage EU — Europe ranking for 2026-12-07 (Mon)

Sealed Fri 2026-12-04 ~14:50 UTC while the European markets were open, so every spot below is an
**intraday price, not a close**. Window for every name: close(2026-12-04) → close(2026-12-07), bmo.
Ranked on `impact_sum` (the `ranking_key` in `edge-scores.json`).

## Ranking

| # | ticker | market | company | session | impact_sum | above 2.8 floor | impact_scaled | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SDI | uk | SDI Group plc | bmo | **+0.65** (p58) | no | +0.40 | 5.0 | 54 |
| 2 | TUN | uk | Tungsten West plc | bmo? | **+0.20** (p23) | no | −0.39 | 6.5 | 47 |
| 3 | TKMS | de | TKMS AG & Co. KGaA | bmo? | **−1.20** (p80) | no | −0.51 | 8.5 | 47 |
| 4 | STM | de | Stabilus SE | bmo? | **−1.40** (p83) | no | −0.72 | 9.0 | 46 |

**No name clears the 2.8 conviction floor.** Over the whole US sample the sign below the floor was a coin flip.

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four ran on their pinned `-intl-` definitions, 4/4 ids each, no fallback.

| rank | ticker | selected (3 of 4) | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | STM | **yes** | 80 | short | 10 | 82S* | 62S | 89S* | 85S* | 3 | −0.88 | −1.40 |
| 2 | TUN | | 37 | long | 50 | 84L* | 22L | 39S | 80L* | 2 | +0.50 | +0.20 |
| 3 | TKMS | | 59 | short | 15 | 74S | 75S | 43S | 45S | 0 | −0.54 | −1.20 |
| 4 | SDI | | 51 | long | 12 | 38L | 70L | 50L | 46L | 0 | +0.40 | +0.65 |

Own top 20% starts at: opus5 |1.04|, opus55 |0.70|, sonnet55 |0.66|, fable51 |0.90| (200 live sizes each).

**STM (selected, short, panel_pct 80).** FY2026 was fully pre-released in the 2026-11-05 ad-hoc, so Monday's 07:00 CET annual report turns on the **first FY2027 guide**. The judges' notes rest on: JPMorgan's 2026-11-24/25 downgrade (target €30→€13, 2026/27 EPS −7% on weak Chinese customers, [Deutsche Börse/dpa-AFX](https://live.deutsche-boerse.com/nachrichten/ANALYSE-FLASH-JPMorgan-senkt-Stabilus-auf-Neutral---Ziel-mehr-als-halbiert-d8bf9773-b20d-4fc8-b879-0b152877b4ce), original: „senkten die Experten ihre Gewinnschätzungen für 2026 und 2027 um 7 Prozent"); the company's own cut of the 2030 revenue target from ~€2.0bn to ~€1.5bn ([EQS](https://www.eqs-news.com/news/corporate/stabilus-se-fulfills-forecast-for-fiscal-2026-and-adjusts-2030-medium-term-targets/abfa4b3d-3676-46a8-81bd-1d7e955a2d74_en)); a Q4 FCF miss against a deleveraging priority; and last year's equivalent first guide, which closed −7.99%. **Strongest case against:** the stock is already −23% since the prelims and sits on JPM's new €13 target; the Q4 exit rate beat clearly (revenue +13%, adj EBIT +32% vs consensus) and ~€19m of committed FY27 savings support the margin guide. The FY27 consensus could not be sourced, so every guidance item is a proxy. Opus 5.5 was the one member not in its own top 20%.

**Where panel and hunter disagree most:** TUN — the hunter's +0.20 sits near zero, while Opus 5 and Fable put it in their own top 20% long on the Environment Agency's 6 Nov operating-hours extension, which no company RNS has yet carried ([EA](https://engageenvironmentagency.uk.engagementhq.com/devon-cornwall-isles-of-scilly-regulated-industry-sites/news_feed/we-are-allowing-hemerdon-to-increase-their-operating-hours)). Sonnet 5.5 leaned short, so the spread is 50. No name is above the conviction floor, so there is no floor-clearer the panel skipped.

What the numbers are not: `panel_score` ranks and does not forecast. There is no `expected_edge_pct` off the US. Certainty (`p_up`) is recorded and decides nothing. The member scales come from E-P's live range, not ~200 European panel names. In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established (2026-10-21: ρ +0.22, p 0.19 on 45 names).

## Top and bottom name

- **Top, SDI (+0.65):** the hunter treats the half as most likely in line, with the FY27 guide reiterated. The company told the market on 2026-09-23 that it was trading in line with its FY27 bar (rev £82.8m, adj op £13.1m; [AGM update](https://www.investegate.co.uk/announcement/rns/sdi-group--sdi/agm-trading-update/9785564)). Two small leans point up. The largest outside holder (Stiskin) bought into the low, crossing 15.03% on 2026-11-25 ([TR-1](https://www.investegate.co.uk/announcement/rns/sdi-group--sdi/holding-s-in-company/9897581)). Oxford Instruments' read-across is firm. The tail risk is a cut: the Dec 2023 interims fell 21.8%.
- **Bottom, STM (−1.40):** see the panel paragraph above.

## Not ranked

- **DUKE** (uk) and **IPX** (uk): the hunter found **no results release on 2026-12-07**. Both rows came from RNS notices of investor webinars (Investor Meet Company) that re-present results already out. DUKE's interims were released 2026-12-03 (−27% that day), and IPX's FY26 results were released 2026-11-25 ([IPX notice](https://www.investegate.co.uk/announcement/rns/impax-asset-management-group--ipx/investor-presentation-of-full-year-results/9908136)). This is a calendar false-positive class: `uk_rns_calendar.py` dates an *investor-presentation* notice as if it were a print. It is worth filtering.

## Every-run facts

- **Selection:** "all 6 eligible names (at or under the cap)". No random draw was needed (8 scheduled, 6 eligible above $100k, 6 hunted). By market: **uk 4, de 2**, every other market 0. **Market concentration: uk 67%**, two markets represented. This is one thin Monday, mostly London.
- **Calendar sources:** RNS notices read (5 dated: added IPX, DUKE and NTBR; confirmed SDI and TUN). EQS events read for de (added STM). **Yahoo's calendar was unavailable on every market.** bankier (pl) returned HTTP 403. The Nordic issuer calendars read but had 0 dated for the target.
- **`session_unresolved`:** DUKE, IPX, TUN, STM and TKMS. Only SDI was resolved from the calendar. The hunters then confirmed from the issuers' own notices: TUN at 07:00 RNS (presentation 10:00 GMT) and STM at 07:00 CET annual report. TKMS is bmo inferred from past releases, with no timestamp for this one.
- **Options:** null in all ten markets. Europe runs in the **anchor-less regime** (FINDINGS §33: ρ +0.073, p 0.45 over 104 events).
- **Short registers:** FCA (as of 2026-12-03) and Bundesanzeiger (as of 2026-12-03) both read. **`anchor_covered: true` on 3 of 6:** IPX 1.53%, TKMS 2.02% and TUN 0.2%. DUKE, SDI and STM are truncated zeros (below 0.5%), not measurements.
- **Spain/Poland:** 0 names. **Germany:** 2 names (STM, TKMS). Germany cannot reach `event_occurred: false`.
- **`lean_vs_free_control_rho`:** the last resolved European run on disk is 2026-10-16 (se 0.60). There is none for uk/de since.
- **The lean's weights** are priors borrowed from the US runs, measured nowhere in Europe.
- **`history.basis`:** **estimated (cadence) for STM and TKMS** — a scale, not a record of dates. The four UK names are `observed_rns`.
- **Already public / new in release:** STM's FY2026 is fully pre-released, so only the FY27 guide is new. TKMS has no prelims, so the FY figures, the first FY26/27 guide and the first dividend are all new. SDI's H1 numbers are new and its guide was reaffirmed in September. TUN's H1 (pre-revenue) is new, along with the first word on the commissioning timeline since 15 Sep.
- **`language_note` (interesting):** for STM, the German dpa-AFX and Börsen-Zeitung coverage carried the JPM rationale, last year's full first-guide package and the vacant CFO post, which the English sources did not. For TKMS, German defence trade press (esut.de) carried the CEO's Canada-signing timing and the dividend's dependence on down payments. The UK names' domestic sources added nothing beyond RNS.
- **One day is not a result.**

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
