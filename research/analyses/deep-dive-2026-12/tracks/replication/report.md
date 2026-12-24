# Do the November claims about stage E-P hold on the names after them?

*2026-12-24. Test sample: 321 us-panel.v3 names on 26 run days, 13 Nov to 21 Dec, unseen by either earlier analysis. The test list was fixed first in `PLAN.md`.
Outcome: the traded window, gross. Brackets are 90% intervals from resampling whole run days. "Dev" = 29 Oct to 12 Nov (217 names, 11 days).*

## Answer

**The panel's score and probability held up. The ideas for improving on them did not.**

- Four of 17 planned tests passed the bar I set beforehand: the value of a judged point, the within-day ranking, the calibration of p_up, and "previous reaction on our side".
  Only p_up survives a correction for running 17 tests (corrected p 0.03; the next best is 0.42).
- **None of the leads A to F replicated.** Lead F (disagreement between judges is good) came out reversed.
- **The $0.3-10bn market-cap rule is gone**: 0.0 points better than the rest, against +4.8 and +7.0 before.
- The ranking after 12 Nov sits in companies under $0.3bn. Above $0.3bn it is zero in this sample (rho +0.01). Those small names cost the most to trade, and many cannot be shorted at Alpaca.

## The 17 planned tests

| Claim | Was | Now | P(sign as claimed) | Verdict |
|---|---|---|---|---|
| A judged point is worth about 0.8 point of move | +0.82 | +2.0 [0.0, 4.1]; +1.1 with outliers clipped | 0.95 | **replicated**, size loose |
| The score ranks the day (within-day rho) | +0.08 | +0.12 [0.02, 0.23], 20 days | 0.97 | **replicated** |
| p_up is calibrated (slope, 1 = perfect) | 0.71 | 0.94 [0.41, 1.50] | 1.00 | **replicated** |
| Previous reaction on our side is better | no size stated | +2.7 points [0.0, 5.4], 238 names | 0.95 | **passed**, see below |
| panel_pct >= 60 beats below 60 | +3.2 | +2.0 points [-0.2, 4.3] | 0.93 | same sign, not shown |
| panel_pct >= 80 earns | +2.8% | +4.1% [-1.0, 8.3], 46 names | 0.91 | same sign, not shown |
| Large caps (> $10bn) lose | -2.1% | -1.1% [-2.3, 0.4], 69 names | 0.88 | same sign, not shown |
| Technology is weak | -3.5 points | -1.2 [-3.7, 1.5] | 0.78 | same sign, not shown |
| Lead A: consensus evidence counts for less | below average | slope +0.7 above the rest [-2.8, 4.5] | 0.39 | failed |
| Lead B: expectations evidence helps | +0.13 per sd | 0.00 [-0.09, 0.11] | 0.51 | failed, old size excluded |
| Lead C: statements inside the quarter help | +0.10 | -0.05 [-0.31, 0.09] | 0.31 | failed, old size excluded |
| Lead D: one-offs are weak | -0.13 | +0.06 [-0.22, 0.35] | 0.36 | failed |
| Lead D: peer read-throughs are weak | -0.09 | -0.01 [-0.16, 0.16] | 0.52 | nothing there |
| Lead E: counterparty numbers are best | above average | -6.9 [-20.5, 2.6]; -0.6 clipped | 0.20 | failed |
| Lead F: a contested call is not weaker | +0.12 per sd | **-0.11 [-0.20, -0.02]** | 0.02 | **reversed** |
| >= 60 and $0.3-10bn beats the rest | +4.8 (v2 +7.0) | 0.0 points [-3.6, 3.8], 43 against 68 names | 0.51 | failed, old size excluded |
| Free control: minus the 20-day run-up | +0.34 (Sept) | rho **-0.13 [-0.24, -0.02]** | 0.02 | **reversed** |

Leads are in expected moves per standard deviation, day effects removed.

## What sits behind these

