# Stage E-P v3b — 2026-12-15 amc + 2026-12-16 bmo

**This is stage E-P v3b: Opus 5.5 searchers (unpriced-searcher-v3b) and four blind judges on the v3b prompts, no orders.** All four judges ran as their registered agents, pinned to claude-opus-5, claude-opus-5-5, claude-sonnet-5-5 and claude-fable-5-1 (none wrote its model id into its output). One day is an anecdote; v3b is judged only by `v3b_compare.py`, pooled, at 20 and 30 run days.

7 names in the window (HEI.A folded into HEI), 7 confirmed by the sweep with a company source for every session, 7 hunted, 7 complete (`search_complete: true`, none retried, none shed), **7 of 7 hunts carry the v3b fields** (expectations, next_guide, evidence_type on every item). **No name selected** (top panel_pct 69, JBL long).

## Panel (own v3b history; selection: panel_pct >= 80 with all four judges)

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | pct on E-P scale | mean p_clears_real_bar | guide (mode) | searcher impact_sum | E[return] (80% band) | P(right) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | JBL | bmo | | 69 | long | 5 | 72L | 60L | 70L | 72L | 71 | 53.5 | raise | +0.30 | +1.46% [+0.18, +3.13] | 0.56 |
| 2 | HEI | amc | | 50 | short | 22 | 56S | 14S | 70S | 62S | 50 | 42.0 | initiate | -0.50 | +0.30% [-0.42, +1.46] | 0.56 |
| 3 | ABM | bmo | | 44 | long | 12 | 38L | 52L | 26L | 58L | 44 | 50.8 | initiate | +1.80 | +0.29% | 0.56 |
| 4 | WOR | amc | | 35 | long | 16 | 32L | 48L | 11L | 51L | 35 | 53.0 | no_guide | +1.65 | +0.29% | 0.56 |
| 5 | NDSN | amc | | 22 | short | 9 | 11S | 30S | 18S | 32S | 23 | 42.0 | initiate | -0.20 | +0.29% | 0.56 |
| 6 | GNSS | amc | | 1 | short | 32 | 36S | 24S | 46L | 10L | 3 | 44.2 | initiate | +0.30 | +0.29% | 0.56 |
| 7 | TTC | bmo | | 0 | long | 24 | 32L | 18S | 26S | 14L | 1 | 47.5 | initiate | +0.30 | +0.29% | 0.56 |

Judges' percentiles are each judge's own range (no judge put any name in its own top 20% today). `expected_return_pct` is **stage E-P's calibration curve**, not one fitted on v3b: what names at that percentile have earned, gross, scorebord window, flat at about +0.3% below 50, with a weak out-of-sample record (+0.12 correlation). It is the translation of the percentile, not a forecast. The v3b history is still mostly the frozen E-P seed, so both scales read almost the same.

## Selected names
None. The nearest is **JBL long at 69**, four of four judges long and tightly agreed (sd 5). What they lean on: Amazon and Oracle capex well above expectations since Jabil last guided, every EMS peer (Flex, Celestica) raising since 30 Sep, estimates up about 6% while the stock fell about 23% on sector days. The case against: the whisper ($4.20) sits at the top of the guide, the last beat-and-raise fell 10% on margin, free cash flow and inventory, and the 25-delta put skew is +27 vol points.

## Where panel and searcher disagree most
- ABM: searcher +1.80 (its largest), panel only 44 long; Sonnet 5.5 at 26.
- WOR: searcher +1.65, panel 35 long; Sonnet 5.5 at 11.
- HEI: searcher -0.50 (small), panel 50 short; the judges weight the +21% run into the print more than the searcher did.

