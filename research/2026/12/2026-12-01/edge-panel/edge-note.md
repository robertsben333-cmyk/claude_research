# Edge hunt (panel) — 2026-12-01 amc + 2026-12-02 bmo

**This is stage E-P: Opus 5.5 searchers, a blind four-model panel, and since 2026-10-19 the stage that places the Alpaca book (live, then paper).**
All four members ran on their pinned models: Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5, Fable 5.1; 20 of 20 names covered by each.
One day is an anecdote. Nothing here is a finding until days pool.

## The panel table

Percentiles are each judge's own: the share of its live sizes from runs before today with a smaller |impact_sum|, 0-100, side in its own column (`*` = in that judge's own top 20%). `pct` is the size of the mean of the four signed percentiles. Selection: `pct` ≥ 80 with all four present.

| # | ticker | session | sel | pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | P(right) |
| -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| 1 | NCNO | amc 12-01 | **yes** | 86 | long | 6 | 86L* | 95L* | 77L | 86L* | 3 | +1.48 | +2.30 | +3.46% [+1.36, +5.46] | 0.65 |
| 2 | CRDO | amc 12-01 | top-up | 72 | long | 8 | 83L* | 76L | 64L | 66L | 1 | +1.00 | +0.50 | +1.74% [+0.28, +3.49] | 0.56 |
| 3 | CRNC | amc 12-01 | top-up | 72 | short | 11 | 76S | 87S* | 60S | 64S | 1 | -0.97 | +0.40 | +1.71% [+0.27, +3.45] | 0.56 |
| 4 | DCI | bmo 12-02 | top-up | 72 | long | 6 | 67L | 74L | 64L | 80L* | 1 | +0.98 | +0.85 | +1.69% [+0.26, +3.42] | 0.56 |
| 5 | MRVL | amc 12-01 | top-up | 71 | long | 10 | 69L | 88L* | 60L | 66L | 1 | +0.92 | +1.50 | +1.60% [+0.24, +3.31] | 0.56 |
| 6 | CXM | bmo 12-02 | | 68 | short | 6 | 63S | 75S | 60S | 74S | 0 | -0.97 | -1.00 | +1.40% | 0.56 |
| 7 | SIG | bmo 12-02 | | 64 | long | 4 | 69L | 59L | 60L | 67L | 0 | +0.84 | +0.00 | +1.08% | 0.56 |
| 8 | NTAP | amc 12-01 | | 60 | long | 4 | 60L | 56L | 60L | 66L | 0 | +0.80 | +1.60 | +0.86% | 0.56 |
| 9 | CBRL | bmo 12-02 | | 60 | long | 12 | 60L | 80L* | 52L | 48L | 0 | +0.74 | +0.90 | +0.83% | 0.56 |
| 10 | ASAN | amc 12-01 | | 59 | long | 9 | 69L | 62L | 60L | 44L | 0 | +0.77 | +1.90 | +0.70% | 0.56 |
| 11 | OOMA | amc 12-01 | | 46 | long | 15 | 48L | 68L | 40L | 26L | 0 | +0.57 | +0.70 | +0.29% | 0.56 |
| 12 | BOX | amc 12-01 | | 40 | short | 12 | 30S | 52S | 26S | 52S | 0 | -0.57 | -0.70 | +0.29% | 0.56 |
| 13 | WDH | bmo 12-02 | | 38 | short | 12 | 52S | 32S | 22S | 48S | 0 | -0.51 | -0.80 | +0.29% | 0.56 |
| 14 | MDB | amc 12-01 | | 34 | long | 35 | 24L | 52L | 16S | 77L | 0 | +0.53 | +0.10 | +0.29% | 0.56 |
| 15 | GTLB | amc 12-01 | | 24 | short | 35 | 30S | 28S | 31L | 67S | 0 | -0.40 | -0.10 | +0.29% | 0.56 |
| 16 | TCOM | amc 12-01 | | 23 | short | 16 | 22S | 48S | 2S | 20S | 0 | -0.33 | -0.20 | +0.29% | 0.56 |
| 17 | SY | bmo 12-02 | | 18 | long | 16 | 6L | 0 | 40L | 26L | 0 | +0.27 | +0.00 | +0.29% | 0.56 |
| 18 | OKTA | amc 12-01 | | 13 | short | 30 | 20S | 32S | 38L | 36S | 0 | -0.36 | +1.10 | +0.29% | 0.56 |
| 19 | HQY | amc 12-01 | | 5 | long | 7 | 5S | 14L | 8L | 2L | 0 | +0.12 | +0.50 | +0.29% | 0.56 |
| 20 | M | bmo 12-02 | | 4 | long | 23 | 8S | 28L | 23L | 26S | 0 | +0.07 | +1.00 | +0.29% | 0.56 |

