# Options around earnings: is the implied move fair, and can options carry the panel's view?

2026-12-24. Literature track `options-vol`. Own numbers: `options_vol_checks.py`, output in `options_vol_checks.txt`
(discovery days only, 10-14 to 11-30; December not opened).

**Source quality, read first.** Direct page fetching was refused for the publisher and university hosts tried
(Tsinghua, MDPI, NYU Stern), so I stopped fetching. **Every literature number below was seen only in a search
snippet or an abstract**, none in the full paper. No search was refused for budget. "Not seen" means not found, not absent.

## Short answer

1. **Options look dear through the print, and cheap a few days before it.** The two literatures disagree in sign
   mainly because they hold over different windows (my reading; no source I saw tests it directly).
2. **Our own sealed option prices agree with "dear".** Stocks moved 0.86 times what liquid options implied in v3, and
   a modelled long straddle lost about 16% of its premium at mid prices.
3. **Do not swap the panel's stock trade for options.** The spread is the reason: median 20% of the option price.
   Bought options and spreads both lose to stock at the same delta once the quote is crossed.
4. **Selling options is not a free lunch either.** Net of the quote the gain is not distinguishable from zero, and
   one name can lose 20% to 28% of its spot price.

## What the literature says

### Is the implied move fair? Holding through the announcement

