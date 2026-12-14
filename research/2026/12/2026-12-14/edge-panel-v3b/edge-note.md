# Stage E-P v3b — 2026-12-14 amc + 2026-12-15 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1). One day is an anecdote; v3b is judged only by `v3b_compare.py`, pooled, from 20 run days.

Searcher `unpriced-searcher-v3b` (named agent, no fallback) on all 11 names; all 11 hunts complete and all carry `expectations`, `next_guide` and an `evidence_type` on every finding.

## Panel (own v3b history; selection panel_pct >= 80, all four judges)

| # | ticker | session | sel | panel_pct | side | sd | E-P-scale pct | opus5 | opus55 | sonnet55 | fable51 | k | searcher impact_sum | E[ret] (80% band) | p_right | mean p_clears_real_bar | guide (mode) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HYFT |  | **yes** | 93 | short | 5 | 94 | 96S* | 94S* | 84S* | 97S* | 4 | -1.70 | +4.46% [+2.43, +6.30] | 0.70 | 30 | no_guide |
| 2 | VNCE |  | **yes** | 90 | long | 6 | 91 | 82L* | 98L* | 88L* | 93L* | 4 | +2.20 | +4.10% [+2.00, +6.05] | 0.69 | 58 | raise |
| 3 | EH |  | **yes** | 86 | short | 9 | 85 | 70S | 92S* | 92S* | 88S* | 3 | -0.10 | +3.42% [+1.31, +5.42] | 0.65 | 37 | no_guide |
| 4 | KMTS |  | **yes** | 85 | long | 5 | 88 | 92L* | 84L* | 88L* | 78L | 3 | +3.00 | +3.37% [+1.26, +5.38] | 0.65 | 57 | raise |
| 5 | ELVA |  | **yes** | 81 | short | 10 | 83 | 98S* | 70S | 78S | 78S | 1 | -0.90 | +2.73% [+0.72, +4.68] | 0.61 | 38 | initiate |
| 6 | CSBR |  | **yes** | 80 | short | 7 | 84 | 92S* | 75S | 78S | 78S | 1 | -0.70 | +2.68% [+0.68, +4.63] | 0.61 | 38 | no_guide |
| 7 | PLAY |  |  | 58 | long | 20 | 59 | 88L* | 63L | 46L | 33L | 1 | +0.50 | +0.60% [-0.20, +2.08] | 0.56 | 48 | no_guide |
| 8 | ARKR |  |  | 49 | long | 14 | 48 | 72L | 44L | 46L | 33L | 0 | +0.90 | +0.29% [-0.44, +1.38] | 0.56 | 54 | no_guide |
| 9 | ORCL |  |  | 18 | long | 40 | 16 | 46S | 24L | 27L | 66L | 0 | +1.00 | +0.29% [-0.62, +0.82] | 0.56 | 48 | maintain |
| 10 | ABVX |  |  | 15 | long | 22 | 15 | 17S | 8L | 44L | 26L | 0 | -0.10 | +0.29% [-0.65, +0.81] | 0.56 | 60 | maintain |
| 11 | OGI |  |  | 3 | short | 39 | 2 | 46L | 36S | 24L | 45S | 0 | -0.30 | +0.29% [-0.75, +0.78] | 0.56 | 48 | initiate |

Percentiles are 0-100 with the side apart (L/S); `*` = in that judge's own top 20%. `E[ret]` is stage E-P's calibration curve (fitted 2026-10-14 on 148 resolved E-P names), not one fitted on v3b: gross, scorebord window, flat at about +0.3% below a percentile of 50. It is the translation of the percentile, not a separate forecast. Weights are research; this stage places no orders.

## Selected names

