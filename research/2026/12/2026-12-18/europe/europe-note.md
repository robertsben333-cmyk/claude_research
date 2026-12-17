# Stage EU — Europe ranking for 2026-12-18 (Friday)

Sealed Thursday 2026-12-17 at about 14:35 UTC (15:35 Amsterdam), while the European markets were still open. Each sealed spot is an intraday price, not a close.

**Answer first.** Two names are ranked, and both are below the 2.8 conviction floor.
- The four-judge panel does not select either name under its own 3-of-4 rule.
- **SKIS_B** (SkiStar, Sweden) reads `panel_pct` **72, short**, with all four judges present. That clears the IBKR executor's bar (>= 70, four judges), so it is the only name in the handoff.
- **TKCC** (tk accelis, Germany) reads `panel_pct` 16, long. It is close to a non-event: 18 Dec is the publication of the annual report (Geschäftsbericht) for results already released on 7 Dec.

| # | ticker | market | company | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | TKCC | de | tk accelis Group AG & Co. KGaA | bmo? (**session_unresolved**) | **+0.10** (p14) | no | +0.00 (p7) | 3.0 | 50 |
| 2 | SKIS_B | se | SkiStar AB Class B | bmo (07:00 CET, issuer notice) | **−1.00** (p74) | no | −0.54 (p70) | 4.5 | 44 |

`ranking_key` = `impact_sum` (version 2). The conviction floor of 2.8 applies to it only. Across the whole US sample the sign was a coin flip below the floor, and both names here are below it.

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran, and none needed a fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SKIS_B | no | 72 | short | 11 | 88S* | 60S | 75S | 64S | 1 | −0.69 | −1.00 |
| 2 | TKCC | no | 16 | long | 3 | 14L | 16L | 21L | 12L | 0 | +0.14 | +0.10 |

Each judge's own top 20% starts at: opus5 |1.28|, opus55 |0.70|, sonnet55 |0.70|, fable51 |0.96|. Each is read against that judge's last 200 live sizes.

**SKIS_B is not selected. It is the handoff name because the executor's rule differs from the selection rule.** The selection needs 3 of 4 judges in their own top 20%; here only Opus 5 is. The executor's rule is `panel_pct` >= 70 with all four judges present.

The judges' sizes for SKIS_B:

| judge | abs_move_pct | p_up | impact_sum |
| --- | --- | --- | --- |
| Opus 5 | 5.0 | 42 | −1.7 |
| Opus 5.5 | 4.0 | 44 | −0.48 |
| Sonnet 5.5 | 3.75 | 42 | −0.6 |
| Fable 5.1 | 4.5 | 42 | −0.72 |

- **What the judges sized:** the updated winter 2026/27 booking figure is the one genuinely new line, because the company has given no update since 30 Sept (+3%). Last year the same line fell from +3% in October to −2% in the December Q1 report. Opus 5 built most of its number on that one-year pattern.
- **The strongest case against:**
  - The case rests on one prior year.
  - The Q1 profit bar has no sourced consensus.
  - The stock has already fallen about 4% since DNB Carnegie's "record season" note, and has gone ex-dividend.
  - The same outcome last December moved the stock only −0.76%, per Opus 5's reading of the pack.

**Panel against the hunter.** The panel and the hunter agree on sign for both names, and neither name is above the floor.

**What these numbers are not:**
- `panel_score` ranks and does not forecast.
- There is no `expected_edge_pct` off the US.
- `p_up` is recorded and decides nothing.
- The EU panel has no measured edge (2026-10-21: ρ +0.22, p 0.19 on 45 names).
- In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established.

## Top and bottom

