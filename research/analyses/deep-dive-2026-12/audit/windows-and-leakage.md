# Audit: reaction windows, leakage, exclusions

Read-only audit of 2026-12-24. Nothing was fixed. Numbers come from repo files; `windows_check.py` (under a second) reproduces the main ones. No trading rule was tested here. Covered: `build_ledger.py`, `build_scorebord.py`, `build_entry_exit.py`, `edge_exit.py` (the ledger's price source), `edge_resolve.py`, `panel_score.py`, `panel_calibrate.py`, `build_dataset.py`.

## Short answer

- **`mv_strategy` / `ret_strategy` are sound for 719 of the 734 rows.** They come from `scorebord-frozen.json`, which uses the real New York clock. Six further rows are on the wrong clock (W1); nine have no value.
- **Every other intraday field in the ledger and dataset is one hour off from 2026-11-01**, which includes `mv_open` / `ret_open`. Use the frozen exit instead for amc.
- **No look-ahead in the live percentiles.** All recomputed exactly.
- Two run days are counted at entry prices nobody could have had. One of them carries most of the v2 panel's negative mean.

## Defects

### W1. The ledger's intraday clock is an hour early since 1 November (high)

`researcher_us/scripts/edge_exit.py:52` fixes New York at UTC-4. From 2026-11-01 it is UTC-5. A bar labelled 09:30 is really 08:30, pre-market; 13:30 is 12:30.

| Check against `scorebord-frozen.json` | Summer time | From 1 Nov |
|---|---|---|
| Ledger column `1330` equals the true 13:30 entry | 156 of 156 | 23 of 490 |
| Ledger column `1430` equals the true 13:30 entry | 10 of 156 | **492 of 492** |
| amc median size of `mv_ext_early` ("16:30") | 5.11 (n 69) | 0.57 (n 282): it is 15:30, before the release |

Rows: AMBA 11-24 `mv_open` -34.2, true open -24.3. LEU 11-04 `mv_open` -4.9, true +3.1.

`ret_open` on winter amc names, ledger against true opening print:

| panel_pct | Names / days | Ledger | True | Difference (95%, day bootstrap) | Over 1 point off |
|---|---|---|---|---|---|
| all | 280 / 29 | +0.57 | +0.60 | -0.02 [-0.31, +0.27] | 107 |
| 60+ | 110 / 26 | +2.37 | +2.22 | +0.15 [-0.40, +0.69] | 46 |
| 80+ | 47 / 19 | +5.05 | +4.65 | +0.40 [-0.68, +1.29] | 20 |

The average bias is not distinguishable from zero; the row error is large. Any exit-hour comparison across November is invalid.

Affected: `mv_open`, `mv_pre_open`, `mv_m15` to `mv_midday`, `mv_ext_early`, all `hr_*`, `enpx`, `runup_*`, and the dashboard's timing tabs. bmo `mv_open` cannot be corrected from repo files, because the frozen file holds only the 13:00 exit. `mv_close` is not affected once the day is settled.

Two side effects:

- **Six dataset rows have `mv_strategy` on the wrong clock** because no frozen value exists: CREX 11-13, NXB 11-16 (panel_pct 85.4), MOG.A 11-19, BLRX and THCH 11-20, VALN 11-23.
- **The "session is over" test passes an hour early** (lines 243-247), so a build between 15:00 and 16:00 New York time publishes a live price as the close. RFIL (run 12-21) showed `mv_close` +3.69 in the build of 12-22 20:01 UTC; it settled at +5.14. This corrects itself.

### W2. The 2026-10-21 run is scored at a price from before its calls existed (high)

The judges hit a rate limit. The run was scored at 16:09 New York time, after the close, and its run log says no book was bought. The scorebord (`us_live`, `us_move_any`), the ledger and the dataset still credit entry at 13:30.

Its eight strong names average **-9.04** (TTMI -28.39, CRS -22.38, KALU -11.81, LRCX -10.86, SPOT -10.27, ARGX -1.50, META +4.38, ASIC +8.48).

| Strong panel names | Names / days | Mean (95%, day bootstrap) | Median | Mean without 3 largest |
|---|---|---|---|---|
| v2 as shown | 39 / 11 | -0.64 [-5.04, +4.16] | -2.11 | -1.28 |
| v2 without 10-21 | 31 / 10 | +1.53 [-2.13, +5.32] | -2.07 | -0.92 |

The mean moves; the median and the verdict (nothing established) do not. As a test of the forecast these rows are still usable: the searchers finished about 13:52 and the judges have no web access. As a return they are not.

### W3. Closed-market days are priced and counted (medium; also costs orders)

- **2026-11-27, half day, close 13:00.** Stage E-P fires at 13:06. Orders for HMR (98.4 short) and BOSC (82.9 long) were refused, "market closed". The scorebord counts both as resolved strong calls, +4.45 and -3.61. The same miss will recur on any 13:00 close.
- **2026-11-26, Thanksgiving.** XYF is credited with entry on 11-25 at 13:30, a day before that run existed.

Removing 11-27 moves the v3 strong mean from +3.68 (n 79) to +3.77 (n 77).

### W4. A missing Yahoo close shifts the whole event by a day (medium)

`edge_exit.daily` (line 132) and `edge_resolve.bars` (line 91) drop a day whose close is empty, then take "last close before" and "first close after" from what is left.

KBH reported after the close on 12-22. In the build of 12-23 20:01 UTC its entry was **12-21** at 37.70 and `mv_close` was +4.40. The correct entry is 12-22 at 38.70. RFIL, in the same build, had its reaction day moved from 12-22 to 12-23, `mv_close` +9.50 against +5.14.

The ledger repairs itself when Yahoo fills the gap. `edge_resolve.py` writes its file once, so it would keep the error. No current row is wrong: all 734 entry and reaction dates and all frozen exit days were checked against the trading calendar.

### W5. Refitting the calibration would score shorts as longs (medium, not yet triggered)

`expected_return.october_pcts` (called from `panel_calibrate.py:142`) returns the unsigned `panel_pct` for runs from 2026-10-14, and `panel_sample` then takes its sign as the side.

CMTL, 10-14, was a 92.6 **short**; the stock rose 4.77. `panel_calibrate.py --check` today counts it as a +4.77 win. All nine shorts of that day are treated this way.

The refit also reads only stage E's rows and only October files, so it sees no run after 10-14. If the later panel rows were added without fixing the sign, the expected return at percentile 90 would read +0.05 instead of +2.53.

The published curve predates this (fitted 2026-10-14, last day 10-12) and is unaffected. Do not refit first.

### W6. `traded` is False on all 734 panel rows (medium)

The ledger builds offline and keeps old fills; its newest trade is 2026-09-22. `trade_ret_pct` is empty throughout. The paper order files show submitted entries on 101 of these names over 34 days, for example FEIM 12-09, 110 shares filled and closed. **A traded-against-untraded split on this column is meaningless.**

### W7. SUPN mixes two price scales (low)

SUPN 10-29: daily close 35.25, last intraday bar 41.72, a ratio of 0.845 that points to a later corporate-action adjustment (cause not verified). `mv_open` reads **+19.35**; on one scale it is about +0.8. All its `hr_*` fields are wrong too. panel_pct is 7.4, so no strong-name figure moves. `mv_strategy` (+0.29) is right.

### W8. The dashboard's stage E-P view omits its first seven run days (low)

`build_ledger.py:394` drops runs without `panel_pct_signed`. That is 10-05 to 10-13: 42 resolved names, mean +2.45, five of them strong at +10.23. The scorebord computes the percentile and keeps them. So for 80+ the dashboard shows +2.21 on 119 names and the scorebord +2.58 on 123.

### W9. The scorebord counts one event twice (low)

XYF's 11-27 print was hunted on 11-25 and 11-26. The ledger flags the duplicate; the scorebord does not check it for the panel, so +0.38 enters twice in "all names" (763). Both rows are also in the dataset, one with `duplicate_event` True. It is the only such pair.

### W10. Names that can never resolve on the scorebord (low)

Thirteen panel names read "niet opgelost". One was strong: NXB, 85.4 short, about -2.9 on the ledger's prices. MOG.A fails because `chart` and `intraday_at` send the dot to Yahoo, which wants a hyphen, so every class share is lost. The rest are mostly thin names without a 13:30 or 13:00 trade. Adding NXB would lower the v3 strong mean by about 0.08.

### W11. `last_reaction` is sometimes the day after the reaction (low)

43 of 632 names with a history carry a session conflict on the most recent print, flagged by the baseline itself. `build_dataset.py` and `build_entry_exit.py` use the flagged number anyway. LOOP 10-15: `last_reaction` -12.86, the baseline's alternative +12.04.

The entry-exit lead on this variable barely changes for v3 (442 names, 30 days): high minus low +4.03 (t 2.61) as shown, +4.04 (t 2.61) corrected, +3.77 (t 2.35) with conflicts dropped. In 25 histories the same print is also listed twice, so `hist_n` is too high.

## Checked and found clean

- **Percentile references.** Recomputed for every run since 10-14 from sizes dated before that run: largest difference 0.0, no selection changes. The history has no repeated ids and is in date order.
- **Published calibration curve.** No event sits on two days, so leave-one-day-out does not leak that way.
- **Entry at 13:30 although scoring usually finishes 13:33 to 13:56.** This does not flatter the results. Against the first half-hour price after scoring, 80+ names earn 0.16 *less* at 13:30, [-0.36, +0.05], 87 names, 27 days.
- **Session tags.** Of 110 morning reviews, 38 give a release time and all 38 fit the tag. The other 72 give none, so this is partial.
- **Splits in the frozen file.** CYPH's price scale changed tenfold after its event; the frozen entry and exit share one scale, so its move is right.
- **Unfinished research on 10-28.** Five names were withdrawn because the search was cut off, a reason independent of the outcome. Their returns are not in the panel record.

## Not settled

- CTW 10-15: 13:30 entry 2.20 against a daily close of 1.83. A real fall or a scale mix; no intraday bars are left in the repo to tell.
- Whether other bmo opens are badly wrong: no true opening price is stored for them.

## For the other tracks

Use `mv_strategy` and `mv_close`. For amc opens use the frozen exit over `entry_close`. Leave out `duplicate_event`, 10-21 and 11-26/11-27 when the claim is about tradeable returns, and ignore `traded`.
