# What drives the reaction to an earnings report, beyond the headline surprise

Literature track of the December 2026 deep dive, written 2026-12-24.

**How far to trust the sources.** WebFetch could not reach any outside host I tried (core.ac.uk,
openaccess.city.ac.uk, arxiv.org, haslam.utk.edu, archive.nyu.edu), so I stopped trying. Every
paper below was read through search results only: abstracts and excerpts as the search tool reported
them, never the full text or a table. Treat all literature numbers as **snippet only** and check the
paper before building on one. "Not seen" means the search did not show it, not that the paper lacks it.
No search was refused for a budget or a rate limit.

## Short answer

1. The headline surprise explains little. Even someone who knew the size of the earnings surprise in
   advance would have gained on at most 62% of names.
2. Guidance and sales explain more than reported EPS. The strongest single item is the sales guide for
   the next quarter.
3. With everything known *after* the release, the best models explain roughly 15-20% of the variation
   in returns. Before the release only a fraction of that is available.
4. The bar that matters is not the published consensus. The market already expects the habitual beat.
5. The known pre-release signals are worth roughly 1.3 to 1.6 points between extreme groups, before
   stock trading costs, in older samples. Three of them do not show their published sign in our data.

## 1. How much can be explained at all

| Information used | Result | Sample | Out of sample / after costs | Source |
|---|---|---|---|---|
| Size of the EPS surprise, known in advance | Highest chance of a gain on one firm: **62.2%** | Annual earnings, First Call, 1992-97 | In sample; before costs | [Kinney, Burgstahler and Martin 2002, abstract listing](https://academicnewsletter.sufe.edu.cn/node/20971) |
| Same study, sign of the surprise | About 45% of names move against the surprise. 43% of beats fell, 46% of misses rose (seven days around the release) | same | same | [journal listing](https://ideas.repec.org/a/bla/joares/v40y2002i5p1297-1329.html), [press release](https://newswise.com/articles/earnings-surprise-does-not-affect-stock-price-changes) |
| 13 item surprises (sales, guidance, cash flow, EPS) | Adjusted R² **about three times** that of the EPS surprise alone. Levels not seen | FactSet and I/B/E/S; period not seen | In sample | [Hand, Laurion, Lawrence and Martin 2022](https://ideas.repec.org/a/spr/reaccs/v27y2022i4d10.1007_s11142-021-09597-6.html) |
| Call transcript plus surprise, read by language models | R² from **8%** (standard benchmarks) to **close to 20%** (best optimised system) | Evaluated on the last quarter of 2025 only | Out of sample, but explains the *same-day* move with post-release text; not a trade | [Koijen and Levy 2026, NBER w35431](https://www.nber.org/papers/w35431), [BFI version](https://bfi.uchicago.edu/wp-content/uploads/2026/07/BFI_WP_2026-100.pdf) |
| Text of the press release | Explains the announcement-day move about as well as the earnings surprise; priced by the open, so not profitable after release | 138,000+ releases, 2005-2023 | Authors say no profit unless leaked | [Wu et al. 2025, arXiv 2509.24254](https://arxiv.org/abs/2509.24254) |

**What this means for a trader (my arithmetic, assuming normal returns).** Our traded window has a standard
deviation of 12.5 points, or 8.7 when the fat tails are ignored (374 v3 names). A signal with
correlation r has R² = r².

| R² | Correlation | Right on all names | Right on its top 20% | Gross return per top-20% trade | Names needed to detect it (80% power) |
|---|---|---|---|---|---|
| 1% | 0.10 | 53% | 57% | +1.6 to +2.3% | 780 |
| 2% | 0.14 | 55% | 60% | +2.2 to +3.2% | 390 |
| 4% | 0.20 | 56% | 64% | +3.0 to +4.4% | 195 |
| 8% | 0.28 | 59% | 70% | +4.4 to +6.3% | 100 |
| 20% (reads the release first) | 0.45 | 65% | 81% | +6.8 to +9.8% | 40 |

The 62.2% ceiling corresponds to a correlation near 0.37, or an R² near 14%. A pre-release method that
claims to be right on more than 60% of **all** names is therefore claiming nearly as much as knowing the
EPS number. A within-day correlation of 0.10-0.15 is a realistic goal, and it only shows itself after
400-800 names. The counts treat names as independent; days are correlated, so the real need is higher.

## 2. Which parts of the release move the stock

- **Guidance and sales come first.** In order: next-quarter sales guidance, reported sales, full-year EPS
  guidance, reported EPS. These four give about half of the gain in R². No balance sheet or expense item
  matters. [Hand et al. 2022](https://ideas.repec.org/a/spr/reaccs/v27y2022i4d10.1007_s11142-021-09597-6.html)
- **EPS can drop out.** One study finds *no* link between the "street" EPS surprise and the reaction once
  other surprises (revenue, net income, EBITDA) are included.
  [Bilinski 2024](https://openaccess.city.ac.uk/id/eprint/33655/1/the%20other%20surprises%2027.08.24_full_autor_details.pdf). Size and sample not seen.
- **Guidance given with earnings beats earnings news.** The link with returns is stronger for guidance
  news than for the earnings themselves. [European Accounting Review 2018](https://econpapers.repec.org/RePEc:taf:euract:v:27:y:2018:i:1:p:105-128).
  About 80% of forecasts come bundled with the release in one sample
  ([Wharton working paper](https://accounting.wharton.upenn.edu/wp-content/uploads/2015/04/MS_11072017_wharton.pdf)).
- **Reactions have grown, partly for this reason.** From 2001 to 2016 the response rose, and concurrent
  guidance, analyst forecasts and line items explain part of it, not all.
  [Beaver, McNichols and Wang 2020](https://ideas.repec.org/a/eee/jaecon/v69y2020i1s0165410119300394.html)
- **Tone of the call matters, but arrives after the release.** Tone predicts abnormal returns and volume,
  and dominates the surprise over the next 60 trading days.
  [Price, Doran, Peterson and Bliss 2012](https://ideas.repec.org/a/eee/jbfina/v36y2012i4p992-1011.html). Coefficients not seen.
  We leave at the next open or at 13:00, so this could matter for exits, not for our entry.

## 3. The bar: whispers, habit and the walk-down

- **The habitual beat is no longer paid.** The mean EPS surprise went from −1/−2 cents (1990s) to +1/+2
  cents (2010s), while the average announcement return fell from **+0.30% to −0.30%**. A forecast of the
  surprise built from past errors and peers' errors tracks what the market expects.
  [Heater, Liu, Tan and Zhang, SSRN 3853030](https://papers.ssrn.com/abstract=3853030). Raw evidence that
  "they usually beat" is evidence about the bar, not about the move.
- **A second consensus can take the reward away.** The premium for beating the sell side disappears when
  the firm misses the crowd's number (Estimize).
  [Schafhäutle and Veenman 2024, repository](https://dare.uva.nl/id/9a3a84bc-90aa-4dd4-b9ca-8a27e96ad7c5?page=1031) (this finding came from the
  2023 seminar version). With five or more contributors, the crowd number explained three-day returns
  better than the sell-side one ([summary of Jame et al. 2016](https://alphaarchitect.com/2017/06/26/academic-research-insight-the-value-of-crowsourced-earnings-forecasts/)).
- **Whispers** were more accurate than First Call, but tended to be too high.
  [Bagnoli, Beneish and Watts, AAII article](https://www.aaii.com/journal/article/earnings-expectations-how-important-are-the-whispers-) (1999 paper). No return numbers seen.
- **Walk-down.** Beating or meeting earned almost **3%** more over the *quarter*, given the quarter's
  earnings ([Bartov, Givoly and Hayn 2002](https://ideas.repec.org/a/eee/jaecon/v33y2002i2p173-204.html)). That is not the announcement
  return, and one search excerpt of the later walk-down paper says the reward later disappeared.
- **The tradable version.** Firms likely to manage expectations down earn *less before* and *more during*
  the announcement. [Johnson, Kim and So 2020](https://econpapers.repec.org/RePEc:oup:rfinst:v:33:y:2020:i:10:p:4580-4626.). Size and costs not seen.

## 4. Positioning and price signals known before the release

| Signal | Published effect | Sample | Costs | Source |
|---|---|---|---|---|
| Call options dearer than matched puts | Top minus bottom fifth: **more than 1.5 points** in two days | not seen | Not seen; stronger where options are liquid and the stock is not | [Atilgan 2014](https://econpapers.repec.org/RePEc:eee:jbfina:v:38:y:2014:i:c:p:205-215) |
| Good reaction last quarter, firms with active options | Top tenth *lags* the bottom tenth by **1.59 points** at the next print (an earlier draft says 1.29) | 1996-2010 | Not seen | [Milian 2015](https://ideas.repec.org/a/bla/joares/v53y2015i1p175-220.html), [draft](https://benny.aeaweb.org/conference/2014/retrieve.php?pdfid=731) |
| Move in the days before the print | Short-term reversal **six times** as strong as in normal periods | not seen | Not seen; it is pay for providing liquidity | [So and Wang 2014](https://ideas.repec.org/a/eee/jfinec/v114y2014i1p20-35.html) |
| Short selling | **Papers disagree.** Heavier abnormal shorting goes with lower returns after the print; another study finds no sign that shorts anticipate bad news | first: not seen; second: not seen | Not seen | [2014 study](https://ideas.repec.org/a/eee/jfinin/v23y2014i2p255-278.html), [Daske, Richardson and Tuna](https://www.cis.upenn.edu/~mkearns/finread/daske.pdf) |
| Just being due to report | 9.9% a year abnormal in one study; another says the US premium vanished after the 2004 8-K rules (weekly portfolio return 23.9 bp lower) | see papers | Not seen | [Savor and Wilson 2016](https://www.econbiz.de/Record/earnings-announcements-and-systematic-risk-wilson-mungo/10011426694), [Heitz et al. 2020 draft](https://www.iimb.ac.in/ARC2020/Papers/The_Disappearing_Earnings_Announcement_Premium.pdf) |
| ~97 known anomalies together | Returns **six times** higher on earnings days | not seen | Not seen | [Engelberg, McLean and Pontiff 2018](https://ideas.repec.org/a/bla/jfinan/v73y2018i5p1971-2001.html) |

I found no paper that forecasts the reaction from *pre-release* text with a clean date cut-off, the closest
thing to stage E-P. The published R² figures therefore cannot be used as our target.

## 5. Quick check against our own data

`reaction_drivers_checks.py` (output in `reaction_drivers_checks.txt`). Discovery days only; the December
holdout was not opened. Signs were fixed from the papers first. Figures are within-day rank correlations
with the raw stock move, with a 95% day-bootstrap interval. **48 numbers were computed** (20 planned, 2 paired, 24
follow-up, 2 returns), so one interval that misses zero means little.

| Signal (predicted sign) | v2, traded window | v3, traded window | v3, close to close |
|---|---|---|---|
| Last reaction, optioned names (−) | −0.09 [−0.29, +0.14], 120 names, 9 days | **+0.14** [−0.04, +0.30], 207, 17 | +0.10 [−0.08, +0.26] |
| 5-day run-up (−) | **+0.16** [+0.03, +0.26], 183, 10 | **+0.08** [−0.03, +0.18], 361, 20 | +0.11 [−0.02, +0.21] |
| 25-delta put skew (−) | +0.02 [−0.21, +0.24], 110, 9 | +0.07 [−0.09, +0.22], 184, 19 | **+0.17** [+0.02, +0.31] |
| Searcher's guidance points (+) | −0.12 [−0.27, +0.07], 183, 10 | **+0.15** [+0.06, +0.23], 368, 20 | +0.09 [−0.02, +0.20] |
| Searcher's reported-quarter points (+, weaker) | −0.04 [−0.15, +0.09], 183, 10 | −0.07 [−0.19, +0.06], 368, 20 | −0.07 [−0.19, +0.05] |

- **The three price signals do not show their published sign in v3.** Run-ups continued instead of
  reversing, in both samples. Do not add any of them with the textbook sign. (Our skew is a 25-delta
  put-minus-call gap, not the matched-strike spread of the paper.)
- **Guidance beats the reported quarter, as the papers say, in v3.** The gap is +0.22 [+0.04, +0.41] on the
  traded window and +0.16 [−0.03, +0.34] close to close. In the top fifth by size, guidance points returned +4.9% gross per name
  [+0.7, +9.5], median +3.8%, 62% right, 79 names over 20 days; without the 3 largest moves +4.8%. Reported-quarter
  points returned −0.3% [−3.5, +2.9], 94 names over 21 days.
- **Reasons for caution.** v2 does not show it. The November half is weaker (+0.08 [−0.07, +0.19], 151 names,
  9 days) than the first half (+0.20). The first half overlaps the sample of `us-panel-v3-information`, which
  had already looked at evidence by line, so it is not independent. In November the searcher's *total* did
  better (+0.23) than guidance alone. The panel itself sits at +0.12 [+0.02, +0.21] on the same 368 names.

## 6. What to test, as exact hypotheses

Common rules: us-panel.v3 names only, one row per event, within-day Spearman weighted by names minus one, 4,000 day
bootstraps, `mv_strategy` as primary and `mv_close` as check. Report median and drop-3. State costs apart.

**Testable now, one shot on the December holdout**

1. **H1, guidance over quarter.** Correlation of the summed `expected_impact_pct` with
   `lands_on = guidance`, minus the same for `lands_on = reported_quarter`, is above zero. Passes if the interval excludes zero.
   Expect it to be underpowered: the discovery interval was ±0.18 on 20 days.
2. **H2, use in the panel.** The average of the within-day ranks of `panel_pct_signed` and the guidance sum
   correlates better than `panel_pct_signed` alone. Fixed equal weights, no fitting. Not run here.
3. **H3, run-up continues.** `run_up_5d` is *positively* related to the move. This is our own observation,
   against the literature, so it needs a sample it was not seen in.

**Testable with a cheap addition**

4. **H4, the expected beat.** Save consensus EPS and the last eight EPS surprises at the seal. Expected
   surprise = median of the firm's past surprises (as % of price). Prediction: it does **not** relate to the
   move, while the searcher's `print_vs_bar` *minus* that expected surprise relates better than `print_vs_bar` itself.
5. **H5, sales guide.** Split the guidance line into *next-quarter sales*, *full-year EPS* and *other*, and store
   the street's number beside the searcher's expected guide. Prediction: next-quarter sales has the
   highest correlation per point. The v3b `next_guide` block already asks for both numbers, in free text.
6. **H6, ceiling after the fact.** After each print, record actual sales, EPS and guide against consensus.
   Regress `mv_close` on the four surprises. This gives the ceiling *for our names* and separates two failures:
   wrong about the release, or right about it and wrong about the reaction. **This is the most useful addition**,
   because it says whether to fix the search or the sizing.
7. **H7, matched-strike spread.** Save call minus put implied volatility at the same strike and expiry, 
   weighted by open interest. Prediction: positive, on names with an at-the-money option spread below 10% of mid.
   At 1.5 points between fifths it would need several hundred optioned names.

**Not worth building:** a short-interest signal on its own (papers conflict), an announcement-premium tilt
(reported gone in the US), a call-tone model for the entry (the tone arrives after we are in).

## 7. Unfinished

- No full text was read; R² levels, sample periods and costs marked "not seen" are still open. Hosts to allow: the five named above.
- No figure found for the share of the move that comes from the call rather than the release, or for the size of a
  whisper-based or expectation-management trade.
- Net returns were not computed: the dataset has no stock spread.
