# Stage E-P v3b — 2026-12-07 amc + 2026-12-08 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1), 17 of 17 packs each, no fallback. One day is an anecdote; v3b is judged only by `v3b_compare.py`, pooled, against the pre-registration (first read at 20 run days).

Universe 20 calendar rows; the sweep confirmed 17 of 19 (WLY unconfirmed: no company scheduling release; VERU's release is after the close on 12-08, outside the window). WLYB was treated as folded into WLY (`share_class.py` did not fold it). 17 v3b searchers, all `search_complete: true`, all 17 carry `expectations`, `next_guide` and an `evidence_type` on every item; no `v3b fields missing`. CNM's baseline was amended `suspect -> unknown` from the sweep's company source, after the hunts (an event-existence flag only).

## Panel (own history: `panel-history-v3b.json`)

Selected = `panel_pct` >= 80 with all four judges (stage E-P's rule). `panel_pct` 0-100, side apart. "pct on E-P scale" is the dry-run against stage E-P's judges' live range (`edge-scores-panel-epscale.json`). The three-part forecast columns are the four judges' mean `p_clears_real_bar` and their most common `guide_direction`.

| # | ticker | session | selected | panel_pct | side | sd | pct on E-P scale | mean p_clears_real_bar | guide (most common) | E-P panel_pct, side |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DBI | bmo | yes | 96 | long | 4 | 96 long | 55 | cut | 70 long |
| 2 | SAIL | bmo | yes | 92 | short | 6 | 93 short | 37 | raise | 67 short |
| 3 | YEXT | bmo |  | 78 | short | 3 | 76 short | 38 | no_guide | 56 short |
| 4 | SUNB | bmo |  | 62 | long | 12 | 60 long | 58 | raise | 54 long |
| 5 | UNFI | bmo |  | 53 | short | 9 | 47 short | 46 | maintain | 16 short |
| 6 | ANTA | bmo |  | 51 | short | 23 | 49 short | 38 | cut | 36 short |
| 7 | BRC | bmo |  | 50 | long | 4 | 46 long | 57 | maintain | 28 long |
| 8 | TOL | amc |  | 49 | short | 9 | 44 short | 42 | initiate | 64 short |
| 9 | OLLI | bmo |  | 43 | short | 14 | 37 short | 43 | maintain | 3 long |
| 10 | GIII | bmo |  | 30 | long | 15 | 28 long | 50 | maintain | 54 short |
| 11 | KFY | bmo |  | 23 | long | 15 | 21 long | 54 | cut | 19 long |
| 12 | ASO | bmo |  | 20 | long | 21 | 20 long | 52 | maintain | 38 long |
| 13 | AZO | bmo |  | 12 | short | 25 | 12 short | 46 | maintain | 36 short |
| 14 | ODC | amc |  | 10 | short | 8 | 7 short | 47 | no_guide | 66 short |
| 15 | SGU | amc |  | 4 | short | 2 | 3 short | 45 | no_guide | 2 short |
| 16 | THO | bmo |  | 4 | short | 33 | 1 short | 50 | unknown | 46 short |
| 17 | CNM | bmo |  | 2 | long | 5 | 2 long | 50 | maintain | 31 short |


Per-judge own percentiles (L/S, `*` = in that judge's own top 20%), as `panel_score.py` printed them:

```
rank ticker   session sel pct side    sd  members (own percentile, L/S)                 k  score  E[return] at this pct (80% band)  P(right)
   1 DBI      bmo     yes  96 long     4  opus5:100L* opus55:100L* sonnet55: 98L* fable51: 89L*  4  +2.73  +4.85% [+2.93, +6.57]           0.72
   2 SAIL     bmo     yes  92 short    6  opus5: 95S* opus55: 95S* sonnet55: 82S* fable51: 96S*  4  -1.94  +4.36% [+2.31, +6.23]           0.70
   3 YEXT     bmo          78 short    3  opus5: 77S  opus55: 81S* sonnet55: 74S  fable51: 79S   2  -1.21  +2.32% [+0.50, +4.20]           0.58
   4 SUNB     bmo          62 long    12  opus5: 48L  opus55: 76L  sonnet55: 52L  fable51: 71L   0  +0.88  +0.97% [-0.05, +2.49]           0.56
   5 UNFI     bmo          53 short    9  opus5: 66S  opus55: 41S  sonnet55: 52S  fable51: 52S   0  -0.69  +0.34% [-0.35, +1.67]           0.56
   6 ANTA     bmo          51 short   23  opus5: 52S  opus55: 46S  sonnet55: 84S* fable51: 20S   1  -0.70  +0.30% [-0.40, +1.50]           0.56
   7 BRC      bmo          50 long     4  opus5: 43L  opus55: 54L  sonnet55: 52L  fable51: 52L   0  +0.68  +0.30% [-0.41, +1.49]           0.56
   8 TOL      amc          49 short    9  opus5: 65S  opus55: 44S  sonnet55: 42S  fable51: 46S   0  -0.60  +0.29% [-0.43, +1.40]           0.56
   9 OLLI     bmo          43 short   14  opus5: 32S  opus55: 50S  sonnet55: 28S  fable51: 64S   0  -0.55  +0.29% [-0.50, +1.04]           0.56
  10 GIII     bmo          30 long    15  opus5: 52L  opus55: 21L  sonnet55: 11L  fable51: 34L   0  +0.42  +0.29% [-0.56, +0.85]           0.56
  11 KFY      bmo          23 long    15  opus5: 40L  opus55: 17L  sonnet55:  2L  fable51: 32L   0  +0.38  +0.29% [-0.58, +0.83]           0.56
  12 ASO      bmo          20 long    21  opus5: 48L  opus55:  4S  sonnet55:  4L  fable51: 34L   0  +0.33  +0.29% [-0.59, +0.82]           0.56
  13 AZO      bmo          12 short   25  opus5: 44S  opus55: 17L  sonnet55: 28S  fable51:  8L   0  -0.11  +0.29% [-0.67, +0.80]           0.56
  14 ODC      amc          10 short    8  opus5:  8S  opus55:  4S  sonnet55:  4S  fable51: 24S   0  -0.16  +0.29% [-0.68, +0.80]           0.56
  15 SGU      amc           4 short    2  opus5:  2S  opus55:  4S  sonnet55:  3S  fable51:  8S   0  -0.12  +0.29% [-0.73, +0.78]           0.56
  16 THO      bmo           4 short   33  opus5: 36L  opus55: 17L  sonnet55: 52S  fable51: 15S   0  +0.02  +0.29% [-0.74, +0.78]           0.56
  17 CNM      bmo           2 long     5  opus5:  2S  opus55: 10L  sonnet55:  2S  fable51:  0-   0  -0.04  +0.29% [-0.75, +0.78]           0.56
```

Expected return at the percentile (`expected_return_pct`) is **stage E-P's calibration curve, not one fitted on v3b**: DBI (96) +4.85% [80% band +2.93, +6.57], p_right 0.72; SAIL (92) +4.36% [+2.31, +6.23], p_right 0.70; flat at about +0.3% below a percentile of 50. Gross, scorebord window. Out of sample that curve correlated +0.12 with realised return over 148 names: a translation of the percentile, not a forecast to size on. `weight_equal` 1.0 each; precision tilt DBI 0.93, SAIL 1.07. Research only: this stage places no orders and nothing trades these weights.

## The selected names

**DBI (bmo 12-08), long, panel_pct 96, all four judges in their own top 20% (Opus 5 +5.40, Opus 5.5 +4.48, Sonnet 5.5 +2.90, Fable 5.1 +2.50).** The judges' case: the stock fell 34% in five sessions into the print on a UBS note (2026-12-01, snippet only, body 403) calling a Q3 miss and an FY cut to $0.40-0.45, which would still sit above the $0.38 street; short interest 5.6M shares, 12.1 days to cover (11-13), about 35-38% of float; and the board declared the $0.05 dividend on 11-24, after Q3 had closed (8-K). The Dec-2025 print on a similar setup was +48%. **Case against:** peers in the same quarter cut (Caleres, Shoe Station -5.1% comps and a deep FY EPS cut, Genesco "slowed meaningfully"), the September guide raise rested mostly on a ~$0.27/share IEEPA refund, so a guide cut is the base case (judges' modal `guide_direction`: cut) and a deeper cut than UBS's is the live tail. $215M market cap; abs move sized 25-30%. The searcher's own `impact_sum` was only +1.20 (p_up 50), so the panel reads the evidence far more bullishly than the searcher.

**SAIL (bmo 12-08), short, panel_pct 92, all four in their own top 20% (Opus 5 -3.45, Opus 5.5 -2.64, Sonnet 5.5 -1.55, Fable 5.1 -3.30).** The case: +30% in 20 days and ~+40% since the last print with a +13% no-news theme day on 12-03, spot above the $21.88 mean target at 65x+ forward; closed down after 6 of 7 prints, including -11.5% on a beat-and-raise after the June rally; FY ARR raised only by each beat ($8M, $11M); 10b5-1 insider sales including on 12-03. **Case against:** ~22.3M shares short, about 24-25% of the non-Thoma-Bravo float (searcher's computation; source snippet only), and a -8.5 vol-point call-bid skew; the base case is still an ARR beat (judges' modal guide: raise). SAIL is also the only name above the searcher's 2.8 floor (-2.80).

## Where the panel and the searcher disagree most

- DBI: searcher +1.20 (p_up 50, scaled 0.00); panel 96 long. The judges size the drawdown and the short far above the searcher.
- BRC: searcher +2.10 (2nd); panel 50 long.
- GIII: searcher +1.50 (3rd); panel 30 long.
- TOL: searcher -2.40 (2nd most negative); panel 49 short.
- YEXT: searcher -1.10; panel 78 short, the third-strongest name.

## Comparison with stage E-P (same day, its own sweep and searchers)

Stage E-P's `edge-panel/edge-scores-panel.json` exists: 18 names (it hunted WLY; v3b did not). **17 names ranked by both. Selected: v3b DBI, SAIL; stage E-P none** (its maximum was DBI 69.8 long, then SAIL 66.9 short). **Spearman ρ between the two `panel_pct_signed` columns: +0.681 over 17.** On the E-P scale v3b still selects the same two (DBI 96, SAIL 93), so the difference is the prompts and the searcher evidence, not the history.

Disagreements on side or selection, one line each:
- DBI: v3b 96 long (selected); E-P 70 long
- SAIL: v3b 92 short (selected); E-P 67 short
- OLLI: v3b 43 short; E-P 3 long
- GIII: v3b 30 long; E-P 54 short
- CNM: v3b 2 long; E-P 31 short

Also notable without a side flip: ODC (E-P 66 short, v3b 10 short) and TOL (E-P 64 short, v3b 49 short).

## Searcher key and controls

Searcher `impact_sum` (the key, never traded here), scaled, V2 and context labels are in the `score_report.py` table in the run's closing reply and in `edge-scores.json` / `edge-scores-scaled.json` / `edge-scores-grounded.json`. Only SAIL (-2.80) clears the 2.8 floor; below it the sign is a coin flip on the evidence so far. Sign balance of the searcher's key: 6 positive, 1 zero, 10 negative. The free control `-run_up_20d_pct` is in each row's baseline. Nothing checked the findings for factual error (no adversary), and the key is not reproducible to better than its own size (historic paired gap median 2.40, 4 of 12 opposite signs). An implied move from the option chain on 12 of 17 hunted names (YEXT and DBI with no usable skew); the other 5 use the historical-reaction fallback. Thin names: SGU (~16k units a day), ANTA (~$22k a day), DBI ($215M cap).

## Not ranked

VERU (event outside the window), WLY (unconfirmed by the sweep, not hunted), WLYB (folded into WLY).

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
