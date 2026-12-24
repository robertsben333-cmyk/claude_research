# Move size: who forecasts it, is the option price right, and can it be traded?

Discovery only: 560 names, 34 run days, 2026-10-14 to 2026-11-30. No December row, run folder or
outcome was opened. Brackets are 95% day-bootstrap intervals. "Move" is close to close unless stated.

## Answer

1. **The option market overstates the move by about a fifth.** Realised |move| is 0.82 of the implied
   move [0.74, 0.92] (347 names, 33 days); 0.80 without the three largest moves; 0.79 / 0.81 / 0.91 in
   v2 / v3_dev / v3_nov (the last interval includes 1).
2. **That does not make a general trade.** Buying loses 36% of premium after the spread [-42, -30].
   Selling everything loses 17%, because crossing the quoted spread twice costs 26% of premium
   against a 10% gross gain. One narrow short arm is a lead (below).
3. **The judges tie with the option price and clearly beat the historical median.** Where a usable
   implied move exists they add nothing in walk-forward. Where it does not (38% of names), they are the best number we have.
4. **The baseline's `expected_move_pct` is on two scales.** It is 1.2x too high when it comes from
   options and 1.5x too low when it falls back on the historical median: a 1.8x gap between two groups of names in the same day.
5. **Sizing positions on the forecast did not improve the book measurably.** It is useful for stating the day's risk.

## Forecast quality

323 names, 30 days, with implied move, history and realised volatility all present:

| forecast | within-day rho with abs(move) | walk-forward gamma deviance, minus implied (251 names, 24 days; lower is better) |
|---|---|---|
| implied move | +0.33 [+0.23, +0.42] | 0 |
| four judges, geometric mean | +0.37 [+0.27, +0.46] | +0.002 [-0.035, +0.034] |
| searcher | +0.34 [+0.26, +0.43] | +0.021 [-0.024, +0.059] |
| historical median | +0.11 [-0.03, +0.24] | +0.494 [+0.298, +0.755] |
| geometric mean of implied and judges | +0.36 (scored days) | -0.011 [-0.031, +0.006] |
| fitted implied + judges | +0.34 (scored days) | +0.026 [-0.030, +0.083] |

- Judges minus implied in rho: +0.04 [-0.06, +0.14]. The judges mostly copy the anchor (log
  correlation 0.88, 56% within 10% of it).
- In sample a regression gives the judges weight beside the implied move (z 3.6). It does not survive
  walk-forward, and the disagreement signal fades: +0.21 in v2, +0.10 in v3_dev, -0.03 in v3_nov.
- **No usable implied move** (157 names, 28 days): the judges beat the history on deviance, -0.49
  [-0.92, -0.19] walk-forward (131 names, 22 days). On absolute error they only tie, -0.20
  [-0.93, +0.44]: the gain is in not badly underestimating names, not in the typical miss.
  29% of these names move more than twice the history figure, against 14% for the judges.
- For the traded window, multiply the judges' size by 0.66 (amc) or 0.88 (bmo).

## The straddle

Bought or sold at the sealed mid (about 13:08 ET), marked at the close of the reaction day. The exit
quote is **not observed**: remaining life is valued at the pre-print realised volatility (k = 1), so
k = 1.3 is shown as a check. `atm_spread` is the worse leg's full width, so the cost is an upper bound.

| arm | names / days | short, gross | short, net | win | worst |
|---|---|---|---|---|---|
| all | 354 / 33 | +10% | -17% [-27, -8] | 49% | -306% |
| spread 0.10 or less | 51 / 22 | +15% | +9% [+1, +18]; **-1% at k = 1.3** | 67% | -106% |
| spread 0.10-0.20 | 122 / 30 | +12% | -1% [-11, +7] | 62% | -238% |
| spread 0.20-0.35 | 92 / 29 | +7% | -18% [-35, -4] | 47% | -237% |
| spread above 0.35 | 89 / 29 | +6% | -46% [-70, -28] | 25% | -306% |
| expires on the reaction day | 25 / 6 | +39% [+29, +49] | +23% [+14, +36] | 80% | -126% |

