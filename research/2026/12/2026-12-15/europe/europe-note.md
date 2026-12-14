# Stage EU — Europe ranking for 2026-12-15 (Tuesday)

Sealed Monday 2026-12-14, around 14:40 UTC, while the European markets were still open. Each sealed spot is an intraday price, not a close.

**Answer first.** Two names are ranked and one row is a phantom.
- Both ranked names lean mildly negative, and neither is above the 2.8 conviction floor.
- The four-judge panel puts PAAL B (Per Aarsleff) at `panel_pct` 74, short, with all four judges present. That clears the IBKR executor's bar (>= 70 with four judges), so PAAL B goes into the handoff.
- No name meets the 3-of-4 consensus selection: only one judge has either name in its own top 20%.

| # | ticker | market | company | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | RWS | uk | RWS Holdings | bmo | **-0.20** (p23) | no | -0.32 | 8.0 | 48 |
| 2 | PAAL_B | dk | Per Aarsleff Holding B | bmo? (hunter confirms bmo) | **-1.60** (p88) | no | -0.48 | 8.0 | 47 |
| – | GSF | uk | Gore Street Energy Storage Fund | — | not ranked | | | | |

`ranking_key` = `impact_sum` (version 2).

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran, and none needed a fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | PAAL_B | no | 74 | short | 9 | 66S | 72S | 89S* | 69S | 1 | -0.69 | -1.60 |
| 2 | RWS | no | 46 | short | 45 | 88S* | 72S | 29L | 53S | 1 | -0.60 | -0.20 |

- **No name was selected.** Consensus selection needs 3 of 4 judges in their own top 20%, and each name had one.
- **PAAL B passes the executor's separate rule** (`panel_pct` >= 70 with four judges, side from the panel). This is a fourth judge agreeing at a modest level, not a strong call:
  - All four judges are short, at the 66th to 89th percentile of their own ranges.
  - The `p_up` values are 44–47.
  - The evidence is inference about the margin in the first FY26/27 guide, against a FY27 bar taken from a single aggregator.
- **RWS splits the panel** (sd 45). Opus 5 is short at its 88th percentile and Sonnet 5.5 is long at its 29th. The panel and the hunter agree on sign for both names.
- **What these numbers are not:**
  - `panel_score` ranks and does not forecast.
  - There is no `expected_edge_pct` off the US.
  - `p_up` is recorded and decides nothing.
  - The member scales are still mostly the frozen E-P seed until Europe has about 200 panel names of its own.
  - The EU panel has no measured edge (2026-10-21: ρ +0.22, p 0.19 on 45 names).

**IBKR handoff.** PAAL B, short, `panel_pct` 74. The operator's server sizes and places the order; see `ibkr-handoff.json` and the `eu-ibkr-log` branch.

## Top and bottom

