# Does the evidence itself predict anything the panel score does not?

## Answer

**No. Nothing in the content of the evidence adds to the panel score once you correct for the number of things tried.** Source type, age, numbers in the text, conflicts, "already priced" admissions and the words themselves all score about the same as shuffled labels.

Two weak hints kept the same sign in every prompt version. They are the only things worth testing on December:

1. **Fewer findings, better call.** At panel_pct 60 or higher (v3), names with at most 7 filed findings returned +6.0% on the panel's side (70 names, 66% right). Names with 8 or more returned 0.0% (63 names, 52% right). The gap is +6.0 points, 95% interval +0.4 to +11.7, over 21 days. It leans on November: without the three largest moves in each group, the gap is gone in v3_dev and v2 and stays only in v3_nov. The family-wise p in its screen is about 0.4. This is a lead, not a finding.
2. **The searcher as a fifth vote.** When the searcher's own sum had the opposite sign to the panel, the panel's side did worse in v2, v3_dev and v3_nov. It rarely matters for the book: only 10 of the 133 v3 names at 60 or higher disagree.

December was not opened. All returns are before costs, on the traded window, on the panel's side.

## Data and method

- 560 names over 34 run days, 14 October to 30 November, with 4,224 filed findings. Verdicts rest on v3 (374 names, 23 days). v2 (186 names, 11 days) only checks the sign.
- The move is the traded-window move divided by the sealed expected move (a stand-in where none was sealed), capped at 3, less the day's average.
- Each finding is weighted by the average size the four judges gave it. Rebuilt this way, the net of the findings has a rank correlation of 0.99 with the panel score.
- The screen uses ranks within the day and removes the panel score first. The null shuffles outcomes within the day 1,000 times. The family-wise p uses the largest correlation in each shuffle. Days with fewer than four names drop out, which leaves 368 v3 names over 20 days (117 over 15 days at 60 or higher).
- **About 300 feature-and-outcome tests were run on v3**, plus their v2 repeats and a few threshold checks.

## 1. Screen of 59 evidence features (`analyse.py`)

| Question (v3, given the panel score) | Features | p < 0.05 expected | Seen | Lowest family-wise p |
|---|---|---|---|---|
| Direction of the move, traded window | 29 | 1.5 | 0 | 0.74 |
| Direction of the move, close to close | 29 | 1.5 | 1 | 0.64 |
| Is the panel's side right, all names | 30 | 1.5 | 2 | 0.39 |
| Is the panel's side right, 60 or higher | 30 | 1.5 | 0 | 0.83 |
| Size of the move against expected | 30 | 1.5 | 0 | 0.83 |

- The average strength of the features is close to that of shuffled data in every row (for direction, 0.044 against 0.043).
- The direction features do not repeat between versions. v2 and v3 agree on the sign for 45% of them, which is a coin flip.
- One-sided evidence, net direction on any single line, and conflicts the searcher noted add nothing.

## 2. Is a judged point worth more in one class of evidence? (`rules.py`, part 1)

| Difference in move per judged point | v3 | v2 |
|---|---|---|
| Primary minus secondary sources | +0.10 [-1.40, +1.79] | -0.76 [-2.05, +0.81] |
| Last 14 days minus older than 60 days | -0.05 [-2.58, +2.68] | -0.16 [-1.69, +1.46] |
| Independent minus shared source | -0.99 [-2.42, +0.76] | -0.10 [-0.97, +1.50] |
| Number-dense minus wordy | +0.40 [-0.99, +1.47] | -0.34 [-1.28, +1.06] |
| "Not priced" argument minus "partly priced" admission | +1.45 [-0.38, +3.16] | +0.28 [-1.12, +1.47] |
| Guidance minus reported quarter | +1.21 [-0.48, +2.99] | -0.64 [-1.72, +0.44] |

Every 95% interval contains zero. They are wide, so this shows no case for weighting by class. It does not prove the classes are equal.

## 3. Text models, walk-forward (`text_model.py`)

Ridge on TF-IDF words and word pairs, trained on all earlier days, scored on the 23 v3 days. Ten combinations of input and target, two penalties each, 200 shuffled-label placebos per model.

