# When is the panel right? Conditioning on the kind of name

**Answer: nothing we can see before the print tells us reliably when the panel is right.**
Of 33 features tested, none survives a correction for having looked at 33. No model that
lets the panel's strength depend on the name beats plain `panel_pct` out of sample; the
most flexible models ranked worst. The size rule written down on 13 November
($0.3bn to $10bn) kept its sign in the names since then, but the support is gone once
three names are removed. Do not add a filter on this evidence. Three rules are frozen
below for one test on December.

Data: `panel_discovery.csv` only, 14 October to 30 November. No December row, run or
outcome was opened. Return is `ret_strategy`: the traded window on the panel's side,
**gross of costs**. t-values are clustered by day, intervals resample whole days.
v2 = 186 names, 11 days. v3 = 374 names, 23 days (217 up to 12 Nov, 157 after).

## The base the conditions have to beat

| v3 | names / days | panel side | t | shorting the same names |
|---|---|---|---|---|
| all | 374 / 23 | +0.81% | 1.5 | +0.46% |
| `panel_pct` >= 60 | 133 / 21 | +3.14% | 2.6 | +1.97% |
| `panel_pct` >= 80 | 58 / 19 | +3.64% | 1.6 | +1.55% |

v2 earned nothing at any level (>= 60: +0.08%, 75 names). The panel only differs from
"short everything" on its longs, and the longs at >= 60 made +1.3% (59 names, t 0.8).
The gap to shorting the same names at >= 60 is +1.2 points [-1.9, +4.2], and zero without the three
largest moves. A win over blind shorting is not shown (last block of `costs_power.txt`).

## 1. The claims written down on 13 November, on the names after that date

These come from `../../../us-edge-where/report.md`, so 13 to 30 November is a real forward
test (157 names, 12 days). Group minus rest, at `panel_pct` >= 60:

| claim | v2 | v3 to 12 Nov | **forward, 13-30 Nov** | verdict |
|---|---|---|---|---|
| H1 cap $0.3-10bn | +7.0 | +4.9 | **+2.5 [-5.4, +9.7]**, 20 against 33 names | sign held, support not |
| H2 price $10-50 | +5.6 | +2.4 | **-4.0**, 13 against 41 | reversed |
| H3 side agrees with 5-day move | +2.7 | +2.8 | **+7.7 [-7.5, +18.6]**, 34 against 20 | same sign, far too noisy |
| H4 longs beat shorts | +3.3 | -0.6 | **-8.9 [-18.0, +1.0]**, 17 against 37 | reversed |
| H5 usable option chain | +1.0 | +2.1 | **-2.2 [-12.9, +9.7]**, 26 against 28 | reversed |
| H6 not Technology | +0.2 | +4.9 | **+8.9 [-0.6, +19.5]**, 42 against 12 | same sign, 12 tech names |

H1 in detail: the group made +4.17% a name (20 names, 8 days, t 2.0), but without its
three largest moves -0.75%, its median (+3.4%) is below that of the names it leaves out
(+4.5%), and with moves clipped at 15 points the gap is -0.7.

## 2. The scan: 33 features, two levels

Cap, volume, volatility, price, session, side, sector, history length, past reactions,
implied move, option spread, chain quality, implied over historical, skew, run-ups, last
reaction, 52-week high, day size, judge spread, number of findings and others, each as a
rank. The correction flips whole days and takes the largest |t| over the features.

- v3, all names: best is `expected_move` (t 2.9, family-wise p 0.20). At >= 60: Technology
  (t -2.5, family-wise p 0.48).
- v2 and v3 combined without pooling: best is the $0.3-10bn band at >= 60, family-wise
  p 0.21, almost all from v2, where it was found. Everything else is above 0.75.
- Session is flat (|t| below 0.8 on all names in every sample); history length leaned negative in v2
  (t -2.0) and is zero in v3. Sign differs between samples: side,
  volatility, implied over historical, chain quality, skew agreement, price-lean agreement.