| Finding | Effect | Sample | After costs / out of sample | Source |
|---|---|---|---|---|
| Realised moves fall short of what options price; long straddle over the announcement loses | **-8% per announcement**, called highly significant; standardised returns below 1 | not seen | Not seen / not seen | [Dubinsky, Johannes, Kaeck, Seeger, 2017 slides](https://www.stern.nyu.edu/sites/default/files/assets/documents/NYU%20conference%20Johannes%20final.pdf); published in [RFS 2019](https://ideas.repec.org/a/oup/rfinst/v32y2019i2p646-687..html) |
| Long at-the-money straddle, S&P 500, bought 9 days to expiry, sold the next session | **Mean -18.5%, median -26.5%, wins 22%**, 9,622 events | 2021-2026 | Priced on bid/ask per the summary. **Vendor study, unaudited** | [IVolatility](https://www.ivolatility.com/news/3147) |
| Retail buyers of options before earnings | Lose **5-9%** on average, **10-14%** where expected volatility is high; half-spread about 8% | not seen; published 2025 | After costs, they are the finding | [de Silva, So, Smith](https://www.gsb.stanford.edu/faculty-research/publications/losing-optional-retail-option-trading-expected-announcement); half-spread from a [press summary](https://www.advisorperspectives.com/articles/2023/02/19/the-wealth-destroying-behavior-of-retail-option-trading) |
| Selling straddles on the largest US names | **Loses net of costs on average**; profitable net only where the option-implied risk premium is high. Gross: 0.23% (t 3.6) in high-premium cases on the slides, 0.56% in another version | S&P 500, 2010-2021 | Yes, both statements are net claims / not seen | [Liu, Mao, Tang, Zhou, AEA 2024 slides](https://aeaweb.org/conference/2024/program/powerpoint/bZnfSifb), [paper](https://aeaweb.org/conference/2024/program/paper/5GGEki7i) |
| Short straddles have a fat left tail | Two-day median **+1.93%**, mean **-3.83%** | not seen; book 2012 | Not seen | [Zhou, preface](https://informit.com/articles/article.aspx?p=1960830) |
| Against: realised above implied in one season | About 5.5% average move against 3.9% implied | One season, S&P 500, January 2025 | n/a | [Bloomberg](https://www.bloomberg.com/news/articles/2025-01-25/stocks-are-jumping-on-earnings-wins-by-the-most-since-2018) |

The last row matters: a single season can turn the average round.

### Before the announcement

| Finding | Effect | Sample | After costs / out of sample | Source |
|---|---|---|---|---|
| Straddle from 3 days before to the announcement date | **+3.34%**; 2.1% to 3.34% over the windows tried | 1996-2010 in the early version | Gross. | [Gao, Xing, Zhang, JFQA 2018](https://econpapers.repec.org/RePEc:cup:jfinqa:v:53:y:2018:i:06:p:2587-2617_00) |
| Same study, net | 4-10 days to expiry: **+1.64% a day** paying half the spread. At the full spread it is positive (+1.16% a day) only with short expiry, near the money and spreads in the lower half; otherwise it turns to a loss | same | Net; in sample | [CXO summary](https://www.cxoadvisory.com/volatility-effects/option-straddles-around-earnings-announcements/), secondary |
| Independent support | Straddles bought before announcements earn positive returns, most after calm periods | not seen; published 2017 | Not seen | [Chung, Louis 2017](https://pure.psu.edu/en/publications/earnings-announcements-and-option-returns/) |

Stronger in small, volatile, thinly traded names, which are the ones where the spread eats it.

### What ranks straddle returns across names

| Predictor | Result | After costs | Source |
|---|---|---|---|
| Past earnings move against implied earnings move | High past / low implied: straddles do better. Significant in portfolios and regressions; size not seen. Plain volatility measures: nothing | Not seen | [Milian 2023](https://ideas.repec.org/a/gam/jjrfmx/v16y2023i5p270-d1145938.html), weekly options |
| Hump-shaped (concave) volatility curve before the print | Larger absolute moves **and** lower straddle returns: the market knows, and overcharges | Not seen | [Alexiou, Goyal, Kostakis, Rompolis 2025](https://econpapers.repec.org/RePEc:oup:revfin:v:29:y:2025:i:4:p:963-1007.) |
| Term structure slope | Slope positively related to later option returns, 1996-2007. **Contradicted in part**: [Jones and Wang](https://msbfile03.usc.edu/digitalmeasures/christoj/intellcont/jones_wang-1.pdf) report the average slope does not predict average straddle returns over time, though they do find cross-sectional predictability | Not seen | [Vasquez 2017](https://econpapers.repec.org/RePEc:cup:jfinqa:v:52:y:2017:i:06:p:2727-2754_00) |
| Realised minus implied volatility (all months, not earnings) | Long-short straddle return falls **to 4.1% a month** at the full quoted spread | Yes | [Goyal, Saretto 2009](https://www.cis.upenn.edu/~mkearns/finread/CrossOptions.pdf) |
| Vendor "edge" label | Rank correlation -0.73; top fifth +37%, bottom fifth -45% | Bid/ask | [IVolatility](https://www.ivolatility.com/news/3147). Too good: I suspect the label is built from the same history it is scored on. Do not use |

**A warning over the whole shelf.** Duarte, Jones, Khorram, Mo and Wang could not replicate several influential option
papers and blame look-ahead in the data filters ([RFS forthcoming](https://sfs.org/rfs-forthcoming-paper-79/),
[Rice summary](https://www.business.rice.edu/wisdom/when-research-promises-impossible-investors-pay-price)).

### Costs, and expressing a direction

- At-the-money option spreads can reach about **20% of price against 0.6% for the stock**, and option signals work
  mostly where option spreads are low ([Govindaraj, Li, Zhao draft](https://acfr.aut.ac.nz/__data/assets/pdf_file/0004/29731/562865-Y-Li-Transaction-Cost-Paper.pdf)).
- Traders who time their orders pay **under 40%** of the conventional effective spread; the overall average is a quarter
  below conventional ([Muravyev, Pearson, RFS 2020](https://ideas.repec.org/a/oup/rfinst/v33y2020i11p4973-5014..html)).
  An older version used 39 very liquid symbols. Ours are not those.
- **I found no study comparing stock, a bought option and a vertical spread on the same directional earnings signal.**
  McKeon 2016 covers index options only. That gap is what the check below fills, roughly.

## What our own option prices say

Each baseline seals the straddle midpoint, strike, expiry and quoted spread around 13:10 New York. Of 560 names, 355
have a usable straddle. Median spread is **20% of the option price**; only 34% of those names are at 15% or tighter.

**Limits.** No option price after the print was ever stored. I valued what is left of each option by Black-Scholes at
20-day realised volatility. If volatility stays above that, straddles did better than shown; at mid they break even
only at 1.6-1.7 times realised volatility. Cost = the whole quoted spread for the round trip, using the worse leg, so it
is a hard case. Volatility of the short leg in spreads is assumed flat. Intervals resample whole days.
Two prompt samples are kept apart. **The option price does not depend on the prompt, so v2 is a fair second look for A and B.**

**A. Moves against the implied move, close to close** (1.00 = fair)

| Sample | Names / days | Mean | 95% interval | Median (0.85 if fair and bell-shaped) | Without 3 largest |
|---|---|---|---|---|---|
| v2, spread <= 15% | 55 / 10 | 0.74 | 0.60 to 0.87 | 0.52 | 0.63 |
| v3, spread <= 15% | 63 / 19 | 0.86 | 0.73 to 1.00 | 0.77 | 0.78 |
| v3, all usable | 225 / 22 | 0.85 | 0.76 to 0.95 | 0.70 | 0.82 |

**B. Long straddle through the print, close exit, % of premium**

| Sample | Names / days | At mid | 95% interval | Median | Full quote crossed |
|---|---|---|---|---|---|
| v2, spread <= 15% | 58 / 11 | -17.6 | -25.5 to -5.8 | -31.0 | -27.6 |
| v3, spread <= 15% | 63 / 19 | -15.5 | -23.8 to -6.3 | -23.7 | -25.3 |
| v3, same, exit volatility x1.3 | 63 / 19 | -8.5 | -16.8 to 0.0 | -15.1 | not run |
| v3, all usable | 231 / 22 | -11.1 | -18.4 to -3.4 | -21.8 | -39.6 |

Same sign and size range as the two through-the-print sources above.

**C. Selling it, spread <= 15%, full quote, % of spot.** v3 +0.81 [-0.60, +2.00], 63 names, 19 days, worst name -27.9.
v2 +0.47 [-0.63, +1.18], 58 names, 11 days, worst -19.7. Not established, with the tail in plain sight.

**D. Milian's ratio does not rank here.** Median past move over implied move against straddle return, within-day rank
correlation: v3 +0.02 [-0.13, +0.16], 190 names, 18 days; v2 -0.07 [-0.30, +0.19], 113 names, 9 days.

**E. The panel's view, v3, traded window** (option minus the same delta in stock, % of spot)

| Structure | Cut | Names / days | At mid | 95% interval | Full quote crossed |
|---|---|---|---|---|---|
| Buy the at-the-money option | >= 60 | 88 / 20 | **-1.28** | -2.23 to -0.08 | -3.66 |
| Buy a spread to the implied move | >= 60 | 88 / 20 | -0.42 | -0.82 to +0.04 | -3.71 |
| Sell a spread with the view | >= 60 | 88 / 20 | +0.37 | -0.23 to +0.94 | **-2.81** |
| Buy the at-the-money option | >= 80 | 36 / 16 | -1.11 | -2.46 to +0.74 | -3.88 |
| Sell a spread with the view | >= 80 | 36 / 16 | +0.06 | -0.83 to +0.86 | -3.80 |

- Stock itself bears a spread too, not charged here. It is far below these amounts by the 0.6% figure above.
- **Coverage kills it anyway.** Of 58 v3 names at >= 80, 36 had a usable straddle and 9 a spread of 15% or less.
  Of the 9 shorts recorded as not shortable (the field is blank for most names), 2 had a usable straddle and none a tight one, so puts do not solve borrow.
- What options do buy is a cap: worst name at >= 60, all usable chains, -19.6% on full-size stock against -14.4% of spot
  on the option. Smaller stock positions buy the same protection without the spread.

**Variants looked at: about 100 printed cells** (two samples, two exits, two liquidity cuts, two cost levels, two exit
volatilities, four structures, two panel cuts, three rankers). No correction was applied. The sign
is the same in every cell of A and B. The interval includes "fair" in v3 A at tight spreads (0.73 to 1.00 at the close, 0.72 to 1.06
over the traded window) and in both samples of B under the higher exit volatility.
F and G in the script were added after seeing A to E.

## What to test next, stated now

- **O1, implied move is too large.** December, spread <= 15%, close to close: mean of |move| / event-implied move is below 1,
  with the 95% day-bootstrap interval excluding 1. Nothing to add; the script needs only the December file. If it fails,
  the discovery result was the season.
- **O2, shrink the expected move.** Multiply the event-implied move by 0.86 (v3 value, frozen) wherever a size forecast
  is read from it. Prediction: lower mean absolute error on |move| than 1.00 in December. This touches size only, never
  the side or the pick.
- **O3, price the exit.** Cheap addition: at stage M and at 13:00 New York, store bid and ask for the *same* strike
  and expiry the baseline sealed. Prediction: long straddle at mid -5% to -25% of premium. The spread of outcomes is 43% of
  premium, so about 145 tight-spread names give 80% power to see 10 points if names were independent; more with day clustering.
- **O4, sell the view as a spread, on paper only.** Names at >= 60 with a tight chain (<= 10%), sell the option against the
  view, buy one at the implied move, filled at the real bid and ask from O3. Prediction to beat: more than the same delta
  in stock, net. Expect a null; at mid it was +0.37 with an interval over zero. No order needed.
- **O5, pre-print run-up.** Seal the straddle 3 trading days before for names on the calendar, compare with our 13:10 seal,
  both at real quotes. Prediction from Gao, Xing and Zhang: positive at mid, about zero after the full quote. It does not use
  the panel at all, so it is a separate strategy and low priority.
- **O6, hump-shaped curve.** Store volatility at five strikes in the baseline. Prediction: a hump marks larger |move|.
  Useful for sizing down, not for direction.

## Unfinished

Full texts were not readable, so sample periods, net-of-cost tables and Milian's effect size are missing where marked.
December was not touched. No post-print option quotes exist in the repo; B to E rest on a model exit.