Weights: one selected name, so `weight_equal` and `weight_precision_tilt` are both 1.0 on NCNO (research only). The book rule in `alpaca_trade.py` (`execution.panel`) adds the 70-79 top-up on a one-strong-name day: CRDO, CRNC, DCI and MRVL at equal weight, at most 25% of equity each; see the run log for what was sent.

**Expected return** is the translation of the percentile, one number per percentile, the same for every name at that `pct`: gross, on the scorebord's window, flat at about +0.3% below a percentile of 50, fitted on 148 resolved panel names. It is what names at that percentile have earned, with a weak out-of-sample record (correlation +0.12 with the realised return), not a forecast to size on.

Not hunted: VFS and RGCO (sweep could not source a date from the company), BNS and BMO (shed at the 20-name cap on lowest `hunt_priority`). Unfinished searches: none (hunt_status 0 of 20).

## The selected name

**NCNO (nCino, Q3 FY27, amc 2026-12-01), pct 86 long, 3 of 4 judges in their own top 20%.** The evidence the members lean on: management said on the August call, and repeated at a September conference, that the year's largest (international) deal would be booked in Q3, while the FY net-ACV target ($60-65m) was left unraised; nCino beat the top of its revenue guide in each of the last two quarters; early multiyear renewals at >10% higher contract value with RPO rising $1.3bn → $1.4bn; and about 19% of float short at 9-15 days to cover into a 12% 20-day decline. The bar is the company's own guide (revenue $161.25-163.25m, non-GAAP operating income $42-44m); no two agreeing sell-side figures were found. **The strongest case against:** the stock closed −4.8% after a beat-and-raise in December 2025 and its largest moves have come on the forward guide (−19.7% April 2025), which nothing found decides; mortgage (~12% of revenue) faces higher rates and a cut MBA forecast; the deal claim is one management statement, and the option chain is too thin to say anything about positioning.

## Where the panel and the searcher disagree most

- **OKTA**: searcher +1.10 (a repeat cRPO beat), panel 13 short-leaning — the judges read the beat as the buy-side whisper at ~11x sales.
- **CRNC**: searcher +0.40 (the Microsoft settlement offsetting weak OEM output), panel 72 short — three judges sized the OEM production data and the first FY27 guide over the undisclosed settlement.
- **M**: searcher +1.00, panel 4 — two judges flipped short on the high bar after the run-up.
- **SIG**: searcher 0.00, panel 64 long — all four judges leaned on the +4.6% Black Friday jewelry read.
- **ASAN**: searcher +1.90, panel 59 — the judges shrank the crowded-short and leading-indicator case against a name that sold its last top-of-guide beat by 12.7%.

## Stage E comparison

Stage E's `edge-scores.json` does not exist for this date (its Routine is stopped), so there is no overlap or Spearman ρ to report.

## What the numbers are not

- `expected_return_pct` / `expected_edge_pct` is what names at that percentile have earned historically; its out-of-sample record is weak. The weights are research; nothing trades them except as the book rule in config says.
- `p_up` is recorded and decides nothing; it did not predict on the development names.
- No searcher name cleared the 2.8 conviction floor on `impact_sum` (max NCNO +2.30); the searcher's key is the comparison arm, not the book.
- Nothing checked the findings: no adversary and no second searcher, so a factually wrong finding enters at full size. The key is not reproducible to better than its own size (when double-hunted, 4 of 12 pairs had opposite signs).
- Sign balance of the searchers: 13 positive, 2 at zero, 5 negative of 20. The panel's sides: 13 long, 7 short.
- Option chains: usable implied moves on most amc software names; none usable for DCI, CXM, WDH, SY, RGCO, and thin/indicative for SIG, HQY, OOMA. Where absent, the baseline's expected move is a historical median. The six foreign private issuers (TCOM, SY, WDH and the unhunted BMO, BNS, VFS) carry no reaction history because `SEC_USER_AGENT` is not set and www.sec.gov refused the 6-K reads.
- Capacity: every book name clears the $200k turnover floor; SY ($0.63m/day) and WDH ($0.26m/day, not lendable at Alpaca) are thin.

## Context: retail, search and volatility (not used for selection)

See `edge-context.json` and the score-report table in the run log: these three labels are context only; nothing ranks, selects, sizes or trades on them.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
