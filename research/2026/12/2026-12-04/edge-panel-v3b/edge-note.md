# Edge hunt (panel v3b) — 2026-12-04 amc + 2026-12-07 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.**
All four judges ran on their pinned models (panel-judge-v3b-opus5 / -opus55 / -sonnet55 / -fable51, no fallback); the searcher was the `unpriced-searcher-v3b` agent, not the fallback.
One day, and here one name, is an anecdote.

## The day

Window: 2026-12-04 amc plus 2026-12-07 bmo. `--window` gave 1 name (MOMO). The thin-day check (`session_resolve.py --apply`) killed ENLV and carried 16 time-not-supplied rows; this stage's own `edge-sweep` confirmed none of them (11 phantoms: HTT, AIV, AREC, LOT, GDEV, SIDU, PVL, AAME, SCLX, IPST, CBAT; TOUR is dated 2026-12-16; TORO, CURR, CELU and GDC are unconfirmed rather than proven absent). One name was hunted: MOMO, Q3 2026 before the US open on Monday 2026-12-07 (company PR 2026-11-05). Nothing shed. The hunt carried every v3b field: `expectations`, `next_guide` and an `evidence_type` on 9 of 9 findings.

## Panel table

| # | ticker | session | selected | panel_pct (v3b history) | side | sd | panel_pct (E-P scale) | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | P(right) | mean p_clears_real_bar | guide_direction (mode) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | MOMO | bmo 12-07 | no | 58 | short | 7 | 52 | 59 S | 46 S | 60 S | 67 S | 0 | -0.80 | -1.40 | +0.65% [-0.19, +2.13] | 0.56 | 36 | cut (4 of 4) |

Judges' raw sizes, for the record only: opus5 -1.5, opus55 -0.84, sonnet55 -0.9, fable51 -1.4. No judge put MOMO in its own top 20%. `expected_return_pct` is stage E-P's calibration curve (148 resolved panel names, fitted 2026-10-14), not one fitted on v3b. It is gross, on the scorebord's window, flat at about +0.3% below a percentile of 50, and it translates the percentile rather than forecasting separately. Its out-of-sample record is weak (correlation +0.12). `p_up` is recorded and decides nothing.

No name was selected (rule: panel_pct >= 80 with all four judges).

## What the evidence is

The searcher's lean is mildly negative (impact_sum -1.40, below the 2.8 floor; abs_move 6.5, p_up 45):

- **next_guide, -1.2.** Applying the company's own Q3 segment guide (mainland down high-teens, overseas up high-thirties) to the Q4 2025 base with 2025 seasonality gives about RMB2.40-2.48bn for Q4. The street implies about RMB2.52bn, derived from an FY26 estimate of RMB9.84bn on a single source (https://stockanalysis.com/stocks/momo/forecast/). The stock trades on the guide: -7.02% after the Q2 FY-outlook cut on 2026-09-03 (https://www.tipranks.com/stocks/MOMO/earnings).
- **reaction_history, -1.0.** The stock fell after 3 of its last 4 EPS beats.
- **expectations, +0.4.** Spot $3.96 is a 52-week low, about half the $7.67 mean target, below net cash. The stock is 8.5% down over 5 days against KWEB -4.6% (Yahoo chart API, read 2026-12-04).
- **capital, +0.5.** $62m is left on the buyback, about 10% of the market cap.
- **Peers net to roughly zero.** JOYY's MENA revenue was up (+0.4). Yalla's soft voice-chat revenue and lower Q4 guide count against (-0.3), as does TME's live-streaming decline of 15.7% (-0.2).
- **Positioning.** Short interest was 2.60M ADS with 4.78 days to cover at 2026-11-13, rising but small (https://equibles.com/stocks/momo/short-interest).
- **Nothing else found.** There is no usable option chain, and the searcher found no management statement after the 2026-09-03 call.

**The strongest case against the short:** the setup is washed out, with the stock below net cash, at a 52-week low and already worse than its sector into the print. The judges sized the expectations item between +0.8 and +1.5. And the "street" Q4 number the cut is measured against comes from one source.

## Where the panel and the searcher disagree

They do not on side: all four judges and the searcher lean short. The judges size it smaller than the searcher, because they weigh the expectations item more heavily.

## Comparison with stage E-P (same day, same name)

Stage E-P's `edge-scores-panel.json` exists. Both stages ranked one name, MOMO, and both put it on the short side, unselected.

- **Stage E-P:** panel_pct 30 short (judges 32/31/26/30, sd 2.3); searcher impact_sum -0.40. Its evidence rested on peer proxies, mainly Kuaishou's tipping deterioration.
- **Stage E-P v3b:** panel_pct 58 short on its own history, 52 on stage E-P's scale; searcher impact_sum -1.40. Its evidence rests on a bottom-up Q4 guide build against the street.

The overlap of the selected sets is empty on both sides. Spearman ρ between the two `panel_pct_signed` columns is undefined with one name. The difference is in strength, not side: on one scale v3b reads 52 against E-P's 30, and that difference is the v3b `next_guide` search. Judged only by `v3b_compare.py`, pooled.

## Context: retail, search and volatility (not used for selection)

MOMO: retail tilt 55 (≥50 yes), Google search 1.04x on 2026-12-03 (not quiet), 20-day realised vol 38% (not ≥58). Context only.

## Standing caveats

Nothing checked the findings for factual error. The key is not reproducible to better than its own size. MOMO has no option chain, so the baseline's expected move is a historical median. The free control (-run_up_20d_pct) would lean long here (20-day -13.5%). V2 grounded was written before the first print (-1.48).

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
