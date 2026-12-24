# The four judges: what each adds, and how many we need

**The panel is close to one judge asked four times.** The four scores correlate 0.82 with each other, which is worth about 1.15 independent opinions. Fable 5.1 can be dropped without any measurable loss, and so can any other single judge. The one lead is **Opus 5's own strongest calls**. In us-panel.v3 they paid +6.4% a name before costs (76 names, 17 days, 70% right), against +2.5% for the panel's top 20%. That lead does not appear in us-panel.v2, in the August-September re-judge, in the v3b stage or in Europe and Japan. Run it as a shadow book and do not switch to it. Extremising the probabilities makes them worse, and disagreement is not a reason to skip a name.

Sample: `panel_discovery.csv` only. v3 is 374 names over 23 run days (29 Oct to 30 Nov) and leads. v2 is 186 names over 11 days, used as a check and never pooled for a verdict. Outcome is `mv_strategy`, the traded window, gross. Intervals are 95% day bootstraps. Rank correlations are within day, on the move divided by the sealed expected move. No December row or folder was opened.

I looked at about 45 rules (15 judge combinations, 9 ways to add them up, 7 probability stretches, 5 weights, 5 thresholds, 4 disagreement measures) and roughly 250 numbers.

## 1. Ranking and direction

| v3, within-day rank correlation | rho | minus the full panel | top 20%, return on side | right |
|---|---|---|---|---|
| Opus 5 | +0.075 [-0.03, +0.18] | -0.009 [-0.05, +0.04] | +6.35 [+3.5, +9.2] | 70% |
| Opus 5.5 | +0.083 [-0.02, +0.19] | +0.001 [-0.05, +0.05] | +3.90 [+0.1, +7.9] | 57% |
| Sonnet 5.5 | +0.057 [-0.04, +0.16] | -0.027 [-0.09, +0.05] | +1.75 [-1.6, +5.2] | 56% |
| Fable 5.1 | +0.044 [-0.06, +0.14] | -0.039 [-0.07, -0.01] | +3.22 [+0.1, +6.4] | 61% |
| Opus 5 + Opus 5.5 | +0.092 [-0.01, +0.19] | +0.009 [-0.02, +0.04] | +6.57 [+3.3, +9.9] | 67% |
| all without Fable 5.1 | +0.086 [-0.00, +0.18] | +0.003 [-0.01, +0.02] | +3.70 [+0.0, +7.5] | 59% |
| **all four (live)** | **+0.083 [-0.00, +0.18]** | | **+2.51 [-0.5, +5.7]** | 56% |

- Nobody ranks the day reliably. In v2 every combination was slightly negative (-0.05 to -0.10).
- Over all names each judge gets the side right 50 to 53% of the time in v3 and 47 to 49% in v2.
- **Smallest panel that does as well:** on ranking, one judge. Opus 5.5 alone sits within 0.05 of the panel either way. On picking the same names you need three: any three keep 91 to 93% of the panel's top 20%, a single judge keeps 68 to 85%.

## 2. The Opus 5 lead, and the case against it

For it, all in v3:

- It survives a correction for picking the best of 15 combinations: shuffling moves within days gives p 0.002 for the return, and p 0.04 to 0.05 for the gap with the panel. On moves divided by the expected move, the gap's p is 0.12.
- One outlier helps the comparison: AMBR, a $0.63 stock that rose 75% against the panel's short. Without it the gap is +2.7 [+0.8, +5.3]. With moves capped at 25% it is +3.0 [+1.2, +5.3].
- It holds with each day's average move removed (+5.2%).

Against it:

- **v2:** Opus 5 own percentile 80 or higher paid -0.5% (42 names, 10 days, 48% right).
- **August-September blind re-judge (128 US names, 21 days):** Opus 5 was the *weakest* of the four, +2.9% in the top 20% against +5.4% for Sonnet 5.5.
- **Live panels in Europe and Japan, October-November (695 names):** Opus 5 is no better than the panel (+0.3 points [-0.4, +1.1]). Fable 5.1 was best there.
- **v3b stage, same names with other evidence (92 names, 9 days):** Opus 5's top 20% lost 4.4%, or 1.8% with moves capped at 25%.
- **Names we could trade** ($1 or more, $200k a day, shorts only if shortable), at the live threshold: Opus 5 +6.8% (36 names), panel +6.0% (30 names), so little is gained in the book as we run it. At equal counts, before the shortable check, the gap is still there: +2.5 [+0.3, +5.3].

The best judge changes with the sample: Sonnet 5.5, then Opus 5, then Fable 5.1. That is what choosing among near-copies looks like.

## 3. Probabilities