- **HYFT** — Short, 93. Every judge puts it in its own top 20%. The evidence: about one quarter of cash at 2026-07-31 (C$7.6m against ~C$4.0m quarterly burn), an undrawn, board-gated US$30m revolver the company calls "not a funding plan", a US$3.2m revenue bar that needs +14% q/q after fee-for-service work was dropped, and a board revolt at the 11-17 AGM. Case against: a first quantification of the Teva deal on the call, a stock already -53% in 20 sessions at a ~$22m market cap, and a $0.47 microcap where a short is hard to hold.
- **VNCE** — Long, 90. All four in their top 20%. Guide arithmetic (Vince-only $89.4-91.9m at 7.5-8.5% margin) sits at or above the $0.35-0.36 EPS consensus, management has raised four times, OVO consolidation makes a raise near-mechanical, Bloomingdale's (a named partner) comped +5.8%, and a 41% unexplained slide into the print. Case against: G-III and Oxford both called a soft, promotional holiday; the slide has no explanation, which is exactly what a seller who knows something looks like; no options, ~$0.1bn cap.
- **EH** — Short, 86. Three of four in their top 20% (Opus 5 at 70). Q3 is the first full quarter under China's manned low-altitude flight pause, no order or delivery release in the quarter, no guide since the August withdrawal while the street's FY figure implies an unsupported Q4 ramp. Case against: a crowded and rising short (12.3m shares, 16 days to cover), a disputed bar (one source at half of Q2's revenue), and the +14% move on 12-10.
- **KMTS** — Long, 85. Three of four in their top 20% (Fable 5.1 at 78). Management repeated the $141m FY27 guide on 12-01 after Q2 had closed, the street ($137.2m) sits below it, the company has raised at each recent print, and short interest rose 52% into the print. Case against: EPS has missed at three of four prints, the H1/H2 split stated on the September call implies Q2 near $31m against a ~$32m bar, and the reiteration came from an AI summary rather than a transcript. It is also the only name above the searcher's 2.8 floor (+3.00).
- **ELVA** — Short, 81. Only Opus 5 has it in its own top 20% (98); the other three sit at 70-78, so this is a mean-percentile selection without consensus (k=1). The evidence: the first FY27 guide is likely below Roth's $120m, as at the last two December prints; Jamestown cell production slipped to H1 2027; a $250m shelf with a habit of raising around year-end results. Case against: Q4 revenue is already pre-released, short interest has risen three settlements running (~14% of float), the stock is at its 52-week low after -29% in 20 days, and the Jamestown slip moved the price on 12-08.
- **CSBR** — Short, 80 (exactly at the line). Only Opus 5 in its own top 20% (k=1). The evidence is an unexplained +18.6% five-day run on ~$36k a day and a name that has sold six of its last seven prints. Case against: the bar is unsourced (prior-year quarter as proxy), deferred revenue rose, and at that turnover the move is not tradable at any size.

## Where the panel and the searcher disagree most

- **EH**: searcher −0.10 (near nothing); panel short 86. The judges sized the flight pause and the missing guide well above the searcher, who netted them against the crowded short.
- **CSBR / ELVA**: searcher −0.70 / −0.90; panel short 80 / 81, both carried by Opus 5 alone.
- **ORCL**: searcher +1.00 (third in its ranking); panel 18 with the widest spread of the day (sd 40): Opus 5 leans short, Fable 5.1 long. A coin flip on the panel.
- **PLAY**: searcher +0.50; panel long 58 with sd 20, Opus 5 at 88L and Fable 5.1 at 33L.

## Comparison with stage E-P (same day, own sweep and searchers)

- Names both ranked: 11 of 11 (ABVX, ARKR, CSBR, EH, ELVA, HYFT, KMTS, OGI, ORCL, PLAY, VNCE).
- Selected: v3b CSBR, EH, ELVA, HYFT, KMTS, VNCE; E-P CSBR, EH, HYFT, KMTS, VNCE. Overlap 5 (CSBR, EH, HYFT, KMTS, VNCE); v3b adds ELVA.
- Spearman ρ between the two `panel_pct_signed` columns: **+0.81** (n=11).
  - ABVX: v3b +15, E-P -5.
  - ELVA: v3b -81 selected, E-P -67.
  - OGI: v3b -3, E-P +37.
  - PLAY: v3b +58, E-P -30.

## Standing caveats

- The searcher's key (`impact_sum`) cleared the 2.8 floor on KMTS only. Below the floor its sign is a coin flip on the evidence so far.
- Nothing checked the findings for factual error: no adversary, no second searcher.
- The key is not reproducible to better than its own size (double-hunt pairs: median gap 2.40, 4 of 12 opposite signs).
- Option anchor: live chains only for ORCL, PLAY and EH (EH's is near-unusable); ABVX's is indicative (53% spread). The rest run on historical-reaction medians, and for EH, OGI, ELVA, HYFT and ABVX that history is a 6-K text match the searchers rebuilt from confirmed prints.
- Capacity: CSBR (~$36k/day), ARKR (~$65k/day) and HYFT trade under any useful size; the extremes of this ranking are partly untradeable. This stage places no orders anyway.
- Session risk: ABVX's searcher found Earnings Whispers listing 12-21 amc and one French agenda saying bmo 12-14; kept at amc 12-14 per the company calendar and its 2025 practice. ARKR's release hour is unsettled (12-14 amc or 12-15 before the 11:00 call); both are inside the window.
- Control: `-run_up_20d_pct` is printed in `edge-scores.json`; the panel's shorts (HYFT, EH, ELVA, CSBR) mostly sit on big 20-day falls except CSBR's run-up, so the ranking is not simply the run-up control.

## Context: retail, search and volatility (not used for selection)

See the `retail ≥50 / search quiet / vol ≥58` columns of `score_report.py`; context only, nothing selects on them.

## Universe

11 timed names in the window, 11 confirmed by the sweep, 0 phantom, 11 hunted, none shed (cap 20). Unfinished searches: none. v3b fields missing: none.

## What the numbers are not

`expected_return_pct` is what names at that percentile earned on stage E-P (correlation +0.12 out of sample over 148 names), not a forecast to size on. `p_up` is recorded and decides nothing.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
