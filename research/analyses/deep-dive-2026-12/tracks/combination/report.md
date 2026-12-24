# Combination: do the parallel stages add independent information?

Exploration on run days to 2026-11-30 (prompt us-panel.v3: 374 names, 23 run days). December is untouched and is the test.

## Answer

**No, not measurably. Do not average the stages.** The stages read the same names in much the same way (rank correlation 0.60 to 0.70 between stages), so four of them are worth about one and a half independent opinions. No equal-weight average ranks a day clearly better than E-P alone, and fitted weights do not either.

Two leads are worth one December test each:

1. **A strong stage H lean on E-P's side marks the better E-P calls.** At `panel_pct` >= 60, confirmed calls paid +7.9% against +1.0% for the rest. This is not established: the family-wise p is 0.23.
2. **E-P ranks only the 12 names the sweep puts first.** Within-day rank correlation is +0.17 on them and -0.10 on the rest. It showed the same sign on 8 v3 days that were not used to find it.

All returns are gross on the traded window (in 13:30 ET; amc out at the next open, bmo out 13:00 ET). Take off about 1.5 points for costs, the flat round trip this repo uses. Real spreads are not measured here.

## 1. The stages are not independent

| pair | rank correlation | both take the same side | correlation of right/wrong (phi) |
|---|---|---|---|
| E-P / v3b | 0.63 | 75% | 0.50 |
| E-P / H evolving | 0.60 | 70% | 0.42 |
| E-P / H control | 0.60 | 75% | 0.49 |
| v3b / H evolving | 0.70 | 79% | 0.59 |
| H evolving / H control | 0.69 | 81% | 0.62 |
| E-P / its own searcher's `p_up` | 0.85 | - | - |
| the 4 judges inside E-P (mean) | 0.82 | - | - |

- On the 58 names all four stages judged (7 days), the mean correlation is 0.58: 1.45 effective opinions out of 4. The four judges inside E-P are worth 1.15 out of 4.
- That caps the gain. With equal skill, averaging two stages at 0.60 lifts a rank correlation by at most 12%, for example 0.18 to 0.20, and four stages by 21%. The difference between that average and E-P alone has a standard error of about 0.04 on 156 names, so a gain that small would need roughly 500 run days to show.

## 2. Averages do not rank better than E-P alone

Within-day rank correlation with the traded move, on the same names; brackets are 95% day-bootstrap intervals.

| combination | names / days | combination | E-P alone | difference |
|---|---|---|---|---|
| E-P + H evolving | 156 / 15 | +0.155 | +0.182 | -0.03 [-0.11, +0.05] |
| E-P + H evolving + H control | 117 / 15 | +0.204 | +0.204 | 0.00 [-0.12, +0.10] |
| E-P + v3b | 92 / 9 | +0.053 | +0.116 | -0.06 [-0.12, +0.01] |
| all four | 58 / 7 | +0.093 | +0.223 | -0.13 [-0.32, +0.18] |

- **Fitted weights** (ridge, earlier days only): E-P + H evolving beat the equal average by +0.05 [-0.03, +0.13], by putting nearly all weight on E-P. That is E-P alone again. With the control added they were worse (-0.03).
- **The judges against the searcher.** The searcher's own `searcher_sum` ranks at +0.122 [+0.04, +0.20], the panel at +0.108 [+0.01, +0.21]; difference +0.01 [-0.08, +0.10]. The four judges show no measurable ranking gain over the evidence sizes they were handed. The searcher's `p_up` (+0.091) adds nothing beside the panel.
- **v3b** ranks at -0.04 [-0.17, +0.15] on its first 9 days. That is an early look: its pre-registration says nothing is read before 20 run days, so it is no verdict on v3b, and the v3b decision must not use it.

## 3. Does confirmation pay?

Being merely on the same side does not. Over all scores, calls H evolving agreed with were right 54% of the time (105 names) and the others 63% (51 names); the return gap is +0.9 points (p 0.69).

