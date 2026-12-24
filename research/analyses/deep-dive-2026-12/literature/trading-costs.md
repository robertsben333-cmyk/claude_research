# Trading costs, borrow, gap risk and position size around earnings

Literature track of the December 2026 deep dive, written 2026-12-24.

**How far to trust the sources.** WebFetch could not reach any of the three hosts I tried (nber.org,
faculty.haas.berkeley.edu, sec.gov), so I stopped trying. **Every outside number below was read through
search results only** (abstracts and excerpts, never a full paper or table): treat all of them as
*snippet only*. "Not seen" means the search did not show it. No search was refused for a budget or rate limit.
Numbers about our own trades come from `tracks/execution/report.md`, `tracks/exits/report.md` and
`literature/trading_costs_checks.txt` (discovery days, v3 prompts).

## Short answer

1. **At our size the spread is not the main problem.** Our measured cost is about 0.1% a book and at most 0.6%.
   Published retail round trips are 0.07% to 0.46%. A model of price impact says this holds to roughly
   $100,000 of equity.
2. **Position size is.** If the net edge is 1% a trade, the growth-optimal position is about 35% of equity in
   one name, and half of that is the usual advice. The live cap is 50%.
3. **Thin names are where paper profits disappear**, in the literature and in our own open exits.
4. **Do not trade outside regular hours.** Spreads there are three to four times as wide.
5. **Borrowing is about availability more than price.** One night at 100% a year costs about 0.3%. Alpaca has
   lent hard-to-borrow shares through its API since June 2026, for a separate locate fee. We do not use it.

## 1. Spread and impact

