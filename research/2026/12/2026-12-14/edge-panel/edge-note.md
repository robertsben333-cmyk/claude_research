# Stage E-P — 2026-12-14 amc + 2026-12-15 bmo

**This is stage E-P: Opus 5.5 searchers (`unpriced-searcher`), a blind four-model panel, and the panel's book placed on the live and paper Alpaca accounts at step 6b.**
All four judges ran on their pinned models: Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5, Fable 5.1. No fallback.
One day is an anecdote: 11 names cannot establish anything, and the pooled record is the result.

Window: 8 amc names on 2026-12-14 and 3 bmo names on 2026-12-15. The sweep confirmed 11 of 11 with 0 phantoms; the ARKR release hour and the ABVX hour are not company-confirmed, but both land inside the window. All 11 were hunted (cap 20, none shed) and all 11 searches completed (`hunt_status`: 0 unfinished).

## The panel (selection: panel_pct ≥ 80 with all four judges)

Each judge is shown as its own percentile, 0-100, of its live range before today. L means long and S means short; `*` means the name is in that judge's own top 20%. `E[return]` is the gross return names at that panel_pct have earned on the panel's side over the scorebord's window. It is one number per percentile and is a translation of the percentile, not a separate forecast. Below a percentile of 50 it is flat at about +0.3%.

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | P(right) | w_equal | w_tilt | control −run_up_20d |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | EH | bmo 2026-12-15 | **yes** | 91 | short | 5 | 84S* | 92S* | 97S* | 93S* | 4 | -1.75 | -1.50 | +4.28% [+2.21, +6.17] | 0.69 | 1.00 | 0.75 | +29.2 |
| 2 | VNCE | bmo 2026-12-15 | **yes** | 91 | long | 2 | 88L* | 94L* | 92L* | 89L* | 4 | +1.60 | -0.20 | +4.18% [+2.09, +6.10] | 0.69 | 1.00 | 1.00 | +41.4 |
| 3 | KMTS | amc 2026-12-14 | **yes** | 90 | long | 2 | 93L* | 88L* | 88L* | 89L* | 4 | +1.52 | +3.40 | +4.04% [+1.94, +5.99] | 0.68 | 1.00 | 1.03 | +5.2 |
| 4 | CSBR | amc 2026-12-14 | **yes** | 88 | short | 3 | 84S* | 90S* | 92S* | 86S* | 4 | -1.46 | -1.50 | +3.73% [+1.63, +5.71] | 0.67 | 1.00 | 1.08 | -17.6 |
| 5 | HYFT | amc 2026-12-14 | **yes** | 86 | short | 6 | 84S* | 88S* | 95S* | 79S* | 4 | -1.40 | -2.70 | +3.55% [+1.45, +5.55] | 0.66 | 1.00 | 0.75 | +52.7 |
| 6 | ELVA | amc 2026-12-14 |  | 67 | short | 19 | 64S | 74S | 92S* | 38S | 1 | -1.00 | -0.30 | +1.33% [+0.11, +2.96] | 0.56 | 0.00 | 0.00 | +29.0 |
| 7 | OGI | bmo 2026-12-15 |  | 37 | long | 13 | 34L | 20L | 58L | 38L | 0 | +0.56 | +0.70 | +0.29% [-0.53, +0.90] | 0.56 | 0.00 | 0.00 | +31.0 |
| 8 | PLAY | amc 2026-12-14 |  | 30 | short | 70 | 84L* | 81S* | 92S* | 30S | 2 | -0.84 | +1.70 | +0.29% [-0.56, +0.85] | 0.56 | 0.00 | 0.00 | +35.3 |
| 9 | ARKR | amc 2026-12-14 |  | 27 | long | 6 | 34L | 18L | 28L | 28L | 0 | +0.42 | +0.70 | +0.29% [-0.57, +0.84] | 0.56 | 0.00 | 0.00 | +1.3 |
| 10 | ORCL | amc 2026-12-14 |  | 26 | long | 24 | 2L | 10L | 27L | 64L | 0 | +0.28 | -0.50 | +0.29% [-0.57, +0.84] | 0.56 | 0.00 | 0.00 | +20.4 |
| 11 | ABVX | amc 2026-12-14 |  | 5 | short | 6 | 10S | 10S | 6L | 4S | 0 | -0.16 | +0.00 | +0.29% [-0.73, +0.78] | 0.56 | 0.00 | 0.00 | +18.9 |

Five names are selected, all 4 of 4 in their own top 20% (k=4). The old 3-of-4 rule would select the same five. **Tradability decides the book, not the panel.** EH and HYFT are shorts that Alpaca would not lend in the `assets` snapshot (HYFT is also thin, at $0.16m a day), and CSBR is a short on about $0.04m a day. Step 6b's `plan` applies the turnover floor and the borrow check; the run log and the closing reply carry what it kept.

## The selected names

**EH (short, 91).** All four judges rest on one item. The two-analyst Q3 revenue bar of CNY 138m needs +77% on Q2's CNY 77.9m, while management said on the Q2 call that Hefei passenger approval "has been delayed", that Thailand deliveries start next year, and that FY guidance is withdrawn with no replacement (https://earningswhispers.com/transcript/EH/Q22026). The last two revenue misses sold off −23% and −7%. Two further items: the report is three weeks later than last year, and it is the first quarter under a new auditor after a 2025 revenue restatement. *Strongest case against:* 22.6% of shares are short with 13.9–17 days to cover in a $200m name already down 82% (https://stockanalysis.com/stocks/eh/statistics/), and some Q2 EH216 revenue was deferred into later quarters. Every judge cut its size for the squeeze. Not lendable at Alpaca on the snapshot.

