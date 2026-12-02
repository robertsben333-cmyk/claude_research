# Stage E-P v3b: 2026-12-02 amc + 2026-12-03 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models: Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5 and Fable 5.1. All 20 hunts came from `unpriced-searcher-v3b`; no fallback was used. One day is an anecdote. The comparison with stage E-P is judged only by `v3b_compare.py`, pooled over at least 20 run days.

- **Universe:** 34 names in the window (11 amc, 23 bmo).
- **Sweep:** confirmed 32. DDC is a phantom (a semi-annual FPI). BF.A was folded into BF.B.
- **Hunted:** 20, by `hunt_priority`. Shed: DG DSGX SNOW HRL DOO KR CRM DSC MNY TD CM RY.
- **v3b fields:** all 20 hunts carry `expectations`, `next_guide` and an `evidence_type` on every finding.
- **Search:** no search was unfinished.
- **CAL baseline:** amended from `suspect` to `unknown` after the searchers and before scoring. The 2026-11-19 8-K was a pre-announcement; `amended_from` is kept.

## The panel (own v3b history), selected names first

`panel_pct` is the mean of the judges' signed percentiles, each measured against that judge's own range in `researcher_us/analysis/panel-history-v3b.json`. That history was seeded on 2026-11-14 with stage E-P's history, so stage E-P's scale still dominates it.

Selection rule: `panel_pct` ≥ 80 with all four judges present.

How to read the columns:
- **Judge columns:** each judge's own percentile 0-100, with L/S for the side; `*` marks a name in that judge's own top 20%.
- **`panel_pct` on E-P scale:** from `edge-scores-panel-epscale.json` (the dry run against stage E-P's judges' live range).
- **The two forecast columns:** the judges' mean `p_clears_real_bar` and their most common `guide_direction`.

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_pct on E-P scale | judges' mean p_clears_real_bar | modal guide_direction | searcher impact_sum | E[return] (80% band) | p_right | w_equal | w_tilt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | NTSK | amc | yes | 96 | short | 3 | 98S* | 92S* | 96S* | 98S* | 4 | 95 (sel) | 39 | raise | -1.90 | +4.80% [+2.85, +6.53] | 0.72 | 1.00 | 1.25 |
| 2 | TLYS | amc | yes | 93 | long | 6 | 83L* | 93L* | 98L* | 97L* | 4 | 92 (sel) | 59 | initiate | +4.80 | +4.47% [+2.44, +6.31] | 0.70 | 1.00 | 1.00 |
| 3 | AEO | amc | yes | 90 | short | 6 | 88S* | 90S* | 99S* | 84S* | 4 | 89 (sel) | 38 | maintain | -1.30 | +4.13% [+2.03, +6.07] | 0.69 | 1.00 | 0.81 |
| 4 | BBW | bmo | yes | 90 | long | 5 | 83L* | 88L* | 96L* | 92L* | 4 | 88 (sel) | 58 | maintain | +1.20 | +4.02% [+1.92, +5.98] | 0.68 | 1.00 | 1.15 |
| 5 | CAL | bmo | yes | 86 | long | 8 | 83L* | 91L* | 96L* | 76L | 3 | 84 (sel) | 61 | maintain | +1.10 | +3.57% [+1.46, +5.56] | 0.66 | 1.00 | 0.84 |
| 6 | HOV | bmo | yes | 82 | short | 5 | 84S* | 76S | 90S* | 80S* | 3 | 82 (sel) | 40 | cut | -3.75 | +2.98% [+0.93, +4.95] | 0.62 | 1.00 | 1.13 |
| 7 | PVH | bmo | yes | 81 | short | 8 | 68S | 88S* | 89S* | 78S | 2 | 78 | 42 | maintain | -2.90 | +2.73% [+0.72, +4.68] | 0.61 | 1.00 | 0.97 |
| 8 | CSIQ | bmo |  | 63 | short | 18 | 46S | 68S | 90S* | 48S | 1 | 59 | 44 | cut | +0.20 | +1.03% [-0.03, +2.57] | 0.56 | 0.00 | 0.00 |
| 9 | AI | amc |  | 63 | short | 10 | 50S | 56S | 74S | 71S | 0 | 55 | 43 | maintain | +0.50 | +1.02% [-0.03, +2.56] | 0.56 | 0.00 | 0.00 |
| 10 | PHR | amc |  | 62 | short | 18 | 34S | 73S | 79S* | 64S | 1 | 58 | 44 | initiate | -1.40 | +0.98% [-0.05, +2.50] | 0.56 | 0.00 | 0.00 |
| 11 | BLBD | amc |  | 62 | long | 20 | 28L | 72L | 68L | 79L | 0 | 58 | 54 | initiate | +0.80 | +0.96% [-0.06, +2.47] | 0.56 | 0.00 | 0.00 |
| 12 | SAIC | bmo |  | 53 | short | 11 | 68S | 56S | 39S | 50S | 0 | 46 | 44 | raise | -1.15 | +0.35% [-0.33, +1.72] | 0.56 | 0.00 | 0.00 |
| 13 | FIVE | amc |  | 45 | long | 20 | 68L | 46L | 52L | 14L | 0 | 39 | 51 | raise | +1.10 | +0.29% [-0.48, +1.12] | 0.56 | 0.00 | 0.00 |
| 14 | LE | bmo |  | 33 | short | 14 | 14S | 40S | 52S | 28S | 0 | 28 | 44 | cut | -0.80 | +0.29% [-0.55, +0.86] | 0.56 | 0.00 | 0.00 |
| 15 | DXLG | bmo |  | 22 | short | 12 | 8S | 14S | 40S | 28S | 0 | 19 | 44 | no_guide | -1.50 | +0.29% [-0.59, +0.83] | 0.56 | 0.00 | 0.00 |
| 16 | GCO | bmo |  | 17 | short | 24 | 34S | 22S | 23L | 36S | 0 | 14 | 46 | maintain | -1.10 | +0.29% [-0.63, +0.82] | 0.56 | 0.00 | 0.00 |
| 17 | AOUT | amc |  | 12 | short | 33 | 34L | 54S | 0- | 30S | 0 | 10 | 45 | maintain | +0.50 | +0.29% [-0.67, +0.81] | 0.56 | 0.00 | 0.00 |
| 18 | VSXY | bmo |  | 12 | long | 42 | 34L | 52L | 59S | 24L | 0 | 9 | 52 | raise | +1.30 | +0.29% [-0.67, +0.81] | 0.56 | 0.00 | 0.00 |
| 19 | BF.B | bmo |  | 2 | short | 9 | 8S | 12S | 4L | 10L | 0 | 2 | 49 | maintain | -0.00 | +0.29% [-0.75, +0.78] | 0.56 | 0.00 | 0.00 |
| 20 | REX | bmo |  | 1 | long | 6 | 2L | 3L | 9S | 7L | 0 | 0 | 50 | no_guide | +1.00 | +0.29% [-0.76, +0.78] | 0.56 | 0.00 | 0.00 |

