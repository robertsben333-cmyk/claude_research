# Stage E-P — 2026-12-16 amc + 2026-12-17 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel.** Since 2026-10-19 it trades the Alpaca paper account, and since 2026-11-12 a live account too, buying the panel's book after this note (step 6b).
**All four judges ran**: Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5, Fable 5.1, each its pinned agent, with no fallback used.
**One day is an anecdote.** Twelve names cannot establish anything; only the pooled resolved days can.

## The panel

12 names in the window (LEN.B folded into LEN); the sweep confirmed 12 of 12, with no phantoms. 12 searchers, all `search_complete: true`, so none were shed or retried.

| # | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | P(right) | w_equal | w_tilt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FCEL | bmo 12-17 | **yes** | 90 | short | 7 | 96 S* | 78 S | 92 S* | 93 S* | 3 | -1.75 | -1.20 | +4.10% [+2.00, +6.05] | 0.69 | 1.0 | 1.0 |
| 2 | LEN | amc 12-16 | | 61 | short | 14 | 48 S | 51 S | 82 S* | 63 S | 1 | -0.82 | -1.20 | +0.88% [-0.10, +2.37] | 0.56 | 0 | 0 |
| 3 | ARQQ | bmo 12-17 | | 56 | long | 24 | 87 L* | 72 L | 37 L | 28 L | 1 | +0.76 | +1.10 | +0.49% [-0.24, +1.97] | 0.56 | 0 | 0 |
| 4 | OCC | bmo 12-17 | | 56 | long | 15 | 66 L | 38 L | 46 L | 76 L | 0 | +0.80 | +0.60 | +0.49% [-0.24, +1.97] | 0.56 | 0 | 0 |
| 5 | FDS | bmo 12-17 | | 55 | long | 14 | 70 L | 66 L | 46 L | 37 L | 0 | +0.74 | +1.30 | +0.38% [-0.29, +1.86] | 0.56 | 0 | 0 |
| 6 | KMX | bmo 12-17 | | 42 | long | 18 | 26 L | 60 L | 24 L | 60 L | 0 | +0.65 | +0.30 | +0.29% [-0.50, +1.01] | 0.56 | 0 | 0 |
| 7 | ACN | bmo 12-17 | | 14 | long | 21 | 21 S | 30 L | 19 L | 28 L | 0 | +0.34 | -0.30 | +0.29% [-0.66, +0.81] | 0.56 | 0 | 0 |
| 8 | YB | bmo 12-17 | | 11 | long | 9 | 13 L | 4 S | 18 L | 17 L | 0 | +0.28 | -0.70 | +0.29% [-0.68, +0.80] | 0.56 | 0 | 0 |
| 9 | MLKN | amc 12-16 | | 8 | short | 45 | 57 S | 18 L | 53 L | 46 S | 0 | -0.18 | -0.30 | +0.29% [-0.70, +0.79] | 0.56 | 0 | 0 |
| 10 | GIS | bmo 12-17 | | 7 | long | 4 | 7 L | 2 L | 7 L | 13 L | 0 | +0.19 | +0.00 | +0.29% [-0.71, +0.79] | 0.56 | 0 | 0 |
| 11 | IA | bmo 12-17 | | 6 | short | 42 | 38 S | 14 L | 53 L | 52 S | 0 | -0.16 | +0.50 | +0.29% [-0.72, +0.79] | 0.56 | 0 | 0 |
| 12 | CTAS | bmo 12-17 | | 2 | long | 2 | 1 L | 2 L | 6 L | 0 - | 0 | +0.07 | +0.00 | +0.29% [-0.75, +0.78] | 0.56 | 0 | 0 |

How to read the table:
- **Member columns:** each judge's percentile of its own live range, 0-100, plus its side. A `*` means the name is in that judge's own top 20%.
- **Selection:** a name is selected when the mean signed percentile (`panel_pct`) is 80 or more with all four judges present.
- **Expected return:** the translation of the percentile. Every name at the same `panel_pct` carries the same number. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50.
- **The book:** FCEL is the only name at 80 or above. No name sits at 70-79, so the one-name top-up has nothing to add, and the rest of the budget stays cash.

## The selected name

**FCEL, short, panel_pct 90, three of four judges in their own top 20%.**

