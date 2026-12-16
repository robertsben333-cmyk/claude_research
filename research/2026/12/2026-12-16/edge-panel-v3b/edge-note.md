# Stage E-P v3b — 2026-12-16 amc + 2026-12-17 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.**
**All four judges ran**, each its pinned agent with no fallback: `panel-judge-v3b-opus5` (claude-opus-5), `-opus55` (claude-opus-5-5), `-sonnet55` (claude-sonnet-5-5), `-fable51` (claude-fable-5-1). Searcher `unpriced-searcher-v3b` (claude-opus-5-5), registered agent, no fallback.
**One day is an anecdote.** Twelve names establish nothing; v3b is judged only by `v3b_compare.py`, pooled, from 20 run days (decision at 30).

## The day

12 names in the window (LEN.B folded into LEN): LEN and MLKN amc 2026-12-16; ACN, CTAS, GIS, FDS, KMX, FCEL, YB, IA, ARQQ, OCC bmo 2026-12-17. The sweep confirmed 12 of 12, 0 phantoms; ARQQ's release hour is not company-stated (bmo likely, last year's FY release 08:00 ET). 12 searchers, all `search_complete: true`, none shed, none retried. **All 12 hunts carry the v3b fields** (`expectations`, `next_guide`, an `evidence_type` on every finding); none is `v3b fields missing`. The searcher's `impact_sum`: 12 rankable, **0 clear the 2.8 floor** (range +1.00 FDS to −1.80 LEN).

## The panel (own history, `panel-history-v3b.json`)

Percentiles 0-100 with side apart; `*` = in that judge's own top 20%. `E-P scale` is the same judges read against stage E-P's judges' live range (`edge-scores-panel-epscale.json`). `p_clear` is the judges' mean p_clears_real_bar, `guide` the most common guide_direction.

| # | ticker | session | selected | panel_pct | side | sd | E-P scale | opus5 | opus55 | sonnet55 | fable51 | k | searcher impact_sum | p_clear | guide | E[return] (80% band) | P(right) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FCEL | bmo | **yes** | 84 | short | 6 | 87 short | 85S* | 86S* | 74S | 92S* | 3 | +0.70 | 34 | maintain | +3.22% [+1.14, +5.22] | 0.64 |
| 2 | MLKN | amc | | 73 | long | 5 | 75 long | 66L | 79L | 74L | 71L | 0 | −0.50 | 59 | maintain | +1.81% [+0.30, +3.57] | 0.56 |
| 3 | ACN | bmo | | 52 | long | 9 | 54 long | 40L | 64L | 56L | 46L | 0 | −0.40 | 55 | maintain | +0.32% | 0.56 |
| 4 | FDS | bmo | | 39 | long | 18 | 39 long | 55L | 58L | 13L | 29L | 0 | +1.00 | 52 | maintain | +0.29% | 0.56 |
| 5 | CTAS | bmo | | 30 | short | 8 | 32 short | 40S | 29S | 18S | 30S | 0 | −1.00 | 41 | raise | +0.29% | 0.56 |
| 6 | GIS | bmo | | 28 | long | 8 | 29 long | 15L | 32L | 36L | 30L | 0 | +0.20 | 57 | maintain | +0.29% | 0.56 |
| 7 | LEN | amc | | 22 | short | 16 | 20 short | 20S | 10S | 48S | 9S | 0 | −1.80 | 45 | cut | +0.29% | 0.56 |
| 8 | ARQQ | bmo | | 20 | short | 15 | 19 short | 15S | 40S | 26S | 0 | 0 | +0.70 | 40 | initiate | +0.29% | 0.56 |
| 9 | KMX | bmo | | 17 | long | 13 | 14 long | 3L | 37L | 8L | 20L | 0 | +0.80 | 49 | maintain | +0.29% | 0.56 |
| 10 | YB | bmo | | 16 | long | 17 | 15 long | 15L | 4L | 44L | 0 | 0 | −0.90 | 51 | no_guide | +0.29% | 0.56 |
| 11 | IA | bmo | | 14 | long | 37 | 14 long | 62L | 13S | 36L | 29S | 0 | +0.60 | 52 | unknown | +0.29% | 0.56 |
| 12 | OCC | bmo | | 7 | short | 12 | 5 short | 3S | 7S | 8L | 26S | 0 | −0.60 | 46 | no_guide | +0.29% | 0.56 |

Selection is stage E-P's rule (panel_pct >= 80, all four judges). **The expected return is stage E-P's calibration curve, not one fitted on v3b**: what E-P names at that percentile have earned, gross, scorebord window, flat at about +0.3% below 50, with a weak out-of-sample record (+0.12 correlation over 148 names). It is a translation of the percentile, not a forecast to size on. Weights are research; nothing trades them. `p_up` decides nothing. Both scorings agree on the one selection.

## Selected: FCEL short (panel_pct 84; 87 on E-P's scale)

