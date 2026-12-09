# Edge hunt — stage E-P v3b — 2026-12-09 amc + 2026-12-10 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models (`panel-judge-v3b-opus5` claude-opus-5, `-opus55` claude-opus-5-5, `-sonnet55` claude-sonnet-5-5, `-fable51` claude-fable-5-1), each covering all 20 packs. One day is an anecdote: v3b is judged only by `v3b_compare.py`, pooled, against the pre-registration (first read at 20 run days).

Window: 27 names (14 amc today, 13 bmo tomorrow); the sweep confirmed 27 of 27 (MEI's session unsettled; its reaction lands in the Dec 10 session either way). 20 hunted at the cap, shed by `hunt_priority`: LITB, LIVE, COE, IMPP, KEQU, CULP, LEE (ADBE, AVGO and CIEN kept for their live option chains). All 20 searchers were the named `unpriced-searcher-v3b` agent, all 20 hunts `search_complete: true`, and **all 20 carry the v3b fields** (`expectations`, `next_guide`, an `evidence_type` on every item). AVGO and CIEN were re-sealed after the first seal's price fetch failed, before any searcher launched.

## The panel (own history, `panel-history-v3b.json`)

Selection is stage E-P's rule: `panel_pct` >= 80 with all four judges present. `panel_pct` is 0-100, side in its own column. 'E-P-scale pct' reads the same v3b sizes against stage E-P's judges' live range (`edge-scores-panel-epscale.json`). The forecast columns are the judges' mean `p_clears_real_bar` and their most common `guide_direction`. **E[ret] is stage E-P's calibration curve, not one fitted on v3b**: what names at that percentile earned on the panel's side, gross, scorebord window, flat at about +0.3% below a percentile of 50; out of sample it correlates only +0.12 with the realised return. It translates the percentile and is not a separate forecast.

| rank | ticker | sel | panel_pct | side | sd | E-P-scale pct | mean p_clears_real_bar | modal guide | E[ret] (80% band) | p_right |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SKIL | yes | 95 | short | 6 | 95 short | 40 | cut | +4.74% [+2.76, +6.50] | 0.72 |
| 2 | FEIM | yes | 95 | long | 4 | 95 long | 58 | maintain | +4.69% [+2.70, +6.46] | 0.71 |
| 3 | VRA | yes | 94 | long | 4 | 95 long | 58 | raise | +4.63% [+2.63, +6.42] | 0.71 |
| 4 | ASYS | yes | 86 | long | 11 | 87 long | 54 | raise | +3.48% [+1.37, +5.48] | 0.65 |
| 5 | CIEN | yes | 82 | long | 3 | 83 long | 54 | raise | +2.83% [+0.81, +4.79] | 0.61 |
| 6 | MTN |  | 67 | long | 8 | 65 long | 58 | maintain | +1.34% [+0.12, +2.98] | 0.56 |
| 7 | RENT |  | 62 | long | 25 | 63 long | 53 | maintain | +1.00% [-0.04, +2.53] | 0.56 |
| 8 | LOVE |  | 62 | long | 21 | 61 long | 54 | maintain | +0.97% [-0.05, +2.49] | 0.56 |
| 9 | JACK |  | 54 | short | 21 | 53 short | 44 | initiate | +0.36% [-0.31, +1.80] | 0.56 |
| 10 | MEI |  | 40 | short | 14 | 41 short | 43 | maintain | +0.29% [-0.51, +0.93] | 0.56 |
| 11 | DLTH |  | 22 | short | 71 | 22 short | 48 | maintain | +0.29% [-0.59, +0.83] | 0.56 |
| 12 | SPWH |  | 18 | long | 51 | 17 long | 48 | maintain | +0.29% [-0.61, +0.82] | 0.56 |
| 13 | OXM |  | 16 | short | 43 | 13 short | 46 | cut | +0.29% [-0.64, +0.81] | 0.56 |
| 14 | HOFT |  | 15 | short | 11 | 14 short | 47 | no_guide | +0.29% [-0.65, +0.81] | 0.56 |
| 15 | BIRK |  | 13 | short | 23 | 14 short | 48 | initiate | +0.29% [-0.67, +0.81] | 0.56 |
| 16 | ADBE |  | 12 | short | 40 | 14 short | 50 | initiate | +0.29% [-0.67, +0.81] | 0.56 |
| 17 | DAKT |  | 12 | short | 54 | 13 short | 46 | maintain | +0.29% [-0.67, +0.80] | 0.56 |
| 18 | DLHC |  | 10 | short | 20 | 8 short | 47 | unknown | +0.29% [-0.69, +0.80] | 0.56 |
| 19 | UEC |  | 8 | long | 21 | 9 long | 49 | no_guide | +0.29% [-0.71, +0.79] | 0.56 |
| 20 | AVGO |  | 0 | short | 25 | 2 long | 47 | maintain | +0.29% [-0.76, +0.78] | 0.56 |

Per-judge percentiles (own range, L/S, `*` = in its own top 20%), as `panel_score.py` printed them:

```
members opus5, opus55, sonnet55, fable51; selection panel_pct >= 80, all 4 members present; 80 sizes added to the history
own top 20% starts at: opus5 |2.04|, opus55 |1.68|, sonnet55 |1.44|, fable51 |2.00|  (live sizes before 2026-12-09, opus5 n=200 live, opus55 n=200 live, sonnet55 n=200 live, fable51 n=200 live)
rank ticker   session sel pct side    sd  members (own percentile, L/S)                 k  score  E[return] at this pct (80% band)  P(right)
   1 SKIL     amc     yes  95 short    6  opus5: 86S* opus55: 98S* sonnet55: 99S* fable51: 98S*  4  -2.34  +4.74% [+2.76, +6.50]           0.72
   2 FEIM     amc     yes  95 long     4  opus5: 94L* opus55: 98L* sonnet55: 98L* fable51: 88L*  4  +2.12  +4.69% [+2.70, +6.46]           0.71
   3 VRA      bmo     yes  94 long     4  opus5: 96L* opus55: 98L* sonnet55: 94L* fable51: 88L*  4  +1.99  +4.63% [+2.63, +6.42]           0.71
   4 ASYS     amc     yes  86 long    11  opus5: 96L* opus55: 84L* sonnet55: 94L* fable51: 69L   3  +1.76  +3.48% [+1.37, +5.48]           0.65
   5 CIEN     bmo     yes  82 long     3  opus5: 80L* opus55: 82L* sonnet55: 86L* fable51: 78L   3  +1.29  +2.83% [+0.81, +4.79]           0.61
   6 MTN      amc          67 long     8  opus5: 75L  opus55: 64L  sonnet55: 74L  fable51: 55L   0  +0.97  +1.34% [+0.12, +2.98]           0.56
   7 RENT     bmo          62 long    25  opus5: 90L* opus55: 84L* sonnet55: 45L  fable51: 31L   2  +1.00  +1.00% [-0.04, +2.53]           0.56
   8 LOVE     bmo          62 long    21  opus5: 82L* opus55: 30L  sonnet55: 80L  fable51: 58L   1  +1.00  +0.97% [-0.05, +2.49]           0.56
   9 JACK     amc          54 short   21  opus5: 20S  opus55: 58S  sonnet55: 62S  fable51: 78S   0  -0.80  +0.36% [-0.31, +1.80]           0.56
  10 MEI      amc          40 short   14  opus5: 38S  opus55: 28S  sonnet55: 32S  fable51: 63S   0  -0.53  +0.29% [-0.51, +0.93]           0.56
  11 DLTH     bmo          22 short   71  opus5: 32S  opus55: 77S  sonnet55: 97L* fable51: 74S   0  -0.83  +0.29% [-0.59, +0.83]           0.56
  12 SPWH     amc          18 long    51  opus5: 66S  opus55: 58L  sonnet55: 62L  fable51: 20L   0  +0.55  +0.29% [-0.61, +0.82]           0.56
  13 OXM      amc          16 short   43  opus5: 38L  opus55: 13L  sonnet55: 68S  fable51: 50S   0  -0.21  +0.29% [-0.64, +0.81]           0.56
  14 HOFT     bmo          15 short   11  opus5:  3S  opus55:  7S  sonnet55: 32S  fable51: 20S   0  -0.22  +0.29% [-0.65, +0.81]           0.56
  15 BIRK     bmo          13 short   23  opus5: 26S  opus55: 30S  sonnet55: 22S  fable51: 26L   0  -0.39  +0.29% [-0.67, +0.81]           0.56
  16 ADBE     amc          12 short   40  opus5: 26L  opus55: 30S  sonnet55: 22L  fable51: 70S   0  -0.05  +0.29% [-0.67, +0.81]           0.56
  17 DAKT     amc          12 short   54  opus5: 54S  opus55:  9L  sonnet55: 68L  fable51: 70S   0  -0.31  +0.29% [-0.67, +0.80]           0.56
  18 DLHC     amc          10 short   20  opus5: 40S  opus55: 14L  sonnet55:  0-  fable51: 14S   0  -0.11  +0.29% [-0.69, +0.80]           0.56
  19 UEC      bmo           8 long    21  opus5: 10S  opus55:  4L  sonnet55: 42L  fable51:  6S   0  +0.01  +0.29% [-0.71, +0.79]           0.56
  20 AVGO     amc           0 short   25  opus5: 32S  opus55: 28L  sonnet55: 20L  fable51: 16S   0  +0.04  +0.29% [-0.76, +0.78]           0.56
E[return]: what a name at this panel_pct has earned on the panel's side (one number per percentile, scorebord window, gross); curve fitted 2026-10-14T08:30:16+00:00 on 148 resolved panel names.
```

## The selected names

**SKIL**, short, 95. Evidence the judges cite: a ~$14M equity stub under $578.6M of term loans maturing 2028-07-16, a fund N-PORT marking the loan at 47.5 cents (2026-09-30), lender talks 'very soon' since the Sep 9 call with no 8-K since, a Moody's Caa2 downgrade, and 6 of 7 prints down. Strongest case against: a 4.7M-share float that is -49.8% in 20 days and 8% short can squeeze hard on a 'talks ongoing, guide held' release; turnover is about $75k a day (thin), so the headline return is an upper bound.

Judges' notes:
  - opus5: Item 0 is the best-sourced thing on the day and no equity-side source carries it: a fund's N-PORT marks the first-lien term loan at 47.5 cents at 2026-09-30 on $578.6M of principal beneath a ~$14M equity, and the 2020 precedent left first-lien holders 96%; item 2 adds a likely revenue trim into a street figure still above the company's own guide. Item 4 keeps the size moderate because a 4.7M float with 5.8 days to cover squeezes hard on 'nothing yet'.
  - opus55: First-lien loan marked at 47.5c (i0) and an open lender process whose status this release must describe (i1), plus a likely revenue-guide trim, on a name that sold 6 of 7 prints; the squeeze path (i4) keeps it from larger.
  - sonnet55: Term loan marked 47.5 cents and the first scheduled disclosure of the lender process, plus a likely further revenue-guide trim; a no-transaction print on a 4.7M float is the squeeze case.
  - fable51: A creditor's N-PORT marks the first-lien term loan at 47.5 cents while the equity still trades as a $14M option, the revenue guide is likelier cut than held, Q3 consumes cash, and 6 of 7 prints fell; a 'no transaction yet' release on a 4.7M float is the squeeze path that keeps p_up at 40.

**FEIM**, long, 95. Evidence: the Q1 10-Q's ~67% 12-month conversion of a $129M funded backlog (~$21.6M a quarter) against an $18.4-18.8M street revenue bar read from snippets, a mid-quarter reaffirmation of the FY29 targets (2026-10-21), and a 32% fall since the last print. Strongest case against: management's own 'lumpy quarters' warning and a Q1 gross margin partly from maturing-program efficiencies; the bar itself is snippet-only and EPS bars disagree ($0.20 vs $0.27).

Judges' notes:
  - opus5: Item 0 is a company-level number in a primary document on a two-analyst name: 67% of $129M funded backlog converting within 12 months is ~$21.6M a quarter against a bar of $18.4-18.8M that was cut 9% after a record quarter; item 4 is a reaffirmation of the FY29 targets made ten days before the quarter closed, which is the best kind of mid-quarter statement.
  - opus55: 10-Q backlog conversion (~$21.6M/quarter on over-time recognition) against an $18.4-18.8M street bar (i0), FY29 targets reaffirmed ten days before quarter end (i4) and a full give-back of the last pop; margin reversion is the main risk.
  - sonnet55: Funded backlog converts to about $21.6M a quarter against a revenue street of $18.4-18.8M that was cut 9%, with the FY29 targets reaffirmed on Oct 21; stock has given back the whole Q1 pop; margin reversion is the risk.
  - fable51: The 10-Q's 67% twelve-month backlog conversion (~$21.6M a quarter) sits 13-15% above a two-analyst $18.4-18.8M bar, with the FY29 targets reaffirmed ten days before quarter end and the whole Q1 pop given back; lumpy margins are the risk.

**VRA**, long, 94. Evidence: segment arithmetic (last year's Q3 base at Q2 trends) giving ~$61.3M against a one-analyst $57.1M bar, a FY operating-loss guide already beaten by H1, an easy gross-margin compare lapping a $5.9M write-down, and +35.7/+8.8/+34.5% on the last three beats. Strongest case against: H1 included $7.7M of tariff refunds the 10-Q says will not recur, the revenue bar is disputed ($57.1M vs $60.7M at Benzinga), and the -36% 20-day fall has no found cause.

Judges' notes:
  - opus5: Item 0 rolls Q2's segment trends onto last year's base for ~$61.3M against a stale single-analyst $57.1M that models -8.3% after two quarters of growth, item 4 shows that analyst has been low by 0.08, 0.24 and 0.19 on three prints that paid +35.7%, +8.8% and +34.5%, and item 1 is a gross-margin compare lapping a $5.9M write-down; item 3 (the whole Oct-Nov rally given back with no identified cause) is the one thing that could be informed selling and carries the largest single negative.
  - opus55: Q2 segment trends give ~$61M revenue against a single-analyst $57M bar that has been low three prints running (i0, i4), an easy margin compare after last year's write-down (i1) and a loose operating guide (i2), after the whole rally was given back.
  - sonnet55: Single-analyst bar below the segment-trend run-rate, an operating-loss guide with H2 room and insider buying, after the whole Oct-Nov rally was given back; unexplained selling is the caveat.
  - fable51: The single analyst models Q3 revenue -8% while Q2 segment trends give ~$61M, the margin compare is against a write-down quarter, the operating guide is loose, the CEO said the quarter opened with strength and insiders bought at $5; the unexplained 36% slide is the one thing that argues the other way.

**ASYS**, long, 86 (3 of 4 in their own top 20%; Fable at 69). Evidence: counterparty prints on the same quarter (Amkor record computing sales, BESI orders +96%, K&S revenue +131%), a single stale FQ1 street estimate ($20.96M) below the backlog-implied run-rate, June backlog $28.7M with thermal book-to-bill 1.37, and a stock 52% off its high. Strongest case against: the name sold its last beat-and-raise (-8.2%), the put skew is +29.5 vol points (thin chain), and the EPS bar is disputed.

Judges' notes:
  - opus5: Rests on item 1, counterparty prints on the same quarter (Amkor record computing, BESI orders +96%, K&S revenue +131% with a flat FQ1 guide against a seasonal decline), with item 2 the clean next-guide case: the only published FQ1 estimate is $20.96M against a $23-24M run-rate on a 1-2 analyst name sold down 52% from its high.
  - opus55: Linked packaging counterparties (BESI, K&S, Amkor) and backlog conversion against a lone stale $20.96M FQ1 street (i1, i2), tempered by a name that sells good prints and a downside skew on a thin chain.
  - sonnet55: One-analyst FQ1 street of $20.96M against backlog conversion and strong OSAT/packaging counterparties, plus CEO/CFO insider buys; heavy put skew is on a thin chain.
  - fable51: Advanced-packaging counterparties (Amkor, BESI, K&S) and backlog conversion against a one-analyst FQ1 bar of $21M, tempered by a name that sold its last beat and a thin put-bid chain.

**CIEN**, long, 82 (3 of 4 in their own top 20%; Fable at 78). Evidence: Ciena's own post-Q3 statements (first-month Q4 orders near all of Q3, backlog to exceed $10B, 30% FY27 growth 'a floor' at the Sep 16 forum), raised outlooks from Marvell, Coherent, Lumentum, Cisco and Nokia since, and a washed-out setup (-57.7% from the high, below the lowest target). Strongest case against: all three 2026 beat-and-raise prints fell 10-14%, the street's FY27 $8.43B already sits at the top of the preliminary guide, the Q4 gross-margin guide steps down, and skew pays +14.2 vol points for downside. The searcher's own key on this name is only +0.30.

Judges' notes:
  - opus5: Item 4 is a mid-quarter company statement with numbers in it (first-month Q4 orders near all of Q3, backlog to exceed $10B, FY27 supply secured for 30%+) and item 6 is the counterparty evidence that the supply cap is easing early; the three sold beat-and-raises in item 1 all came at ~120x, and the stock now trades below every published target at ~25x FY27.
  - opus55: Spot below the lowest target (i0) plus mid-quarter order statements and supplier capacity easing (i4, i6) favour an FY27 guide above the 30% floor; three sold beat-and-raises (i1) and the GM line keep it moderate.
  - sonnet55: Price 57% off high and below every target, FY27 supply easing per Coherent/Lumentum/Cisco and management's 30% floor; offset by three straight sold beat-and-raise prints.
  - fable51: Spot below the lowest target with mid-quarter backlog statements (first-month Q4 orders near all of Q3) and supplier capacity arriving early, against three straight sold beats and a +14 put skew.

## Where the panel and the searcher disagree most

- CIEN: searcher `impact_sum` +0.30 (below its own floor), panel 82 long and selected. The judges weighted the counterparty outlooks over the beat-selling history.
- OXM: searcher +2.30, panel 16 short. Judges split on sign (Opus 5 and 5.5 long, Sonnet and Fable short) over a likely third guide cut against a 34%-of-float short.
- DLTH: searcher +1.70, panel 22 short with the widest spread of the day (sd 71): Sonnet 97 long, the other three short.
- RENT: searcher −0.20, panel 62 long (Opus 5 and 5.5 in their own top 20% long, Sonnet and Fable mild).
- SKIL: searcher −10.30, the largest key of the day; the panel agrees on side and selects it at 95.

## Comparison with stage E-P (same day, its own sweep and searchers)

Stage E-P's `edge-scores-panel.json` (generated 18:45 UTC) existed when this note was written. The two stages ran independent sweeps, so the hunted sets differ.

Names both ranked: 17 of v3b's 20 and E-P's 20 (SKIL, FEIM, VRA, ASYS, CIEN, MTN, RENT, LOVE, JACK, DLTH, SPWH, OXM, HOFT, BIRK, DAKT, DLHC, UEC). v3b only: MEI, ADBE, AVGO. E-P only: LEE, KEQU, CULP.
Selected: v3b ['ASYS', 'CIEN', 'FEIM', 'SKIL', 'VRA']; E-P ['DLTH', 'FEIM', 'HOFT', 'OXM', 'SKIL', 'VRA']; overlap ['FEIM', 'SKIL', 'VRA'] (3).
Spearman rho between the two panel_pct_signed columns on the 17 common names: +0.603.

Disagreements (side or selection), one line each:
- ASYS: v3b 86 long selected; E-P 52 long
- CIEN: v3b 82 long selected; E-P 5 long
- LOVE: v3b 62 long; E-P 30 short
- DLTH: v3b 22 short; E-P 98 short selected
- OXM: v3b 16 short; E-P 81 short selected
- HOFT: v3b 15 short; E-P 81 long selected
- BIRK: v3b 13 short; E-P 61 long
- DAKT: v3b 12 short; E-P 56 long
- UEC: v3b 8 long; E-P 2 short

Stage E's `edge-scores.json` does not exist for today (stage E's Routine is stopped), so there is no stage E line.

## The searcher's own key

`impact_sum` clears the 2.8 floor on 4 names (VRA +6.50, FEIM +4.70, ASYS +2.80 long; SKIL −10.30 short). The sign balance is 13 positive, 1 zero (DAKT) and 6 negative. Below the floor the sign has been a coin flip; the key ranks and does not size, and it double-counts facts filed twice. Nothing checked the findings for factual error (no adversary, one searcher per name), and the key's reproducibility is no better than its own size (median paired gap 2.40, 4 of 12 pairs with opposite signs when the double hunt last ran). 14 of the 20 hunted names had a usable option chain; the rest use a historical median for the expected move. V2 is written (`edge-scores-grounded.json`) and is not a decision input. The score_report table is in the run's closing reply and reproducible with `scripts/score_report.py --run research/2026/12/2026-12-09/edge-panel-v3b`.

## Context: retail, search and volatility (not used for selection)

- SKIL: retail tilt 78 (>=50); search sparse; 20d vol 114% (>=58)
- FEIM: retail tilt 65 (>=50); search sparse; 20d vol 71% (>=58)
- VRA: retail tilt 81 (>=50); search spike 1.38x; 20d vol 97% (>=58)
- ASYS: retail tilt 74 (>=50); search sparse; 20d vol 91% (>=58)
- CIEN: retail tilt 50 (>=50); search spike 0.96x; 20d vol 97% (>=58)
- MTN: retail tilt 43 (<50); search spike 1.27x; 20d vol 30% (<58)
- RENT: retail tilt 74 (>=50); search spike 0.98x; 20d vol 84% (>=58)
- LOVE: retail tilt 66 (>=50); search sparse; 20d vol 42% (<58)
- JACK: retail tilt 77 (>=50); search spike 0.82x; 20d vol 63% (>=58)
- MEI: retail tilt 75 (>=50); search failed; 20d vol 97% (>=58)
- DLTH: retail tilt 59 (>=50); search spike 1.07x; 20d vol 48% (<58)
- SPWH: retail tilt 81 (>=50); search spike 0.86x; 20d vol 82% (>=58)
- OXM: retail tilt 72 (>=50); search sparse; 20d vol 52% (<58)
- HOFT: retail tilt 52 (>=50); search sparse; 20d vol 36% (<58)
- BIRK: retail tilt 47 (<50); search spike 1.29x; 20d vol 39% (<58)
- ADBE: retail tilt 32 (<50); search spike 1.12x; 20d vol 38% (<58)
- DAKT: retail tilt 60 (>=50); search spike 1.17x; 20d vol 46% (<58)
- DLHC: retail tilt 71 (>=50); search spike 0.88x; 20d vol 74% (>=58)
- UEC: retail tilt 72 (>=50); search spike 1.03x; 20d vol 70% (>=58)
- AVGO: retail tilt 34 (<50); search spike 1.18x; 20d vol 72% (>=58)

These labels are context only: nothing ranks, selects or sizes on them.

## What the numbers are not

Stage E-P v3b places no orders, and `alpaca_trade.py` refuses this directory. `expected_return_pct` is stage E-P's curve applied to v3b percentiles, not a forecast to size on. The judges' `p_up` and three-part forecasts are recorded and decide nothing. One day is an anecdote.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