**VNCE (long, 91).** The company's Q3 guide covers the Vince business only. OVO was consolidated from 2026-08-24, about ten weeks of the quarter, and the previews do not say how much of it the two-contributor $94.4m consensus carries, so reported revenue near $97–101m would be a mechanical 3–6% headline beat. Bloomingdale's, a direct wholesale customer, comped +5.8% over Aug–Oct (Macy's, 2026-12-02). EPS consensus of $0.36 sits at the low end of the company's own margin guide. *Strongest case against:* the holiday read from peers is weak (Macy's Q4 guide, G-III's cut, Oxford's "promotional"). The last beat-and-raise fell 21% in the one session this window scores. The stock is down 41% in 20 days with no company explanation (the sweep could not find a cause). Thin float, no options.

**KMTS (long, 90).** The day's best agreement between the searcher and the panel: the searcher's +3.40 is the only name above the 2.8 floor. The $32.0m Q2 revenue bar implies only +3% sequential growth against +8% and +16.5% steps and two straight 6–7% beats (https://finviz.com/news/431410/kestras-raised-outlook-meets-its-first-test-as-back-half-revenue-ramp-looms). The street's FY27 of $137.2m sits below the company's own raised $141m guide. Short interest has risen from about 5% to 15.01% of float, with 9.6 days to cover (https://www.chartmill.com/stock/quote/KMTS/ownership/short-interest). *Strongest case against:* the last two beat-and-raises bought only +1.8% and +4.7%, EPS missed both times, and the consensus-beat case is inference from public numbers, not a document.

**CSBR (short, 88).** The stock ran +18.6% in five sessions on 8–12k shares a day, with no Form 4, 13D or release behind it. That repeats last December, when a pre-release spike was followed by −13.7% after the amc print; the searcher settled the baseline's session conflict from the 16:00 ET release timestamp. The only consensus found, $16.7m in revenue, sits above the company's run-rate, and is single-source (Chartmill snippet). Five of the last seven prints fell. *Strongest case against:* the bar is a single snippet, deferred and unbilled revenue built through Q1, and Charles River's bookings read was positive. At about $36k a day it is effectively untradeable at size.

**HYFT (short, 86).** Fable 5.1 sits just under its own top 20% at 79; the other three are inside theirs. Cash was C$7.6m at 31 July against a C$4.0m quarterly operating burn, with a going-concern paragraph, an ATM and live shelves. The CEO called the new US$30m revolver "not a funding plan". Tonight is the first disclosure of 31 October cash. The company's own revenue series (C$3.83m last quarter) sits below an aggregator bar above every quarter on record. *Strongest case against:* the stock is −53% in 20 days at a $22m market cap, which already prices a raise. The call may give the first revenue framing for the Teva ReefIQ deal, and short interest is uncrowded (about 2.3%). Thin, and not lendable at Alpaca.

## Where the panel and the searcher disagree most

- **VNCE:** the searcher's findings net to −0.20 (its scaled read is +0.96), while the panel is long at 91. The judges weighted the OVO-stub arithmetic above the peer holiday reads that the searcher sized at −1.5.
- **PLAY:** the searcher sums +1.70; the panel is short at 30 with the day's largest spread (sd 70). Opus 5 is long at 84 on the squeeze; Opus 5.5 and Sonnet 5.5 are short at 81 and 92 on the liability-management process; Fable 5.1 is near zero.
- **ORCL:** the searcher is at −0.50 and the panel is long at 26. Only Fable 5.1 (64L) gave the funding cap any weight.
- **HYFT:** both are short, but the searcher's −2.70 is the largest negative of the day while the panel puts it fifth.

## Stage E

Stage E's Routine is stopped (since 2026-10-19) and there is no `<RUN>/edge/` today, so no overlap or Spearman ρ against stage E's `impact_sum` can be computed. Within this run, the searcher's own `impact_sum` and the panel's `panel_pct_signed` rank the 11 names at Spearman ρ = +0.685.

## What the numbers are not

- `expected_return_pct` (and `expected_edge_pct`, its signed form on a selected name) is what names at that percentile have earned. Its out-of-sample record is weak: correlation +0.12 with the realised return over 148 names. It is not a forecast to size on.
- `weight_equal` and `weight_precision_tilt` are research; nothing trades them. The book uses `execution.panel` (weight = panel_pct − 60, at most 50% of equity a name).
- The judges' certainty (`p_up`) is recorded and decides nothing.
- Nothing checked the searchers' findings for factual errors, and the searcher's key is not reproducible to better than its own size (median gap 2.40 points across twelve double-hunted pairs, four with opposite signs).
- The searcher's signs split 4 positive, 6 negative and 1 zero.
- Live option chains with an implied move: ORCL, ABVX, PLAY and EH. The rest fall back to historical medians.
- The searcher's V2 grounded score was written before the first print (`edge-scores-grounded.json`); see the score report.

## Context: retail, search and volatility (not used for selection)

These are context only; the panel and the book decide nothing on them. See `edge-context.json` and the score report in the closing reply.

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
