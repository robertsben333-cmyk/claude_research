# Stage E-P v3b — 2026-12-08 amc + 2026-12-09 bmo

**This is stage E-P v3b: Opus 5.5 searchers (`unpriced-searcher-v3b`) and four blind judges on the v3b prompts, no orders.**
All four judges ran on their pinned models: Opus 5 (`panel-judge-v3b-opus5`), Opus 5.5, Sonnet 5.5 and Fable 5.1, each scoring 17 of 17 names. No fallback was used for any judge or searcher.
One day is an anecdote. The v3b-versus-E-P question is settled only by `v3b_compare.py`, pooled over at least 20 run days, against `research/analyses/us-panel-v3-information/PREREGISTRATION.md`.

## Window and coverage

- **Names:** 17 in the window (11 amc on 12-08, 6 bmo on 12-09). The sweep confirmed all 17 from company releases: 0 phantoms, 0 sessions unsettled. Nothing was shed; all 17 were hunted (cap 20).
- **Search:** every searcher finished (`search_complete: true` on 17 of 17). None was unfinished or retried.
- **v3b fields:** every hunt carries the `expectations` and `next_guide` blocks and an `evidence_type` on every item (17 of 17). No hunt is marked `v3b fields missing`.
- **Untrustworthy reaction histories** (flagged by the sweep and passed to the searchers): GLOO, BNED, CGNT and BRZE. BRZE is under a $47.50 all-cash Salesforce agreement and trades on the deal spread.

## The panel (own v3b history; `edge-scores-panel.json`)

The selection rule is stage E-P's: `panel_pct` ≥ 80 with all four judges present. Percentiles run 0-100, with the side shown separately. A `*` marks a judge's own top 20%.

- `E-P scale` is the same evidence read against stage E-P's judges' live range (`edge-scores-panel-epscale.json`, dry run).
- `p_clears` is the judges' mean `p_clears_real_bar`. `guide` is the most common `guide_direction` across the four judges.
- `E[ret]` is stage E-P's calibration curve, **not one fitted on v3b**. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50.

| # | ticker | session | sel | pct | side | sd | E-P scale | opus5 | opus55 | sonnet55 | fable51 | k | p_clears | guide | searcher impact_sum | E[ret] (80% band) | p_right |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LULU | amc | **yes** | 86 | short | 4 | 86 | 93S* | 82S* | 82S* | 86S* | 4 | 35 | cut | −2.80 | +3.49% [+1.39, +5.49] | 0.65 |
| 2 | MAMA | amc | **yes** | 82 | long | 11 | 80 | 88L* | 88L* | 63L | 90L* | 3 | 57 | no_guide | +3.00 | +2.92% [+0.88, +4.89] | 0.62 |
| 3 | AVAV | amc | – | 76 | long | 5 | 74 | 84L* | 78L | 70L | 74L | 1 | 56 | maintain | +1.70 | +2.18% [+0.44, +4.03] | 0.58 |
| 4 | PPIH | bmo | – | 60 | short | 9 | 58 | 50S | 58S | 58S | 74S | 0 | 40 | withdraw | −1.70 | +0.81% | 0.56 |
| 5 | SNPS | amc | – | 59 | long | 15 | 55 | 32L | 66L | 70L | 66L | 0 | 56 | maintain | +0.30 | +0.70% | 0.56 |
| 6 | JILL | bmo | – | 55 | long | 21 | 51 | 22L | 54L | 70L | 75L | 0 | 57 | maintain | +0.80 | +0.39% | 0.56 |
| 7 | CASY | amc | – | 53 | long | 30 | 51 | 1L | 64L | 80L | 66L | 0 | 54 | raise | −0.20 | +0.34% | 0.56 |
| 8 | MIND | amc | – | 46 | short | 24 | 42 | 71S | 32S | 14S | 66S | 0 | 37 | no_guide | −1.30 | +0.29% | 0.56 |
| 9 | CHWY | bmo | – | 44 | short | 19 | 38 | 68S | 57S | 24S | 26S | 0 | 42 | maintain | −0.70 | +0.29% | 0.56 |
| 10 | BNED | amc | – | 38 | short | 39 | 36 | 84S* | 37S | 24L | 53S | 1 | 41 | maintain | −1.00 | +0.29% | 0.56 |
| 11 | PLAB | bmo | – | 37 | short | 28 | 35 | 20S | 64S | 63S | 0 | 0 | 42 | maintain | −0.60 | +0.29% | 0.56 |
| 12 | NAVN | amc | – | 36 | short | 45 | 36 | 54S | 52S | 39L | 79S | 0 | 44 | raise | −1.30 | +0.29% | 0.56 |
| 13 | GLOO | amc | – | 26 | short | 8 | 23 | 26S | 35S | 31S | 12S | 0 | 42 | maintain | −2.00 | +0.29% | 0.56 |
| 14 | WOOF | amc | – | 16 | long | 30 | 14 | 12L | 17L | 24S | 60L | 0 | 47 | maintain | −0.90 | +0.29% | 0.56 |
| 15 | CPB | bmo | – | 11 | short | 16 | 10 | 10L | 21S | 31S | 0 | 0 | 46 | maintain | −0.00 | +0.29% | 0.56 |
| 16 | CGNT | bmo | – | 5 | short | 34 | 6 | 47S | 20S | 46L | 0 | 0 | 44 | maintain | +0.10 | +0.29% | 0.56 |
| 17 | BRZE | amc | – | 0 | long | 0 | 0 | 0 | 1L | 0 | 0 | 0 | 79 | no_guide | +0.00 | +0.29% | 0.56 |