All four judges size it negative (Opus 5 −2.6, Opus 5.5 −2.08, Sonnet 5.5 −1.4, Fable 5.1 −2.8) on one decomposition from the searcher's own pack: Q3 product revenue was the last Korea GGE modules, now complete, so the ~$48M consensus revenue bar (Earnings Whispers $48.0M, Benzinga $48.3M) needs roughly $30M of first-of-kind Fit Energy Phase 0 shipments from a plant running ~37 MW annualised, after three straight revenue misses and with no conversion of awarded capacity since 2 Sep. Judges' mean p_clears_real_bar is 34. **The case against** is large and is exactly what the searcher netted it to +0.70 on: short interest 23.66M shares (~29.6% of shares outstanding, 4.7 days, 2026-11-30 settlement), skew of −4.5 (upside paid), a market cap below unrestricted cash, and a stock that has already handed back a sector-driven week (−13% over five days). A beat or a capacity-conversion headline into a ~30% short is the squeeze the judges shrank for but did not size away. Thin coverage: the revenue split by project is the searcher's arithmetic on the company's exhibit, not a company statement. Retail tilt high, 20-day vol 139% annualised (context only).

## Where the panel and the searcher disagree most

- **FCEL**: searcher +0.70 (positioning sized up), panel short 84 (bar decomposition sized up). The largest disagreement of the day, and the only selected name.
- **MLKN**: searcher −0.50, panel long 73. The judges weighted the HNI/Steelcase counterparty read (contract orders +6% into November) and the 14% fall with no company news; the searcher netted them against RH and the next guide. Its own expected_move (+0.46) already had the opposite sign to its sum.
- **ACN**: searcher −0.40, panel long 52: the CEO's $3.0M open-market buy and the sector-led drop over the FX risk to the guide.
- **IA**: judges split (Opus 5 62L and Sonnet 36L against Opus 5.5 13S and Fable 29S), sd 37, the day's widest.

## Comparison with stage E-P (same day, same 12 names)

Stage E-P's `edge-scores-panel.json` exists. Names both ranked: 12. **Selected sets overlap fully: FCEL short in both** (E-P 90, v3b 84). **Spearman ρ between the two `panel_pct_signed` columns: +0.256** over 12 names. Side disagreements:

- **MLKN**: v3b long 73, E-P short 8.
- **OCC**: v3b short 7, E-P long 56.
- **ARQQ**: v3b short 20, E-P long 56.
- **CTAS**: v3b short 30, E-P long 2.
- **IA**: v3b long 14, E-P short 6.

Same side, different strength: LEN short 22 (E-P 61), KMX long 17 (E-P 43), FDS long 39 (E-P 55), ACN long 52 (E-P 14). The two stages searched separately, so the panels differ in both evidence and prompt; only the pooled comparison can separate them.

## Unfinished searches

None.

## What the note must also say

- **Control**: −run_up_20d_pct per name: ACN +8.77, ARQQ −8.18, CTAS +1.66, FCEL +6.30, FDS +4.65, GIS +11.27, IA −2.57, KMX +1.41, LEN +16.07, MLKN +16.32, OCC +18.11, YB −12.37. The control would go long OCC, MLKN and LEN; the panel is short OCC and LEN and long MLKN, so it is not the control in disguise.
- **Sign balance** (searcher): 6 positive, 6 negative. Panel: 6 long, 6 short.
- **Nothing checked the findings**: no adversary, no second searcher. A factually wrong finding enters at full size.
- **The searcher's key is not reproducible to better than its own size** (median 2.40-point gap and opposite signs on 4 of 12 pairs when double hunts ran); today, against stage E-P's separate searcher on the same names, FCEL is +0.70 here and −1.20 there.
- **Option-measured baselines**: 7 of 12 names (ACN, CTAS, GIS, FDS, KMX, FCEL, LEN) have an implied move; YB, IA, ARQQ, OCC and MLKN use a historical median. OCC's and ARQQ's baseline reaction histories were flagged untrustworthy by the sweep and their searchers told not to use them.
- **Tradability** is not reported here: this stage makes no `alpaca_trade.py` call of any kind, including the read-only `assets`. Liquidity context: OCC, IA, YB, ARQQ are small and thin.
- **V2**: `edge-scores-grounded.json` written before the first print.

## Context: retail, search and volatility (not used for selection)

Retail ≥50: ARQQ, FCEL, IA, MLKN, OCC, YB. Search quiet (<1.0x): KMX, GIS, ACN, OCC, LEN (sparse for FDS, ARQQ, FCEL, IA, MLKN, YB). Vol ≥58: ARQQ (226), FCEL (139), OCC (115). Context only; nothing ranks, selects or trades on these.

---

This is a forecasting exercise over public information. It is not investment advice. Every company figure above comes from the hunt files in `hunts/`, each with its source URL.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
