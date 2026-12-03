# Stage E-P — 2026-12-03 amc + 2026-12-04 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel.** The book it buys (step 6b) follows `execution.panel` in `alpaca_trade.py`, not this note.
All four judges ran on their pinned models — Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5, Fable 5.1 — and each judged 20 of 20 names.
One day is an anecdote; the panel is judged only pooled.

Window: 22 calendar rows (19 amc on 12-03, 3 bmo on 12-04). Sweep confirmed 22 of 22 from company sources, 0 phantoms. 20 hunted (cap 20): CMCM and LX shed (lowest `hunt_priority`, no option chain); VEEV kept below LX for its live chain. 0 unfinished searches.

## Panel table

Percentiles are 0-100 of each judge's own live range; L/S is that judge's side; `*` = in its own top 20%. Selected = all four present and panel_pct >= 80.

| # | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | p_right | w_equal | w_precision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SWBI | amc | yes | 95 | long | 2 | 95L* | 94L* | 98L* | 93L* | 4 | +1.95 | +2.80 | +4.74% [+2.76, +6.50] | 0.72 | 1.00 | 0.95 |
| 2 | ZUMZ | amc | yes | 94 | short | 3 | 90S* | 92S* | 94S* | 100S* | 4 | -1.90 | -0.90 | +4.64% [+2.64, +6.43] | 0.71 | 1.00 | 1.00 |
| 3 | CHPT | amc | yes | 88 | long | 3 | 90L* | 88L* | 91L* | 84L* | 4 | +1.53 | +1.10 | +3.81% [+1.71, +5.78] | 0.67 | 1.00 | 1.25 |
| 4 | TTAN | amc | yes | 86 | long | 4 | 82L* | 92L* | 84L* | 86L* | 4 | +1.38 | +1.70 | +3.52% [+1.42, +5.52] | 0.65 | 1.00 | 0.85 |
| 5 | S | amc | yes | 85 | short | 1 | 86S* | 83S* | 86S* | 86S* | 4 | -1.38 | -1.20 | +3.40% [+1.29, +5.41] | 0.65 | 1.00 | 1.11 |
| 6 | VEEV | amc |  | 78 | long | 5 | 86L* | 72L | 78L* | 78L | 2 | +1.16 | +1.80 | +2.42% [+0.54, +4.32] | 0.59 | 0.00 | 0.00 |
| 7 | CURV | amc |  | 77 | short | 10 | 85S* | 61S | 78S* | 85S* | 3 | -1.21 | -1.50 | +2.30% [+0.49, +4.17] | 0.58 | 0.00 | 0.00 |
| 8 | COO | amc |  | 70 | short | 15 | 90S* | 65S | 48S | 76S | 1 | -1.03 | -1.50 | +1.55% [+0.22, +3.24] | 0.56 | 0.00 | 0.00 |
| 9 | DOCU | amc |  | 66 | short | 12 | 70S | 51S | 59S | 84S* | 1 | -0.89 | -1.30 | +1.26% [+0.08, +2.87] | 0.56 | 0.00 | 0.00 |
| 10 | IOT | amc |  | 66 | long | 13 | 72L | 47L | 83L* | 62L | 1 | +0.95 | +1.20 | +1.25% [+0.07, +2.86] | 0.56 | 0.00 | 0.00 |
| 11 | JFIN | bmo |  | 64 | short | 15 | 46S | 54S | 84S* | 70S | 1 | -0.89 | -1.10 | +1.10% [+0.00, +2.66] | 0.56 | 0.00 | 0.00 |
| 12 | PD | amc |  | 51 | long | 13 | 36L | 73L | 46L | 48L | 0 | +0.63 | +2.00 | +0.31% [-0.39, +1.54] | 0.56 | 0.00 | 0.00 |
| 13 | AGX | amc |  | 49 | short | 44 | 82S* | 54S | 24L | 82S* | 2 | -0.98 | -0.80 | +0.29% [-0.44, +1.36] | 0.56 | 0.00 | 0.00 |
| 14 | TPCS | amc |  | 46 | short | 27 | 70S | 39S | 6S | 70S | 0 | -0.77 | -0.10 | +0.29% [-0.47, +1.19] | 0.56 | 0.00 | 0.00 |
| 15 | GWRE | amc |  | 44 | short | 16 | 52S | 24S | 36S | 65S | 0 | -0.56 | +0.10 | +0.29% [-0.49, +1.07] | 0.56 | 0.00 | 0.00 |
| 16 | KNOP | bmo |  | 41 | long | 9 | 41L | 28L | 54L | 40L | 0 | +0.61 | +1.10 | +0.29% [-0.51, +0.94] | 0.56 | 0.00 | 0.00 |
| 17 | WLTH | amc |  | 36 | long | 15 | 22L | 24L | 59L | 40L | 0 | +0.50 | +0.40 | +0.29% [-0.54, +0.88] | 0.56 | 0.00 | 0.00 |
| 18 | IDT | amc |  | 24 | short | 17 | 31S | 39S | 6L | 30S | 0 | -0.48 | +0.10 | +0.29% [-0.58, +0.83] | 0.56 | 0.00 | 0.00 |
| 19 | PATH | amc |  | 4 | short | 50 | 52S | 24L | 64L | 54S | 0 | -0.18 | +0.80 | +0.29% [-0.73, +0.78] | 0.56 | 0.00 | 0.00 |
| 20 | ULTA | amc |  | 4 | short | 31 | 46S | 32L | 20L | 20S | 0 | -0.03 | -0.10 | +0.29% [-0.74, +0.78] | 0.56 | 0.00 | 0.00 |

