# Stage E-P — edge hunt (panel) — 2026-12-29 amc / 2026-12-30 bmo

**This is stage E-P: Opus 5.5 searchers, then a blind panel of four models. It trades the live and paper Alpaca accounts at step 6b, under the rule in `execution.panel`.**
All four judges ran on their pinned agents: Opus 5 (`claude-opus-5`), Opus 5.5 (`claude-opus-5-5`), Sonnet 5.5 (`claude-sonnet-5-5`) and Fable 5.1 (`claude-fable-5-1`). Coverage was full.
This is one day with two names, an anecdote and not evidence.

**Two names were selected.** YRD is 100 short and AVXL is 90 long, with all four judges in their own top 20% on the same side for each. YRD is `elsewhere`: Alpaca would not lend it on this snapshot, and it trades a thin $0.32m a day. If `alpaca_trade.py` drops it before the split, AVXL is the only strong name and the top-up rule applies. There is no 70–79 name, so the remaining budget stays cash.

**The universe is a substitute.** api.nasdaq.com timed out again and there are no Finnhub or FMP keys. Rows came from [Earnings Whispers 12-29](https://www.earningswhispers.com/calendar/20261229), [Earnings Whispers 12-30](https://www.earningswhispers.com/calendar/20261230) and the Stocktwits headline lists for [12-29](https://stocktwits.com/markets/calendar/2026-12-29) and [12-30](https://stocktwits.com/markets/calendar/2026-12-30).
- 7 rows were sealed. UXIN was below the $200k floor.
- Of the 6 swept, the sweep confirmed 2 from company releases:
  - AVXL: [release](https://www.stocktitan.net/news/AVXL/anavex-life-sciences-to-report-fiscal-fourth-quarter-and-full-year-u2m0vex13yyb.html), amc 12-29.
  - YRD: [IR page](https://ir.yiren.com/), bmo 12-30.
- ENGN, TAYD, DRUG and ZENA rest on vendor rows only, so they were not hunted.

## Panel table

| rank | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | consensus_k | panel_score | searcher impact_sum | E[return] (80% band) | p_right | weight_equal | weight_tilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | YRD | bmo 12-30 | yes | 100 | short | 0.2 | 100 S* | 100 S* | 100 S* | 100 S* | 4 | -4.06 | -6.50 | +5.10% [+3.30, +6.72] | 0.73 | 1.0 | 1.14 |
| 2 | AVXL | amc 12-29 | yes | 90 | long | 3.1 | 90 L* | 85 L* | 93 L* | 92 L* | 4 | +1.66 | +1.00 | +4.11% [+2.02, +6.06] | 0.69 | 1.0 | 0.86 |

- `*` marks a judge's own top 20%. Each percentile is that judge's |size| against its own last 200 live sizes.
- The expected return translates the percentile and is not a separate forecast. It is gross, on the scorebord's window, on the panel's side. Below percentile 50 it is flat at about +0.3%.

## The selected names

**YRD (100, short; Alpaca would not lend it, $0.32m a day, thin).**
- **Evidence the judges name:**
  - At 2026-06-30 the company carried RMB2,005M of related-party receivables, about 7.6x its roughly $39M market cap ([Q2 release, SEC](https://www.sec.gov/Archives/edgar/data/0001631761/000121390026104849/ea030683601ex99-1.htm)).
  - The controlling group CreditEase said it "may be insolvent", and the founder and CEO was detained in October. On 2026-10-14 the company said it is "still assessing any further financial impact" ([finviz](https://finviz.com/news/402196/yiren-digital-provides-further-update-on-operations)). Q3 is the first quarter that can carry a further provision.
  - Two peers' Q3 prints show origination collapses. X Financial was −62.6% QoQ ([panabee](https://www.panabee.com/news/x-financial-earnings-q3-2026)) and LexinFintech about −78% ([panabee](https://www.panabee.com/news/lexinfintech-earnings-q3-2026)). Both are AI summaries, so treat them as proxies.
  - The stock ran up about +43% in five days on nothing but a date notice.
- **Strongest case against:**
  - The ADS sits near 4% of Q2 book equity and well below cash per share, so the market may already have written off most of the related-party assets.
  - On 2026-10-14 the stock rallied 39–50% just because the company published a cash figure.
  - An ETH fair-value gain and the undisclosed execution of a $20M buyback (about half the market cap) could surprise up.
  - There is no analyst bar and no option chain. Realised vol is 191%.

**AVXL (90, long; turnover $1.55m a day).**
- **Evidence the judges name:**
  - All four prints in the baseline were up days, including +14.5% on 2026-08-25 ([finviz](https://finviz.com/news/385201/anavex-life-sciences-reports-third-fiscal-quarter-2026-financial-results-and-business-update)).
  - Option open interest is almost all calls, and short interest fell from 13.56M to 11.65M shares (snippet_only).
  - Cash is about 1.6x market cap: $118.3M at 6-30 against roughly $67M.
  - The ATM overhang ends mechanically with the 10-K.
  - The outcome of the FDA pediatric-Rett meeting is still undisclosed, and this release or call is its first likely venue. Its sign is unknown.
- **Strongest case against:**
  - The stock already jumped +29% on 12-23 on the date notice alone.
  - A second adverse internal-controls opinion is likely, litigation is widening, and three directors resigned.
  - Tax-loss selling hits a stock down 79% this year.
  - This print is amc while the four up-prints were bmo, so the reaction history is not like for like.
  - The 10-K had not been filed as of the hunt.

## Panel against the searcher

- **YRD:** both are short. The searcher's −6.50 clears the 2.8 floor and is its own p100.
- **AVXL:** the searcher is a weak long at +1.00 (p74), below the floor. Every judge sized it in its own top 20%, so the panel is far more confident than the searcher. This is the largest disagreement of the day.

## Stage E comparison

`research/2026/12/2026-12-29/edge/` does not exist (stage E's Routine is stopped), so there is no overlap and no Spearman ρ.

## Not ranked

DRUG, ENGN, TAYD and ZENA were not hunted, because the sweep left their events unconfirmed. UXIN was below the turnover floor. No searcher was unfinished.

## Context: retail, search and volatility (not used for selection)

These labels are context only. Nothing ranks, selects or trades on them.
- AVXL: retail 98 (yes), search failed, vol 146 (yes).
- YRD: retail 99 (yes), search failed, vol 191 (yes).

## What the numbers are not

- **`expected_return_pct`:** it is what names at that percentile have earned. Its out-of-sample record is weak: a correlation of +0.12 with the realised return over 148 names. It is not a forecast to size on.
- **The weights:** they are research, and nothing trades them.
- **`p_up`:** it is recorded and decides nothing.
- **The findings:** nothing checked them, so a factually wrong finding enters at full size.
- **Two names:** a day with two names says nothing about the ranking.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
