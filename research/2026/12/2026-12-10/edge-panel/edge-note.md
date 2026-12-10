# Stage E-P — 2026-12-10 amc + 2026-12-11 bmo

**This is stage E-P: Opus 5.5 searchers, then a blind panel of four models judges their evidence.** Since 2026-10-19 this stage trades the panel's book on Alpaca, live account first and then paper. All four members ran on their pinned models: Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5 and Fable 5.1. **No name was selected today, so nothing was bought.** One day is an anecdote.

## What happened

- **Universe.** 8 names were on the calendar in the window, and the sweep confirmed 7 of them. CMTL was not confirmed: there was no company announcement and no 8-K, so the calendar row looks like a vendor projection, and it was not hunted.
- **Searchers.** 7 ran and all 7 finished their search (`hunt_status`: 0 unfinished).
- **Options data.** No option chain was read for any name. Yahoo's crumb endpoint returned 429 for the whole run, while the chart endpoint answered normally. So every baseline's expected move is the name's own reaction history, and every `priced_lean_pct` is the run-up fallback.
- **Panel.** No name reached `panel_pct` 80, and none reached 70, so the top-up did not apply either. The highest is RH at 56 (long).
- **Book.** 100% cash on both accounts. Step 3s had already sold yesterday's bmo legs (DLTH, HOFT, VRA) on both accounts.

## The panel table

`panel_pct` and each member's percentile run 0-100 against that member's own live range before today; the side is shown separately. `*` marks a percentile in that member's own top 20%. E[return] is what names at this percentile have earned on the panel's side, gross, on the scorebord window. It is the percentile translated into a return, not a separate forecast, and it sits flat at about +0.3% below a percentile of 50.

| # | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | p_right | w_equal | w_tilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | RH | amc 12-10 | no | 56 | long | 14 | 78 L | 60 L | 44 L | 42 L | 1 | +0.71 | +0.80 | +0.42% [-0.27, +1.92] | 0.56 | 0 | 0 |
| 2 | SFIX | amc 12-10 | no | 44 | long | 18 | 38 L | 21 L | 70 L | 46 L | 0 | +0.64 | +1.40 | +0.29% [-0.49, +1.06] | 0.56 | 0 | 0 |
| 3 | LAKE | amc 12-10 | no | 43 | long | 48 | 80 L* | 38 S | 59 L | 70 L | 1 | +0.89 | +0.50 | +0.29% [-0.50, +1.02] | 0.56 | 0 | 0 |
| 4 | MITK | amc 12-10 (hour unsettled) | no | 29 | long | 50 | 84 L* | 48 S | 59 L | 21 L | 1 | +0.58 | +0.70 | +0.29% [-0.56, +0.85] | 0.56 | 0 | 0 |
| 5 | JOUT | bmo 12-11 | no | 25 | long | 14 | 32 L | 16 L | 44 L | 9 L | 0 | +0.41 | +0.75 | +0.29% [-0.57, +0.84] | 0.56 | 0 | 0 |
| 6 | PL | amc 12-10 | no | 8 | short | 36 | 55 S | 20 L | 28 S | 33 L | 0 | -0.03 | -0.90 | +0.29% [-0.71, +0.79] | 0.56 | 0 | 0 |
| 7 | COST | amc 12-10 | no | 2 | long | 4 | 3 S | 2 L | 8 L | 3 L | 0 | +0.06 | -0.10 | +0.29% [-0.75, +0.78] | 0.56 | 0 | 0 |

Not ranked: **CMTL**. The sweep did not confirm a print, so it was not hunted.

## Selected names

None. No paragraph is owed. The day is thin: seven names, every searcher sum under 1.5 points, and none of the searcher's numbers clears the 2.8 conviction floor.

## Where the panel and the searcher disagree most

- **LAKE.** The searcher's draft before reading LESSONS.md was +3.25, and its final figure is +0.50. Opus 5 (80 L) and Fable 5.1 (70 L) sized the crowded short and the peer prints as a long. Opus 5.5 (38 S) weighted the unrepeated FY27 objective as a short. With an sd of 48, the panel is split.
- **MITK.** Opus 5 is in its own top 20% on the long side (84 L), driven by the lowered Q4 bar, the habit of beating it and six up reactions out of six. Opus 5.5 leans short (48 S) on the FY27 guide pressure management has already flagged.
- **PL.** The searcher's -0.90 is the most negative number of the day. The panel splits two members each way (Opus 5 55 S, Sonnet 5.5 28 S against Opus 5.5 20 L, Fable 5.1 33 L) and nets to 8.
- **SFIX.** The searcher's largest number (+1.40) gets only 44 from the panel. Sonnet 5.5 alone puts it at 70.

## Stage E comparison

Stage E's Routine is stopped, and `<RUN>/edge/edge-scores.json` does not exist for 2026-12-10. There is no overlap and no Spearman ρ to report.

## What the numbers are not

- **`expected_return_pct`.** It is what names at that percentile have earned in the past. Its out-of-sample record is weak (correlation +0.12 with the realised return over 148 names), so it is not a forecast to size on.
- **The weights.** They are research; nothing trades them.
- **Certainty (`p_up`).** It is recorded and decides nothing.
- **The ranking.** The searcher's `impact_sum` ranks names; it does not size them, and nothing checked the findings for factual errors.
- **Reproducibility.** The key is not reproducible to better than its own size: twelve double-hunted pairs had a median gap of 2.40 points, and four of the twelve came back with opposite signs.
- **Below the floor, the sign is a coin flip** (53% over 38 events), and every name today is below it.
- **Sign balance.** The searcher leaned long on 5 names and short on 2 (PL, COST). Every judge put 4 or more of the 7 on the long side, and Fable 5.1 put all seven there. That matches a day where five names sit near their lows into crowded shorts.
- **The baseline is inferred, not measured.** 0 of 7 names had a live option chain today.
- **Free control.** `-run_up_20d_pct` is in each baseline. The panel's order is not tested against it until the day resolves.
- **Tradability.** Every name clears the $200k floor. LAKE ($0.78m a day) and CMTL ($0.23m) are thin, and PL's short is lendable at Alpaca.

## Context: retail, search and volatility (not used for selection)

These are context only: nothing ranks, selects, sizes or trades on them.

| ticker | retail ≥50 | search quiet | vol ≥58 |
| --- | --- | --- | --- |
| SFIX | yes (76) | yes (0.90x) | no (53) |
| RH | yes (63) | yes (0.94x) | yes (60) |
| JOUT | no (43) | n/a (sparse) | no (34) |
| MITK | yes (68) | n/a (sparse) | yes (72) |
| LAKE | yes (75) | n/a (sparse) | yes (78) |
| COST | no (10) | yes (0.80x) | no (13) |
| PL | yes (70) | n/a (sparse) | yes (83) |

---

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