| Input, target | Rank correlation given the panel (penalty 1) | 95% interval | Placebo p (one-sided) |
|---|---|---|---|
| Findings text, direction | -0.00 | -0.12 to +0.09 | 0.54 |
| Up-items minus down-items, direction | -0.05 | -0.14 to +0.05 | 0.81 |
| Judges' notes, direction | +0.05 | -0.02 to +0.12 | 0.15 |
| All direction features plus panel, direction | -0.03 | -0.14 to +0.10 | 0.72 |
| Findings text, panel right? | +0.06 | -0.01 to +0.14 | 0.18 |
| "Why not priced" text, panel right? | +0.06 | -0.03 to +0.13 | 0.10 |
| Judges' notes, panel right? | +0.08 | -0.04 to +0.19 | 0.04 |
| All quality features, panel right? | -0.02 | -0.15 to +0.12 | 0.68 |
| Findings text, size of move | -0.00 | -0.13 to +0.11 | 0.53 |
| All quality features, size of move | -0.06 | -0.19 to +0.06 | 0.92 |

- The best of the 20 models has p 0.035. One in 20 at that level is what chance gives.
- The method does work: the same text predicts the panel score itself at +0.28 (findings), +0.49 (up minus down) and +0.53 (judges' notes). It can read what the panel thinks, but nothing about the outcome beyond that.
- Placebo correlations spread by about 0.05, so a gain well above 0.10 would probably have shown. A smaller one could still be hidden.

## 4. The two hints (`rules.py` part 2, `confound.py`)

**Number of findings: mean return on the panel's side** (panel_pct 60 or higher, unless stated)

| Sample | 7 or fewer | 8 or more | Gap, 95% interval | Without the 3 largest moves per group |
|---|---|---|---|---|
| v2 | +1.4% (44) | -1.8% (31) | +3.2 [-0.3, +7.1] | -0.3% against +0.4% |
| v3_dev | +5.1% (37) | +2.3% (42) | +2.8 [-3.6, +8.8] | +1.8% against +1.9% |
| v3_nov | +7.0% (33) | -4.7% (21) | +11.7 [+1.2, +19.6] | +6.6% against -4.4% |
| v3 together | +6.0% (70) | -0.0% (63) | +6.0 [+0.4, +11.7] | +4.3% against +0.3% |
| v3, 80 or higher | +7.7% (33) | -1.7% (25) | +9.4 [+0.6, +21.1] | +7.4% against -1.1% |

- It is only partly company size. Larger companies get more findings (rank correlation 0.28), but the correlation given score, market cap, volume and volatility stays at +0.11 (p 0.035 uncorrected, v3, all names).
- More reasons for doubt: the cut at 7 is the median and was fixed before looking, but a cut at 6 gives only +1.6. In v2 over all names there is no effect (+0.01). At 60 or higher the rank version is +0.12 with p 0.23. An earlier review (`us-panel-v3-information`) found the number of findings sorted nothing between 50 and 79.
- One possible reason is that a long list means there was no decisive item. That is a guess: in v3 the share held by the largest item predicts nothing.

**Searcher sign.** All versions, all names, less the day's average: +0.6% when it agrees (451) against -2.2% when it does not (109), a gap of +2.9 [+0.7, +5.3]. The rank correlation given the score is +0.11 (p 0.01 before any correction). The medians are +0.3% and -0.1%, so the gap sits in the tails.

## 5. Frozen tests for December (`python3 holdout.py december`, once)

The code was only rehearsed on v3_nov, which is part of this exploration.

- **F1.** panel_pct >= 60. Mean `ret_strategy` with `n_findings` <= 7 minus `n_findings` >= 8. Passes if the gap is above 0 and the lower end of the 80% day-bootstrap interval is above 0. Read the version without the three largest moves beside it.
- **F2.** All names. Mean side return, less the day's average, when the sign of `searcher_sum` equals `panel_side`, minus the rest. Same pass rule.
- **F3 (null).** Findings-text ridge, penalty 1, trained on discovery, target "panel right?". Expected rank correlation given panel_pct inside -0.15 to +0.15.
- **F4 (null).** Move per judged point, primary minus secondary sources. The 95% interval should contain 0.

One month can confirm an F1 gap of many points and nothing smaller. A pass is a reason to run a shadow book, not to change the live rule.

## What to do with this

- Do not build a text model, a source-quality weight or a freshness weight on this evidence.
- Do not ask the searcher for more findings. Nothing here shows that more evidence makes a better call, and the only hint points the other way.
- If F1 passes, log "at most 7 findings" beside the live selection. In v3 the names with 8 or more earned about zero before costs, so dropping them would save the costs too.

## Not done

- The v3b `evidence_type` and `expectations` fields: too few days in this window, and v3b is a separate track.
- Rejected and out-of-window items were only counted, not read.
- No cost model: spreads are not in these files.
- Source class and age come from each finding's main link and stated date, by pattern matching. They were not checked by hand.