**E[return]** is the expectation at that percentile: every name at the same panel_pct carries the same number. It is gross, on the scorebord's window, and flat at about +0.3% below a percentile of 50. Its out-of-sample record is weak: a correlation of +0.12 with the realised return over 148 names. It is the translation of the percentile, not a forecast to size on. Weights are research. `p_up` is recorded and decides nothing.

## Selected names (5, every one 4 of 4 in each judge's own top 20%)

- **SWBI long (95).** The two-analyst consensus copies the company's habitually conservative guide: Q1 was guided +15-20% and printed +32%. Ruger's overlapping quarter came in +16.5% (https://www.morningstar.com/news/business-wire/20261104806361/sturm-ruger-company-inc-reports-third-quarter-2026-results). October NICS were +7.9% and Black Friday-week checks +28.7% (https://gunsamerica.com/digest/black-friday-firearm-background-checks-2026/); both land on the guide.
  *Against:* +10.9% in five days into the print, a +10.7 vol-point put skew, spot above the analyst targets. GrabAGun units fell 14%. The only floor-clearer of the searcher's key (+2.80).
- **ZUMZ short (94).** Same-channel peers out this week: Genesco's 8-K this morning said Journeys' October "slowed meaningfully" and November was weak (https://www.sec.gov/Archives/edgar/data/0000018498/000119312526485933/gco-ex99_1.htm). Tilly's Q4-to-date comp is flat, stores −3% (https://www.sec.gov/Archives/edgar/data/0001524025/000162828026076730/q3fy2026earningsrelease.htm). Both land on Zumiez's Q4-to-date comp and guide, against a +6.6% compare. Fable 5.1 put it at its own 100th percentile.
  *Against:* about 10.5% of shares short (Sep settlement, ~9 days to cover), 2% above the 52-week low, cash about half the market cap, insider buying in September. Turnover is $2.4m/day.
- **CHPT long (88).** Four quarters at or above the top of its guide (Q2 $116.1m vs $100-110m); consensus sits at the Q3 midpoint of about $110m. Short interest about 22% of shares, 6.2 days to cover, after a 25.6% 20-day fall.
  *Against:* Wallbox North America −41% and Blink product −51%, the 30C credit's end, non-repeating tariff refunds, an unused ATM. The searcher's findings split 4 positive / 5 negative; its scaled number (+1.70) is larger than its sum (+1.10).
- **TTAN long (86).** Five series dated after the company's September guide show HVAC/trades demand re-accelerating: HARDI +6.7/+7.6/+9% Jul-Sep, Watsco residential units +5% with October better, Lennox −3% vs −12%, Jobber trades +13% in September, Angi improving.
  *Against:* three of the five read one channel. Max's unbilled-first-quarter drag grows into the Q4 guide, and the last beat-and-raise fell 30% on the next-quarter guide.
- **S short (85).** At a 52-week high after +12% in five days, partly on today's sector post-quantum gap. It sits above both mean targets, and the stock fell after 5 of its last 7 prints, including a beat-and-raise. The net new ARR guide sits at the top of the range.
  *Against:* a −19 call-bid skew; peers (CrowdStrike record NNARR, Zscaler) were strong; the CrowdStrike-Zscaler deal at about 11× ARR is a takeover floor. Flag: the searcher expects the print to beat (+0.7%) and the stock to fall.

## Where the panel and the searcher disagree most

- **PD:** the searcher has +2.00 (2nd); the panel has 51, and only Opus 5.5 rates it at 73. The sum is many small positives.
- **VEEV:** searcher +1.80; panel 78, just under the cut, with only Opus 5 in its own top 20%.
- **ZUMZ:** searcher −0.90; panel 94 short. The judges weighed the same-week Genesco and Tilly's reads more heavily than the searcher did.
- **AGX:** spread 44: Opus 5 and Fable put it at 82 short while Sonnet 5.5 leans long; it lands at 49.
- **PATH:** spread 50, panel 4: the judges cancel.

## Comparison with stage E

Stage E's `research/2026/12/2026-12-03/edge/edge-scores.json` does not exist: its Routine is stopped. No ρ.

## The searcher's own key (comparison arm)

**Stage E-P (searcher), 2026-12-03**: ranked on `impact_sum` (version 2, each finding sized on its own); conviction floor 2.8 applies to it only.
V2 at `session_close`, matrix as of 2026-12-03T18:07:48+00:00.
Brackets: percentile of |value| among reference names sized by Opus 5.5 (impact_sum n=1089, impact_scaled n=1134): live runs to date plus the blind re-judges, September Opus 5.5 hunts left out. Scale, not rank.

| # | ticker | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up | V2 grounded | retail ≥50 | search quiet | vol ≥58 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SWBI | amc | **+2.80** (p96) | yes | +2.40 (p98) | 15.0 | 58 | +1.97 | yes (58) | n/a (failed) | no (36) |
| 2 | PD | amc | **+2.00** (p92) | no | +0.96 (p87) | 12.0 | 54 | +1.37 | yes (64) | no (1.04x) | no (45) |
| 3 | VEEV | amc | **+1.80** (p89) | no | +0.76 (p80) | 9.5 | 54 | +1.00 | no (29) | n/a (sparse) | no (30) |
| 4 | TTAN | amc | **+1.70** (p89) | no | +1.30 (p92) | 13.0 | 55 | +0.68 | no (47) | yes (0.98x) | no (47) |
| 5 | IOT | amc | **+1.20** (p80) | no | +1.10 (p89) | 11.0 | 55 | +0.91 | no (37) | no (1.12x) | no (37) |
| 6 | CHPT | amc | **+1.10** (p77) | no | +1.70 (p96) | 17.0 | 55 | +0.89 | yes (82) | yes (0.81x) | yes (83) |
| 7 | KNOP | bmo | **+1.10** (p77) | no | +0.28 (p45) | 3.5 | 54 | +2.70 | yes (65) | n/a (failed) | yes (99) |
| 8 | PATH | amc | **+0.80** (p65) | no | +0.25 (p41) | 12.5 | 51 | +0.83 | yes (68) | yes (0.67x) | no (53) |
| 9 | WLTH | amc | **+0.40** (p40) | no | +0.44 (p61) | 11.0 | 52 | +1.06 | yes (62) | no (1.06x) | no (54) |
| 10 | GWRE | amc | **+0.10** (p14) | no | +0.26 (p42) | 13.0 | 51 | +0.63 | no (42) | n/a (sparse) | no (45) |
| 11 | IDT | amc | **+0.10** (p14) | no | +0.15 (p28) | 7.5 | 51 | +0.01 | no (34) | n/a (failed) | no (24) |
| 12 | TPCS | amc | **-0.10** (p14) | no | +0.21 (p37) | 10.5 | 51 | +0.04 | yes (64) | n/a (failed) | no (52) |
| 13 | ULTA | amc | **-0.10** (p14) | no | +0.00 (p7) | 9.0 | 50 | +0.06 | no (26) | n/a (failed) | no (25) |
| 14 | AGX | amc | **-0.80** (p65) | no | -0.54 (p69) | 9.0 | 47 | -1.90 | yes (56) | yes (0.80x) | yes (90) |
| 15 | ZUMZ | amc | **-0.90** (p69) | no | -1.30 (p92) | 13.0 | 45 | -1.77 | yes (69) | no (1.17x) | no (54) |
| 16 | JFIN | bmo | **-1.10** (p77) | no | -0.72 (p79) | 9.0 | 46 | -0.52 | yes (66) | n/a (sparse) | no (54) |
| 17 | S | amc | **-1.20** (p80) | no | -1.10 (p89) | 11.0 | 45 | -3.19 | yes (65) | no (1.11x) | yes (74) |
| 18 | DOCU | amc | **-1.30** (p82) | no | -1.20 (p91) | 10.0 | 44 | -1.45 | no (42) | no (1.11x) | no (40) |
| 19 | COO | amc | **-1.50** (p85) | no | -1.05 (p88) | 10.5 | 45 | -1.67 | no (40) | yes (0.93x) | no (27) |
| 20 | CURV | amc | **-1.50** (p85) | no | -1.12 (p89) | 14.0 | 46 | -1.44 | yes (65) | n/a (failed) | yes (73) |

Not ranked: CMCM: no hunt

Not ranked: LX: no hunt

`session` is when the print lands: `amc` after the close, `bmo` before the open; `?` = not confirmed by the sweep, `n/a` = no print (stage R).
`impact_scaled` is the hunter's second, separate measurement, (2·p_up/100 − 1)·abs_move. It is not the key and is never pooled with it.
`retail`, `search` and `vol` are context for the reader, shown for every name whatever its score: retail tilt ≥ 50, a Google search spike under 1.0x on the last complete day, and 20-day realised volatility ≥ 58% annualised. Nothing ranks, selects, sizes or trades on them.


## Standing caveats

- Below the 2.8 floor the searcher's sign is a coin flip on the pooled evidence; one name (SWBI) clears it.
- Nothing checked the findings for factual error; there is no adversary.
- The key is not reproducible to better than its own size: four of twelve double-hunted pairs came back with opposite signs.
- Sign balance of the hunts: 11 positive, 9 negative.
- Option chains: 14 of 20 hunted names have a priced implied move; IDT, CURV, ZUMZ, TPCS, KNOP and JFIN take the historical fallback.
- **Baseline amendments:** GWRE and VEEV were amended from `suspect` to `unknown` after the searchers ran, on company sources. This changes event existence only.
- **SEC histories:** `SEC_USER_AGENT` is unset here, so KNOP, CMCM, JFIN and LX carry no SEC reaction history.
- **Capacity:** TPCS ($0.10m/day), JFIN ($0.03m) and CURV ($0.25m) are thin. Every selected name clears the $200k floor; ZUMZ is the thinnest at $2.4m/day.
- Context labels (retail, search, vol) are in the table above and decide nothing.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
