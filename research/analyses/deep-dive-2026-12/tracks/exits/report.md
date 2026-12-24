# Exits: when should a stage E-P position be sold?

**Answer: keep the exits as they are.** No exit time beats the current rule (amc at the next open,
bmo at 13:00 ET) by more than noise. Stage M's morning advice added nothing. The best-looking new
rule reversed sign in the earlier September sample. The most useful result is a clock error in the
data: from 2 November the ledger's intraday prices, and `mv_open` with them, are one hour off.

Sample: 559 names, 34 run days (14 Oct to 30 Nov), returns on the panel's side from the 13:30 ET
entry, before costs. v2 (to 28 Oct) and v3 (from 29 Oct) are reported apart. Intervals are 95% and
resample whole days. No December row, folder or outcome was used. About 585 cells were printed, so
a t of 2 is expected many times by chance.

## 1. `mv_open` is wrong from 2 November

`researcher_us/scripts/edge_exit.py` line 52 fixes New York at UTC-4 (`build_ledger.py` line 50
too). Since the clocks changed, a price labelled 10:00 traded at 09:00, and `mv_open` is an 08:30
pre-market print whenever the stock traded then.

- amc opens off by more than 1 point: 73 of 190. Error: median 0.2 points, one in ten above 4.5.
- Moving the grid back one hour reproduces the scorebord's 13:00 price in 225 of 226 bmo names (the
  other is 1.2 points off).
- `mv_strategy` and `mv_close` are right. `mv_open`, `ret_open` and every hour column are not.
  Three frozen entries (12:30 instead of 13:30) and one split (CYPH) also needed repair.
- The average barely moves (amc, panel_pct >= 80: +4.64 as recorded, +4.18 true), but any result
  about the opening price, or the leg after it, is unreliable without the repair.
- There is no true bmo open after 2 November in the repo. I used the 09:25 price (typical error
  0.5 points), so bmo open results are weaker.

`common.py` holds the repair and can be reused.

## 2. The exit time hardly matters

Difference with the current exit, points per name:

| exit instead of the current one | v2 | v3 |
|---|---|---|
| amc, 13:00 not open, all | +0.13 [-1.07, +1.56], n 71 / 6 d | -0.50 [-1.22, +0.18], n 208 / 18 d |
| amc, close not open, all | +0.72 [-0.24, +1.82], n 90 / 9 d | -0.29 [-1.26, +0.65], n 208 / 18 d |
| amc, close not open, >= 60 | +0.54 [-1.82, +2.87], n 41 / 9 d | +1.64 [+0.20, +3.01], median -0.64, n 79 / 17 d |
| bmo, 10:00 not 13:00, all | +0.67 [-0.35, +1.95], n 64 / 7 d | +0.39 [-0.39, +1.40], n 162 / 22 d |
| bmo, close not 13:00, all | -0.25 [-0.63, +0.11], n 96 / 11 d | +0.14 [-0.90, +0.81], n 163 / 22 d |

The one interval above zero (amc >= 60, close, v3) rests on a few large moves: its median is
negative. Selling an amc name into the release does not help either: for v3 at >= 60, 17:00 gives
-0.92 [-2.73, +0.81] and 19:00 gives -1.39 [-3.01, +0.16] against the open.

## 3. Stage M and its release_read

109 names, 15 mornings, 19 Oct to 11 Nov.

- Review minus the static rule: -0.02 [-0.86, +0.91]. amc -0.70 [-1.96, +0.41], bmo +0.96
  [-0.16, +2.07]. On the 67 names where it chose something else: -0.03 [-1.45, +1.46].
- Half of the limit orders (14 of 28) never filled and went out at the close.
- The release_read ranks the close-to-open move (within-morning rho +0.44, p < 0.001, n 94) but
  not what follows the open: rho -0.08, p 0.47. The gap between the read and the open does not
  predict it either: -0.10, p 0.39; blind reads only, -0.06, p 0.63.
- The analysts' own open-to-close forecast: rho -0.07, p 0.50, n 99.

So the read is good at what the market has already done by 09:30. It is no exit signal.

## 4. "Earnings gaps fade after the open" did not hold up

Stage M's analysts were told this on data to 20 Oct (`open-lag.md`). For amc gaps of 2% or more, open to
close on the side of the gap: **-1.21 [-2.59, +0.47]** to 20 Oct (n 108, 23 days), **+1.45
[+0.26, +2.75]** after (n 207, 23 days). The difference is 2.65 points, t 2.6. Together +0.54
[-0.52, +1.62], median -0.08. It is not a rule in either direction. For bmo the fresh sample with a
true open is too small to say (42 names, 8 days, -0.97 [-2.39, +0.82] at 10:00).

## 5. Two candidate rules, and why neither should be adopted

**Hold winners, sell losers (amc).** If the last pre-market price is on the position's side, hold to
13:00; otherwise sell at the open. At panel_pct >= 60: v2 +0.50 [-1.11, +2.17] (n 35, 6 days), v3
+1.26 [+0.01, +2.71] (n 79, 17 days), both +1.03 [+0.02, +2.18]; without the three largest moves
+0.34. Against it: in stage E's own names from 31 Aug to 13 Oct, the winners *lost* another -0.86
[-3.85, +1.55] from open to close (n 41, 16 days). That test reads the open and the close, because
hourly prices are gone for those runs. It also raises the day-to-day swing (>= 80 book: sd from
about 9.7 to 13.7 points). It is worth one free December test and no build.

**Cover bmo shorts at 11:00 instead of 13:00.** +1.04 [+0.34, +1.85] (n 116, 26 days), same sign in
both versions, but it was the best of 27 bmo cuts and the September sample has the opposite sign
(-0.32 [-1.40, +0.74], n 37, 16 days). Ruled out as a rule for now.

## Frozen tests for December

Run `EXITS_CSV=../../data/panel_all.csv EXITS_START=2026-12-01 EXITS_END=2026-12-31 python3 e_final.py`
(blocks E1, E2 and E3). Prices come from the repaired grid. Skip pending names and duplicate events.

- **T1.** amc, panel_pct >= 60. Pre-market price = 09:25 bar, else 09:00, else 08:00. If it is on the
  panel's side of the 13:30 entry, exit at 13:00; else, or with no such price, at the open. Statistic:
  mean over all these names of (rule - open). Holds if the 95% day-bootstrap interval is above zero
  and the mean stays positive without its three largest moves. With a spread of 6.6 points per name,
  one month can only settle a large effect; expect "undecided".
- **T2.** bmo shorts, all panel_pct: 11:00 minus 13:00, same pass mark. Expected to fail.
- **T3.** amc, true |gap| >= 2%: open to close on the side of the gap. Fade is supported only if the
  interval is wholly below zero, continuation only if wholly above. Expected: neither.

## What this does not cover

Costs differ by exit time and could not be measured: the order files carry no exit fills, and the
bid-ask spread is widest at the open. Exits after the reaction day were not tested, because later
prices are not in the repo and Yahoo is blocked. Stage M stopped on 12 November, so it has no
December test.

Scripts, each about a second: `clock_check.py`, `a_horizons.py`, `b_after_open.py`, `c_rules.py`,
`d_stage_m.py`, `e_final.py`, `f_stage_e_check.py`; output beside each as `.txt`.
