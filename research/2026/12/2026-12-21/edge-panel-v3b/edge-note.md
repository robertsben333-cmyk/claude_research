# Stage E-P v3b — 2026-12-21 amc + 2026-12-22 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts. It places no orders.**
All four judges ran on their pinned agents with no fallback: Opus 5, Opus 5.5, Sonnet 5.5 and Fable 5.1. One day is an anecdote, and a two-name day is less than that. v3b is judged only pooled, by `v3b_compare.py`, after 20 run days.

**One name selected: RFIL short, `panel_pct` 84.4.** Three of four judges put it in their own top 20%; Sonnet 5.5 is on the same side at 56. Stage E-P selected RFIL short too, at 89.9.

## Universe
`api.nasdaq.com` timed out or returned an HTTP/2 INTERNAL_ERROR on every attempt, for the third day running. So the universe was built by hand:
- 17 amc names from finance.yahoo.com/calendar/earnings?day=2026-12-21. Only the first 25 of 35 rows could be read; the rows are sorted by market cap, so the unread ones are all under $6.1M. BMO, TAS, TNS and OTC rows were excluded.
- 1 bmo name, PAYX, from earningswhispers.com/calendar/20261222. Yahoo's page ignores its day parameter, so Earnings Whispers' confirmed list was the only Dec 22 source reached, and other bmo names may be missing.

That makes 18 names:
- **6 below the $200k turnover floor**, set aside in `baselines/_below_floor/`: BLIN CLGN DGNX GWH JOB PLCE.
- **2 confirmed** by the sweep from the companies' own releases, out of the 12 eligible: RFIL (amc today, call 16:30 ET) and PAYX (bmo 12-22, call 09:30 ET).
- **3 phantoms** contradicted by their own filings: DRVN, VZLA, OPHI.
- **7 shed as unconfirmed:** AVXL GSHD CNTY BZAI SIDU ZENA DAVA. These are late or restating filers, and none has announced a date.

Stage E-P's universe was larger (28 sealed, 19 eligible, using digrin.com as well), but its sweep also confirmed only RFIL and PAYX.

## Panel (judges as percentiles of their own range; side apart)
`panel_pct` is read against the v3b history, which is still mostly the 2026-11-14 seed copied from stage E-P. The "E-P scale" column reads the same v3b judges against stage E-P's history. The two three-part forecast columns are the judges' mean `p_clears_real_bar` and their most common `guide_direction`.

| # | ticker | sess | sel | panel_pct | side | sd | E-P scale | opus5 | opus55 | sonnet55 | fable51 | k | old score | p_clears (mean) | guide (mode) | searcher impact_sum | E[return] (80% band) | p_right | w_equal | w_tilt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | RFIL | amc 12-21 | **yes** | 84.4 | short | 16 | 85.0 | 98S* | 90S* | 56S | 92S* | 3 | -1.77 | 35 | no_guide (3/4) | +0.60 | +3.25% [+1.16, +5.25] | 0.64 | 1.0 | 1.0 |
| 2 | PAYX | bmo 12-22 | no | 16.8 | long | 6 | 15.9 | 13L | 10L | 20L | 24L | 0 | +0.31 | 48 | maintain (4/4) | -1.10 | +0.29% [-0.63, +0.81] | 0.56 | 0 | 0 |

`*` marks a judge's own top 20%.

`E[return]` translates the percentile into a return, using **stage E-P's calibration curve, not one fitted on v3b**. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50. Its out-of-sample record is weak (correlation +0.12 over 148 names), so it is not a forecast to size on. The weights are research only; nothing trades them.

## The selected name
**RFIL, short 84.4.** Every judge's case rests on the searcher's expectations block:
- the stock is up 22.7% in 5 sessions and 38.7% in 20, with no 8-K after 2026-09-16, no order release in 2026 and no insider buying (the only Form 4s are tax withholdings);
- it sold off on its last two beats: Q2 fell 9.3% and Q3 fell 12.3%;
- both covering analysts cut Q4 EPS from $0.27-0.28 to $0.20 and FY27 from $0.89 to $0.77 within the last month, with no sourced cause.

The judges expect a beat on the lowered consensus. They treat that as the base case and doubt it clears the real bar: mean `p_clears_real_bar` is 35, and a numeric guide is unlikely (no_guide 3/4).

The strongest case against:
- 710.5K shares short at 6.3 days to cover (11-30 settlement), on a thin tape;
- management said on the Q3 call that DAC sales would be "north of $10M and accelerating" and that they were "really bullish" on FY27, while the street models only +10% FY27 revenue;
- a 10-Q carrier receivables concentration.

Opus 5 discounted the upside-paid skew (-11.8) as retail call buying on 1,134 contracts of open interest. Sonnet 5.5 sized the move without much direction (47 p_up).

RFIL is thin (about $1.8M a day) and its options are wide. A headline return here is an upper bound on what size could get.

## Where the panel and the searcher disagree most
- **RFIL:** the searcher nets to +0.60 (p_up 51); the panel is selected short. The searcher logged the run-up at -1.5 and then offset it with the lowered EPS bar (+0.8) and the next guide (+1.0). The judges weight the run-up and the sold-beat history more heavily and the lowered bar less.
- **PAYX:** the searcher leans negative (-1.10, p_up 45). All four judges lean slightly long (52-55) on low expectations (every December rating a Hold or a Sell, a lag behind the S&P's week) and the 17 Nov J.P. Morgan conference remarks.

## Comparison with stage E-P (`edge-panel/edge-scores-panel.json`, read at the end)
- **Names both ranked:** 2 (RFIL, PAYX).
- **Selected:** RFIL in both, so the overlap is 1 of 1.
- **Spearman ρ** between the two `panel_pct_signed` columns is +1.00 over 2 names. With two names that is arithmetic, not evidence.
- **Side disagreement:** PAYX is long 16.8 in v3b and short 42.5 in E-P. Neither selects it.
- **Strength:** RFIL is short 84.4 in v3b against 89.9 in E-P.

## Hunts
- 2 hunts, both `search_complete: true`, both by the named agent `unpriced-searcher-v3b` with no fallback. Both carry the `expectations` and `next_guide` blocks and an `evidence_type` on every finding (RFIL 10 of 10, PAYX 11 of 11). No hunt is flagged `v3b fields missing`.
- No name clears the 2.8 conviction floor on `impact_sum`. The table above sorts by `panel_pct`; the searcher's own order is RFIL +0.60, PAYX -1.10.
- Option chains were live for both names (RFIL implied 24.6%, PAYX 8.1%), so the expected move was measured, not inferred.
- Nothing checked the findings. There is no adversary, and the key is not reproducible to better than its own size.

## Context: retail, search and volatility (not used for selection)
- RFIL: retail tilt 82 (≥50), search sparse, 20-day volatility 93% (≥58).
- PAYX: retail tilt 22, search quiet (0.29x), 20-day volatility 25%.

These labels are context only.

## What the numbers are not
- `expected_return_pct` is what names at a given percentile have earned, not a forecast.
- `p_up` is recorded and decides nothing.
- This stage trades nothing: no `alpaca_trade.py` call was made.
- V2 (grounded) was written at about 18:36 UTC, before the first print (RFIL, after 16:00 ET).

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