- Sectors: the spread between v3 sector averages is what chance gives (Q 14.6 on 10 degrees
  of freedom). Partial pooling pulls Technology from -1.0% to -0.3%.

## 3. Walk-forward models

Each day predicted from earlier days only; 275 names, 18 days, 5 to 30 November. Ridge
strength chosen inside the training days. Trained on v3, and again on v2 plus v3.

| trained on v3 | within-day rho | top 20% a day, per name (58) | top 20% minus `panel_pct` |
|---|---|---|---|
| **`panel_pct` alone** | **+0.145** | +2.76% | |
| partly pooled groups (sector, cap, session x side) | +0.094 | +5.50% | +2.7 [+0.7, +5.9] |
| panel x 21 name features | +0.072 | +3.99% | +1.2 [-3.4, +6.4] |
| panel plus direct signals (run-up, skew, last reaction) | +0.077 | +3.45% | +0.7 [-2.2, +4.2] |
| all of it | +0.018 | +2.68% | -0.1 [-3.7, +3.8] |
| boosted trees | -0.013 | +1.00% | -1.8 [-5.7, +2.6] |
| shorting everything | | +0.39% (all names) | |

The one interval above zero, pooled groups, is one of 14 model runs, ranks the day worse than
`panel_pct`, and turns to -1.0 when v2 is added to its training days. I do not count it.

**Ranking on `panel_pct` x expected move** needs no fitting and looked useful (+5.2%). Over
all v3 days it adds +0.8 points [-1.6, +3.3], v2 goes the other way (-0.9), and per unit of
expected move it earns slightly less (0.35 against 0.38). It buys bigger movers, not
better calls.

## 4. What this means

- December cannot settle this. At `panel_pct` >= 60 a return has a standard deviation of 15
  points, so 100 names detect a gap of about 9 points and 400 names one of about 4.4. A
  December "no" is therefore weak and a December "yes" needs the robust checks too.
- Costs are not measured. The order files hold 77 entry quotes, but they show a median
  spread of 2.35% for companies above $10bn, which is not credible, so I did not subtract
  them. What they do suggest is that names trading under $2m a day are the expensive end.

## Frozen rules for December

Score `ret_strategy`; names with four judges, not pending; day-clustered. All three were
chosen after seeing the data, so test them as a family of three (one-sided p < 0.017 each).
**Pass** needs all of: gap above zero at that level, still above zero after removing the three
largest |moves| in the tested set, and group median above the rest's median.

- **F1 size.** `panel_pct` >= 60. Group: 3e8 <= `market_cap_usd` < 1e10. Rest: all others with a cap.
- **F2 not Technology.** `panel_pct` >= 60. Group: `sector` != 'Technology' (missing counts as not).
- **F3 agrees with the week.** `panel_pct` >= 60. Group: `panel_side` x `run_up_5d` > 0. Rest: <= 0.

Expected to stay null, report once each:

- **N1.** Top 20% a day (rounded up) by `panel_pct` x `expected_move` does not beat top 20% by
  `panel_pct` on mean `ret_strategy` / `expected_move`. If `expected_move` is missing use
  `realised_vol_20d`/15.87 x 2.2, else 9.3; clip to 2-25.
- **N2.** Longs minus shorts, and amc minus bmo, at `panel_pct` >= 60: interval includes zero.

## What was tried

About 170 looks: 18 frozen-claim cells (6 claims, 3 levels), 132 scan cells (33 features, 2
levels, 2 metrics, each also shown per sample), 14 model runs, 3 no-fit rankers, 5
selection keys. Scripts: `cuts.py` (25 s), `models.py` (27 s), `follow.py`,
`costs_power.py`; each prints to the `.txt` beside it. `retail_tilt` is a percentile over the
whole ledger, so it carries a little hindsight; it showed nothing.
