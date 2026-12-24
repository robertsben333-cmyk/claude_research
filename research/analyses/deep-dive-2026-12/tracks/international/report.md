# Other markets: does the panel work outside the US, and which stage earns its cost?

Data to 2026-12-24. Research only, not investment advice.

## Answer

- **Europe is the only non-US stage with any sign of ranking, and it does not pay after costs
  yet.** Within-day rank correlation of the signed `panel_pct` with the move divided by the
  expected move: **+0.10, 95% interval 0.00 to 0.19, permutation p about 0.02, 542 names, 43
  days**. December, kept apart, does not confirm it: **-0.14 [-0.36, +0.07], 63 names, 13 days**.
- **The rule the live European account trades (`panel_pct` >= 70, turnover >= $200k) earned
  nothing.** +0.09% a name before costs [-3.2, +2.4], 107 names, 43 days; about -1% after
  purchase taxes and an assumed 1% round trip. Hit rate 57% [47, 66].
- **Japan's panel does not rank**: -0.05 [-0.22, +0.14], 202 names, 13 days. Its strong calls
  (>= 70) earned -1.5% [-4.2, +2.1], 40 names, 10 days.
- **Australia and Canada cannot be judged**: 17 and 2 usable names.
- **Pooled over Europe, Japan and the US** (v2 and v3 as separate samples, US to 11-30): **+0.05
  [-0.01, +0.11]**. The four samples differ no more than chance allows (Q 3.1 on 3 df), so
  "Europe is better" is not established either.

Verdict: keep EU as research, but no result backs the live money. Leave Japan, Australia and
Canada stopped (last runs 10-29, 10-15 and 10-13).

## The live European account (branch `eu-ibkr-log`)

The most urgent part: it is money, and the fault is operational.

- At 15:35, the moment it should sell, the server **could not reach the broker on 15 of 30
  trading days** since 11-12.
- Since then the rule picked 55 names; 19 orders were sent and 15 filled.
- **6 of 15 round trips closed late.** HBX, MPCC and GRE were opened for the 11-25 print and
  closed on **12-08**. HLMA, SGE and SKIS_B closed one session late.
- The last log (12-23, 16:30 UTC) shows **LIKE still held**, its sell order unfilled.
- The 15 round trips averaged +1.9% gross, median +0.4%; the scored window gives the same names
  +0.5%. HBX (+18%) and KEOC (+13.5%) make up the whole mean. That is not evidence of an edge.
- Fills were near the price each limit was set from: median 0.1% worse on entry, 0.1% better on
  exit (15 each, against a delayed quote, so rough). Minimum commissions of EUR 1.25-3
  (`researcher_europe/EXECUTION.md`) add 0.2-0.4% a side on a EUR 700 position.

## One name decides the book

On 11-30 the only call was a short in **NORSE**, an airline whose subsidiary had filed for
bankruptcy days before, at 0.0115 NOK after a 95% fall in five days. The scored move was +124%.
The run note said a borrow was very unlikely and still handed the order over. The gateway was down.

| EU, turnover >= $200k | names / days | gross mean | median | without 3 largest moves | hit | after tax and 1% |
|---|---|---|---|---|---|---|
| >= 70 (live rule) | 107 / 43 | +0.09 [-3.2, +2.4] | +0.97 | +1.31 | 57% | -0.99 |
| same, no name down over 50% in 5 days | 106 / 42 | +1.25 [-0.5, +2.8] | +1.02 | +1.54 | 58% | +0.17 |
| >= 80 | 68 / 35 | +1.06 [-4.0, +4.6] | +1.62 | +3.07 | 63% | -0.01 |
| same, no name down over 50% in 5 days | 67 / 34 | +2.92 [+0.6, +5.1] | +1.73 | +2.78 | 64% | +1.85 [-0.6, +4.1] |

- The exclusion was chosen after seeing NORSE, so rows 2 and 4 show sensitivity, not proof. It
  is still sensible: such a short can rarely be borrowed.
- The 70-80 band is where the live rule loses: -1.6% a name on 39 names above the turnover floor
  (+0.1% on all 46). In-sample, and the band edges were not fixed in advance.