## Comparison with stage E-P (from <RUN>/edge-panel/edge-scores-panel.json)
```
names both ranked: 7 ['ABM', 'GNSS', 'HEI', 'JBL', 'NDSN', 'TTC', 'WOR'] | only v3b: [] | only E-P: []
selected v3b: [] | selected E-P: [] | overlap: []
Spearman rho, panel_pct_signed v3b vs E-P on 7 names: 0.321
ticker  v3b_signed  v3b_epscale  E-P_signed
JBL         +68.8        +70.6      +62.4  
HEI         -50.1        -49.8      +19.9  SIDE differs
ABM         +43.6        +43.8      -20.1  SIDE differs
WOR         +35.4        +34.6      +33.6  
NDSN        -22.5        -23.0       -7.0  
GNSS         -0.8         -2.9      -59.4  
TTC          +0.4         -0.8      -51.8  SIDE differs
```
Neither stage selected a name. Sides differ on HEI (v3b short, E-P long), ABM (v3b long, E-P short) and TTC (v3b at zero, E-P -51.8). The largest gap is GNSS and TTC, which E-P has as clear shorts and v3b at zero.

## Searcher ranking (impact_sum) and context
**Stage E-P v3b (searcher), 2026-12-15**: ranked on `impact_sum` (version 2, each finding sized on its own); conviction floor 2.8 applies to it only.
V2 at `session_close`, matrix as of 2026-12-15T18:11:47+00:00.
Brackets: percentile of |value| among reference names sized by Opus 5.5 (impact_sum n=1124, impact_scaled n=1175): live runs to date plus the blind re-judges, September Opus 5.5 hunts left out. Scale, not rank.

| # | ticker | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up | V2 grounded | retail ≥50 | search quiet | vol ≥58 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ABM | bmo | **+1.80** (p90) | no | +0.75 (p80) | 7.5 | 55 | +0.73 | no (31) | n/a (sparse) | no (18) |
| 2 | WOR | amc | **+1.65** (p88) | no | +0.33 (p51) | 5.5 | 53 | +0.93 | no (36) | n/a (sparse) | no (32) |
| 3 | GNSS | amc | **+0.30** (p33) | no | +0.00 (p7) | 7.0 | 50 | +0.27 | yes (70) | n/a (sparse) | yes (69) |
| 4 | JBL | bmo | **+0.30** (p33) | no | +0.30 (p47) | 7.5 | 52 | +1.67 | no (43) | yes (0.90x) | yes (61) |
| 5 | TTC | bmo | **+0.30** (p33) | no | +0.00 (p7) | 6.0 | 50 | +0.05 | no (28) | n/a (sparse) | no (23) |
| 6 | NDSN | amc | **-0.20** (p23) | no | -0.20 (p36) | 5.0 | 48 | -0.18 | no (27) | no (1.00x) | no (33) |
| 7 | HEI | amc | **-0.50** (p48) | no | +0.15 (p28) | 7.5 | 51 | -0.91 | no (20) | n/a (sparse) | no (31) |

`session` is when the print lands: `amc` after the close, `bmo` before the open; `?` = not confirmed by the sweep, `n/a` = no print (stage R).
`impact_scaled` is the hunter's second, separate measurement, (2·p_up/100 − 1)·abs_move. It is not the key and is never pooled with it.
`retail`, `search` and `vol` are context for the reader, shown for every name whatever its score: retail tilt ≥ 50, a Google search spike under 1.0x on the last complete day, and 20-day realised volatility ≥ 58% annualised. Nothing ranks, selects, sizes or trades on them.

0 of 7 clear the 2.8 conviction floor. Nothing checked the findings for factual error (no adversary). All seven baselines have an option-implied move except GNSS (no usable chain; turnover about $75k a day, below the $200k floor). Thin chains on WOR and ABM (ATM spreads 29% and 44% of mid). HEI's baseline was sealed on the third try after Yahoo bars HTTPErrors, before any searcher launched. The sweep flagged WOR's baseline reaction history as untrustworthy (paired 8-K 2.02 filings); its searcher rebuilt the history from the four confirmed releases.

## What the numbers are not
The expected return and `p_right` are stage E-P's curve at that percentile, not a forecast to size on; certainty (`p_up`) decides nothing; the three-part forecast is recorded beside the numbers and decides nothing. This stage places no orders.

This is a forecasting exercise over public information, not investment advice.