**Leads A to F.** The original labels were never committed, so I rebuilt them with a classifier trained on the tags v3b's searchers give their own findings (77% agreement in
cross-validation; F-score 0.48 for counterparty items, 0.65 for mid-quarter statements, 0.78 to 0.93 for the other lead types). On the old sample my versions reproduce B, F and the peer half of D in sign,
A only by sign, and not C, one-offs or E. So C, one-offs and E are weaker tests of the original claim. Two cross-checks agree with the null: v3b's own tagged items (240 names, 18 days) bring no lead to the bar,
and lead B at panel_pct >= 60 is negative in both stages (-0.16 and -0.42 per sd). The type weights of the two periods barely correlate (0.07).

**Calibration is good but narrow.** The judges' mean p_up still has a standard deviation of 6 points. On its own it beats a flat 50% by 0.0036 Brier points [-0.0007, 0.0082]. At 58 and higher or 42 and lower (60 names)
the panel was right 6 points more often than it claimed. Above $0.3bn the slope falls to 0.52 [-0.19, 1.26].

**The gradient (seen after the fact).** The review said a 90 is no surer than a 65. After 12 Nov it was: -1.3% (60-69), +1.3%, +2.2%, +7.4% (90+, 17 names). Inside >= 60 that is +2.5% per 10 points [0.2, 4.2]. Dev
had -0.7, and both periods together give +1.4 [-0.2, 2.8]. That does not support moving the 80 floor down.

**Where the return came from (after the fact).** At >= 60, 43 of 111 names were under $0.3bn (dev: 7 of 79). They made +3.5% each, driven by 30 shorts at +5.9%; Alpaca marked 11 of those 30 unshortable. Longs at >= 80
lost 2.5% and shorts made 7.6%, the opposite of dev (+6.3% and -0.5%), so neither side deserves a rule.
Dropping unshortable shorts and names under $200k a day leaves +1.3% per name at >= 60 (90 names), +0.2% without the three largest moves.

**Net of costs.** On this stage's own orders the quoted spread at entry had a median of 0.4% for $0.3-10bn. Under $0.3bn the quotes (IEX only, median 27%) are unusable, so I cannot give a net number there, and no net number for the full book.
The $0.3-10bn book at >= 60 made +0.5% a day net [-2.5, 3.6] over 17 days. The >= 80 book above $0.3bn made +4.3% net [-3.8, 12.9] on 18 names, and +0.02% per name gross without the three largest.

**Previous reaction.** The claim is in neither source document, so I tested the plain reading. It passed at 2.7 points here and 2.7 in dev. But the effect needs no panel: following the last reaction made +1.4% a name here
[0.2, 2.7]. On earlier names it was absent (v2 +0.1%, 184 names; stage E in September and October -1.5%, 86 names). Over all 712 names it is +0.8% [0.1, 1.5] gross with 51% right. Treat it as a number to log, not a rule.

## What to do

1. Do not add a market-cap band, a sector filter or a disagreement bonus to the rule. If a shadow book for the $0.3-10bn band is running, let it run but expect nothing.
2. Write no further prompt text on leads A to F. For B, C and F the old effect size is excluded; A, D and E are only not shown. v3b already carries them; judge it on its own pre-registration.
3. Stop using minus the 20-day run-up as "the control to beat". It has been zero or wrong since October. Do not flip it either: the reversal is all November (-0.25; December -0.02).
4. Report every panel result split at $0.3bn and by tradable or not. That split decides whether the ranking is worth anything after costs.

## Limits

17 planned tests, 20 planned side cuts and about 45 more cuts after reading the results, each marked in `followup.py`. Twenty-six days detect only large effects: most intervals are 4 to 8 points wide.
What predicts the move once the release is known could not be tested, because stage M has no resolved mornings after 12 Nov in the repo.
Scripts: `label_items.py`, `replicate.py`, `followup.py`, `last_reaction.py`; output in the matching `.txt` files. This is research, not investment advice.