**Expected return.** `expected_return_pct` is **stage E-P's calibration curve** (fitted 2026-10-14 on 148 resolved E-P names). It was not fitted on v3b. It is gross, on the scorebord's window, and flat at about +0.3% below a percentile of 50. It is the translation of the percentile: every name at the same `panel_pct` carries the same number. Its out-of-sample record is weak (correlation +0.12 with the realised return), so it is not a forecast to size on. The weights are research and nothing trades them. `p_up` is recorded and decides nothing.

**Selected:** NTSK (short), TLYS (long), AEO (short), BBW (long), CAL (long), HOV (short), PVH (short). On stage E-P's scale the same dry run selects six of them; PVH reads 78 there.

## Selected names: the evidence the judges name, and the strongest case against

**NTSK, short, 96.** All four judges point to the same thing: the expectations setup.
- The stock is +26% over 20 sessions against +4.6% for CIBR, at a post-IPO high, above the average target.
- It sold 3 of its 4 prints by 12-21% and faded its one up print from about +15% to +4.3%.
- A CrowdStrike-Zscaler takeover premium (~14x sales) is in the price, and the release cannot add to it.

*Against:* same-quarter peer demand was strong (CrowdStrike net new ARR +58%, Palo Alto SASE ARR +30%). Management also set a low bar for Q3 net new ARR. The judges' modal guide call is a raise.

**TLYS, long, 93.**
- Fiscal August comped +14.6%, above the top of the +10-14% Q3 guide, while the street sits at the midpoint.
- The stock slid on slowdown fears the guide already assumes.
- The CFO bought shares in the open market inside the quarter.

*Against:* the first Q4 guide laps a +10.1% comp and will likely read as a step down. The option chain is unusable, so liquidity is thin and the size is indicative only.

**AEO, short, 90.**
- The stock is ~43% off its post-print low, above every mean target, with no target raises since September.
- It sold its last three beats by 12-14%.
- The implied Q4 laps a +8% holiday comp with no tariff-refund cushion left.

*Against:* Abercrombie/Hollister comps of +5% and a raised outlook, positive Black Friday apparel spend, calls bid on the skew, and 11-12% of float short.

