# Stage E-P v3b — 2026-12-10 amc + 2026-12-11 bmo

**This is stage E-P v3b: Opus 5.5 searchers (unpriced-searcher-v3b) and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models (claude-opus-5, claude-opus-5-5, claude-sonnet-5-5, claude-fable-5-1, each reported its own id). One day is an anecdote; v3b is judged only by `v3b_compare.py`, pooled, at 20 and 30 run days.

8 names in the window, 8 confirmed by the sweep, 8 hunted, 8 complete (`search_complete: true`, none retried), **8 of 8 hunts carry the v3b fields** (expectations, next_guide, evidence_type on every item). 30 time-not-supplied rows checked with `session_resolve.py`: 1 killed, 29 carried, none confirmed; not hunted. MITK and CMTL sessions read amc but were not settled from a company source.

## Panel (own v3b history; selection: panel_pct >= 80 with all four judges)

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | pct on E-P scale | mean p_clears_real_bar | guide (mode) | searcher impact_sum | E[return] (80% band) | P(right) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PL | amc | **yes** | 82 | short | 8 | 89S* | 72S | 90S* | 76S | 83 | 39.5 | maintain | +1.30 | +2.87% [+0.84, +4.84] | 0.62 |
| 2 | CMTL | amc | | 77 | long | 6 | 74L | 80L | 86L* | 69L | 78 | 46.8 | no_guide | +2.00 | +2.25% [+0.47, +4.12] | 0.58 |
| 3 | MITK | amc | | 64 | long | 20 | 52L | 36L | 78L | 87L* | 64 | 52.5 | initiate | +2.40 | +1.07% [-0.01, +2.63] | 0.56 |
| 4 | SFIX | amc | | 57 | short | 16 | 60S | 44S | 82S* | 43S | 56 | 40.8 | maintain | +0.30 | +0.59% [-0.21, +2.07] | 0.56 |
| 5 | LAKE | amc | | 38 | long | 28 | 76L | 0- | 44L | 30L | 35 | 47.2 | no_guide | +1.30 | +0.29% | 0.56 |
| 6 | JOUT | bmo | | 14 | long | 10 | 14L | 6L | 32L | 6L | 14 | 51.8 | no_guide | +0.60 | +0.29% | 0.56 |
| 7 | RH | amc | | 13 | long | 53 | 16S | 85L* | 55S | 40L | 15 | 48.8 | cut | +1.00 | +0.29% | 0.56 |
| 8 | COST | amc | | 7 | short | 2 | 10S | 6S | 6S | 6S | 6 | 46.2 | no_guide | -0.50 | +0.29% | 0.56 |

Judges' percentiles are each judge's own range (`*` = in its own top 20%). `expected_return_pct` is **stage E-P's calibration curve**, not one fitted on v3b: what names at that percentile have earned, gross, scorebord window, flat at about +0.3% below 50, with a weak out-of-sample record (+0.12 correlation). It is the translation of the percentile, not a forecast. The v3b history is still mostly the frozen E-P seed, so both scales read almost the same today.

## The selected name

**PL short (panel_pct 82).** All four judges short; Opus 5 and Sonnet 5.5 in their own top 20%. The evidence they lean on: the FY27 range implies a Q4 of about +42% y/y after a Q3 guided at +27%; RPO fell from $816m to $753m and backlog from about $906m to $815m between Q1 and Q2; net dollar retention fell from 113% to 109%; only seven-figure or undisclosed awards since 3 Sep; both FY27 beats were sold (−26% in June); and the stock ran about 19% in the two sessions into the print. The strongest case against: management has raised the low end of the range at every print and beaten its own quarterly guide each time, shorts are building (13% of float), call skew is rich, and the same quarter last year moved +35%. Note the searcher itself summed **+1.30** on this name: the panel and the searcher disagree on side.

## Where panel and searcher disagree most
- PL: searcher +1.30, panel 82 short.
- RH: searcher +1.00, panel split (Opus 5.5 85L, Opus 5 16S, Sonnet 55S), sd 53, net 13 long.
- LAKE: searcher +1.30, panel 38 (Opus 5.5 exactly 0).

