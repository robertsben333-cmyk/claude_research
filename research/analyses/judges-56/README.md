# Opus 5.6 and Sonnet 5.6 as panel judges (2026-12-21)

**Question (operator).** Run the existing test set on Opus 5.6 and Sonnet 5.6 as judges.

**Answer: no case for swapping either into the panel.** Opus 5.6 judges much like Opus 5.5
and ranks slightly worse on the clean set. Sonnet 5.6 looks like the best judge on the old
test set, but on part of that set it scores just as well with no evidence at all, and on the
clean set it ranks nothing. Research only, not investment advice. Trial output: never pool it with live runs.

## What was run

`PREREG.md` was committed before the first judge ran. 383 names, 46 sessions, one per pack
per model, exact ids `claude-opus-5-6` and `claude-sonnet-5-6` at high effort, in a
directory holding only the pack and the judge files as they stood in git at the time.
No CLAUDE.md, no web. `runs.json` records the model served, every file read (none outside
the directory), that every company's pack was read, and that every sum adds up.

| set | what | US names resolved |
|---|---|---|
| A | Opus 5-era re-judge packs, 08-31 to 09-22 | 116 (plus 21 EU and Japan) |
| B | stage E-P packs, 10-05 to 10-13 | 35 |
| C | stage E-P packs, 10-26 to 11-06 (the Fable 5.2 trial) | 194 |

A + B is the standing test set (`../rejudge-codex/`). Both models report a training cutoff
of October 2026, so C is the cleaner set. Its first five days are still in October.

## Result, US, gross

rho is the within-day rank correlation with the move, permutation p. Top 20% is on each
judge's own largest |impact_sum|, traded on its sign.

| judge | A+B rho (p) | A+B top 20% | C rho (p) | C top 20% |
|---|---|---|---|---|
| **Opus 5.6** | +0.143 (0.090) | +5.69%, 79% right (29) | +0.036 (0.63) | +3.94%, 49% (37) |
| Opus 5.5 | +0.132 (0.140) | +3.70%, 67% (30) | +0.087 (0.24) | +5.82%, 57% (35) |
| **Sonnet 5.6** | +0.297 (<0.001) | +5.39%, 73% (30) | −0.046 (0.53) | +1.80%, 45% (38) |
| Sonnet 5.5 | +0.236 (0.004) | +9.26%, 87% (30) | −0.045 (0.54) | +4.62%, 54% (37) |
| Opus 5 | +0.200 (0.023) | +6.71%, 79% (28) | +0.066 (0.37) | +3.06%, 55% (38) |
| Fable 5.1 | +0.199 (0.025) | +4.21%, 74% (27) | +0.052 (0.50) | +2.45%, 50% (36) |
| current panel | +0.203 (0.017) | +6.96%, 81% (26) | +0.063 (0.40) | +4.47%, 54% (28) |
| panel, Opus 5.6 for 5.5 | +0.208 (0.017) | +5.90%, 82% (22) | +0.041 (0.57) | +3.72%, 50% (26) |
| panel, Sonnet 5.6 for 5.5 | +0.250 (0.005) | +7.57%, 83% (23) | +0.072 (0.34) | +2.07%, 50% (28) |
| panel, both | +0.247 (0.004) | +7.24%, 83% (23) | +0.054 (0.46) | +2.90%, 46% (28) |

GPT-6-Astra and sol61 on A+B: rho +0.051 and +0.063. Shorting everything: +0.27% on A+B,
−0.66% on C.

**Paired, 95% day bootstrap, on C.** Opus 5.6 minus Opus 5.5: rho −0.051 [−0.10, −0.01],
return on the 39 largest calls −0.8 points [−3.0, +1.1]. Sonnet 5.6 minus Sonnet 5.5: rho
−0.001 [−0.10, +0.10], return −1.4 points [−5.1, +3.3]. At an equal 39 names the panel with
Sonnet 5.6 returns 1.4 points more [+0.2, +3.3], where the live cut of 80 returns 2.4 points
less (table). The two readings of the same swap point opposite ways and the difference is
four names, so neither is a result.

## Why Sonnet 5.6's score on the old set does not count

Asked with ticker, date and session only, neither model claimed to recall one outcome. But:

| within-day rho, set A (Aug to Sep) | with evidence | no evidence (p) | evidence, after removing the no-evidence view (p) |
|---|---|---|---|
| Sonnet 5.6 | +0.197 | **+0.270 (0.007)** | +0.039 (0.69) |
| Opus 5.6 | +0.101 | +0.098 (0.34) | +0.073 (0.47) |

Without evidence Sonnet 5.6 gets 67% of its calls in A right and 42% in C. That is what
partial memory of the outcomes looks like. It is not proof: a stock prior that happened to
work in September would look the same. Either way A cannot credit this model, and the plan
required a flat control. On B the control is flat for both, but B is 35 names on which every
panel judge ranks well. The removal step (`scripts/leak_check.py`) was added after seeing
the control and is not in the plan.

## Also worth knowing

- **Sonnet 5.6 is the most independent judge.** Its scores on C correlate 0.57 to 0.64 with
  the panel's judges, against 0.78 to 0.89 between those. Independence only helps if the
  independent part is right, and on C it is not.
- **Both 5.6 models size larger than their 5.5 versions** (C median 1.20 against 0.95, and
  1.04 against 0.80; 80th percentile 2.52 against 1.94, and 2.22 against 1.68). A swap would
  need a fresh percentile history.
- **No judge ranks C.** The set cannot separate good judges from each other.

## Limits

One pass per name; earlier work found the same judge re-run agrees with itself at only 0.54
to 0.69, and the intervals above do not contain that noise. The 5.5-era judges read set C
live through the pinned agents, the 5.6 models read the same packs headless without
CLAUDE.md. A and B were used to develop the panel. About a dozen comparisons were made, so
one interval that excludes zero is expected by chance. Gross of costs.

## Files

`out/<model>/<pack>.json` raw judgements, `rows.json` one row per name, `results.txt` and
`results.json` all tables, `set-c-rows.json` moves and Fable 5.2 scores copied from branch
`claude/project-thread-sg8cyk`. Rerun: `scripts/build.py <workdir>`, `run.py`, `recall.py`,
`collect.py`, then `score.py` and `leak_check.py`, which need only `rows.json`.