**Selected:** LULU (short, 86, 4 of 4 judges in their own top 20%) and MAMA (long, 82, 3 of 4). On stage E-P's scale the same two names read 86 and 80, so both still clear 80. The selection does not depend on which history the judges are read against.

**Panel status:** `panel-history-v3b.json` is still mostly the frozen 2026-11-14 seed of stage E-P's history. Since 2026-11-16 the v3b judges have been adding their own sizes, and 68 were added today.

## The selected names

**LULU — short, 86.** All four judges put it in their own top 20%, with the tightest spread of the day (sd 4). Their mean `p_clears_real_bar` is 35, and the most common guide call is `cut`. The searcher's evidence rests on the next guide:
- **Street sits at the top of the range.** FY revenue is $10.46B against the company's $10.35–10.50B guide.
- **Weak holiday checks.** BMO's Black Friday store checks found weak traffic and full clearance racks (2026-12-01).
- **Weak card data.** Truist reported weak US direct-to-consumer card transactions (2026-12-07).
- **Weak supplier orders.** The supplier Eclat said on 2026-11-11 that lululemon orders remain weak.
- **Reset expected.** Analysts expect the new CEO to reset FY27.

**The strongest case against:**
- The stock is already −13.8% over 20 days against XLY −3.4%, and 5.6% above its 52-week low.
- Shorts are 12.4% of shares, though they covered 19% since mid-October.
- A +9.2 put skew means part of the downside is paid for.
- An EPS beat is the base case: the whisper is $1.09 against $0.98–1.02 consensus.
- The last two guide cuts cost 17.4% and 8.6%. A cut that lands no worse than feared could squeeze.

**MAMA — long, 82.** Opus 5, Opus 5.5 and Fable 5.1 put it in their own top 20%. Sonnet 5.5 is at 63. The evidence:
- **Post-quarter CEO statement.** The 2026-11-24 date release, written after the quarter closed, speaks of "exciting momentum ... robust sales growth".
- **Low expectations.** The whisper ($0.05) sits below consensus ($0.06). The stock is −16.4% in 20 days against XLP +1.3% and 4% above its 52-week low, while all eight brokers rate it Buy at about $21 targets against $11.54 spot.
- **Fidelity added.** Its 13G/A shows a stake raised from 9.0% to 13.5%.
- **Crowded short.** About 10% of shares are short, at 12.95 days to cover.

**The strongest case against:**
- The consensus bar comes from a single source (Earnings Whispers), and the company gives no numeric guide.
- The stock fell after three of its last four beats.
- Q3 is the first quarter to lap the Bay Shore acquisition fully, so growth falls from +55% to about +19%.
- Deli prepared-foods units were soft (−0.4% in September).
- The option chain is wide: the at-the-money spread is 46% of mid.

