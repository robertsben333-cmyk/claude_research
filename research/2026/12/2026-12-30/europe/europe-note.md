# Stage EU — Europe researcher — 2026-12-30 session

**One rankable name: Gerresheimer (de). Its hunter found almost nothing unpriced (`impact_sum` −0.25, below the 2.8 conviction floor), and the panel did not select it (`panel_pct` 39, short, 0 of 4 judges in their own top 20%). No name reaches the IBKR rule.** Two names were hunted. Ethernity Networks (uk) is not ranked because its hunter found no event on this date.

Sealed on 2026-12-29 at about 14:45 UTC, while the European markets were still open. The baseline spot and `run_up_20d_pct` are **intraday prices, not closes**. The event date is **2026-12-30 (Wednesday)**. `market_closed` is null in all ten markets.

| # | ticker | market | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GXI | de | bmo? | **−0.25** | no | −0.06 | 3.0 | 49 |
| — | ENET | uk | bmo? | not ranked | | | 10.0 | 50 |

ENET: the hunter found no event on this date (`event_confirmed: false`).

The ranking key is `impact_sum`, as `edge-scores.json` reports it. `impact_scaled` is shown beside it and is not the key.

## Panel

**Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunter's evidence. The panel ranks beside `impact_sum` and replaces nothing.** All four members ran on their own agents, with no fallback.

| rank | ticker | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GXI | — | 39 | short | 16 | 38S | 52S | 54S | 14S | 0 | −0.39 | −0.25 |

- **No name is selected.** All four judges agree in sign with the hunter: small, short.
- Their `impact_sum` values were −0.5 (Opus 5), −0.4 (Opus 5.5), −0.36 (Sonnet 5.5) and −0.14 (Fable 5.1).
- **What the numbers are not:**
  - `panel_score` ranks; it does not forecast.
  - There is no `expected_edge_pct` off the US.
  - `p_up` is recorded and decides nothing.
  - The member scales are still mostly the frozen E-P seed.
  - In the four-model re-judge, the judges ranked Europe better than the live hunt but Japan and Australia worse, so nothing about this market's panel is established.

## What drives GXI

The **only live finding is −0.25, on the FY2026 guidance arithmetic.**
- The FY2026 guide is 17–18% adjusted EBITDA margin on lower-half revenue. Reaching it needs a Q4 margin of about 19.7%, against 17.1% in Q3. That tilts slightly toward "low end" wording.
- The size is kept small for two reasons. No ad-hoc has been filed since the 30 Nov year end, and under MAR a material miss would probably already be out. The baseline also carries no consensus.
- Source for the guide: https://www.eqs-news.com/news/ad-hoc/gerresheimer-ag-publication-of-the-2025-financial-statements-on-june-29-2026-annual-general-meeting-on-september-1-2026-adjustment-of-the-2026-guidance/101a221a-eebb-417d-9ff9-8114ee022ace_en

**Already public (`already_public`): the period was pre-released.**
- The Q3 prelims came out on 30 Oct: revenue EUR 605m, adjusted EBITDA EUR 103m. https://www.eqs-news.com/news/corporate/gerresheimer-reports-revenue-growth-and-stable-adjusted-ebitda-in-the-third-quarter-of-2026/83afe414-de16-4ac0-866f-77738cf14655_en
- The Q1 final matched its prelims.
- The Schott Pharma peer read is scored 0.0, because its two halves offset.

**Likely guidance change (`new_in_release`): the hunter expects none.** The release is the first word on how FY2026 landed.

**The takeover talks dominate the tape and are outside the window.**
- On 15 Dec the company confirmed talks with private-equity investors at an indicative price of around EUR 45 a share.
- The sealed spot is 38.52, with a 20-day run-up of +26.8% and 54.6% realised volatility.
- The LESSONS rule "in a live bid, results are noise" cut the guidance finding from −0.4 to −0.25.

**`language_note`:** "Börsen-Zeitung (German) carried the 1.55bn valuation, the BaFin review still not being closed and the argument that LBO debt would undo the deleveraging. The English wires and trade press carried only the 45-euro headline." The German half added context but no new number on this print.

**Bottom name / not ranked: ENET.**
- The issuer's RNS list has no notice of results for 2026-12-30: https://www.investegate.co.uk/company/ENET
- H1 2026 was reported on 2026-09-28, and FY results are due around June 2027.
- The RNS-calendar row that added this name was therefore wrong for this date.
- The 0.003p stock trades in one-tick steps, so its `abs_move_pct` of 10 is tick structure, not an event size.

## Every-day caveats

**Selection**
- `selection.method` is "all 2 eligible names (at or under the cap)". No random draw was needed.
- `by_market`: uk 1, de 1, every other market 0.
- `market_concentration`: the largest market is uk at 0.5, with 2 markets represented. A two-name day supports no pooled statement.

**Calendar sources**
- Read:
  - UK RNS forward calendar (3 dated for the target; it added ENET)
  - EQS events for de (1 dated; it added GXI)
  - Inderes and Nasdaq Nordic for se, dk and fi (0)
  - Euronext Oslo (0)
- Unavailable:
  - **Yahoo firm dates in all ten markets** ("quote endpoint failed on every batch")
  - **bankier for pl** (HTTP 403)

**Session**
- **Both names carry `session_unresolved`.** Each was defaulted to bmo, and the resolver measures both windows.
- GXI's past results releases came out at 07:30 and 09:04 CET, which points to bmo.

**Anchors**
- **`options` is null in all ten markets.** Europe runs in the anchor-less regime.
- The short registers resolved for de (Bundesanzeiger, as of 2026-12-28) and uk (FCA, as of 2026-12-25).
- **1 of 2 names carries `anchor_covered: true`:** GXI, at 3.19% net short across 4 holders, unchanged. ENET is not named on the FCA register, so its 0.0 is a truncated zero.

**Weak legs**
- **No names came from Spain or Poland.**
- **1 name came from Germany (GXI). Germany cannot reach `event_occurred: false`.**

**Measurement**
- `lean_vs_free_control_rho`: the most recent resolved European run is 2026-10-16, and it reports se 0.6 only. **No European run since 2026-10-16 has been resolved.**
- The lean's weights are priors borrowed from the US runs and measured nowhere in Europe.
- `history.basis`: GXI is `estimated_from_cadence`, a scale and not a record of dates. ENET is `observed_rns`.
- **Conviction floor:** no name is above it. Over the whole US sample, the sign below the floor was a coin flip.

**IBKR:** the handoff is written after this note. No name reaches `panel_pct` ≥ 70, so the executor's server should buy nothing for this session.

One day is not a result, and a one-name day even less so.

_This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone._
