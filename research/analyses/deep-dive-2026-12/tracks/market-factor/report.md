# Day and market exposure of the stage E-P book

**Answer.** Do not hedge the market, pair longs with shorts, or cap sectors to raise return per
unit of risk. Names that report together barely move together: about 2% of a single name's
move is shared by the day, and nothing measurable by the sector. The book's risk is single
names. What reduces it is more names and smaller caps. One lead is worth a forward test:
a selected name paid more when its side matched the average score of the other names that day.

Data: `panel_discovery.csv`, 560 names on 34 run days (2026-10-14 to 11-30), traded window, gross
unless stated. No December row, run folder or outcome was opened. v3 = v3_dev + v3_nov, the verdict
sample; v2 is shown apart. Intervals are 95% day bootstraps. No index prices were available,
so "the market" is the average move of the hunted names. **About 90 variants were computed, so
read every p as uncorrected unless it says otherwise.**

## 1. How big is the day effect?

| measure (moves clipped at 25%) | result |
|---|---|
| Correlation between two names on the same day | +0.023 [-0.015, +0.068], 5,057 pairs, 33 days |
| Same sector, same day | -0.015 [-0.091, +0.068], 829 pairs |
| Same industry, same day | -0.087 [-0.252, +0.054], 168 pairs |
| Day share of variance, traded window | 2.2%, p 0.08 (v3 alone 2.0%, p 0.16) |
| Day share of variance, close to close | 3.9%, p 0.014 (v3 alone 4.5%, p 0.012) |

A single name has a (clipped) sd of 9.8%, so the shared day move has an sd of about 1.5% (2.6% at the
upper end of the interval). The traded window holds less of it than close to close.

## 2. What does it do to the book?

- **Variance.** The daily variance of the v3 book is no larger than if names were shuffled over
  days: ratio 0.82 at panel_pct >= 60 (p 0.67), 0.95 at >= 70, 0.81 at >= 80. Net tilt times the
  shrunk day factor explains about 1% of daily variance.
- **Tilt.** The book is often one-sided (at >= 70, 8 of 21 v3 days fully; average |net| 0.61). It did
  not earn its return there. At >= 60 the v3 mean per name is +3.14%: +0.22 comes from a steady net
  short in a falling universe, +0.43 from side times the day's average, +2.71 from the name itself.
- **Hedging.** Removing the shrunk day factor changes mean/sd by -0.02 at every cut. Removing the full
  day average changes it by +0.10 [-0.23, +0.46] at >= 60, -0.02 at >= 70 and -0.09 at >= 80.
- **Dollar-neutral pairing**, half long and half short, against the plain book on the same days: v3
  >= 60 mean/sd -0.21 [-0.70, +0.07] (17 days), >= 70 -0.21 [-1.23, +0.28] (12 days). It needs both sides,
  which >= 70 gives on 13 of 21 days. Top 3 against bottom 3 regardless of score: +2.69% a day, mean/sd 0.41,
  no better than the plain >= 60 book (0.50).
- **Day-demeaning the scores** before selecting is slightly worse in both samples: v3 rank correlation
  +0.087 against +0.123, same-size >= 80 pick +1.68% against +3.75%.

## 3. Can the day effect be predicted at entry?

Twenty-one entry-time variables on 29 days with ten or more names. Run-up (5 and 20 days), volatility, option
prices, put/call, distance from the high, yesterday's day effect, weekday, size and session mix all have |rho| <= 0.30. The best is
the day's **average signed panel score**: rho +0.48, p 0.010 alone, **0.13 after correcting for the 21**.

To rule out a name predicting itself I used the average of the *other* names, `o`:

| selected names, panel_pct >= 60 | side = sign of `o` | side against `o` | gap |
|---|---|---|---|
| v3 (129 names, 19 days) | +5.10% (77), 68% right | +0.89% (52), 50% right | +4.2 [-1.9, +9.6] |
| v2 (74 names, 10 days) | +2.92% (32), 59% | -2.46% (42), 45% | +5.4 [-1.0, +10.1] |
| both | +4.46% (109), 65% | -0.61% (94), 48% | +5.1 [+0.6, +8.9], day-permutation p 0.013 |

It holds for longs and shorts, with moves clipped at 15 (+4.5), to the open (+3.0) and without the three largest
moves (+5.8). **Three reasons for doubt.** It was found after a search. Neither sample is significant alone.
And it is too big: a day factor with an sd of 1.5% cannot produce a gap of five points, only about three
even if `o` read it perfectly. If it is real, expect 1 to 3 points. On those numbers it is a
sizing tie-breaker, not a gate, and its variance-reducing effect is nil because it makes the book more one-sided.

## 4. What does lower the risk: breadth

Share of equity, idle cash earns nothing, v3 days with eight or more names (19), then without 2026-11-30 (AMBR +75% against
a roughly 50% short):

| rule | mean/day | sd | mean/sd | worst day | without 11-30: mean, sd, mean/sd |
|---|---|---|---|---|---|
| live rule (>= 80, weight pct-60, cap 50%, top-up) | +3.19 | 10.87 | 0.29 | -32.8 | +5.19, 6.69, 0.78 |
| >= 70, equal, cap 25% | +3.93 | 5.73 | 0.69 | -6.2 | +4.49, 5.34, 0.84 |
| >= 60, equal, cap 25% | +3.51 | 4.68 | 0.75 | -4.7 | +3.96, 4.37, 0.91 |

At an assumed 1% round trip per invested dollar, >= 60 keeps +2.56 against +2.26 for the live rule. **Most of the gap is
one day**; without it the live rule has the higher mean and the ratios are close. The interval on
the mean/sd gain is [-0.10, +0.80]. In v2 all rules lost gross; the sd fell from 5.7 to 3.5. So: lower sd is
dependable, higher return is not shown. The live rule here is my reconstruction from the config text, without borrow and
turnover drops.

## Frozen claims for one December test

Use rows with `mv_strategy`; r = `panel_side` x `mv_strategy`; run days with 8+ priced names.

1. **No day factor to hedge.** Clip `mv_strategy` at +-25 and subtract its grand mean; the pooled same-day pair correlation
   (sum of pair products / number of pairs / variance) is below +0.07. Wrong if at or above +0.07.
2. **Pairing does not help.** At panel_pct >= 60, on days with both sides, mean/sd of (average long move - average short move)/2 is not more than
   0.10 above mean/sd of the equal-weight book.
3. **Agreement lead.** `o` = mean `panel_pct_signed` of the other names that run day. At panel_pct >= 60, pooled mean r
   where side = sign(`o`) minus mean r where not is above 0. The standard error on 12 days is about 3.5 points, so
   December can contradict it but cannot confirm it. Confirm only if the lower bound of the 95% day bootstrap is above 0.
4. **Breadth.** Equal weight over panel_pct >= 60, min(1/n, 25%) of equity each, has a lower daily sd than the live rule as coded in
   `agree.py` (`live`). Report the mean difference; no gain in mean is claimed.
5. **Do not demean the scores.** Selecting the same number of names on |`panel_pct_signed` - `o`| does not beat panel_pct >= 80 in mean r.

## Not done

No index, so beta to SPY or a sector ETF is unmeasured; a common market move that hits non-reporting stocks more than these names would be missed.
Sector-day groups are small (829 pairs), so a sector correlation up to +0.07 is not excluded. The window contains no market crash: this
says nothing about a one-sided book on such a night. Hedge and borrow costs were not priced; pairing and hedging already fail before them.

Rerun: `python3 market_factor.py`, `followup.py`, `agree.py` (each under a minute); outputs in `out*.txt`.
