# Stage E-P — 2026-12-21 amc + 2026-12-22 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel.** Since 2026-10-19 this stage also places the panel's book on Alpaca (live account first, then paper), in step 6b, after this note is published.
**All four members ran on their pinned models:** Opus 5 (`claude-opus-5`), Opus 5.5 (`claude-opus-5-5`), Sonnet 5.5 (`claude-sonnet-5-5`) and Fable 5.1 (`claude-fable-5-1`). No fallback was used.
**Only two names were judged. One day is an anecdote, and a two-name day is a smaller one.**

## The panel table

| rank | ticker | session | selected | panel_pct | side | sd | Opus 5 | Opus 5.5 | Sonnet 5.5 | Fable 5.1 | k | panel_score | searcher impact_sum | E[return] (80% band) | p_right | w_equal | w_tilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | RFIL | amc 12-21 | **yes** | 90 | short | 10 | 99 S* | 72 S | 92 S* | 96 S* | 3 | −1.89 | −0.20 | +4.08% [+1.99, +6.03] | 0.68 | 1.0 | 1.0 |
| 2 | PAYX | bmo 12-22 | no | 42 | short | 4 | 46 S | 37 S | 42 S | 45 S | 0 | −0.60 | −0.80 | +0.29% [−0.50, +1.01] | 0.56 | 0 | 0 |

Each member is shown as its own percentile, 0-100, measured against its last 200 live sizes before today. `*` marks a member that puts the name in its own top 20%. The expected return is a translation of the percentile and not a separate forecast: every name at the same `panel_pct` carries the same number. It is gross, on the scorebord's window, and on the panel's side. Below a percentile of 50 it is flat at about +0.3%.

## RFIL: selected, short, panel_pct 90

All four judges lean short. Three put the name in their own top 20%, and Opus 5.5 sits at its 72nd percentile. The case the judges' notes name:

- **The Q3 margin carried a one-off.** Q3's 35.6% gross margin included a one-time $0.3M tariff refund. Ex-refund the margin is about 34.3%, which on Q3-level sales gives about $0.16-0.17 non-GAAP EPS against a $0.18-0.20 bar ([Q3 call](https://quartr.com/events/rf-industries-ltd-rfil-q3-2026_oSbVGJvO)).
- **A peer's margins fell on the same inputs.** Clearfield's gross margin fell to 30.7% from 34.6% on tariffs on fiber and sheet-metal inputs ([Clearfield FY26](https://finviz.com/news/420468/clearfield-reports-fourth-quarter-and-full-year-fiscal-2026-results)).
- **The run-up repeats a setup that sold off in September.** The stock is +38.7% over 20 days and +22.7% over 5 days into the print. The record Q3 on 2026-09-14 fell 12.3% after a similar run-in.

**The strongest case against** is the reported quarter itself:

- **Bookings look healthy.** Backlog rose from $18.6M to $19.8M in the first six weeks of Q4 while the company shipped, which implies book-to-bill above 1 ([Q3 release](https://finviz.com/news/391489/rf-industries-reports-third-quarter-fiscal-year-2026-financial-results)).
- **The bar has already come down.** Both analysts cut Q4 EPS from $0.27 to $0.20 in the last 30 days ([Yahoo analysis](https://finance.yahoo.com/quote/RFIL/analysis/)).
- **The options market leans the other way.** The chain is bid on the call side (25-delta skew −11.76, put/call OI 0.14). Opus 5 discounted this because the chain is thin (about 1,134 contracts, a wide ATM spread).
- **The move cuts both ways.** It is a two-analyst microcap with realised volatility around 93% annualised, so a 14-15% move in either direction is ordinary. The searcher's own findings net to −0.2 (3 positive and 3 negative, flagged "nets opposing theses").

Liquidity: $1.78m a day of turnover (`ok`), and Alpaca will lend it.

## Where the panel and the searcher disagree

- **RFIL:** the searcher netted to −0.20 (its p23 by size) with `impact_scaled` −1.12. The panel reads the same evidence as a top-decile short, because three of four judges weighted the tariff-refund arithmetic and the run-up above the backlog walk.
- **PAYX:** the two roughly agree. The searcher is at −0.80 and the panel at 42, short, with every judge between 37 and 46. It is a mild negative on Paychex's own November Small Business Jobs Index (98.64, down y/y), PEO peers shrinking and a disputed revenue bar ($1.64B per Earnings Whispers against $1.62B per FMP and a ~4% guide). ADP's small-establishment series points the other way.

## Stage E comparison

Stage E's Routine is stopped and `<RUN>/edge/` does not exist for this date, so there is no ρ between stage E's `impact_sum` and `panel_pct` to report.

## The day

**Calendar source.** Nasdaq's calendar API timed out or returned a proxy error on every attempt (third day running). The universe was built from Yahoo Finance's calendar and digrin.com instead; the sources are in `universe.json`.

**How the universe narrowed to two names:**

| step | names | detail |
| --- | --- | --- |
| sealed | 28 | |
| below the $200k turnover floor | 9 | ASPU BLIN CLGN CTOR CTXR DGNX GWH JOB SEAC |
| swept | 19 | |
| phantom | 11 | OCC OPXS VZLA had already reported. DAVA's 20-F is unfiled with no date set. VENU has announced nothing. OPHI has only a vendor row. DRVN GSHD CNTY SIDU BZAI are late on the 10-Q (restatements) with no date set |
| unconfirmed | 6 | OPTT MSS AVXL YCBD ZENA OTLK |
| confirmed and hunted | 2 | RFIL (amc tonight, company release of 12-08) and PAYX (bmo 12-22, company release of 12-08) |

**Searchers.** Both returned `search_complete: true`. None was unfinished, none was retried and none was shed.

**Option chains.** Both names have a live chain, so on both the baseline's expected move is priced rather than inferred.

**Free control.** Both hunted names lean the same way, negative. The free control `-run_up_20d_pct` ranks the two names the same way the panel does: RFIL −38.7 (short side) ahead of PAYX +5.0.

## What the numbers are not

- **`expected_return_pct` is not a forecast to size on.** It is what names at that percentile have earned. `expected_edge_pct`, which carries the same expectation as a signed move, is the same thing. Its out-of-sample record is weak: correlation +0.12 with the realised return over 148 names.
- **The weights are research.** Nothing trades them. The book is `execution.panel`'s rule in `alpaca_trade.py`.
- **`p_up` decides nothing.** It is recorded, and it did not predict on the development names.
- **Nothing checked the findings for being wrong.** There is no adversary pass.
- **`impact_sum` is not reproducible to better than its own size.** The old double hunt measured a median gap of 2.40 points between two hunters, with 4 of 12 pairs on opposite signs. Neither name clears the 2.8 floor; below it the sign has been a coin flip.
- **The book this rule implies.** The rule is panel_pct ≥ 80 with all four judges. On a day with exactly one such name, the names at 70-79 top it up, and there are none today. So the book is RFIL short at the 50% per-name cap, and the rest stays in cash.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