A **strong** lean (H at least 5 points from 50, on E-P's side) looks better. E-P calls at `panel_pct` >= 60:

| confirmed by | confirmed | not confirmed | gap [95%] | gap, returns capped at 20 |
|---|---|---|---|---|
| H evolving >= 5 | 40 names, +7.8%, 65% right | 24 names, +0.3%, 54% | +7.6 [0.0, +15.7] | +4.0 (p 0.18) |
| H control >= 5 | 28 names, +11.4%, 79% right | 20 names, -1.7%, 50% | +13.0 [+4.8, +20.8] | +8.1 (p 0.02) |
| mean of the H views >= 5 | 37 names, +7.9%, 62% right | 27 names, +1.0%, 59% | +6.9 [+0.4, +12.8] | +3.0 (p 0.30) |

For it: all 27 cells (three E-P floors, three H views, three thresholds) have a positive gap. Confirmed calls move no more than the others (mean 13.0% against 12.4%), so this is not just volatility. It holds with entry at the close, after H has published: +7.7% against +0.2%.

Against it:
- The best of 27 cells has a family-wise p of 0.23.
- It fades at a threshold of 7.
- It sits mostly in the second half of the days: gap +3.1 in the first 7 and +12.5 in the last 7.
- Three losing calls carry much of it: AMBR (+75% against a short), JMIA and RRGB.

**Timing.** H publishes around 14:30 to 14:45 ET, after E-P buys (about 14:00). Using it as a filter means entering near the close or running H earlier.

## 4. E-P works on the names the sweep ranks first

E-P looked better on the names stage H took than on the names it left. H simply takes the 12 highest `hunt_priority` names, so I checked that rule on days before H existed.

| days | top 12: rank correlation, return per name | rest | return gap |
|---|---|---|---|
| 15 H days (where it was seen) | +0.16, +2.5% (161 names) | -0.06, -1.9% (90) | +4.4 [+1.3, +7.8] |
| 8 earlier v3 days (new) | +0.18, +2.0% (76) | -0.18, -2.0% (47) | +4.0 [-2.3, +10.6] |
| 11 v2 days (older prompt) | -0.16, -1.3% (122) | -0.28, +0.2% (64) | -1.5 [-5.2, +1.9] |

It does not carry to the older prompt. It is also unproven at the traded floor: at `panel_pct` >= 80 the rest is only 12 names. If it holds, a cap of 12 names costs nothing and saves 8 searchers a day.

## Frozen for December

`frozen_test.py --csv ../../data/panel_all.csv --from 2026-12-01` runs all of these. Resampling is by day. "Holds" means the interval excludes zero; the right sign alone is "unresolved"; the wrong sign is "fails".

- **C1 (rule out averaging).** Rank by `panel_pct_signed`/54 + (H evolving `p_up` - 50)/6 against `panel_pct_signed`, on names with both. Averaging is ruled out unless the difference is above zero with its interval.
- **C2 (lead, primary).** Among `panel_pct` >= 60 with an H view: mean of the available H views at least 5 points on E-P's side, against all others. Expected gap positive on `mv_strategy` and on `h_move`. C2b is the same with H control only.
- **C3 (rule out).** H merely on E-P's side (above 50 for a long) does not separate returns.
- **C4 (lead).** Rank each day's E-P names by `hunt_priority` (ties by ticker). E-P's return per name and rank correlation are higher in the top 12 than in the rest.
- **C5 (rule out).** `searcher_sum` ranks no worse than `panel_pct_signed`.
- **C6 (early look only).** E-P + v3b does not outrank E-P. Not a v3b verdict.

## What was tried, and two warnings

About 200 result rows, many overlapping: 141 in `combine.py`, 53 in `confirm.py`, 27 cells in `familywise.py`, 4 day groups in `priority.py`. Few would survive a full correction.

- **I saw some December numbers.** While reading background I opened `researcher_holistic/analysis/evaluation.md`, generated 2026-12-23. It pools stage H results including December. It shows H leans of 5 or more doing reasonably overall, control included, and E-P's >= 80 calls on H's names paying. I opened no December rows, but C2 and C2b are therefore not fully blind. That is why the primary is the mean of both views and not the control, which looked best.
- **H's playbook changed** three times in this sample (hp.v1 to hp.v4) and hp.v4 leans about 1.5 times wider, so "5 points" does not mean the same thing across versions. Only the control is on a fixed scale.
