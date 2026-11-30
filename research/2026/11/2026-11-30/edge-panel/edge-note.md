# Stage E-P — 2026-11-30 amc + 2026-12-01 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel.** The panel's book is traded on the live and paper Alpaca accounts at step 6b, after this note (see the run log and `alpaca-orders*.json`). All four judges ran on their pinned models (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1), no fallback. **One day is an anecdote.**

Window: 10 calendar names with a session, 10 confirmed by the sweep from company sources, 0 phantoms, all 10 hunted, none shed, all 10 searches complete. CANG's release hour was not stated; its searcher established amc from the Q2 pattern (6-K accepted 16:05 ET) and found nothing out at 12:55 ET. SEC_USER_AGENT is not set in this environment, so the FPI baselines (NIO, CANG, AMBR, MOB, PXS) carry no reaction history; searchers rebuilt some from web sources.

## The panel

| rank | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | consensus_k | panel_score | searcher impact_sum | E[return] (80% band) | p_right | weight_equal | weight_precision_tilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NIO | bmo | **yes** | 83 | short | 11 | 70 S | 94 S* | 73 S | 95 S* | 2 | -1.46 | -2.50 | +3.03% [+0.98, +5.01] | 0.63 | 1.00 | 1.07 |
| 2 | AMBR | bmo | **yes** | 81 | short | 23 | 42 S | 98 S* | 97 S* | 88 S* | 3 | -2.07 | -1.10 | +2.79% [+0.77, +4.74] | 0.61 | 1.00 | 0.93 |
| 3 | CPRT | bmo | no | 78 | short | 5 | 82 S* | 84 S* | 75 S | 72 S | 2 | -1.17 | -2.10 | +2.43% [+0.55, +4.33] | 0.59 | 0.00 | 0.00 |
| 4 | RBRK | amc | no | 76 | short | 9 | 88 S* | 64 S | 73 S | 81 S* | 2 | -1.11 | -1.50 | +2.19% [+0.45, +4.05] | 0.58 | 0.00 | 0.00 |
| 5 | PXS | amc | no | 76 | long | 9 | 80 L* | 74 L | 86 L* | 62 L | 2 | +1.12 | +2.70 | +2.08% [+0.40, +3.92] | 0.57 | 0.00 | 0.00 |
| 6 | CANG | amc | no | 74 | short | 10 | 58 S | 78 S* | 83 S* | 78 S | 2 | -1.20 | -0.60 | +1.93% [+0.35, +3.73] | 0.56 | 0.00 | 0.00 |
| 7 | CTRN | bmo | no | 68 | long | 13 | 83 L* | 48 L | 73 L | 68 L | 1 | +0.94 | +1.10 | +1.40% [+0.15, +3.05] | 0.56 | 0.00 | 0.00 |
| 8 | MOB | amc | no | 62 | short | 20 | 36 S | 54 S | 90 S* | 66 S | 1 | -0.80 | -1.20 | +0.95% [-0.07, +2.46] | 0.56 | 0.00 | 0.00 |
| 9 | NNE | amc | no | 49 | long | 15 | 35 L | 58 L | 68 L | 35 L | 0 | +0.63 | +1.90 | +0.29% [-0.43, +1.39] | 0.56 | 0.00 | 0.00 |
| 10 | VSTS | bmo | no | 44 | short | 38 | 53 S | 69 S | 73 S | 21 L | 0 | -0.84 | -1.00 | +0.29% [-0.49, +1.05] | 0.56 | 0.00 | 0.00 |

Member columns are each judge's own percentile against its last 200 live sizes, 0-100, with L/S for its side; `*` marks the judge's own top 20%. E[return] is the translation of `panel_pct`, one number per percentile: what names at that percentile have earned on the panel's side, gross, on the scorebord window, flat at about +0.3% below a percentile of 50. It is not a separate forecast.

## The selected names

**NIO, short, panel_pct 83 (all four on the short side; Opus 5.5 and Fable 5.1 in their own top 20%).** The evidence every judge names is item 0: company model milestones put November deliveries near 35k (October 34,246), so the Q4 guide likely lands under the company's own >120k target and under the ~RMB 36.8bn of Q4 revenue that the single sourced 2026 consensus (TIKR) implies; China retail was -25% y/y in 1-15 November; the stock bounced +18% in five sessions with calls bid (put/call OI 0.35). Strongest case against: the most covered name on the list with public monthly deliveries, the last two guide misses cost only about 4% against a ~10-11% implied move, the revenue bar rests on one source, and Q3 margin, adjusted profit and cash lean the other way. Two events land in the window (Q3 results and November deliveries, same morning).

**AMBR, short, panel_pct 81 (all four short; Opus 5.5, Sonnet 5.5 and Fable 5.1 in their own top 20%, Opus 5 near a coin flip at 42).** Every judge rests on one line: amounts due from related parties rose from $32.3m to $60.1m in H1 against $34.2m of cash and a ~$64m market cap, and the 30 Sep balance on this print is the first update since the 14 Nov anonymous letter naming AMBR's president. Strongest case against: the direction of that balance is genuinely unknown, the ADS has already fallen ~65% from $1.96 to $0.68, the $50m buyback authorisation ($44.2m unused at 30 Jun) expires on the print date and a renewal (last year's Q3 release launched it, about +61% that day) would be a sharp squeeze; the call is management's first on-record answer. Its spread (23) is the day's second widest, and it is thin (~$64m cap, ~94k ADS a day).

## Where the panel and the searcher disagree most

- **PXS**: the searcher's top long (+2.70); panel 76 long, not selected (Fable 5.1 only 62).
- **AMBR**: searcher only -1.10 (near a non-result); panel 81 short and selected. The judges weighed the related-party line far heavier than the searcher's own netting against the buyback.
- **CTRN**: searcher +1.10 long; panel 68 long, Opus 5 alone in its own top 20%.
- **VSTS**: searcher -1.00; panel 44 with the day's widest spread (38): Fable 5.1 long, the other three short.

## Stage E

Stage E's `<RUN>/edge/edge-scores.json` does not exist: its Routine has been stopped since 2026-10-19, so there is no overlap and no Spearman rho to report.

## Context (decides nothing)

`edge-context.json` carries retail tilt, search spike and 20-day volatility per name; neither the panel nor the book reads it.

## What the numbers are not

`expected_return_pct` (and `expected_edge_pct`, the same expectation as a signed move) is what names at that percentile have earned, with a weak out-of-sample record (correlation +0.12 with the realised return over 148 names), not a forecast to size on. `weight_equal` and `weight_precision_tilt` are research; the book uses `execution.panel`'s own rule. The judges' `p_up` is recorded and decides nothing. No name cleared the searcher's 2.8 conviction floor; that floor governs nothing here. V2 grounded scores were written before the first print (`edge-scores-grounded.json`).


---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
