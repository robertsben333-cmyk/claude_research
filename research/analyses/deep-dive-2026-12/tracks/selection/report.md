# Selection and sizing of the stage E-P book

**Answer.** The size is ahead of the evidence, and the 80 line buys nothing that a 70 line does not.
On the current prompts (v3: 374 names, 23 run days, 29 Oct to 30 Nov) the book made money and survives
costs of 1%. On the previous prompts (v2: 186 names, 11 days) the same rules made nothing. Buy every
name at `panel_pct` >= 70, equal weight, and cap a name at **10%** of equity, not 50%, until the edge is
better known. That keeps about 35% of the account at work. If the true net edge is zero, today's rule
loses half the account within 250 run days in about two of three simulated paths; the 10% cap does
so in about 5 to 11%. If the net edge is 1% a trade, the 10% cap still about doubles the account.

Returns are the traded window, on the panel's side. Intervals are 95% bootstraps over days. "Borrowable"
drops the shorts Alpaca refused to lend. December was not opened. About 65 variants were tried on v3.

## 1. Threshold and bands (per name, gross, borrowable)

| band | v2 mean (n names, n days) | v3 mean [95%] (n names, n days) | v3 median |
|---|---|---|---|
| 0-60 | -1.41 (110, 11) | -0.62 [-1.69, +0.56] (238, 22) | 0.00 |
| 60-70 | +1.20 (15, 8) | +1.25 [-2.55, +4.89] (37, 18) | +0.85 |
| 70-80 | +0.39 (20, 9) | **+4.36** [+0.74, +7.23] (36, 19) | +3.65 |
| 80-90 | -3.03 (17, 6) | +2.24 [-3.33, +8.98] (26, 16) | +0.48 |
| 90-100 | +1.44 (21, 10) | +6.95 [+1.53, +13.53] (19, 13) | +6.84 |

- 80 and up against 70-79: v3 -0.13 points [-4.36, +4.98], v2 -0.95 [-5.18, +5.28]. No sign that 80 is a
  better line, though the interval is wide. The weak 80-90 band is not established either: against 70-80
  it is -2.1 [-8.3, +5.4].
- 70 and up against below 70: v3 **+4.65** points [+1.66, +7.70], v2 +0.87 [-2.64, +4.57]. Searching eight
  thresholds on v3 (all names) gives a family-wise p of 0.03. Lines of 60, 65 and 70 test equally well.
- Inside the >= 70 names the percentile does not rank the return (v3 within-day rank correlation +0.04, p 0.74).

## 2. Weighting, cap, number of names (borrowable, gross, % of equity a day)

| book | v2 mean / sd | v3 mean [95%] / sd | v3 mean/sd | v3 worst day | money at work |
|---|---|---|---|---|---|
| live rule (80+, pct-60, cap 50, top-up) | -0.19 / 6.2 | +4.53 [+1.66, +7.46] / 7.3 | 0.63 | -8.4 | 83% |
| 70+ equal, cap 25 | -0.13 / 3.9 | +3.41 [+1.33, +5.62] / 5.3 | 0.65 | -4.5 | 75% |
| 70+ equal, cap 20 | -0.10 / 3.6 | +2.98 [+1.16, +4.95] / 4.7 | 0.65 | -3.6 | 65% |
| 70+ equal, cap 10 | -0.02 / 3.0 | +1.51 [+0.53, +2.58] / 2.5 | 0.61 | -2.1 | 35% |

- The live rule earned more in v3, but with more risk: cap 20 cuts daily swings to 0.64 [0.50, 0.79] of the
  live rule's in v3 and to 0.59 in v2. Return per unit of risk does not change measurably.
- Weight `pct - 60` against equal weight, same names at 80+: +0.19 a day [-0.16, +0.62]. Inverse expected
  move: -0.47 [-1.15, +0.13]. Neither earns its complexity.
- Taking only the best one, three or five names a day gave no better mean/sd in v3 than all names at 70+.
- Thin names limit the size. With the 1%-of-turnover limit on a $20,000 account, the live rule's v3 mean
  drops from 4.53 to 3.52 a day; cap 10 only from 1.51 to 1.39.

## 3. Long against short: no rule

At 70+ longs beat shorts by 3.6 points in v2 and by 3.0 in v3 up to 12 Nov; after that shorts beat longs by
14.0. The side that wins flips, so do not tilt to either.

Alpaca refused 13 of the 37 v3 shorts at 80+. All 15 refused at 70+ averaged +7.1% without AMBR, and AMBR
lost 75%. Had it been lendable, the live rule would have lost about a third of the account that day. So a
scoreboard that counts refused shorts is not the traded book. No borrowable v3 name at 70+ lost over 30%,
but 6 of all 560 names did, so the observed days understate the tail.

## 4. Costs and compounding

What happened, as a multiple of the starting account (largest fall):

