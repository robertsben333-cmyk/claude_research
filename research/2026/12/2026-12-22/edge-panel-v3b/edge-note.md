# Stage E-P v3b — 2026-12-22 amc / 2026-12-23 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts. It places no orders.** All four judges ran on their pinned agents: `panel-judge-v3b-opus5`, `-opus55`, `-sonnet55` and `-fable51`. **One day is an anecdote**, and two names is less than that.

**No name selected.** No name reaches `panel_pct` >= 80. Both names are mild shorts.

The day is thin. 18 calendar rows were sealed and 6 fell below the $200k turnover floor, leaving 12 eligible names. The sweep confirmed only **KBH** and **SRXH**, both amc on 2026-12-22, each from a company release. The other 10 were killed: EPAC's print is on 2027-01-05, and the rest had no company date or had already reported. Both hunts carry the v3b fields: the `expectations` block, the `next_guide` block, and an `evidence_type` on every item. Both report `search_complete: true`.

Deviation: api.nasdaq.com was unreachable from this session (empty replies and read timeouts, 9 attempts). The **calendar rows were therefore copied from stage E-P's hand-built `universe.json`**, which is calendar data only. Every baseline, the sweep and the hunts are this stage's own.

## Panel (own history: `panel-history-v3b.json`)

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | panel_pct on E-P scale | mean p_clears_real_bar | guide_direction (mode) | searcher impact_sum | E[return] at pct (80% band) | P(right) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | KBH | amc 12-22 | no | 57 | short | 16 | 84S* | 42S | 51S | 52S | 56 short | 41 | initiate (4/4) | −1.80 | +0.56% [−0.22, +2.05] | 0.56 |
| 2 | SRXH | amc 12-22 | no | 46 | short | 15 | 60S | 61S | 28S | 32S | 46 short | 36 | no_guide (4/4) | +1.20 | +0.29% [−0.48, +1.14] | 0.56 |

The judges are reported as percentiles of their own history, 0 to 100, with L or S for the side. A `*` marks a judge's own top 20%. On `consensus_k`, KBH has 1 judge in its own top 20% and SRXH has 0.

The expected return is a translation of the percentile, not a separate forecast. It is gross, on the scorebord's window, and flat at about +0.3% below a percentile of 50. It comes from **stage E-P's calibration curve, not one fitted on v3b**. That curve's out-of-sample record is weak: a correlation of +0.12 over 148 names. `p_up` is recorded and decides nothing.

## The two names

**KBH (KB Home), short 57.** The case for the short:
- [Lennar](https://stockanalysis.com/news/len-q4-fy2026-earnings-miss/) is the counterparty with the same Sep-Nov quarter. It printed a 12.2% home-sales gross margin against its own 15.5-16.0% guide, with orders down 20%. KB set its 16.0-16.6% margin guide on 2026-09-22, before the late-September rate spike.
- KB gives its first FY27 guide on this call. The street figure is stale: revenue $5.17bn and EPS $3.79 ([webull](https://www.webull.com/news/15638769276109825)). The last first-year guide, in December 2025, saw the stock fall 8.54% despite an EPS beat.
- [Hovnanian](https://finviz.com/news/430090/hovnanians-margin-recovery-breaks-down-gross-margin-misses-guidance-october-orders-fall-27-and-a-q1-loss-is-now-expected), Toll and D.R. Horton all missed on margin or orders.

The strongest case against the short is expectations. The stock is down 16.7% over 20 sessions against about −10% for ITB, 2.4% above its 52-week low and below every price target found. About 15% of shares are short, and over 80% of Q4 deliveries were already in a rate-locked backlog.

Only Opus 5 puts KBH in its own top 20%. The other three sit near their medians.

**SRXH (SRX Global), short 46, against a mildly long searcher.** The case for the short:
- The 2026-12-11 Series D convertible preferred ([8-K](https://www.sec.gov/Archives/edgar/data/1471727/000149315226057225/form8-k.htm)) resets to 95% of the lowest 5-day VWAP. That implies about 17-19m new shares against about 21.4m outstanding.
- SRX took 60% of CERo Therapeutics by forgiving a $10.19m note ([8-K](https://www.sec.gov/Archives/edgar/data/1471727/000149315226046085/form8-k.htm)), and CERo may need more money from SRX.

The case against the short:
- SRX disclosed about $34m of cash and T-bills against a market cap of about $12.6m ([company update](https://finviz.com/news/412781/srx-global-provides-update-on-balance-sheet-and-share-buyback)).
- Short interest is 11.2% of shares and has doubled in a month ([equibles](https://equibles.com/stocks/srxh/shortinterest)).

The bar is unsourced: there is no consensus, no guide and no options. The baseline's reaction history was a misdated row, and the searcher rebuilt it.

**Where panel and searcher disagree most.** On SRXH the searcher's `impact_sum` is +1.20 (long) and all four judges are short. On KBH both are short.

## Comparison with stage E-P (`edge-panel/edge-scores-panel.json`)

Both stages ranked the same two names. Neither selected a name, so the selected sets overlap trivially (both empty).

| ticker | E-P panel_pct | v3b panel_pct |
|---|---|---|
| KBH | 78 short | 57 short |
| SRXH | 58.5 short | 46 short |

- The Spearman ρ between the two `panel_pct_signed` columns is +1.0. With n = 2 that is a tie in order and carries no information.
- The two stages agree on side for both names. They agree on selection in the sense that neither selected a name.
- v3b is about 20 points weaker on KBH and 12 points weaker on SRXH. E-P's 78 on KBH sits in its 70-79 top-up band; v3b's 57 does not.
- The searchers differ in sign on SRXH: E-P's searcher is at −0.40 and v3b's at +1.20.

## Searcher key (`impact_sum`), and what it is not

- **KBH** is at −1.80. Its pre-lessons draft was −2.50. Its findings split 4 positive / 7 negative.
- **SRXH** is at +1.20. Its pre-lessons draft was +0.70. Its flags: the bar is unsourced, 2 findings worth −1.30 are dated after the exit window, and its findings split 7 positive / 5 negative.
- Neither clears the 2.8 conviction floor.
- Below the floor the sign is a coin flip on the evidence so far.
- `impact_sum` ranks; it is not a forecast of the move.
- The free control, `-run_up_20d_pct`, favours KBH long (it is down 16.7% over 20 sessions).
- Sign balance: the searcher has 1 long and 1 short. The panel has 2 shorts.
- Nothing checked the findings for factual error.
- The key is not reproducible to better than its own size: when the stage still double-hunted, 4 of 12 pairs came back with opposite signs.
- Option chains were usable only on KBH. DRUG and SIDU also have chains but were not hunted.
- Both names clear the $200k turnover floor. Neither is traded here.

V2 grounded was written before the print: KBH −1.59, SRXH +1.98.

## Context: retail, search and volatility (not used for selection)

- **KBH:** retail 52 (≥50: yes); search 2.12x (not quiet); 20-day volatility 44% (not ≥58).
- **SRXH:** retail 98 (yes); search not available (the fetch failed); 20-day volatility 106% (yes).

These are context only. Nothing ranks, selects, sizes or trades on them.

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
