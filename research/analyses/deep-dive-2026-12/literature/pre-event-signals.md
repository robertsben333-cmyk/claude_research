# Signals known before the print: what the literature supports, and what we can test

Written 2026-12-24. Question: which facts known before an earnings announcement predict the
announcement return, out of sample and after costs, and which can we use?

**How far to trust this page.** No paper could be opened. Every site tried refused to resolve
from this session, so **every literature number below comes from a search extract of the
abstract, the paper or a summary ("snippet only")**. Sample periods are given only where an
extract stated them. Read the paper before building on any single number.

## Answer first

1. No signal has clear evidence that it still pays in the announcement window, after 2015 and
   after costs. The effects are 0.5 to 2.5 points around the print, gross, in older samples.
2. The best-supported ones are short interest or borrow fee, changes in the announcement date,
   and the lottery or high-volatility effect. The option signals largely look like the borrow
   fee in another form.
3. Being long every reporter no longer pays in the US on the one direct study found, and does
   not pay in our data.
4. Our sample is far too small to confirm effects of this size. A 1.5-point gap between two
   groups needs about 870 independent names **per group**; our whole discovery sample is 560.
5. In our data one of ten literature signals stood out, high 20-day volatility, and it has the
   sign the lottery papers give. It does not survive a correction for ten tries (0.012 x 10 =
   0.12), so it is a forward test and not a rule.

## What the papers say