- Weighting by 1 / expected move or equally did not beat the live weights in Europe. In US v3 it
  was 0.4-0.7 points a day worse. Drop that idea.

## Where in Europe

| cut | rank correlation (names, days) | reading |
|---|---|---|
| UK / Nordics / rest | -0.02 (101, 19) / +0.15 (207, 28) / +0.07 (179, 27) | intervals overlap, none stands out |
| short register does not name the stock | **+0.20 [0.07, 0.31]** (354, 36) | opposite of what the stage expected |
| short register names the stock | **-0.17 [-0.34, 0.00]** (161, 30) | gap p < 0.01; p 0.03 above $1m turnover |
| turnover under $1m | +0.19 [0.04, 0.32] (208, 35) | the signal sits where trading is hardest |
| $1-5m / $5-25m / over $25m | -0.05 / +0.03 / -0.09 | nothing |
| history estimated / observed | +0.17 (336, 33) / +0.07 (173, 30) | real past dates do not help |

The register split was planned, but the direction is a surprise. Japan shows none of it (-0.04
named, -0.02 not), and in December the unnamed half read -0.18 (28 names). It is a lead to watch,
not a filter. The free controls (5-, 20- and 60-day run-up, the baseline's lean) do not rank either.

## The judges against the hunter

In Europe the hunter's own `impact_sum` ranks as well as the four-judge panel: +0.105 against
+0.100, difference -0.005 [-0.06, +0.05]. At equal size (122 names) the panel's book beats the
hunter's by 0.16 expected moves [-0.25, +0.54], not distinguishable. On 66 names the panel
reversed the hunter's side, and that earned -1.5% [-3.9, +0.7]. The four extra sessions a day
have shown no gain here, and no harm.

## A record that is being lost

No `eu-resolved.json` is in the repo after the 10-16 run. The dashboard build recomputes the
outcomes and commits only `dashboard/` and its feeder files. The Nordic announcement feed goes back about
twelve days, so the check that a company really reported expires: **all 58 Swedish, Danish and
Finnish names of November have none, and 319 of 555 EU panel names have none.** The rank signal
is in the unconfirmed names (+0.16 [0.03, 0.29], 299) and not in the confirmed ones (+0.04 [-0.10,
+0.16], 210). Market and stock size may explain that, but it can no longer be checked for the
Nordics. The moves themselves are present.

## What each stage costs and gives

| stage | hunts | usable outcomes | panel names / days | verdict |
|---|---|---|---|---|
| Europe | 700 | 619 | 555 / 50 | keep as research; live money unproven |
| Japan | 270 | 269 | 204 / 14 | leave stopped |
| Australia | 37 | 17 | 1 / 1 | leave stopped; only a results season can test it |
| Canada | 5 | 2 | 0 | leave stopped |

Token costs are not recorded (`dashboard/data/costs.csv` is empty), so cost is counted in hunts.
Without NORSE, the live rule's daily result has a standard deviation of 5.3%. Detecting a true
+1% a day at t = 2 takes about 110 trading days with a pick. There are 42.

## Limits

- About 220 cuts, books and tests were run. The panel rank per market is the headline test;
  the rest is exploration, and I claim no family-wise significance for any of it.
- Moves are close to close, from each market's own resolver. The account enters roughly an hour
  before the first close and leaves about two hours before the second. From the sealed spot the
  live rule gives +0.4% instead of 0.0% (the 95 names with both prices).
- No index was available. Day-demeaned returns agree: +1.15% [-1.3, +3.0] at >= 70, any turnover.
- Spreads of unfilled names and borrow costs for shorts are unmeasured. The 1% round trip is an
  assumption; `EXECUTION.md` puts the spread alone at roughly 0.5%.

## Rerun

`python3 build.py`, then `analyse.py`, `deeper.py`, `sizing.py`, `liverule.py`. For the fills:
fetch branch `eu-ibkr-log`, extract `orders/` to a directory, then `fills.py DIR` and `yield.py DIR`.