## Comparison with stage E-P (from <RUN>/edge-panel/edge-scores-panel.json)
```
names both ranked: 7 ['COST', 'JOUT', 'LAKE', 'MITK', 'PL', 'RH', 'SFIX'] | only v3b: ['CMTL'] | only E-P: []
selected v3b: ['PL'] | selected E-P: [] | overlap: []
Spearman rho, panel_pct_signed v3b vs E-P on 7 names: 0.286
ticker  v3b_signed  v3b_epscale  E-P_signed
PL        -81.8      -82.6       -7.5  SELECTION differs
MITK      +63.5      +64.4      +29.1  
SFIX      -57.4      -56.2      +43.9  SIDE differs
LAKE      +37.5      +35.4      +42.6  
JOUT      +14.2      +14.4      +25.1  
RH        +13.2      +14.8      +55.5  
COST       -6.8       -5.8       +2.4  SIDE differs
```
CMTL is not in stage E-P's ranking ("no hunt"). Stage E-P selected nothing today; v3b selected PL, which E-P has at −7.5 (near zero). Sides differ on SFIX and COST.

## Searcher ranking (impact_sum) and context
**Stage E-P v3b (searcher), 2026-12-10**: ranked on `impact_sum` (version 2, each finding sized on its own); conviction floor 2.8 applies to it only.
V2 at `session_close`, matrix as of 2026-12-10T18:12:50+00:00.
Brackets: percentile of |value| among reference names sized by Opus 5.5 (impact_sum n=1119, impact_scaled n=1168): live runs to date plus the blind re-judges, September Opus 5.5 hunts left out. Scale, not rank.

| # | ticker | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up | V2 grounded | retail ≥50 | search quiet | vol ≥58 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | MITK | amc | **+2.40** (p94) | no | +1.15 (p90) | 11.5 | 55 | +4.34 | yes (68) | n/a (sparse) | yes (73) |
| 2 | CMTL | amc | **+2.00** (p92) | no | +0.96 (p87) | 16.0 | 53 | +4.93 | yes (82) | n/a (failed) | yes (80) |
| 3 | LAKE | amc | **+1.30** (p82) | no | +0.68 (p77) | 17.0 | 52 | +2.67 | yes (75) | n/a (sparse) | yes (77) |
| 4 | PL | amc | **+1.30** (p82) | no | +1.02 (p88) | 17.0 | 53 | +3.23 | yes (69) | n/a (sparse) | yes (82) |
| 5 | RH | amc | **+1.00** (p74) | no | +0.54 (p69) | 13.5 | 52 | +0.99 | yes (63) | yes (0.94x) | yes (59) |
| 6 | JOUT | bmo | **+0.60** (p55) | no | +0.18 (p32) | 4.5 | 52 | +0.50 | no (43) | n/a (sparse) | no (34) |
| 7 | SFIX | amc | **+0.30** (p33) | no | -0.60 (p73) | 15.0 | 48 | -0.43 | yes (76) | yes (0.90x) | no (52) |
| 8 | COST | amc | **-0.50** (p48) | no | +0.12 (p24) | 3.0 | 52 | -0.15 | no (10) | yes (0.80x) | no (13) |

`session` is when the print lands: `amc` after the close, `bmo` before the open; `?` = not confirmed by the sweep, `n/a` = no print (stage R).
`impact_scaled` is the hunter's second, separate measurement, (2·p_up/100 − 1)·abs_move. It is not the key and is never pooled with it.
`retail`, `search` and `vol` are context for the reader, shown for every name whatever its score: retail tilt ≥ 50, a Google search spike under 1.0x on the last complete day, and 20-day realised volatility ≥ 58% annualised. Nothing ranks, selects, sizes or trades on them.

0 of 8 clear the 2.8 conviction floor. Sign balance of the searcher's sums: 7 positive, 1 negative. Nothing checked the findings for factual error (no adversary). Option chains: 6 of 8 baselines use an option straddle; CMTL and JOUT fall back to the median historical reaction; several chains were wide (LAKE, SFIX ATM spreads above 50% of mid). Three baselines (COST, PL, RH) were sealed after Yahoo 429 retries, before any searcher launched.

## What the numbers are not
The expected return and `p_right` are stage E-P's curve at that percentile, not a forecast to size on; certainty (`p_up`) decides nothing; the three-part forecast is recorded beside the numbers and decides nothing. This stage places no orders.

This is a forecasting exercise over public information, not investment advice.