| Signal | Effect | Sample | After costs? Out of sample? | Source (snippet only) |
|---|---|---|---|---|
| **Announcement premium** (long every reporter) | About 36 bps lower after 2004 per announcement (27 bps factor-adjusted); weekly portfolio 23.9 bps lower against a premium in the low 30s before. UK still 88 bps a week after 2004 | US before/after 2004; end year not seen | Gross. The later years are the out-of-sample part | [Heitz, Narayanamoorthy, Zekhnini 2020](https://www.iimb.ac.in/ARC2020/Papers/The_Disappearing_Earnings_Announcement_Premium.pdf) |
| **Short interest** | Names above the 95th percentile: -0.59% over 3 days, in expansions only | Not seen | Not seen | Working paper with no title in the extract; [candidate link](https://aeaweb.org/conference/2018/preliminary/paper/Dszzrrh3), **attribution not checked** |
| Short selling before the print | Short sellers predict the market reaction better than they process it. No size seen | 2010-2023 | Recent sample; costs not seen | [Weng, Emory 2026](https://etd.library.emory.edu/concern/etds/hm50tt39k) |
| Same, against | No informed shorting before bad news | NYSE 2005; earlier sample | - | [Serfling and Zhang 2011](https://www.ship.edu/globalassets/jbd/articles_archive/short_selling_and_earnings_announcements__evidence_from_nyse.pdf), [Daske, Richardson, Tuna](https://www.cis.upenn.edu/~mkearns/finread/daske.pdf) |
| **Borrow fee** | 162 anomalies: +0.15% a month before borrow fees, -0.02% after. Without the 12% of stock-dates with high fees there is no profit even before fees | July 2006 - Dec 2020 | **After borrow fees: zero** | [Muravyev, Pearson, Pollet](https://conference.nber.org/conf_papers/f184100/f184100.pdf), [summary](https://www.wealthmanagement.com/equities/do-short-sale-costs-explain-anomaly-returns) |
| **Call minus put implied volatility** | Top minus bottom fifth: more than 1.5% over the 2-day window; stronger with liquid options and illiquid stocks | Not seen; published 2014 | Gross | [Atilgan 2014](https://research.sabanciuniv.edu/id/eprint/24514/) |
| Why options predict | Consistent with implied volatilities carrying the stock borrow fee, not private information | Published 2025 | The fee limits the profit | [Muravyev, Pearson, Pollet, JFE 2025](https://ideas.repec.org/a/eee/jfinec/v172y2025ics0304405x25001618.html) |
| Option signals, against | Skew and spread predict better right before events only for **unscheduled** news | Published 2012 | - | [Jin, Livnat, Zhang 2012](https://econpapers.repec.org/RePEc:bla:joares:v:50:y:2012:i:2:p:401-432) |
| **Announced date postponed** | -2.44% against the market over the 3 days around the print | Not seen; report of June 2019 | Gross; vendor study | [S&P Global 2019](https://www.spglobal.com/market-intelligence/en/news-insights/research/the-dating-game-decrypting-the-signals-in-earnings-report-dates) |
| Date moved forward against back | About 2.6 points in the month after the revision. Prices take it in at the announcement itself | Not seen; published 2018 | Gross | [Johnson and So 2018](https://econpapers.repec.org/RePEc:cup:jfinqa:v:53:y:2018:i:06:p:2431-2464_00), [data vendor's page](https://wallstreethorizon.com/news/So) |
| **Lottery-like stocks** | +0.52% in the 5 days before; that gap reverses by 0.80% in the 5 days after (the 0.80% is from the 2018 draft) | Not seen; published 2020 | Gross | [Liu, Wang, Yu, Zhao 2020](https://econpapers.repec.org/RePEc:eee:jfinec:v:138:y:2020:i:3:p:789-817) |
| Anomaly signals in general | Six times larger on earnings days | 1979-2013 | Gross | [Engelberg, McLean, Pontiff 2018](https://econpapers.repec.org/RePEc:bla:jfinan:v:73:y:2018:i:5:p:1971-2001) |
| The same signals, net | Average anomaly 4 bps a month after spreads and publication; the best about 10; combinations about 20 | 204 anomalies | **Net of spreads, post-publication**; excludes borrow and price impact | [Chen and Velikov 2023](https://econpapers.repec.org/RePEc:cup:jfinqa:v:58:y:2023:i:3:p:968-1004_2) |
| **Earlier reporters in the industry** | The market over-reads them and corrects at the late reporter's own print. Later work: only in the early years; insignificant with sector ETF ownership | Published 2008; decay 2015 | Decayed | [Thomas and Zhang 2008](https://econpapers.repec.org/RePEc:bla:joares:v:46:y:2008:i:4:p:909-940), [Chung, Hrazdil, Trottier 2015](https://econpapers.repec.org/RePEc:eee:jbfina:v:60:y:2015:i:c:p:153-167) |
| **Customers that reported first** | The supplier's own print return is negatively related to its earlier reaction to the customer: an over-reaction | Published 2014 | Gross | [Review of Accounting Studies 2014](https://link.springer.com/article/10.1007/s11142-014-9293-8). Other work finds under-reaction in the days after ([1,083 pairs, 1983-2011](https://core.ac.uk/download/395373381.pdf)) |
| **Alternative data** (car-park images) | 4% to 5% over 3 days, a co-author's quote, on 44 large retailers | Published 2024 | Gross; data cost not counted | [Haas news](https://newsroom.haas.berkeley.edu/how-hedge-funds-use-satellite-images-to-beat-wall-street-and-main-street/), [paper](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/on-the-capital-market-consequences-of-big-data-evidence-from-outer-space/2F5F99D68D1F8940F61578F198D6C005) |
| **Insider trades** | Insiders with a record of profitable trades before prints: over 1% a month, value-weighted. This is a monthly return, **not** an announcement return | To 2014 | Gross | [Ali and Hirshleifer 2017](https://econpapers.repec.org/RePEc:eee:jfinec:v:126:y:2017:i:3:p:490-515) |
| **Predictable analyst errors** | Fundamentals-based forecast above consensus means a likely beat, and returns follow. No announcement-window size seen | Published 2013 | Not seen | [So 2013](https://econpapers.repec.org/RePEc:eee:jfinec:v:108:y:2013:i:3:p:615-640) |
| Crowd forecast against consensus | 0.592% a month | Not seen; hosted by the vendor | Gross | [Bliss](https://webcf.waybackmachine.org/web/20210811085050/http://com.estimize.public.s3.amazonaws.com/papers/Barbara%20Bliss%20-%20University%20of%20San%20Diego%20-%20The%20Value%20of%20Crowdsourcing%20-%20Estimize%20-%20July.pdf) |
| **Seasonal quarters** | 65 bps a month in a company's strongest quarter against 31 in its weakest | Published 2017 | Gross | [Chang, Hartzmark, Solomon, Soltes 2017](https://econpapers.repec.org/RePEc:oup:rfinst:v:30:y:2017:i:1:p:281-323.) |
| Ceiling for any forecast | **With** the release and the call in hand, frontier models explain up to 15% of the return variation; the surprise alone about 5% | Q4 2025, nearly 2,000 prints | Not a pre-print forecast | [Koijen and Levy 2026](https://bfi.uchicago.edu/working-papers/assessing-the-benefits-of-optimized-agentic-ai-systems-for-asset-pricing/) |

### Three things the table adds up to

- **Skew, option spread, short interest and "hard to borrow" may be one signal.** If so, they
  should not be counted as four confirmations, and the profit sits where the short is expensive.
- **Date changes are the cleanest idea**, because the return arrives at the print and the short
  is held one night. It needs the date as first announced, which we do not store.
- **The last row bounds expectations.** If reading the release itself explains 15% of the
  variation (a correlation of about 0.39), a correlation of 0.05 to 0.10 before the print is a
  realistic hope.

## A quick check on our own days

`pre_event_signals_quick.py` tests ten signals, signs fixed from the papers first. Discovery days
only; the December holdout was not used. Measure: within-day rank correlation, positive = the
papers' direction. Intervals resample days; p flips the sign of whole days. The table is the
traded window (`mv_strategy`). These signals do not depend on the prompts, but v2 is shown apart.

| Signal, literature direction | v3 correlation (95%), p | names / days | v2 correlation, p |
|---|---|---|---|
| High 20-day volatility is worse | **+0.145 (0.053 to 0.247), 0.012** | 361 / 20 | +0.062, 0.31 |
| Near the 52-week high is better | +0.120 (-0.005 to 0.258), 0.10 | 361 / 20 | +0.007, 0.94 |
| Last reaction repeats | +0.118 (-0.027 to 0.263), 0.14 | 296 / 19 | -0.050, 0.60 |
| Later than last year is worse | +0.026 (-0.100 to 0.144), 0.69 | 235 / 18 | +0.056, 0.56 |
| Same quarter last year repeats | +0.018 (-0.124 to 0.176), 0.82 | 243 / 19 | +0.038, 0.84 |
| Over-read of industry peers corrects | +0.006 (-0.088 to 0.100), 0.90 | 314 / 20 | +0.023, 0.75 |
| Put/call open interest is worse | -0.016 (-0.135 to 0.104), 0.81 | 312 / 19 | +0.196, 0.04 |
| Expensive puts (skew) are worse | -0.066 (-0.219 to 0.087), 0.42 | 184 / 19 | -0.018, 0.91 |
| 5-day run-up reverses | -0.083 (-0.176 to 0.026), 0.14 | 361 / 20 | -0.159, 0.04 |
| 20-day run-up reverses | -0.115 (-0.232 to 0.002), 0.085 | 361 / 20 | +0.004, 0.95 |

- **Tries:** 10 signals x 2 outcomes x 3 samples = 60 correlations, 4 premium means, 6
  date-change means, then one volatility follow-up. Nothing clears a correction for ten.
- **Skew has the wrong sign**, more so close to close (v3 -0.169, p 0.056). Do not add it as a
  reason to short.
- **The run-up tends to continue rather than reverse** in this sample.
- **Long every name:** v3 -0.46% a name (95% -1.78 to 0.91; median -0.98; 374 names, 23 days),
  v2 +0.35% (-1.00 to 1.96; 186 names, 11 days). No premium.
- **Date moved at least 6 days against last year:** earlier beats later in both samples (v3
  +1.30% on 12 names against -1.40% on 38; v2 +2.19% on 27 against +1.31% on 10). Right sign,
  far too few names, and only a proxy for a postponed date.

### The volatility result, looked at once more (`pre_event_signals_vol.py`)

Within-day thirds on 20-day volatility, traded window, gross:

| | v3 | v2 |
|---|---|---|
| Calm third: mean, median | +1.21%, +0.32% (111) | +1.05%, +0.68% (58) |
| Volatile third: mean, median | -1.67%, -2.31% (130) | -0.61%, -0.32% (66) |
| Difference (95%, days resampled) | **+2.87 (0.24 to 5.64), 23 days** | +1.66 (-0.74 to 4.07), 11 days |
| Without the 3 largest moves | +2.74 | +0.80 |

Beside the panel's own call at `panel_pct` >= 60, on v3: longs in volatile names -3.93% (19),
shorts in volatile names +5.36% (30), longs in calm names +3.32% (16), shorts in calm names
+1.97% (17). On v2 volatile longs were flat (+0.13%, 21). These cells are small and were read
after the signal was found. The volatile short is also where borrowing is dear or refused, so
**the usable half is not buying volatile names**, which costs nothing.

## Exact hypotheses, cheapest first

Write each down before opening December or running it forward. One primary test each.

- **P1, volatile longs (we have the data).** Among names with `panel_pct` >= 60 and side +1, the
  mean `ret_strategy` of the day's most volatile third is below that of the other two thirds.
  Third cut within the day over all ranked names on `realised_vol_20d`. One-sided 5%, days
  resampled. Test once on v3_dec, then forward. If it holds: halve or skip those longs.
- **P2, volatility as the free control (we have the data).** The within-day correlation of
  `-realised_vol_20d` with `mv_strategy` is above zero on v3_dec, and `panel_pct_signed` still
  correlates after removing it. If the second part fails, the panel is partly re-selling a free
  number.
- **P3, borrow status (cheap addition).** Store `shortable`, `easy_to_borrow` and short interest
  as a share of float for **every** ranked name; today `easy_to_borrow` is filled for 13 of 560
  rows. FINRA publishes short interest free, twice a month, on the
  [7th business day after settlement](https://www.finra.org/finra-data/browse-catalog/equity-short-interest).
  Test: names not easy to borrow, or in the top fifth of short interest, return less than the
  rest of the same day. Expected size 0.6 to 1.5 points, so this is a 6 to 12 month collection.
- **P4, real date changes (cheap addition).** Save a daily copy of the earnings calendar for the
  next 45 days. Label a name *postponed* if a company-confirmed date later moved back by at least
  one trading day, *advanced* if it moved forward. Test: postponed below the rest over
  `mv_close`. At -2.44 points it needs about 330 postponed names, and postponements are rare, so
  begin storing now. Until then give the searcher the fact as evidence, not as a rule.
- **P5, options only beside the fee.** Retest skew only after P3 exists, on easy-to-borrow names.
  Prediction from the 2025 paper: about zero. If so, drop skew from the judges' packs.

**Not worth building:** long every reporter, industry-peer reversal (decayed, and +0.006 here),
insider trades as a one-night signal (the evidence is monthly), bought alternative data.

## Unfinished

- No paper opened, so table-level sizes, t-values and most sample periods are missing. First to
  open: Johnson and So 2018 (the share earned in the announcement window) and Muravyev, Pearson,
  Pollet 2025 (what is left on easy-to-borrow names).
- No announcement-window study with an all-post-2015 sample **and** full costs was found for any
  signal. Weng 2026 comes closest on sample; its sizes were not visible.
- Analyst revisions just before the print: no clean effect size found.
- The December holdout was left alone on purpose.