**TKCC, +0.10.** One finding: the CFO bought €70,380 of shares at €23.46 on 9 Dec (https://www.eqs-news.com/news/directors-dealings/tk-accelis-group-ag-co-kgaa-daniel-wodera-buy/ca8ef63b-2e7b-4f3d-b8ae-87aa1be66c04_en). It is mostly priced, after +10.6% since the filing.
- **Already public:** the preliminary FY2025/26 results and the FY2026/27 guide of adjusted EBITDA €330–430m were released on 7 Dec (https://www.boersen-zeitung.de/unternehmen-branchen/tk-accelis-steigert-ergebnis-kraeftig).
- **The event:** the issuer's Finanzkalender lists "18.12. Geschäftsbericht 2025/2026" (https://www.investors.tkaccelis.com/de).
- **New in the release:** only the audited accounts, the cash-flow statement and the risk report. No guidance change is expected.
- **Session:** unresolved. The calendar gives no time for the 18 Dec item.

**SKIS_B, −1.00.** Five findings:

| sign | size | line |
| --- | --- | --- |
| − | 0.6 | Last year's booking decay from Oct to Dec, from the same +3% start |
| − | 0.3 | Less generous Christmas calendar; no pre-season "starkt bokningstryck" ("strong booking pressure") release this year |
| − | 0.2 | DNB Carnegie's "record season" bar (target SEK 225, https://efn.se/analytikerna-spar-en-rekordstark-vintersasong-for-skistar) |
| − | 0.2 | Later season start than last year; Trysil's Høyfjellssenteret opening pushed from 12 to 18 Dec |
| + | 0.3 | Five executives bought shares in Oct–Nov at SEK 176–202 |

- **The event is confirmed** by the company's notice: the report comes out 18 Dec at 07:00 CET.
- **Already public:** winter bookings +3% and the dividend (https://view.news.eu.nasdaq.com/view?id=b41f27179673988849cd535024ddc84bd&lang=en&src=listed).
- **New in the release:** the updated booking figure.

**`language_note`:**
- For SKIS_B, the DNB "rekordstark vintersäsong" ("record-strong winter season") note and last year's booking-pressure release exist only in Swedish sources.
- For TKCC, only the German Finanzkalender identified the 18 Dec item as the annual report, and Börsen-Zeitung carried the net loss ("noch ein kleiner Verlust", "still a small loss").

No name was left unranked.

## The day, and what it is not

**Selection:**
- `selection.method`: all 2 eligible names, at or under the cap of 20, so there was no draw.
- 7 scheduled, 2 eligible above the $100k floor.
- `by_market`: de 1, se 1.
- `market_concentration`: 50% de, 2 markets represented.

**Instrumentation:**
- **Session.** TKCC carries `session_unresolved`; its window was assumed bmo.
- **Options.** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ +0.073, p 0.45 over 104 events on the sealed corpus).
- **Short registers.**
  - The German register read, and TKCC is a truncated zero.
  - **The Swedish register did not read.** Finansinspektionen has moved it: the baseline's URL returns "resource not found". The hunter found the new one at fi.se/sv/vara-register/fis-marknadsregister/blankning/register/, where SkiStar's aggregate is 0.73%. `eu_positioning`'s SE loader needs the new URL; this is a code fix, not made in this run.
  - So **0 of 2 names carry `anchor_covered: true`.**
- **Spain and Poland:** 0 names.
- **Germany:** 1 name (TKCC). It cannot reach `event_occurred: false`.
- **Free-control rho.** The previous resolved EU run on disk is **2026-10-16**, where `lean_vs_free_control_rho` read se 0.6 on 5 names. **No European run since mid-October has been resolved.** Nordic runs must be resolved within about a week, or they resolve null for good.
- **Lean weights.** They are priors borrowed from the US runs and measured nowhere in Europe.
- **History basis.** Both names carry an **estimated** `history.basis` (`estimated_from_cadence`). That is a scale, not a record of dates.

**Already public / new in the release:**
- TKCC: the whole period was pre-released on 7 Dec, and no guidance change is likely.
- SKIS_B: the period was not pre-released. The booking update is a likely change to the forward guide.

One day is not a result. Two names is not a ranking.

**IBKR handoff.** One name goes to the executor: SKIS_B, short, `panel_pct` 72. The operator's server sizes and places the order; see `ibkr-handoff.json` and the `eu-ibkr-log` branch.

*This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.*
