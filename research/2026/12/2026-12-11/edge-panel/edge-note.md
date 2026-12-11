# Stage E-P — 2026-12-11 amc + 2026-12-14 bmo

**This is stage E-P: an Opus 5.5 searcher, a blind four-model panel, and since 2026-10-19 the book on the Alpaca accounts (live, then paper).** All four judges ran on their pinned models: Opus 5, Opus 5.5, Sonnet 5.5 and Fable 5.1. **No name is selected, so no book will be bought today.** One day, and here one name, is an anecdote.

The window held one name, ZDGE. That is 1 of 30 calendar rows. The other 20 `time-not-supplied` rows went through `session_resolve.py`, which killed 1 and found no company announcement for the other 19. They were withheld, as the skill requires.

## The panel

| # | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] at this pct | P(right) | w_equal | w_tilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ZDGE | bmo 2026-12-14 | no | 58 | short | 13 | 76 S | 64 S | 48 S | 45 S | 0 | -0.76 | -0.50 | +0.66% | 0.56 | 0 | 0 |

- **No starred percentiles:** no judge put ZDGE in its own top 20%.
- **What the expected return is:** what past names at a panel_pct of 58 have earned on the panel's side. It is gross, on the scorebord's window, and the curve is flat at about +0.3% below a percentile of 50. It translates the percentile and is not a forecast. It is also not a reason to trade: 58 is below the 70 top-up band and the 80 entry.

**Selected names:** none. Every judge leaned short and none strongly. Judge sizes were Opus 5 -2.10, Opus 5.5 -1.12, Fable 5.1 -1.04 and Sonnet 5.5 -0.8; p_up ran from 43 to 47.

### Panel against searcher

They agree on the sign. The searcher (-0.50, p_up 48) was milder than every judge.

Opus 5 disagreed on two items:
- It reinstated the AppLovin/Unity mobile-ad-demand proxy at +0.9, against the ad-decline read.
- It held the "trading near cash" item at about zero.

### Case against the short lean

- The bar is near breakeven ($0.02 EPS, one analyst), and the searcher calls it disputed. Another source shows a stale-looking $0.07.
- The stock is down 18.6% in 20 days and is 2.7% above its 52-week low.
- Market cap is about $35M against about $28M of pro-forma cash.
- Insiders bought at about $2.93 in September.

## Searcher evidence (hunts/ZDGE.json)

- **Ad revenue (−0.8):** likely down on MAU −17% and Emojipedia weakness.
- **Subscriptions (+0.4):** still growing about 20–26%.
- **Costs (−0.5):** a cost step-up from DataSeeds hiring, a new CEO and the shekel.
- **DataSeeds/Bria (+0.3):** an engagement completed inside the quarter.
- **Innodata (+0.2):** peer proxy only.
- **Near cash (+0.2):** the stock trades close to its cash after the slide.
- **Capital return (−0.3):** no buyback or dividend catalyst this time. The year-ago Q1 print was +14.4% on the first dividend.

The event is confirmed by the company release of 2026-12-03: results about 06:30 ET on 2026-12-14 (https://finviz.com/news/429542/zedge-to-report-results-for-the-first-fiscal-quarter-of-2027).

## Comparison with stage E

`<RUN>/edge/` does not exist: stage E's Routine is stopped, so there is no comparison.

## What the numbers are not

- **`expected_return_pct`:** what names at that percentile have earned. Its out-of-sample record is weak: a correlation of +0.12 with the realised return over 148 names.
- **The weights:** research only.
- **`p_up`:** recorded, decides nothing.

### Things this run did not check

- **The findings:** nothing checked them. There is no adversary pass.
- **Reproducibility:** the key is not reproducible to better than its own size.
- **Option chain:** none was usable. The expected move (14.4%) is a historical median and the lean falls back to the run-up.

### Tradability and context

ZDGE is short-borrowable at Alpaca, but thin at $0.25m a day.

**Context: retail, search and volatility (not used for selection).** These are context only:
- ZDGE: retail tilt 73.6 (≥50 yes)
- search spike 0.98x (quiet)
- 20-day vol 52.3% (<58)

V2 grounded: −0.62.

This is a forecasting exercise over public information. It is not investment advice.