**Just below the line:** AVAV, long, 76. The case for: $720M of November orders, including $405M of international LOCUST orders that a continuing resolution (CR) cannot touch. The case against: the FY guide assumes a defense budget around December, and no FY27 appropriations bill was law on 30 Nov. Not selected.

## Where the panel and the searcher disagree most

- **CASY:** searcher −0.20; panel long 53. Opus 5 has it at 1, Sonnet 5.5 at 80. The judges weight the likely guide raise.
- **WOOF:** searcher −0.90; panel long 16. A low-conviction long on the run-down, against a weak implied Q4.
- **CGNT:** searcher +0.10; panel short 5. Near zero either way; Fable 5.1 sizes it at 0.
- **BNED:** searcher −1.00; panel 38 short. Spread 39, the widest of the day: Opus 5 is at 84 short, Sonnet 5.5 leans long.

## Comparison with stage E-P (`<RUN>/edge-panel/edge-scores-panel.json`, same day, own searchers)

- **Coverage:** both stages ranked the same 17 names.
- **Rank agreement:** Spearman ρ between the two `panel_pct_signed` columns is **+0.67**.
- **Selected sets:** v3b selected LULU and MAMA. **Stage E-P selected none**: its highest names are WOOF long 79, JILL long 68 and CGNT long 68. The overlap of the selected sets is therefore **0**.
- **Where they disagree on side or selection:**
  - **LULU:** both short. v3b 86 (selected), E-P 66 (not selected).
  - **MAMA:** both long. v3b 82 (selected), E-P 41.
  - **AVAV:** v3b long 76, E-P short 6. Opposite side.
  - **BNED:** v3b short 38, E-P long 61. Opposite side.
  - **CGNT:** v3b short 5, E-P long 68. Opposite side.
- **Where E-P is higher:** E-P's WOOF at 79 long is just under its own line; v3b has WOOF at 16 long.

## Searcher key and context

Below is the searcher's `impact_sum` table (`score_report.py`). Two names clear the 2.8 floor: MAMA at +3.00 and LULU at −2.80.
- **Sign balance:** 5 hunts lean positive, 10 negative and 2 sit at zero.
- **Control:** the free control `-run_up_20d_pct` is in `edge-scores.json`. Several names fell hard into the print (AVAV, LULU, JILL, WOOF, GLOO, MIND), so the control leans long on those names; whether the panel's order beats it is settled only after resolution.
- **Unchecked findings:** no adversary checked the findings. A factually wrong item enters at full size.
- **Reproducibility:** the key is not reproducible to better than its own size. When two hunters were run on the same name, the median gap was 2.4 points, and 4 of 12 pairs had opposite signs.
- **Measured anchors:** ten names carry an option-implied move in the baseline (SNPS, CASY, LULU, NAVN, AVAV, WOOF, MAMA, CHWY, CPB, PLAB; MAMA's and AVAV's spreads are wide). The other seven rely on reaction history.
- **V2 grounded:** written before the first print, in `edge-scores-grounded.json`.
- **Context labels:** retail, search and volatility labels are in `edge-context.json`. Nothing here acts on them.

## What the numbers are not

- **`expected_return_pct`** is what names at that percentile have earned on stage E-P's curve. The curve was fitted on 148 resolved E-P names and has a weak out-of-sample record (correlation +0.12). It is not a forecast to size on, and it was not fitted on v3b.
- **No orders:** this stage places no orders, and `alpaca_trade.py` was not run in any form.
- **`p_up` and `p_clears_real_bar`** are recorded and decide nothing.

## Process notes

- **Baselines:** Yahoo returned HTTP 429 on SNPS and CASY at the seal. Both were re-sealed about two minutes later, before the sweep or any searcher read them.
- **Path slip:** a shell-variable slip wrote the six bmo baselines to `/baselines/` outside the repo. They were moved into `baselines/` before anything read them. The empty `/baselines/` directory is left outside the repo; a safety check refused its removal.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
