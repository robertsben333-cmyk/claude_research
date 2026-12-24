# Data that would improve the bar the market really holds

Written 2026-12-24. Question: which free or cheap data gives us a better measure of what the
market expects before a print, for US companies of $0.3-10bn, and may a robot use it?

**How far to trust this page.** Every page I tried to open was blocked (finnhub.io,
financialmodelingprep.com, papers.ssrn.com), so I stopped trying. **Every price, licence term and
paper result below comes from a search extract ("snippet only").** Read the live page before
paying or relying on a term. Our own counts come from files in this repo:
`data_sources_check.py`, output in `data_sources_check.txt`.

## Answer first

1. **Nothing we can buy cheaply has clean, recent evidence of predicting the print return after
   costs.** Papers show that estimates and guidance explain the reaction once the numbers are out.
   That makes them good for measuring the bar and for scoring us. It is not a promise of better calls.
2. **The gap in our data is the next guide, not the past quarter.** Our searchers find the street's
   number for the next quarter in 46% of names and the full year in 76%. In 38% of names they say
   the free sources disagree on the bar. The best paper found ranks the next-quarter sales guide first.
3. **Start free.** Alpha Vantage documents an estimates endpoint with analyst count and revision
   history. Its free tier of 25 calls a day would fit our 20 names a day. Whether the free tier
   includes that endpoint, and how well it covers small companies, is not verified.
4. **If a paid test follows, buy one month and measure coverage first.** Candidates: FMP Premium
   ($69 a month, estimates) or Benzinga guidance through Massive ($99 a month).
5. **Do not buy whisper numbers for the edge.** The whisper was above consensus in 27 of 31 names,
   so "above" says almost nothing, and it exists for only 19% of $0.3-2bn names.
6. **One thing to fix whatever we decide.** Earnings Whispers says scraping is not permitted, and
   its site is cited in 154 of our 284 v3b hunts. I cannot tell from the files how often a page was
   fetched and how often only a search result was read. The licensed route is $59.95 a month.

## What our searchers already get for free

All 284 v3b hunts, 24 run days. These are coverage counts; no outcomes are involved.

| Market cap | Names | Whisper number | Street, next quarter | Street, full year | Short interest | Usable option-implied move* |
|---|---|---|---|---|---|---|
| Under $0.3bn | 59 | 14% | 39% | 66% | 98% | 16% |
| **$0.3-2bn** | 73 | **19%** | **47%** | 77% | 99% | **52%** |
| **$2-10bn** | 60 | 58% | 53% | 80% | 98% | 79% |
| Over $10bn | 53 | 64% | 51% | 85% | 100% | 90% |
| All (39 without a cap) | 284 | 37% | 46% | 76% | 99% | 63% |

*Share of the 724 stage E-P names in `panel_all.csv`, a different and larger set.

"Free sources conflict" is a text match on the searcher's bar note over 538 v3 names: 41% at
$0.3-2bn and 36% at $2-10bn. I read a sample of 14 matches. Most were real conflicts, such as PTON
(EPS $0.14 at Benzinga against $0.30 at Earnings Whispers). A few concerned only the EPS or only
the forward bar. Short interest is not a gap.

## What the papers say each type of data is worth