| Finding | Size | Sample | After costs / out of sample | Source |
|---|---|---|---|---|
| Earnings-drift strategy lives in illiquid stocks | 0.04% a month in the most liquid, 2.43% in the most illiquid; costs take **70-100%** of paper profit | US; period not seen | Little or nothing left after estimated costs. In sample | [Chordia, Goyal, Sadka, Sadka, Shivakumar 2009](https://rpc.cfainstitute.org/research/financial-analysts-journal/2009/liquidity-and-the-post-earnings-announcement-drift) |
| Real retail market orders, five brokers, same trades | Mean round trip **0.07% to 0.46%** by account, before commission | 85,000 orders placed by the authors; dates not seen | A direct cost measurement. Alpaca not seen among the brokers | [Schwarz, Barber, Huang, Jorion, Odean 2025](https://papers.ssrn.com/abstract=4189239) |
| 204 published anomalies after spreads and publication decay | Net 4 to 20 bps a month depending on the version (4 and 8 in the drafts, about 20 in the journal) | US; period not seen | After spreads and after publication; price impact left out | [Chen and Velikov 2023](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/zeroing-in-on-the-expected-returns-of-anomalies/945133D5A3ECEEAF466AEE91551FD225), [Fed draft](https://www.federalreserve.gov/econres/feds/zeroing-in-on-the-expected-returns-of-anomalies.htm) |
| Turnover eats the edge | Most anomalies under 50% turnover a month survive costs, few above it do. We turn over most of the book every day | US; period not seen | Net of costs, in sample | [Novy-Marx and Velikov 2016](https://www.nber.org/papers/w20721) |
| Impact of a large manager's real trades | Just under 9 bps for trades done in a day; higher for small and volatile stocks; rises less than in proportion to size | AQR, $1.7 trillion, 21 markets, 1998-2016 | Real executions. The 9 bps is from a secondary summary | [Frazzini, Israel, Moskowitz](https://papers.ssrn.com/abstract=3229719), [summary](https://alphaarchitect.com/the-best-research-paper-ever-written-on-trading-costs/) |
| Square-root rule | Impact = Y x daily volatility x sqrt(order / daily volume), Y about 1; an order of 1% of volume costs a tenth of daily volatility | Large institutional orders | One study finds small orders follow a straight line, so the rule may overstate our cost | [Toth et al.](https://arxiv.org/pdf/1105.1694), [small orders](https://arxiv.org/pdf/1811.05230.pdf) |
| Small caps are a separate world | Among stocks under $1bn, 25% had an average quoted spread of 15 cents or more; over 41% had 4.5 cents or less | US 2013, price at least $2 | Description, not a strategy | [SEC, Collver 2014](https://www.sec.gov/files/marketstructure/research/small_cap_liquidity.pdf) |

**On our names** (83 names at `panel_pct` 70 or higher, not refused by Alpaca, 20 days; square-root rule with
Y = 1; a model, not a measurement):

| Equity | Position | Median cost, one side | Mean round trip | Names held back by the 1%-of-volume limit |
|---|---|---|---|---|
| $3,300 | 33% | 0.02% | 0.16% | 2% |
| $23,500 | 33% | 0.06% | 0.30% | 14% |
| $100,000 | 33% | 0.12% | 0.41% | 22% |
| $500,000 | 33% | 0.24% | 0.57% | 43% |
| $2,000,000 | 33% | 0.32% | 0.72% | 64% |

The spread comes on top. Impact stays well below the measured +3 to +4% gross. What runs out first is room in
thin names: 14% of these names trade under $1m a day.

**Earnings-day spreads.** I found no usable number for them. Studies disagree on whether spreads widen before
the release ([2002 abstract: yes](https://ideas.repec.org/a/wly/coacre/v19y2002i3p449-472.html);
[Copenhagen: no](https://research-api.cbs.dk/ws/files/59165269/wp2000_6.pdf)).

**Bad news costs more to trade before a release.** Trading on negative news becomes dearer, relative to positive
news, before earnings. That biases the price, and the bias then reverses
([Johnson and So 2018](https://ideas.repec.org/a/bla/joares/v56y2018i1p217-263.html); size not seen). Our paper
entries lean the same way: against the 13:30 price shorts cost +0.26% [+0.01, +0.52] and longs +0.03%
[-0.20, +0.28]. The intervals overlap, so this is not established.

## 2. When to trade: close, open, extended hours

| Finding | Size | Sample | Source |
|---|---|---|---|
| Closing auction is cheaper than continuous trading for all stocks **except Nasdaq microcaps**; opening auctions are illiquid | An order of 1% of daily volume costs about 17.7 bps in the close | Period not seen | [Goyal, Jegadeesh, Wu 2026](https://jfqa.org/2026/01/08/price-impact-in-closing-auctions-opening-auctions-and-continuous-markets-a-benchmark-for-cost-of-trading-on-anomalies/) |
| The open is too high in stocks that just drew attention | +13 bps overnight, then -13 bps in the day; +3 and -3 bps for quiet stocks. Strongest in the first hour. The hidden cost to buyers often exceeds the half spread | 3,000 largest US stocks, 1996-2008; before costs, in sample | [Berkman, Koch, Tuttle, Zhang 2012](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/paying-attention-overnight-returns-and-the-hidden-cost-of-buying-at-the-open/F9AAD159B512C651F09D5D52011D88E0) |
| After-hours spreads | **Three to four times** the daytime ones; under 1/20 as many trades per unit of time | US, published 2004; period not seen | [Barclay and Hendershott 2004](https://faculty.haas.berkeley.edu/hender/After_Hours_Costs.pdf) |
| After-hours prices react at once | Jumps in over 90% of announcement sessions; trading after the release fits efficient pricing after 2016 | 50 stocks, 12 years of ticks | [Christensen, Timmermann, Veliyev 2026](https://arxiv.org/pdf/2601.08962) |
| The evening session does less than half the work | About 0.42 of the event return for after-close releases; 7-10% of the volume | S&P 1500, 2016-2026, preprint | [Dubach 2026](https://arxiv.org/pdf/2611.39750) |
| Patient orders | Retail limit orders cost about 10 bps less, counting missed fills; about 60% of small-cap ones fill | 27 million retail orders | [Retail Limit Orders](https://revfin.org/retail-limit-orders) |

**What this means here.**
- *Entry.* 13:30 to 14:00 avoids the open. The close would be cheaper for large orders in larger names, but ours
  are far too small for that to matter, and thin Nasdaq names are the exception.
- *amc exit.* If the open is too high, selling a long there helps and buying back a short there hurts. The
  published effect is 0.13%, too small for us to see. `tracks/exits` finds no better hour.
- *Limit orders.* Saving 0.1% is a bad swap for missing a trade worth 3%. The one entry our 1% limit missed (PXS)
  would have made 10.4%. Keep the limit as a safety collar only.
- *Opening auction orders.* An older Alpaca guide reserves them for "Elite" users, which is what this repo
  assumes. The current [orders page](https://docs.alpaca.markets/us/docs/orders-at-alpaca) does not mention that,
  as far as the search showed. A one-share test would settle it. The gain would be small, because the queued
  market order already works.

## 3. Borrowing

| Finding | Size | Sample | Source |
|---|---|---|---|
| Anomaly profits vanish after borrow fees | 162 long-short portfolios: +0.15% a month before, -0.01 to -0.02% after. Without the 12% of stock-dates with high fees they do not pay even before fees | From July 2006; mostly out of sample | [Muravyev, Pearson, Pollet 2025](https://conference.nber.org/conf_papers/f184100/f184100.pdf) |
| Expensive borrow is now common | 43% of stocks above 1% a year in July 2022, 10% in June 2003 | US | [Daniel, Klos, Rottke 2025](https://conference.nber.org/conf_papers/f228879.pdf) |
| Uncertain fees and recalls are a cost of their own | Long-short portfolio alpha 9.7% a year (fee risk) and 8.6% (recall risk) | US; costs not seen | [Engelberg, Reed, Ringgenberg 2018](https://ideas.repec.org/a/bla/jfinan/v73y2018i2p755-786.html) |
| Squeezes | A vendor's top-ranked names were 78% more likely to be squeezed, in the sample the model was built on; earnings raise the odds | Markit 2015, not peer reviewed | [Markit](https://cdn.ihsmarkit.com/www/pdf/Short_Squeeze_model.pdf) |

Stocks that are expensive to borrow tend to fall. A backtest that shorts them for free therefore books a gain a
real short seller pays away in fees. Our scorebord counts the shorts Alpaca refused, so it is exposed to this.

**Alpaca's rules** ([docs](https://docs.alpaca.markets/us/docs/margin-and-short-selling),
[fee schedule](https://files.alpaca.markets/disclosures/BrokFeeSched.pdf),
[June 2026 launch](https://alpaca.markets/blog/htb-trading-api-locates/), all snippet only):
- Easy-to-borrow shorts carry no borrow fee on the Trading API.
- Hard-to-borrow shorts need a **locate**: lots of 100 shares, a fee per share charged once and not refunded,
  expiring at 20:00 New York. A quote is advisory and does not reserve shares.
- A daily fee comes on top: shares rounded up to 100, times yesterday's close plus 2% rounded up to a whole
  dollar, times the yearly rate / 360, on calendar days. A Friday short held to Monday pays three days.

My arithmetic at 100% a year: a $20 stock costs about 0.29% for one night and 0.88% over a weekend. A $1.20 stock
costs about 0.46% a night, because $1.22 is rounded up to $2. The locate fee is the unknown and may be larger.

19 of our 55 shorts at 80 or higher could not be placed, 16 of them for lack of borrow. Those 16 scored +2.8%
[-12.9, +13.3], too noisy to say whether paying for the borrow is worth it.

## 4. Gap risk

Nothing stops an overnight gap: a stop order fills after it. The controls are size and choice of name. I found no
published loss quantiles for small caps, so here are our own (all 374 v3 names, 23 days, no selection, percent):

| | 5% worst | 1% worst | worst | lose 20 or more | lose 30 or more |
|---|---|---|---|---|---|
| held long | -18.6 | -33.2 | -53.8 | 4.0% of names | 1.9% |
| held short | -19.2 | -31.5 | -75.1 | 4.5% of names | 1.3% |

- About one position in 23 loses 20% or more. At a 50% weight that is 10% of the account in one night; at a 10%
  weight it is 2%. Shorts are not visibly worse than longs, but only a short can lose more than was put in.
- Names in the volatile half (20-day volatility) move 20% or more 12.5% of the time, against 4.4% in the calm half.

## 5. How big to bet when the edge is uncertain

Kelly is the position that makes an account grow fastest if the edge is known exactly.

| Finding | Source |
|---|---|
| Kelly on an *estimated* edge bets too much: shrink it, and shrink more when the estimate is noisier. Better in simulation and on tennis bets | [Baker and McHale 2013](https://ideas.repec.org/a/inm/ordeca/v10y2013i3p189-199.html); "always shrink" from a [summary](https://stmorse.github.io/journal/odds4.html) |
| Full Kelly gives deep interim losses, and a fraction of it softens errors in the estimated edge. Half is the common compromise | [MacLean, Thorp, Ziemba 2010](https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf) |
| None of 14 optimised weightings beat equal weight reliably over seven datasets; 25 assets would need about 3,000 months of data | [DeMiguel, Garlappi, Uppal 2009](https://ideas.repec.org/a/oup/rfinst/v22y2009i5p1915-1953.html) |

**On our names** (the same 83 names, 20 days, after 0.5% cost, one bet at a time, real tails kept):

- Net mean +3.36% a trade, 95% interval +0.29 to +6.71, standard deviation 16.5.
- Growth-optimal position by true net edge: 0% gives **0**, 1% gives **0.35**, 2% gives **0.62**, 3% gives
  **0.82**. Redrawing the days moves the answer from 0.19 to 2.00 (5% to 95%): the sample cannot settle it.
- Start from "probably no edge, give or take 1 point" and the data pull the estimate to +0.94%: best size 0.33,
  half of it **0.17**. With "give or take 2 points": +2.04%, 0.63 and 0.32. That starting belief is my choice.
- These are generous numbers: the 70 line was picked on these same days, and the previous prompts earned far less.

So a 50% cap is above even the *full* growth-optimal size unless the net edge is well over 1%. The usual half gives
roughly 15-30% a name as a ceiling. `tracks/selection` reached a safer 10% by simulating whole books, which also
covers several positions at once. Equal weight is the sound default inside the book.

## 6. What we can test, as exact hypotheses

Fix these before looking at the data they name. All intervals are 95% day bootstraps.

- **C1. Shorts pay more to enter than longs** (Johnson and So). Entry fill against the last trade, short minus long,
  live account, from 2026-12-28. Holds if the interval is above zero at 60 shorts and 60 longs. *Needs the filled
  price in the order file, which now keeps only the submission.* On paper fills so far the last-trade measure
  points the other way (shorts +0.07%, longs +0.16%), so expect a null.
- **C2. The cost sits in thin names.** Live amc exits, fill against the official open: names under $1m a day minus
  names over $1m. Holds if the gap is above 1 point with the interval above zero at 15 thin legs. We have four
  (mean 4.0). If it holds, cap thin names at 0.25% of daily volume or skip them.
- **C3. A locate is worth buying.** For every short at 70 or higher that is hard to borrow and trades at least $200k a
  day, store the quoted locate fee. After 30 names: score return minus locate, daily fee and 0.5%. Buy locates only
  if the interval is above zero. *Needs a quote call to the broker, so the operator must allow it.*
- **C4. Refused shorts flatter our record.** Shorts at 80 or higher, refused minus traded. The borrow papers predict
  a positive gap. So far +2.8 against +3.0: no support. Print the two lines apart either way.
- **C5. A smaller cap halves the worst fall.** Next 40 book days, 15% cap against the live rule on the same names.
  Holds if the worst fall is at most half. Growth will not be decided in 40 days, so choose the cap on risk.
- **C6. High-attention names open too high** (Berkman). amc names with a Google spike above 1.0x, repaired prices,
  open to 10:30, raw move. Predicted negative. At a published 0.13% we should expect a null; the test only rules
  out something large.

**Cheap additions, in order:** (1) the filled price in the order file; (2) bid and ask at 09:31 and 13:30;
(3) borrow status and locate quote for every short; (4) a one-share opening-auction test.

## What this does not show

No paper was read in full, so sample periods and tables are missing where marked. I found no earnings-day spread for US
small caps, no published loss quantiles for them, and no peer-reviewed squeeze frequency. Section 5 uses in-sample
returns. My script did not open December; the execution track's fills include it. The script computes 29 cells and
none was used to pick a rule.

Run `python3 trading_costs_checks.py` (about 40 seconds).