| book | v2, cost 0.5% | v3, cost 0.2% | v3, cost 0.5% | v3, cost 1.0% |
|---|---|---|---|---|
| live rule | x0.91 (-20%) | x2.53 (-9%) | x2.40 (-9%) | x2.19 (-9%) |
| 70+ equal, cap 20 | x0.95 (-12%) | x1.87 (-4%) | x1.79 (-4%) | x1.66 (-4%) |
| 70+ equal, cap 10 | x0.97 (-10%) | x1.38 (-2%) | x1.35 (-3%) | x1.29 (-3%) |

Resampling the v3 days, even with the edge redrawn per path, puts the chance of losing half in 250 days at
0.2 / 0.5 / 0.9% for the live rule at costs of 0.2 / 0.5 / 1.0%. **Do not use those figures**: all 23 days
come from one good month, and v2 shows a period without any edge. The table to use fixes the *net* edge per
trade (gross minus round-trip cost), so each 0.5% of cost moves you one column left.

Chance of losing half within 250 days (median end multiple). Names drawn from all 560 returns, tail included:

| book | net -0.5% | net 0 | net +0.5% | net +1% | net +2% |
|---|---|---|---|---|---|
| live rule | 89% (x0.22) | **62%** (x0.63) | 28% (x1.77) | 9% (x4.98) | 1% (x39) |
| live rule at half size | 57% (x0.53) | 20% (x0.88) | 4% (x1.48) | 0% (x2.48) | 0% (x7) |
| 70+ equal, cap 20 | 79% (x0.37) | 34% (x0.83) | 6% (x1.88) | 1% (x4.22) | 0% (x21) |
| 70+ equal, cap 10 | 34% (x0.61) | **5%** (x0.95) | 0% (x1.47) | 0% (x2.28) | 0% (x5.5) |

Drawing only from names at 60+, which move more, the zero-edge figures are 73% (live), 46% (cap 20) and
11% (cap 10). Using the observed v3 days: 67%, 39% and 9%. Name draws ignore same-day correlation.

## 5. What size is defensible

- v3 measured +5.5% gross per dollar traded for the live rule, standard error 1.7. If you start out
  believing edges like this are usually within about 1% (a judgement, not a measurement), the best estimate
  is +1.5% gross, or about +1% after a 0.5% cost.
- With that belief and a 0.5% cost, the live rule at full size loses half in 26% of paths, 70+ equal cap 20
  in 9%, and cap 20 at half size (close to cap 10) in 3%. At a 1% cost: 44%, 22% and 7%. These use the
  observed days, without the extra tail. A looser belief (sd 2%) gives 5% and 1% at a 0.5% cost.
- Bootstrapped Kelly is no help here: it hits the search limit of 3x on v3 and says zero on v2.
- It takes about 210 run days to see a net edge of 1% at t = 2, and about 50 days for 2%. One good month
  cannot justify a larger size on its own.

**Recommended book:** all four judges, `panel_pct` >= 70, borrowable, equal weight, 10% cap, rest in cash,
no top-up rule. If December confirms S1 and measured round-trip costs are under 0.5%, cap 20 becomes
arguable. The tolerance (about 10% chance of losing half with no edge) is the operator's to set.

## 6. Frozen claims for the December test

Run `python3 verify_december.py` once. It fixes every rule below and was tested on November only.
Sample: `sample == v3_dec`, four judges, borrowable, `ret_strategy`, day bootstrap.

- **S1** Mean of `panel_pct` >= 70 minus mean of < 70 is above 0. Confirmed if the interval excludes 0.
- **S2** 80+ is not better than 70-79. Refuted if the interval of the gap lies wholly above 0.
- **S3** 70+ equal, cap 20, has a daily sd at most 0.80 of the live rule's, with no worse mean/sd per day.
- **S4** Weight `pct - 60` against equal at 80+, cap 50: interval holds 0 and the mean gap is under 0.5 a day.
- **S5** Neither side wins reliably at 70+. Refuted if shorts beat longs again with an interval that
  excludes 0, as they did in the second half of November (-14.0 [-22.2, -4.4]).

December has few days, so S2, S4 and S5 are weak tests: passing them mostly means "still not shown".

## Limits

- v2 and v3 differ in prompt and in month; this data cannot say which caused the change.
- The 70 line was chosen after seeing these days, so S1's gap is probably overstated.
- Costs are assumed. A quarter of the quotes stored in the plans are 12% wide or more, which looks like a
  partial feed and not the real market, so they are not used as costs.
- Borrow was not checked for most 70-79 shorts before mid-November; they count as borrowable here.
- Borrow fees and margin calls are left out.

Files: `common.py` (rules), `analyse.py` > `results.txt`, `sizing.py` > `sizing.txt`,
`robust.py` > `robust.txt`, `verify_december.py`.