| Data | Finding | Sample | Out of sample, after costs? | Source (snippet only) |
|---|---|---|---|---|
| **Guidance and line-item estimates** | 13 surprises explain 7.7% to 13.4% of the announcement return, depending on scaling, about three times the EPS surprise alone. Ranking: next-quarter sales guide, sales, annual EPS guide, EPS | 1990-2016, richest 2008-2016 | **No forecast.** It uses the released numbers | [Hand, Laurion, Lawrence, Martin 2022](https://lbsresearch.london.edu/id/eprint/1734/1/HLLM_SSRN_20210107.pdf) |
| Street EPS surprise | No link with the return once other surprises are included | Not seen; published 2025 | Same limit | [Bilinski](https://openaccess.city.ac.uk/id/eprint/33655/) |
| Guide cut against a beat | The loss from a guide cut is larger than the gain from a beat | Published 2010 | Same limit | [Rees and Twedt](https://psc.ky.gov/pscecf/2012-00221/rateintervention@ag.ky.gov/10252012f/Rees_and_Twedt_-_Earnings_Guidance_and_Beating_Analysts_Forecasts_-_2010.pdf) |
| **Whisper numbers** | More accurate than consensus, and a trade on them paid in the 5 days **before** the print | 943 forecasts, 1990s, mostly technology | Gross, in sample | [Bagnoli, Beneish, Watts 1999](https://www.purdue.edu/uns/html4ever/1998/9805.Watts.whispers.html) |
| Whispers, against | Later work: analysts are more accurate, though whispers add some information; another finds neither much better | Published 2011 and 2008 | - | [Brown and Fernando](https://ideas.repec.org/a/eee/jbrese/v64y2011i5p476-482.html), [Dewally](https://www.emerald.com/insight/content/doi/10.1108/19355181200800003/full/html) |
| Whispers, vendor's claim | Closer than consensus 69.7% of the time; beating the whisper gives +1.9% that day | Since 1999-2003 | Vendor claim, known only after the print | [Earnings Whispers](https://www.earningswhispers.com/about-whispers) |
| **Crowd estimates** (Estimize) | With I/B/E/S, 30 days before the print, closer than I/B/E/S alone 60% of the time | 51,012 forecasts | Gross; no print-window size seen | [Jame, Johnston, Markov, Wolfe 2016](https://scholar.smu.edu/business_accounting_research/92), [60% summary](https://alphaarchitect.com/2015/03/daily-academic-alpha-crowdsourced-alpha/) |
| Crowd estimates, coverage | 1,391 firms, median 4 contributors a quarter; firms larger than average | 2012-2015 | - | [AEA slides 2019](https://aeaweb.org/conference/2019/preliminary/powerpoint/5hr8ssNd) |
| **Phone and store traffic** | Within-quarter sales signal: 3.4% average excess return at the print | US retailers, about 50 million phones; published 2017 | Gross; data cost not counted | [Froot, Kang, Ozik, Sadka](https://www.nber.org/papers/w22366) |
| Card spending | Long-short 16% a year | Published 2022 | Reported net of trading costs, hypothetical, data cost not counted. **Not** a print return | [Gupta, Leung, Roscovan](https://alphaarchitect.com/2022/09/high-frequency-consumer-spending-dat/) |
| **Google searches for the product** | Rising searches predict positive sales surprises and higher returns around the print. No size seen | Data from 2004; draft of 2011 | Gross, old | [Da, Engelberg, Gao](https://www3.nd.edu/~zda/Google_Earnings.pdf) |
| Best-analyst estimate against consensus | Predicts the direction of the surprise | Vendor note of 2018 | Vendor claim; no independent test found | [StarMine](https://lipperalpha.refinitiv.com/?p=76938) |

Options, short interest, borrow fee and announcement dates are covered in `pre-event-signals.md`.

**How to read this table.** The 7.7% to 13.4% is what you explain after seeing the release. A
better consensus feed tells us where the bar was. It helps before the print only if we also know
which way the company will miss that bar.

## What it costs and what the terms say

Prices are per month unless stated. "Personal" means a private individual's own investing; none of
these licences covers a company or passing the data on.

| Source | What it adds | Price | Automated use | Coverage of $0.3-10bn |
|---|---|---|---|---|
| [SEC EDGAR](https://www.sec.gov/os/accessing-edgar-data) | The company's own guides, all history, word for word | Free | Yes, up to 10 requests a second | All US filers |
| [Alpha Vantage](https://www.alphavantage.co/documentation/) | EPS and sales estimates, **analyst count, revision history** | Free at [25 calls a day](https://qveris.ai/guides/alpha-vantage-pricing-alternative/?lang=zh); paid from $49.99 (third party) | It is an API; [terms](https://www.alphavantage.co/terms_of_service/) allow personal investment research | Not found |
| [FMP](https://site.financialmodelingprep.com/pricing-plans) | Estimates from Premium; transcripts only in Ultimate | [Premium $69, Ultimate $139](https://site.financialmodelingprep.com/api/pricing-md); yearly $49 and $99 a month | Personal. [Own key with an official connector, Claude included](https://site.financialmodelingprep.com/developer/docs/mcp-server); no model training | US, UK and Canada; no count found |
| [Benzinga through Massive](https://massive.com/partners/benzinga) | **Structured guidance**; earnings with estimates since 2011 | $99 per dataset | [Personal research with any tool](https://massive.com/legal/market-data-terms-of-service); an AI tool may process it only for you; no training | Not found |
| [Finnhub estimates](https://finnhub.io/pricing-stock-estimates) | EPS and sales estimates; transcripts separate | $75 or $200 per market | Personal | Not found |
| [Finnhub Open Estimate](https://www.finnhub.io/open-estimate) | One quarter ahead, one year back | Free for 10 estimates a month | A person must supply real estimates | Not found |
| [Earnings Whispers](https://www.earningswhispers.com/investors-sign-up) | Whisper number, consensus, preview | Investor $59.95; [Trader $199.95](https://www.earningswhispers.com/traders-sign-up); firm licence [$2,495](https://secure.earningswhispers.com/data) | [Scraping not permitted](https://www.earningswhispers.com/contact); subscriber API for own use | Vendor says about 4,500 companies, but see our 19% |
| [FINRA short interest](https://developer.finra.org/support) | Official position, twice a month | Free, 10 GB a month | API; [non-commercial, name the source](https://developer.finra.org/specific-terms-equity-data) | All listed names; we have it |
| [Interactive Brokers stock loan file](https://ibkb.interactivebrokers.com/article/2024) | **Borrow fee** and shares available, now | Free FTP; history seen only in the client portal | IBKR publishes the FTP steps; no licence text seen | Names IBKR lends |
| [Alpaca options](https://docs.alpaca.markets/us/docs/about-market-data-api.md) | Chain at a fixed time, trades and bars since February 2024 | Free indicative quotes; real quotes in the $99 plan | It is an API | Does not cure missing chains: 52% usable at $0.3-2bn |
| [ORATS](https://orats.com/data-api) | Implied move, last 12 earnings moves, chains since 2007 | $299 live tier; no cheaper price found | API | Not found |
| Ortex | Estimated daily short interest and fee | [Basic $49, third party](https://tapeboard.com/compare/best-short-interest-tools) | API exists; terms not seen | Not found |
| [Placer.ai](https://www.placer.ai/lp/pricing) | Store traffic | Quote only | By contract | Chains only |
| [Yahoo](https://legal.yahoo.com/xw/en/yahoo/terms/otos/index.html) | Estimates, prices | Free | **Terms bar automated collection** | - |

Two official fixes are not coming soon. The SEC moved the start of large-short reporting to
[January 2028](https://www.orrick.com/en/Insights/2025/12/SEC-Further-Delays-Securities-Lending-and-Short-Position-Reporting-Compliance).
I found no confirmed date for FINRA's public stock-loan data.

**What it costs against the account.** On $10,000, $60 a month is 0.6% a month and $138 is 1.4%.
That comes off the result before any trade. The free sources are free of this problem.

## Three quick checks on our own data

Discovery days only (to 30 November); the December holdout was not used for any outcome. Raw stock
move, traded window. Intervals resample whole days. **Eight comparisons in total.**

1. **Size of the whisper gap: nothing.** 31 whisper and consensus pairs, read by hand. Above
   consensus 27, equal 2, below 2; median gap 4.9%. Correlation with the move -0.10 (95% -0.67 to
   0.50; 21 names, 6 days). Far too small to conclude anything.
2. **"The real bar is below consensus": a lead, in the opposite direction from the easy-bar story.**
   Names where the searcher said this fell 6.7% on average (median -4.7%, 22 names) against roughly
   flat for the rest (62 names). Difference -7.1 points (95% -12.9 to -2.8, 8 days); without the
   three largest moves -5.0 (-10.2 to -0.5). Reasons for doubt: it is the best of eight
   comparisons, and stage E-P already leaned short on 17 of the 22. It is probably the same bearish
   evidence in another field and not a new signal.
3. **Names with conflicting free estimates: no difference shown.** At panel_pct 60 and higher the
   panel's return was 4.9% with a conflict (53 names) and 2.0% without (80 names). Difference +2.9
   points (95% -2.2 to +8.2, 21 days), and the medians point the other way. Paying for clean
   estimates therefore has no measured benefit yet.

## What to test, exactly

Outcome for all: `mv_strategy`, within-day rank correlation, interval by resampling days. A
correlation of 0.10 needs about 780 names for a fair chance (80%) of being seen, which is about 40
run days at 20 names. Names on one day are correlated, so the real need is higher.

| # | Hypothesis | Data | Direction fixed now |
|---|---|---|---|
| D1 | The change in next-quarter consensus over the last 30 days ranks the move | Alpha Vantage revision history, sealed at run time | Positive |
| D2 | Street next-quarter sales minus the last company guide's midpoint, in % of the guide, ranks the move | EDGAR for the guide, Alpha Vantage or FMP for the street | Negative: a street above the guide is a higher bar. Our earlier versions disagreed on this |
| D3 | Whisper gap minus the company's own median beat over four quarters ranks the move | Only if the Earnings Whispers licence is taken | Negative |
| D4 | `real_bar_vs_consensus` = below gives a lower move than the rest **among names with the same panel side** | Already in v3b hunts; no cost | Lower. Run it once on December and then forward |
| D5 | With 3 or fewer analysts, the panel's return at panel_pct 60 and higher differs from better-covered names | Analyst count | Two-sided |
| D6 | On short calls, return net of the borrow fee is lower where the fee is above 10% a year | IBKR file, stored daily from now | Lower |

**Order of work.** First, add one sealed block per name: consensus for this and next quarter,
analyst count, consensus 30 days ago, company guide midpoint, borrow fee. Record it and let nothing
rank on it. Second, run a coverage test on 40 names of $0.3-10bn before any subscription: buy only
if the feed has next-quarter sales for at least 80% of them, against 47-53% now, and matches the
issuer's own definition of adjusted EPS. Third, judge D1 and D2 after about 40 run days. If neither
interval clears zero, stop paying.

**Storage matters more than the vendor.** Most cheap feeds show today's consensus. Unless we save
what we saw before the print, no test can be done later without using numbers from the future.

## Not finished

- No paper or price page was read in full. Hosts to allow: finnhub.io, financialmodelingprep.com,
  alphavantage.co, massive.com, papers.ssrn.com.
- No vendor's coverage by company size was found, which is the number that matters most here.
- Extracts disagreed on whether Alpha Vantage's transcript endpoint is paid, and on Finnhub's top price.
- No current price found for Zacks, Estimize, Similarweb, Earnest or a personal I/B/E/S licence.
  Wall Street Horizon's price was not found either.
- No independent test found, after 2015 and after costs, of any of these feeds on print returns.
