# Edge hunt (panel v3b) — 2026-12-01 amc + 2026-12-02 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models (panel-judge-v3b-opus5 / -opus55 / -sonnet55 / -fable51); 20 of 20 searchers ran as `unpriced-searcher-v3b`, no fallback, all `search_complete`, all 20 carrying `expectations`, `next_guide` and an `evidence_type` on every item. One day is an anecdote; v3b is judged only pooled by `v3b_compare.py` (first read at 20 run days).

Universe 24 of 71 calendar rows; the sweep confirmed 23 (RGCO unconfirmed). Cap 20: shed WDH, BMO, BNS by `hunt_priority`. Selected (panel_pct >= 80, all four judges): **CRDO, long, 84**. MDB (79) and VFS (78, short) fall just below.

## Panel table

`panel_pct` 0–100 with the side apart; each judge's own percentile with L/S (`*` = in its own top 20%). "E-P-scale pct" is the same judges read against stage E-P's judges' range (`edge-scores-panel-epscale.json`). Mean p_clears and the modal guide direction are the judges' three-part forecast. E[ret] is the gross expected return at that percentile on **stage E-P's calibration curve, not one fitted on v3b**, on the scorebord window, flat at about +0.3% below a percentile of 50.

| # | ticker | sess | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | E-P-scale pct | mean p_clears | guide (mode) | searcher impact_sum | E[ret] | P(right) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CRDO | amc 12-01 | yes | 84 | long | 15 | 58L | 93L* | 96L* | 87L* | 81 | 59 | maintain | 0.5 | 3.12 | 0.632 |
| 2 | MDB | amc 12-01 |  | 79 | long | 11 | 62L | 91L* | 84L* | 80L* | 77 | 54 | raise | 1.4 | 2.5 | 0.596 |
| 3 | VFS | bmo 12-02 |  | 78 | short | 6 | 78S | 78S | 86S* | 68S | 75 | 32 | maintain | -2.4 | 2.36 | 0.587 |
| 4 | GTLB | amc 12-01 |  | 72 | short | 13 | 90S* | 68S | 54S | 76S | 70 | 40 | raise | -1.3 | 1.75 | 0.563 |
| 5 | OOMA | amc 12-01 |  | 67 | long | 11 | 62L | 78L* | 77L | 52L | 64 | 55 | raise | 2.6 | 1.34 | 0.56 |
| 6 | NTAP | amc 12-01 |  | 60 | long | 5 | 58L | 68L | 58L | 56L | 57 | 52 | raise | 2.4 | 0.83 | 0.56 |
| 7 | M | bmo 12-02 |  | 59 | short | 6 | 58S | 66S | 50S | 62S | 55 | 38 | raise | -1.05 | 0.72 | 0.56 |
| 8 | SY | bmo 12-02 |  | 58 | long | 15 | 34L | 64L | 73L | 62L | 53 | 52 | maintain | 2.4 | 0.66 | 0.56 |
| 9 | SIG | bmo 12-02 |  | 55 | long | 23 | 55L | 74L | 74L | 18L | 51 | 50 | raise | 0.8 | 0.38 | 0.56 |
| 10 | TCOM | amc 12-01 |  | 54 | short | 7 | 44S | 64S | 54S | 52S | 49 | 43 | unknown | -1.75 | 0.36 | 0.56 |
| 11 | DCI | bmo 12-02 |  | 53 | long | 10 | 55L | 66L | 50L | 40L | 49 | 52 | raise | 1.5 | 0.35 | 0.56 |
| 12 | BOX | amc 12-01 |  | 50 | short | 8 | 62S | 50S | 50S | 40S | 45 | 39 | raise | 1.2 | 0.3 | 0.56 |
| 13 | NCNO | amc 12-01 |  | 49 | long | 17 | 58L | 70L | 44L | 24L | 47 | 50 | raise | 2.35 | 0.29 | 0.56 |
| 14 | CXM | bmo 12-02 |  | 34 | short | 4 | 34S | 32S | 40S | 28S | 31 | 47 | maintain | 0.0 | 0.29 | 0.56 |
| 15 | OKTA | amc 12-01 |  | 31 | long | 8 | 44L | 30L | 27L | 24L | 27 | 52 | raise | 1.6 | 0.29 | 0.56 |
| 16 | CRNC | amc 12-01 |  | 30 | short | 47 | 58S | 40L | 16S | 84S* | 30 | 42 | initiate | 0.2 | 0.29 | 0.56 |
| 17 | ASAN | amc 12-01 |  | 27 | long | 53 | 81L* | 44L | 43L | 62S | 26 | 44 | maintain | 1.4 | 0.29 | 0.56 |
| 18 | CBRL | bmo 12-02 |  | 26 | short | 29 | 48S | 46S | 32S | 24L | 23 | 45 | raise | 0.6 | 0.29 | 0.56 |

## The selected name

**CRDO (Credo, amc 12-01), long, panel_pct 84 (81 on E-P's scale).** Three judges in their own top 20%. The judges' shared case, from the searcher's items: the stock is about 60% off its June high at about 19x this year's EPS while next year's estimates rose, so the `expectations` block puts the real bar *below* consensus; and the largest customer's (probably Amazon) Sep-quarter capex of $77.3B against $58.7B expected is a counterparty number landing after Credo last spoke. Strongest case against: the last three beats were sold 10–20% on margin and opex, the sealed baseline failed (no implied move, skew or reaction history; scale rebuilt from past 12–17% implied moves), and Marvell reports the same evening. The searcher's own sum is only +0.5. Not recommended as a standalone call on one day's evidence; no order is placed.

## Panel against the searcher

- OOMA, NTAP, SY, NCNO: searcher +2.3 to +2.6 (its top four), panel 49–67, not selected.
- CRDO: searcher +0.5, panel 84 (selected) — the judges weighted the expectations reset and the counterparty capex more than the searcher's sold-beats negative.
- BOX: searcher +1.2, panel short 50 (the run-up above targets).
- MRVL: searcher −1.8, panel 7 with the judges split (Opus 5 and Fable short, Opus 5.5 long).

## Against stage E-P (same day, its own sweep and searchers)

only v3b: ['VFS'] only E-P: ['WDH']
selected v3b ['CRDO'] E-P ['NCNO'] overlap []
spearman panel_pct_signed +0.640
- CBRL: v3b 26 -1 vs E-P 60 1: side v3b -1 / E-P 1
- CRDO: v3b 84 1 vs E-P 72 1: selection differs
- M: v3b 59 -1 vs E-P 4 1: side v3b -1 / E-P 1
- NCNO: v3b 49 1 vs E-P 86 1: selection differs
- OKTA: v3b 31 1 vs E-P 13 -1: side v3b 1 / E-P -1

## What the numbers are not

`expected_return_pct` is what names at that percentile earned on stage E-P's history (out-of-sample correlation +0.12 over 148 names), not a forecast to size on, and it was not fitted on v3b. The weights are research; nothing trades them. `p_up` is recorded and decides nothing. No name cleared the searcher's 2.8 floor. Nothing checked the findings for factual errors. Sign balance of the searcher: 14 positive, 1 zero, 5 negative. Seven of 20 baselines failed on bars (CRDO, MDB, MRVL, NTAP, OKTA, HQY, TCOM) and the searchers rebuilt spot, history and implied move from the web. CBRL's searcher filed a Placer.ai item it dated 2026-12-02 (read on 12-01); it said nothing about the results. V2 grounded was written before the first print.

## Context: retail, search and volatility (not used for selection)

See `score_report.py` output and `edge-context.json`; context only.


This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
