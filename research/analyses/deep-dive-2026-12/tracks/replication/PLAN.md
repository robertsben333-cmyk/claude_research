# Replication plan (written 2026-12-24, before any outcome after 2026-11-12 was read by this track)

**Test sample ("new")**: stage E-P us-panel.v3 names with run day after 2026-11-12: v3_nov + v3_dec, 321 names, 26 run days.
**Reference ("dev")**: v3_dev, 29 Oct to 12 Nov, 217 names, 11 run days: the sample most claims were read off. Same code runs on it, only to
check that my definitions reproduce the original claim. v2 is printed for reference and never pooled.

**Outcome**: `mv_strategy` (in 13:30 ET, amc out at next open, bmo out 13:00 ET), gross. `mv_close` (close to close) is a check.
"Scaled" = move / sealed `expected_move_pct`; where that is missing, / mean of the four judges' `abs_move_pct`.
"Day effects removed" = minus that day's mean, only on days with 3 names or more.

**Uncertainty**: resample whole run days, 4,000 times. 90% interval and P(sign as claimed). Checks on every test: scaled move clipped at +-3 (or
median for raw returns), and dropping the 3 largest moves.

**Verdicts, fixed now**
- REPLICATED: sign as claimed and P >= 0.95, and the sign holds in both checks.
- SAME SIGN, NOT SHOWN: sign as claimed, P < 0.95.
- FAILED: sign reversed. "REFUTED AT THE CLAIMED SIZE" is added when the 90% interval excludes the size claimed.
- Holm correction over the primary tests is reported next to it.

**Evidence types.** The review's hand/keyword labels were not kept (`hier*.py` was never committed). I rebuild them without looking at outcomes:
a text classifier (TF-IDF + logistic regression) trained on the `evidence_type` tags stage E-P v3b's searchers put on their own findings,
applied to stage E-P's findings; its cross-validated accuracy (grouped by ticker-day) is reported. Cross-check: the same tests on v3b's own tagged items with
v3b's own judges (secondary measure 5 of v3b's pre-registration, allowed after 20 run days; 23 resolved). I do not read v3b's primary comparison with E-P here.
Judged points of an item = mean over the four judges, an item a judge left out = 0.
"Share" = the type's share of the judged weight that points to the panel's side.

## Primary tests (17), one statistic each

| id | claim (source) | statistic on the new sample | expected |
|---|---|---|---|
| P1 | a judged point is worth about 0.8 point of move (review) | slope of scaled move on scaled judged sum (mean of four `impact_sum`), day effects removed | > 0, about 0.8 |
| P2 | lead A: consensus-bar evidence carries less per point | extra slope of `consensus_bar` points beside all other points | < 0 |
| P3 | lead B: evidence on what is already expected helps | side return (scaled, day removed) per sd of the `expectations` share, all names | > 0 (+0.13) |
| P4 | lead C: statements inside the quarter help | same, `mid_quarter_statement` share, panel_pct >= 50 | > 0 (+0.10) |
| P5 | lead D1: one-offs are weak | same, `one_off` share, panel_pct >= 50 | < 0 (-0.13) |
| P6 | lead D2: peer read-throughs are weak | same, `peer` share, panel_pct >= 50 | < 0 (-0.09) |
| P7 | lead E: counterparty numbers are best per point | extra slope of `counterparty` points beside all other points | > 0 (+0.5) |
| P8 | lead F: a contested call is not weaker | side return per sd of the spread (sd) of the judges' `p_up`, all names | > 0 (+0.12) |
| P9 | panel_pct >= 60 with cap $0.3-10bn beats the rest (us-edge-where H1) | mean `ret_strategy` in the group minus the rest at >= 60 | > 0 (+4.8 v3, +7.0 v2) |
| P10 | large caps (> $10bn) lose | mean `ret_strategy`, all names > $10bn | < 0 (-2.1) |
| P11 | technology is weak | mean `ret_strategy` technology minus rest, all names | < 0 (-3.5) |
| P12 | the score has a gradient | mean within-day Spearman (weighted by names) of `panel_pct_signed` with `mv_strategy` | > 0 (+0.08) |
| P13 | higher bands pay (>= 60 against below) | mean `ret_strategy` >= 60 minus < 60 | > 0 (about +3.2) |
| P14 | the live book (>= 80) earns | mean `ret_strategy` at >= 80 | > 0 (+2.8) |
| P15 | p_up is calibrated | logit slope of "stock rose" on logit(mean judge p_up), no day term | > 0, 1 = calibrated (0.7) |
| P16 | the previous reaction on our side is good. Neither source states this one; I test the plain reading | mean `ret_strategy` where sign(last reaction) = panel side minus where it is not, all names | > 0, no size claimed |
| P17 | free control: minus the 20-day run-up ranks the day | mean within-day Spearman of -run_up_20d with `mv_strategy` | > 0 (+0.34 in September, 0.00 in v3 dev) |

## Secondary, reported whatever they show, never promoted

S1 the rule of P9 as a daily book (equal weight within the day) and >= 80, >= 60 the same way; net of the spreads the broker quoted at entry on this stage's own orders.
S2 hierarchical type model (partly pooled weights): weight per type and P(above average). S3 the same leads at the other score cut, and lead C as "main item of a call >= 60".
S4 side in line with the 5-day move (H3), shorts at >= 80 (H4), usable option chain (H5) from us-edge-where. S5 bands of panel_pct. S6 `mv_close` for every primary test.
S7 the type leads on v3b's own items.

Not testable: what predicts the move given the release (review, section 4). Stage M has no resolved mornings after 12 Nov in the repo.
