# Stage E-P v3b — 2026-12-03 amc + 2026-12-04 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models (`claude-opus-5`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-fable-5-1`). There were no fallbacks and no member is missing. One day is an anecdote: this stage is judged only by `v3b_compare.py`, pooled over at least 20 run days.

22 names in the window and 22 confirmed by the stage's own sweep. 20 were hunted with `unpriced-searcher-v3b` and VEEV and ULTA were shed at the 20-name cap. All 20 hunts finished their search and carry the v3b fields (`expectations`, `next_guide`, an `evidence_type` on every finding). Before any searcher ran, the GWRE and VEEV baselines were amended from suspect to unknown on company releases; see the run log.

## Panel (own history: `panel-history-v3b.json`)

Selection rule: `panel_pct` of 80 or more with all four judges present (stage E-P's rule). The table carries five extra columns. "E-P-scale pct" is `panel_pct` scored against stage E-P's judges' range (`edge-scores-panel-epscale.json`). Then come the judges' mean `p_clears_real_bar`, their most common `guide_direction`, and stage E-P's own panel on the same name. A side of -1 is short and +1 is long.

| # | ticker | sel | panel_pct | side | sd | E-P-scale pct | mean p_clears_real_bar | modal guide | E-P pct | E-P side | E-P sel |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZUMZ | yes | 97 | -1 | 4 | 96 | 33 | cut | 94 | -1 | yes |
| 2 | CMCM | yes | 92 | -1 | 4 | 92 | 35 | maintain | - | - | - |
| 3 | S | yes | 88 | -1 | 10 | 86 | 37 | raise | 85 | -1 | yes |
| 4 | SWBI | yes | 86 | 1 | 4 | 86 | 56 | raise | 95 | 1 | yes |
| 5 | JFIN | yes | 82 | -1 | 13 | 81 | 38 | no_guide | 64 | -1 |  |
| 6 | LX | yes | 80 | -1 | 10 | 79 | 40 | cut | - | - | - |
| 7 | AGX |  | 77 | -1 | 6 | 75 | 36 | no_guide | 49 | -1 |  |
| 8 | CHPT |  | 75 | 1 | 14 | 72 | 50 | maintain | 88 | 1 | yes |
| 9 | TPCS |  | 71 | -1 | 13 | 69 | 40 | maintain | 46 | -1 |  |
| 10 | CURV |  | 67 | -1 | 12 | 61 | 41 | maintain | 77 | -1 |  |
| 11 | DOCU |  | 66 | -1 | 14 | 61 | 41 | raise | 66 | -1 |  |
| 12 | IOT |  | 66 | 1 | 2 | 60 | 52 | raise | 66 | 1 |  |
| 13 | PATH |  | 54 | 1 | 25 | 51 | 50 | raise | 4 | -1 |  |
| 14 | COO |  | 52 | -1 | 27 | 47 | 42 | initiate | 70 | -1 |  |
| 15 | TTAN |  | 51 | 1 | 7 | 47 | 51 | raise | 86 | 1 | yes |
| 16 | PD |  | 47 | -1 | 19 | 42 | 44 | raise | 51 | 1 |  |
| 17 | KNOP |  | 36 | 1 | 13 | 31 | 54 | maintain | 41 | 1 |  |
| 18 | WLTH |  | 30 | 1 | 23 | 26 | 52 | no_guide | 36 | 1 |  |
| 19 | GWRE |  | 25 | -1 | 32 | 21 | 47 | raise | 44 | -1 |  |
| 20 | IDT |  | 6 | 1 | 19 | 5 | 49 | maintain | 24 | -1 |  |

Per-judge percentiles (own percentile, L/S, `*` = in that judge's own top 20%), from `panel_score.py`:

```
rank ticker   session sel pct side    sd  members (own percentile, L/S)                 k  score  E[return] at this pct (80% band)  P(right)
   1 ZUMZ     amc     yes  97 short    4  opus5: 98S* opus55:100S* sonnet55:100S* fable51: 89S*  4  -2.84  +4.87% [+2.96, +6.58]           0.72
   2 CMCM     bmo     yes  92 short    4  opus5: 98S* opus55: 93S* sonnet55: 88S* fable51: 88S*  4  -1.80  +4.33% [+2.27, +6.21]           0.70
   3 S        amc     yes  88 short   10  opus5: 97S* opus55: 93S* sonnet55: 72S  fable51: 92S*  3  -1.88  +3.87% [+1.77, +5.84]           0.67
   4 SWBI     amc     yes  86 long     4  opus5: 82L* opus55: 92L* sonnet55: 88L* fable51: 83L*  4  +1.55  +3.49% [+1.39, +5.49]           0.65
   5 JFIN     bmo     yes  82 short   13  opus5: 62S  opus55: 97S* sonnet55: 92S* fable51: 80S   3  -1.61  +2.98% [+0.93, +4.95]           0.62
   6 LX       amc     yes  80 short   10  opus5: 90S* opus55: 65S  sonnet55: 86S* fable51: 78S   2  -1.37  +2.61% [+0.62, +4.55]           0.60
   7 AGX      amc          77 short    6  opus5: 88S* opus55: 74S  sonnet55: 72S  fable51: 76S   1  -1.15  +2.30% [+0.49, +4.17]           0.58
   8 CHPT     amc          75 long    14  opus5: 88L* opus55: 65L  sonnet55: 56L  fable51: 89L*  2  +1.18  +1.97% [+0.36, +3.78]           0.57
   9 TPCS     amc          71 short   13  opus5: 78S  opus55: 70S  sonnet55: 86S* fable51: 52S   1  -1.08  +1.68% [+0.26, +3.40]           0.56
  10 CURV     amc          67 short   12  opus5: 82S* opus55: 50S  sonnet55: 67S  fable51: 69S   1  -0.90  +1.33% [+0.11, +2.96]           0.56
  11 DOCU     amc          66 short   14  opus5: 85S* opus55: 44S  sonnet55: 67S  fable51: 69S   1  -0.90  +1.29% [+0.09, +2.90]           0.56
  12 IOT      amc          66 long     2  opus5: 66L  opus55: 62L  sonnet55: 67L  fable51: 68L   0  +0.87  +1.25% [+0.07, +2.86]           0.56
  13 PATH     amc          54 long    25  opus5: 54L  opus55: 83L* sonnet55: 15L  fable51: 62L   1  +0.78  +0.35% [-0.32, +1.75]           0.56
  14 COO      amc          52 short   27  opus5: 80S* opus55: 59S  sonnet55:  8S  fable51: 62S   1  -0.78  +0.33% [-0.35, +1.66]           0.56
  15 TTAN     amc          51 long     7  opus5: 54L  opus55: 60L  sonnet55: 41L  fable51: 50L   0  +0.70  +0.31% [-0.39, +1.55]           0.56
  16 PD       amc          47 short   19  opus5: 66S  opus55: 52S  sonnet55: 15S  fable51: 56S   0  -0.71  +0.29% [-0.46, +1.25]           0.56
  17 KNOP     bmo          36 long    13  opus5: 22L  opus55: 26L  sonnet55: 56L  fable51: 39L   0  +0.45  +0.29% [-0.54, +0.88]           0.56
  18 WLTH     amc          30 long    23  opus5: 30L  opus55:  7L  sonnet55: 67L  fable51: 16L   0  +0.34  +0.29% [-0.56, +0.85]           0.56
  19 GWRE     amc          25 short   32  opus5: 63S  opus55: 26L  sonnet55: 26S  fable51: 36S   0  -0.41  +0.29% [-0.57, +0.84]           0.56
  20 IDT      amc           6 long    19  opus5: 27S  opus55: 18L  sonnet55: 15L  fable51: 16L   0  +0.24  +0.29% [-0.72, +0.79]           0.56
```

`expected_return_pct` is stage E-P's calibration curve, fitted on 148 E-P panel names. It was not fitted on v3b. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50. It translates the percentile into a return; it is not a separate forecast, and its out-of-sample record is weak (correlation +0.12).

## Selected names

- **ZUMZ short (97, 4 of 4).** The searcher's main finding: Tilly's, the closest peer, reported on 12-02 with November-to-date comps flat and store comps -3.0%, and fell about 33%; ZUMZ fell only 5.7% in sympathy. Zumiez gives its own November comp tonight. Footwear traffic was weak on Black Friday (a proxy), and a cut to the next guide is likely. The judges' modal guide forecast is "cut", and their mean p_clears_real_bar is 33. The case against: expectations are already low (-16% over 20 days, 2% above the 52-week low), short interest is about 10%, and Q3 itself should land inside the guide.
- **CMCM short (92, 4 of 4).** A +25% two-session spike on no news and about 6x volume into a print, on a thin ADS (about $35k a day). The last four prints all closed down, and the year-on-year comparison is hard. There is no consensus, so the bar is the company's own return to sequential growth. The case against: the cloud and AI revenue target looks easy to beat, and Google Cloud, a counterparty, grew 103%. The tape is too thin for a reliable move.
- **S short (88, 3 of 4; Sonnet 5.5 at 72).** The stock is at its 52-week high and above the mean target, it has fallen on 5 of its last 7 prints including a beat-and-raise, and the street's Q4 sits exactly on the implied guide. The case against: same-quarter peers were strong (CrowdStrike posted record net new ARR), and options price upside skew of -14 vol points.
- **SWBI long (86, 4 of 4).** The Savage Arms acquisition closed 10-21, inside the quarter, and street figures appear not to include it, which makes a mechanical revenue beat and a higher FY guide likely. Black Friday checks were +28.7% and October adjusted NICS +7.9%, both after the company last spoke. The case against: the stock is +10.5% in 5 days and 2.7% off its high, put skew is +6.5, and deal costs hit GAAP EPS.
- **JFIN short (82, 3 of 4; Opus 5 at 62).** Peers that reported after JFIN last spoke show a funding squeeze: FinVolution's mainland volume fell 61% quarter on quarter and its delinquency rose, and Qfin guided Q4 volume down about 20%. The searcher rebuilt the reaction history from confirmed prints: 3 of 4 fell, both large falls on a lower volume guide. There is no bar (no consensus, no guide), so every finding is capped. The case against: market cap is below unrestricted cash, and the stock is down 42% since the last print.
- **LX short (80, 2 of 4 in their own top 20%).** The Q3 loss is pre-warned, so it is mostly priced. Qfin's third guide cut in a row points down, and FinVolution says funding recovered. The stock is +27.6% in 5 sessions on a sector relief rally, and short interest is 9 days to cover. There is no sourced consensus. This name sits exactly on the cut and is the weakest selection.

## Where the panel and the searcher disagree most

- S: the searcher's sum is -2.2 (p93) and the panel is short 88, so they agree in direction. CMCM and JFIN also agree. The searcher's +1.5 on PD and +1.4 on KNOP meet a panel at short 47 and long 36.
- CHPT: the searcher has +1.60 and +2.00 scaled, and the panel is long 75 but not selected (Sonnet 5.5 at 56, Opus 5.5 at 65).
- PATH: the panel is split (Opus 5.5 long 83, Sonnet 5.5 long 15), sd 25, the widest on the day with COO (27) and GWRE (32).

## Comparison with stage E-P (same day, `edge-panel/edge-scores-panel.json`)


Names both panels ranked: 18; only v3b: ['CMCM', 'LX']; only E-P: ['ULTA', 'VEEV']
Selected v3b: ['CMCM', 'JFIN', 'LX', 'S', 'SWBI', 'ZUMZ']; selected E-P: ['CHPT', 'S', 'SWBI', 'TTAN', 'ZUMZ']; overlap: ['S', 'SWBI', 'ZUMZ'] (3 of 8)
Spearman rho of panel_pct_signed on the 18 common names: +0.893
Where they disagree on side or selection:
- JFIN: v3b -1 82 (selected) vs E-P -1 64
- CHPT: v3b 1 75 vs E-P 1 88 (selected)
- PATH: v3b 1 54 vs E-P -1 4
- TTAN: v3b 1 51 vs E-P 1 86 (selected)
- PD: v3b -1 47 vs E-P 1 51
- IDT: v3b 1 6 vs E-P -1 24

Read the difference, not the agreement. The ranking is close (ρ +0.89 on 18 names). The selections differ on JFIN, which v3b selects at 82 against E-P's 64, and on CHPT and TTAN, which E-P selects at 88 and 86 and v3b leaves at 75 and 51. Of the two names only v3b hunted, CMCM and LX, both were selected: E-P shed them and v3b shed VEEV and ULTA, because the two sweeps gave different priorities. On TTAN, the v3b judges weighed the next-guide risk (the street Q4 sits above the implied guide, and the Max revenue headwind grows) against counterparty data (Watsco and Lennox). Which set paid is a question for `v3b_compare.py` once 20 run days exist, never for this one.

## Not ranked

- VEEV, ULTA: shed at the 20-name cap (lowest `hunt_priority`). Both are confirmed reporters.

## Searcher (key `impact_sum`)

3 of 20 clear the 2.8 floor: SWBI +2.90, JFIN -2.80, CMCM -3.10. The full table is in the closing reply and comes from `score_report.py`. V2 grounded was written before the first print. The context labels (retail, search, volatility) decide nothing.

## What the numbers are not

`expected_return_pct` is what E-P names at that percentile have earned, not a v3b forecast. `p_up` is recorded and decides nothing. This stage places no orders, and nothing trades on this note.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone. 