Figures are percent of premium. Break-even for the short is a spread near 0.10 of mid.

- **Where it is too high:** amc 0.76 against bmo 0.91; caps above $10bn 0.79, $2-10bn 0.76, below $2bn 0.92.
  Where the judges sit at or below the implied move, 0.69; where they sit more than 10% above it, 0.98.
  That sorting does not beat the spread (net +8% [-6, +22] at spreads up to 0.20).
- **The lead is the last row.** Its payoff is exact, so no volatility assumption is involved. But it is
  six Thursdays, one of about 30 cuts, picked after looking. On day means it is t of about 2.9 on 5
  degrees of freedom, which does not survive that many looks. The two-session bucket next to it loses
  (net -12%), which argues for luck. The naked short lost 126% of premium on TMDX.
- **Not measured:** real fills, margin, early assignment, and gaps larger than this sample holds. Do not trade it on this evidence.

## Sizing

Panel at 80 or higher, capped at 50% a name (97 names, 30 days): equal weight, the live weight and
1/size all give a day mean of +1.7 to +1.8 with sd 9.4 to 9.6. Differences in mean over sd span zero in all four
books tried. With one to three names a day the cap decides the weights. Uncapped, 1/size cut the worst
day from -33% to -19%, which is one event (AMBR).

- Scaling gross exposure to a predicted 5% day risk cuts the sd from 10.9 to 6.1 and the mean from +2.5
  to +1.4. That is less exposure, not better trades.
- The forecast does state risk correctly: realised day risk is 1.05 to 1.07 times the prediction from the judges' sizes.
- `panel_pct` is partly a size ranking: rho with the judges' move size is +0.39 [+0.32, +0.46], against
  +0.06 (v2) and +0.10 (v3) with the signed return. A high percentile also means "a big mover".

## What to do

- Report the calibrated size: 0.82 x implied where usable, else 1.09 x the judges' mean. Keep the raw fields.
- `v3b_compare.py` divides moves by `expected_move_pct`, so its primary measure inherits the 1.8x gap.
  Leave the pre-registered measure alone; add a second read on the calibrated scale.
- Seal both legs' bid and ask, and record one exit quote. Without that no straddle question can be settled.

## Frozen for December

`python3 frozen_test.py panel_all.csv 2026-12-31 2026-12-01`, once. Pass rules are printed on each line.

| id | rule | discovery |
|---|---|---|
| M1 | sum abs(mv_close) / sum event_implied below 1 (upper bound) | 0.82 [0.74, 0.92] |
| M2a | same ratio on the history median, no usable implied, above 1 (lower bound) | 1.47 [1.26, 1.71] |
| M2b | there, deviance of 1.09 x judges minus 1.47 x history below 0 (upper bound) | -0.39 [-0.70, -0.15] |
| M3 | null: 0.81 x judges is not better than 0.82 x implied | -0.06 [-0.14, 0.00] |
| M4 | long straddle, all names, net below 0 (upper bound) | -36% [-42, -30] |
| M5 | short, spread 0.10 or less, net above 0 at k = 1 and 1.3 | fails at 1.3 |
| M5x | short, expiry on the reaction day, net above 0 (lower bound), 3 or more run days | +23% [+14, +36] |
| M6 | null: 1/size weights and risk-scaled gross do not improve mean over sd | spans 0 |
| M7 | rho(panel_pct, judges' size), lower bound above 0.2 | +0.39 [+0.32, +0.46] |

M3 uses constants fitted on the whole discovery sample and sits on the edge of zero; the walk-forward version is flat.

About 190 variants were tried: 9 forecasts across up to 6 samples, 13 combinations, 30 straddle cuts at 3
volatility settings, 7 weightings on 4 books, and 2 exposure rules. No interval is corrected for that.
M1, M2a and M4 are large enough not to depend on it; M5 and M5x are not.

Scripts: `load.py`, `stats.py`, `forecast.py`, `combine.py`, `straddle.py`, `expiry_day.py`, `sizing.py`,
`frozen_test.py`; each prints its `out_*.txt`. One name was dropped from the straddles (CYPH, 2026-11-13: sealed spot and
close do not match). This is research, not investment advice.