- **No judge's p_up beats a flat 50% reliably.** Brier gain of the mean p_up, times 1,000: +2.6 [-3.6, +8.4] in v3 and -6.5 [-15.8, +3.4] in v2.
- **Calibration slope** (1 is right, 0 is no information): v3 mean +0.80 [-0.10, +1.61], v2 -0.33 [-1.64, +0.72].
- **Stretching away from 50% hurts.** Doubling the log-odds costs 4.4 [-0.9, +10.0] in v3 and 13.4 [+4.0, +22.5] in v2. The best stretch fitted on the other days was 0.7 to 1.0, so shrink if anything. The textbook gain from extremising needs judges with different information, and these share one evidence pack.
- In v3 the shorts carried the signal: said 39% up, was 28% (36 names). The longs did not: said 60%, was 48% (27 names). v2 shows neither.

## 4. Redundancy

- Right or wrong on direction correlates 0.58 to 0.77 between judges. Errors on p_up correlate above 0.99, but mostly because they share the outcome.
- All four pick the same side on 67% of names, and are then right 54% of the time.
- **The evidence matters more than the judge.** Within one stage, different models correlate 0.88 (0.86 in v3b). The *same* model on the same name with v3b's evidence and prompt correlates only 0.51 to 0.65. A second search adds more variety than a fifth judge. On the 92 shared names it did not add return.

## 5. Disagreement, scale, drift

- **Disagreement is not a warning.** At equal `panel_pct`, a wider spread of p_up went with a better return on the side in v3 (+0.17 expected moves per standard deviation [+0.05, +0.33]), but v2 shows nothing (+0.01). This was already a lead on the first half of v3; on November alone it is +0.10 [-0.04, +0.27]. The number of judges on the side sorts nothing. Do not gate on agreement and do not reward dissent.
- **Percentile or raw size makes no difference:** rho +0.004 [-0.01, +0.02] apart, 89% the same top 20%. Median, vote count, weakest link and mean p_up are no better in v3. Dividing sizes by the expected move is slightly worse in v3 (-0.036) and slightly better in v2.
- **Drift is in the scale, not in the skill.** Opus 5's median size went from 0.6 in the first week to 1.7 in early November, then 1.2. So "own top 20%" caught 11% to 33% of names per full week. Daily rank correlation rises over time for Opus 5 (Spearman 0.40, p 0.03, 30 days), which is mostly the v2 to v3 change, one of five such tests.

## 6. Rules frozen for December

`verify_frozen.py` holds them exactly; run it once as `python3 verify_frozen.py ../../data/panel_all.csv v3_dec`. I have run it on discovery only (`frozen_discovery.txt`). Moves in J1 to J4's books are capped at 25%.

| Id | Rule | Pass | Discovery v3 |
|---|---|---|---|
| J1 | Opus 5 own percentile 80 or higher, its side, earns money | mean above 0 and P(at or below 0) under 0.10 | +5.75 [+3.2, +8.4] |
| J2 | Opus 5's top 20% beats the panel's top 20% | gap above 0 and P under 0.10; refuted if below 0 | +3.0 [+1.2, +5.3] |
| J3 | Dropping Fable 5.1 costs no ranking | lower bound of the rho gap above -0.05 | +0.003 [-0.014, +0.023] |
| J4 | Opus 5 + Opus 5.5 rank as well as four | same | +0.009 [-0.016, +0.036] |
| J5 | Doubling the log-odds does not improve Brier | gain at or below 0 | -4.4 |
| J6 | Mean p_up does not beat 50% | interval holds 0 | +2.6 [-3.6, +8.4] |
| J7 | Raw size ranks like percentile | gap under 0.03 | +0.004 |
| J8 | Spread of p_up does not hurt the return | effect at or above 0 | +0.17 |

**What December can and cannot settle.** One name's return has a standard deviation of about 12 points. With 15 names in the Opus 5 book the standard error is about 3 points, so J1 can pass or fail but J2 can hardly be confirmed. J5 to J8 are nulls: a December pass is weak support.

## 7. What to do

1. Record an Opus 5 shadow book beside the live one. Do not reweight: v3 and v2 disagree, and at the live threshold on tradable names the gain is under one point.
2. If tokens matter, drop Fable 5.1 from the US panel. This changes the percentile mix, so it needs a new version number. It does not raise returns.
3. Do not add judges, stretch probabilities, change the scale or filter on agreement. Spend the effort on different evidence.

**Costs.** All returns are gross. A 0.5% round trip takes 0.5 points off every book; it changes none of the comparisons, because every book here trades each name once.

Scripts: `judges.py`, `judges2.py`, `judges3.py`, `verify_frozen.py`, each under 20 seconds. Output: `results.txt`, `results2.txt`, `results3.txt`, `frozen_discovery.txt`.