**PAAL B, −1.60.**
- **Event and session:** the 2025/26 annual report is due on 15 Dec, set by the issuer's own financial calendar of 22 Sep. Every prior annual report went out between 07:36 and 07:48 CET, so the session is bmo.
- **FY25/26 is bounded.** The 5.0–5.3% margin guide was kept on 26 Aug (https://view.news.eu.nasdaq.com/view?id=b5a618c069ab5be65dc61fffee44417a2&lang=en&src=listed). No inside-information adjustment followed, and this company habitually pre-announces upgrades.
- **The move is the first FY26/27 guide.** The biggest finding (−0.5) is margin dilution: CG Jensen / Adserballe & Knudsen earn about 2.6% and are now in for a full year, and Rent-Tech is consolidated from 1 Dec. The FY27 consensus is internally inconsistent: revenue of DKK 28.5bn implies almost no organic growth while EPS is +13.6% (https://stockanalysis.com/quote/cph/PAAL.B/forecast/).
- **Other negatives:**
  - Oil costs the company says it can only partly pass on (−0.6, https://view.news.eu.nasdaq.com/view?id=bde4c2dd3a9eb22b473dee08c774a457e&lang=en&src=listed).
  - Solvency of 30.2% against the 35% target, which makes a buyback unlikely (−0.3).
  - The Fehmarnbelt tail (−0.3).
- **The case against:** the stock has risen on 4 of its last 5 annual-report days (+8.4, +16.0, −1.8, +3.6, +6.1%).

**RWS, −0.20.**
- **FY26 was pre-released on 27 Oct**, so the reported year is worth about zero (https://www.investegate.co.uk/announcement/rns/rws-holdings--rws/trading-statement/9842326).
- **The FY27 guide and current trading pull both ways:**
  - **Positive (+1.5):** management's line that sales investment "is intended to support improved organic growth in FY27".
  - **Negative (−2.0):** the H1 7% / FY 3% organic split implies H2 FY26 at about −1%. H1 FY27 therefore laps the exceptional TrainAI half (https://www.investegate.co.uk/announcement/rns/rws-holdings--rws/half-year-financial-report/9612324).
- **Positioning:** the FCA net short is 2.03% and covering, held by quant and market-making books.

**GSF, not ranked (a phantom row).** The interim results went out at 07:00 on 2026-12-14, the window of yesterday's run (https://www.investegate.co.uk/announcement/rns/gore-street-energy-storage-fund--gsf/half-year-financial-report/9922610). The 15 December row in the calendar is the chair succession, not a results date.
- The sealed spot of 39.56p already reflects a fall of about 18% on the interims.
- The one dated item inside this window is the expiry on 15 Dec of Saba's cash-settled swap over 11.08% of the shares. The hunter sized it at 0.0 because the sign is unknown.
- It should be killed with `event_occurred: false` for this date.

## The day, and its limits

- **Selection:** 9 scheduled, 3 eligible above $100k a day, all 3 hunted. The cap of 20 was not reached, so the random draw was not needed.
  - By market: uk 2, dk 1, the other eight 0.
  - `market_concentration`: the largest market is uk at 0.67, with 2 markets represented.
- **Calendar sources:** RWS from vendor + RNS; GSF from RNS alone (the phantom); PAAL B from vendor + Inderes.
  - **Yahoo's calendar endpoint failed on every batch in all ten markets.**
  - bankier (PL) was unavailable.
- **Unresolved sessions:** PAAL B and GSF were sealed `session_unresolved`. The PAAL B hunter settled bmo from the issuer's own release timestamps.
- **No option anchor:** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ=+0.073, p=0.45 over 104 events on the sealed corpus).
- **Short registers:** the uk (2026-12-11) and dk (27-11-2026) registers read. 2 of 3 names are `anchor_covered`:
  - RWS: 2.03%, covering.
  - GSF: 0.2%.
  - PAAL B: the register was read but names no position. That is a truncated zero, not an anchor, and Denmark's register publishes from 0.1%.
- **Spain/Poland:** 0 names. **Germany:** 0 names.
- **`lean_vs_free_control_rho`:** the last resolved European run is 2026-10-16 (se 0.60), so there is nothing for uk or dk. The lean's weights are priors borrowed from the US runs and have been measured nowhere in Europe.
- **History basis:**
  - PAAL B's history is an **estimated** cadence: a scale, not dates. The hunter notes its 1.57% median understates the move seen on annual-report days.
  - RWS and GSF are `observed_rns`.
- **Above `conviction_floor` (2.8):** none. Over the whole US sample the sign was a coin flip below the floor.
- **`already_public` / `new_in_release` by name:**
  - **RWS:** FY26 already pre-released. The new items are the FY27 guide with Acolad, Oct–Nov trading and the first Acolad integration numbers.
  - **PAAL B:** FY25/26 is inside a kept guide. The new items are the first FY26/27 guide, cash flow and the dividend or buyback.
- **`language_note`:**
  - PAAL B: Swedish Finwire telegrams carried the two pre-print target changes (SEB cut to DKK 995, DNB Carnegie raised to 1,070). The original quote: "SEB sänker riktkursen för Per Aarsleff till 995 danska kronor (1 050), upprepar köp". The Danish DI Byggeri forecast and Ingeniøren's Femern reporting were also local-only.
  - RWS and GSF: the domestic sources added nothing the English ones did not already carry.
- **One day is not a result.** Two ranked names cannot say anything on their own; judge this day only pooled.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