The judges name one evidence item. The bar is Q4 FY26 revenue consensus of about $48M (Earnings Whispers via [finviz, 2026-12-11](https://finviz.com/news/432721/fuelcells-data-center-pivot-faces-first-delivery-test-as-stock-sits-near-lows)). Q3 revenue was $33.0M, so the bar needs roughly +$15M, mostly from Fit Energy's Phase 0. That customer's Pennsylvania site was still in engineering and permitting on 2026-10-06 ([POWER](https://www.powermag.com/fit-energy-will-use-gas-powered-fuel-cells-for-pennsylvania-data-center-project)).

Three things sit behind it:
- three straight revenue misses, each sold (-15.7%, -10.6%, -2.9%);
- a CFO terminated without cause effective 2026-10-06 ([8-K](https://www.sec.gov/Archives/edgar/data/886128/000110465926114207/tm2627140d2_8k.htm)), with a new CFO closing his first year-end;
- no confirmation of the 100 MW annualised production target for October.

The judges' sizes: Opus 5 -3.64, Fable -2.80, Sonnet -2.24, Opus 5.5 -1.56.

**The strongest case against** is positioning and the balance sheet:
- about 30% of shares are short (32.3% of float at the 2026-10-15 settlement, [Quiver](https://www.quiverquant.com/news/FuelCell+Energy+Stock+Short+Interest+Rises+to+32.33%25));
- the stock is down 62% since 2026-10-06 and 13% in the five days into the print;
- net cash is close to the market cap ($658M unrestricted cash);
- constructive prints have risen 22-24% before;
- the option skew is balanced (-0.71), so the market is not paying for the downside.

The EPS bar is disputed between sources (-$0.28 to -$0.39). Every judge shrank its size for the squeeze.

## Where the panel and the searcher disagree most

- **IA**: the searcher is +0.50 (scaled +2.04). The panel is short at 6, split 2 short / 2 long. Opus 5 and Fable weight the Aydin 20% gross-margin drag from the 8-K/A more than the beat habit.
- **ACN**: the searcher is -0.30; the panel is mildly long at 14 on the CEO's open-market buy and the de-risking.
- **YB**: the searcher is -0.70; the panel is mildly long at 11, with no sourceable bar.
- **MLKN**: the searcher is -0.30. The panel is the most split of the day (sd 45): Opus 5 and Fable short, Opus 5.5 and Sonnet long.

## Stage E comparison

Stage E's `edge-scores.json` does not exist for this date. Its Routine has been stopped since 2026-10-19, so there is no overlap and no Spearman ρ to report.

## The searcher's own ranking (comparison arm)

The searcher's `impact_sum`, highest to lowest:

> FDS +1.30, ARQQ +1.10, OCC +0.60, IA +0.50, KMX +0.30, CTAS 0.00, GIS 0.00, ACN -0.30, MLKN -0.30, YB -0.70, FCEL -1.20, LEN -1.20

- No name clears the 2.8 conviction floor. Below the floor the sign is a coin flip on the evidence so far.
- V2 (grounded) is calibrated for 12 of 12 names. ARQQ is +7.19 on its 226% realised volatility.
- Sign balance: 5 names lean up, 2 sit at zero, 5 lean down.
- Free control `-run_up_20d_pct` is in each baseline. Nothing checked the findings for factual errors: there is no adversary and no second searcher.
- The key is not reproducible to better than its own size: double hunts once gave a median gap of 2.4 points, and 4 of 12 pairs had opposite signs.

## What the numbers are not

- **`expected_return_pct`, and `expected_edge_pct` (-4.1 on FCEL):** this is what names at that percentile have earned. Its out-of-sample record is weak (+0.12 correlation over 148 names), and it is not a forecast to size on.
- **Weights:** research only.
- **`p_up`:** recorded and decides nothing.
- **Option chains:** 7 of 12 baselines carry an option-implied move (LEN, FDS, KMX, FCEL, ACN, CTAS, GIS). The others fall back to historical reactions.
- **OCC's baseline history is mis-dated:** the real reaction scale is about 30%, against the baseline's 3%.
- **YB is thin:** $0.54M a day.

## Context: retail, search and volatility (not used for selection)

These labels are context only. Nothing ranks, selects, sizes or trades on them. See the `score_report.py` table above.

- retail ≥ 50: ARQQ, OCC, IA, MLKN, YB, FCEL
- search quiet: OCC, KMX, GIS, ACN, LEN
- vol ≥ 58: ARQQ, OCC, FCEL

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