**BBW, long, 90.**
- The street's FY EPS ($3.57, Zacks, one source, two months old) implies pre-tax at or below the low end of the company's own guide, so holding the range beats the street.
- 22.8% of float is short.
- The stock is below its lowest target.

*Against:* a third guidance cut, after two this year. Put skew is +12.8 vol points, and there is no BBW-specific November data.

**CAL, long, 86.**
- The 2026-11-19 8-K reaffirmed FY adjusted EPS of $1.50-1.65 with Q3 closed and about three weeks of Q4 in hand.
- The stock has since fallen ~11-23% to below every target, including -8% on 12-01 with no news.

*Against:* Shoe Station, Famous Footwear's closest competitor, missed and cut on 11-24; that is known only from headlines. Brand Portfolio grew 3% against a mid-to-high single-digit guide, and put skew is +8. Fable 5.1 sat just outside its own top 20% (76).

**HOV, short, 82.**
- The Q4 guide assumed "no major increases in mortgage rates" at 6.65%; the 30-year rate peaked at 7.40% inside the quarter.
- Street EPS sits at the top of the pre-tax guide.
- The Q1 guide will be set at a 14-year-low NAHB. Last December a Q4 that met its guide fell 22.5% on the Q1 guide.

*Against:* the stock is already down 32% from its Q3-end price, at a 52-week low, and an $882m backlog covers the revenue guide. There are no listed options.

**PVH, short, 81.**
- The stock is up 31% in a quarter on flat estimates, to above the mean target, with a $2.82 whisper number.
- The street's Q4 of $3.75 sits above what a held FY guide implies. PVH sold off -11.9% on that setup last December.

*Against:* the $100m-plus FY27 cost programme, Macy's beat-and-raise, and the fact that PVH has beaten its own EPS guide at every recent print. Opus 5 sat outside its own top 20% (68).

## Where the panel and the searcher disagree most

- **HOV:** the searcher's −3.75 is the day's largest |impact_sum|, and the panel agrees on side (82 short).
- **NTSK:** the searcher has −1.90; the panel has 96, the day's strongest call.
- **AEO:** the searcher has −1.30; the panel has 90 short. The panel weighs the run-up and reaction history more.
- **CSIQ and AI:** the searcher is slightly long (+0.20, +0.50); the panel leans short (63 each).
- **REX and VSXY:** the searcher is long (+1.00, +1.30); the panel is near zero (1 and 12). VSXY carries the widest judge spread of the day (sd 42).

## Comparison with stage E-P (same day, its own sweep, searchers and judges)

- **Names both stages ranked:** 19 of 20. BF.B was ranked by v3b only, DSGX by E-P only.
- **Spearman ρ** between the two `panel_pct_signed` columns on those 19: **+0.75**.
- **Selected sets:** v3b selected NTSK TLYS AEO BBW CAL HOV PVH; E-P selected AOUT TLYS VSXY. Overlap: **TLYS** only.
- **Disagreements, one line each** (v3b vs E-P, signed panel_pct):
  - AEO: −90 selected vs −23. The v3b judges weigh the run-up and the three sold beats.
  - AI: −63 vs +20. Opposite sides.
  - AOUT: −12 vs +88 selected. Opposite sides; v3b sees the guide already pinned and a run-up to the targets.
  - BBW: +90 selected vs +7.
  - CAL: +86 selected vs +36.
  - GCO: −17 vs +8. Opposite sides, both small.
  - HOV: −82 selected vs −76. Same side; E-P is just under the line.
  - NTSK: −96 selected vs −74. Same side; E-P is under the line.
  - PVH: −81 selected vs 0. E-P has no view.
  - VSXY: +12 vs +82 selected.
- **v3b selects more:** seven names against three, and five of its seven are on the short side. The Opus 5 and Sonnet 5.5 v3b judges are not yet on their own scale; ten run days of the seed set it.

## What the numbers are not

- **The searcher's `impact_sum`** ranks, and does not size. Nothing checked the findings for factual errors: there is no adversary pass. The key's reproducibility is unmeasured; the old double hunt found a median gap of 2.4 points and 4 of 12 pairs on opposite signs.
- **Sign balance (searcher):** 10 long, 9 short and 1 at zero (BF.B).
- **Option chains:** 14 of the 20 hunted baselines carry an implied move. AOUT, REX, HOV, GCO, LE and DXLG have none, so their expected move is a historical median. TLYS's chain was judged unusable by its searcher (120 contracts of open interest).
- **Capacity:** the turnover floor was applied at universe build; this stage places no orders.
- **V2 grounded** is in `edge-scores-grounded.json`, written before the first print. Context labels are in `edge-context.json`; nothing acts on them.

---

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
