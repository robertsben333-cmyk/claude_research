# Language models as forecasters: what the evidence to late 2026 says

Written 24 December 2026.

**How far to trust this.** `arxiv.org` and `bfi.uchicago.edu` could not be reached from this session, so I opened no paper. Every number from a paper comes from a search excerpt of its abstract or tables, and I have not checked sample details behind it. Numbers from secondary write-ups are marked. "Our data" means I computed it (`llm_forecasting_check.py`, output in the `.txt` beside it), on run days to 30 November only. December was not used.

## Answer

1. **More judges on the same evidence buy almost nothing. Different evidence is what pays.** Our four judges are worth about 1.3 independent votes. The studies that show a real gain from several models give each one different information.
2. **Aggregation is worth a few percent of forecast error, not a new edge.** Averaging ten runs cut the error score by 3.6% in the best-documented system. No study I found shows an aggregation trick turning a weak stock signal into a strong one.
3. **Do not push our probabilities outward.** Studies on event questions recommend it. On our names it makes the forecast worse or no better.
4. **I found no study that does what we do**: forecast the direction of an earnings reaction before the release, after the model's cutoff, net of costs. The nearest good results use the release itself or trade the first day after news.
5. **Leakage is large enough to explain most published trading results.** Only our forward days count as evidence.

## 1. Look-ahead leakage

| finding | effect | sample, costs | source |
|---|---|---|---|
| Trading agents collapse after the model's cutoff | One of the more leak-resistant of five systems still lost 56% of its Sharpe ratio; most then fail to beat a random baseline | GPT-4o, cutoff October 2023, before against after; costs not seen | [Profit Mirage](https://arxiv.org/abs/2510.07920) |
| Models forecast best on the firm-dates they remember | The link between recall and accuracy disappears after the cutoff. Much of the "works better in small caps" result is memory | headlines to next-day return, and calls to investment; no trading | [Gao, Jiang, Yan](https://arxiv.org/abs/2512.23847) |
| A date filter on web search does not work | 71% of questions returned a page with later information, 41% the answer itself. Error score 0.10 with leaked pages, 0.24 without | 393 resolved questions, Google `before:` | [Temporal Leakage, ACL 2026](https://arxiv.org/abs/2602.00758) |
| A counter-example | Models trained only on data up to each date find the bias "modest" for news-based returns | not seen | [Chronologically consistent models, 2025](https://arxiv.org/abs/2502.21206) |

**For us.** Live runs are clean of this by construction. Re-judging old names is not:
- A newer model may have seen the outcome. The model running this session states an October 2026 cutoff, so it must not re-judge October names.
- `CLAUDE.md` quotes outcomes and is loaded into every agent, so it leaks into any re-judge inside this repo.
- A model given no evidence already ranked our named backtest names at +0.17 (p 0.11, `snap-juror-backtest/`).

## 2. Several models against one

| finding | effect | sample | source |
|---|---|---|---|
| Averaging repeated runs of one system | Brier score 0.1182 for one run, 0.1140 for the mean, 0.1138 median, 0.1142 trimmed mean: **3.6% better**, and the choice of average does not matter | event questions, 10 runs | [AIA Forecaster](https://arxiv.org/abs/2511.07678) |
| A panel of nine frontier judges | About two independent votes. The best single judge matched or beat the panel, by 2.5 and 6.5 points on two sets; the panel led by 0.2 on the third | text-judgement tasks, not forecasts | [Nine Judges, Two Effective Votes](https://arxiv.org/abs/2605.29800) |
| Models agree when wrong | 60% of the time, where chance gives about 33%. Better models have more correlated errors, also across companies | over 350 models, ICML 2025 | [Kim et al.](https://arxiv.org/abs/2506.07962) |
| Three models giving trading calls | Worth 1.03 votes. Majority right 62.0%, where independent votes would give 67.7% | period not seen; returns share one outcome, which inflates this correlation | [Unanimously Bullish](https://arxiv.org/abs/2611.38503) |
| Trained combination of three "lenses" on one filing | Balanced accuracy 0.561 or 0.566 for the best single reader, 0.606 to 0.612 combined (versions differ). Beats majority vote | 18,420 or 9,860 US filings by version; next-day direction **after** the filing; no costs seen | [Kirtac](https://arxiv.org/abs/2603.20965) |
| Trained combination on event questions | Beats every single model and every simple average, by using different errors. A live prediction market still beats all of them | 94 questions after every model's cutoff | [Wisdom of LLM Crowds](https://arxiv.org/abs/2607.18269) |

**Our data.**

| four live judges | v2, 186 names, 11 days | v3, 372 names, 23 days |
|---|---|---|
| correlation of their percentiles | 0.84 [0.80, 0.89] | 0.82 [0.79, 0.85] |
| correlation of being right or wrong | 0.73 [0.65, 0.82] | 0.67 [0.62, 0.73] |
| effective votes out of 4 | 1.25 [1.16, 1.35] | **1.33 [1.26, 1.40]** |
| right when all four agree on direction | 43% [35, 53] | 52% [46, 60] |

All four agree on direction for two names in three, and it tells us nothing about being right. (Intervals resample days. Direction is close to close.)

## 3. Debate, supervisors and split evidence

| finding | effect | sample | source |
|---|---|---|---|
| **Give each agent a different part of the evidence, then let them exchange reasons** | **Brier 12 to 18% better** than the best single or multi-agent baseline, accuracy up 4 to 8 points. Without the split, most of the gain disappears: with identical evidence the agents herd | 375 prediction-market questions | [Diverse Evidence, Better Forecasts](https://arxiv.org/abs/2607.01661) |
| Different models review each other's forecasts | Log loss down 0.020, about 4% (p 0.017), only for different models. Three copies of one model gain nothing | 202 Metaculus questions, one of four designs tested | [Schneider, Schramm](https://arxiv.org/abs/2512.22625) |
| A supervisor that searches again where forecasts clash | The authors call it substantially better than the mean; I could not see the number | event questions | [AIA Forecaster](https://arxiv.org/abs/2511.07678) |

These two results conflict on shared evidence: the second found its gain exactly there. Both agree that copies of one model add nothing.

**For us.** All four judges read the same pack, the design the first study found close to useless. Our own numbers point the same way: judges inside one stage correlate 0.82, while stages with their own search correlate 0.60 to 0.70 (`tracks/combination/`). But the combination track found no gain from averaging those stages, so lower correlation alone is not enough.

## 4. Calibration and extremising

- Pushing the average probability outward (log-odds times 1.73) is standard on event questions, because models hedge toward 50% ([AIA Forecaster](https://arxiv.org/abs/2511.07678), [Logically Consistent Accurate Forecasts](https://arxiv.org/abs/2611.17735)). It corrects under-confidence and needs a real signal to amplify.
- For market forecasts the error runs the other way. Five models forecast the Nasdaq-100 live from September 2025 to November 2026: their 80% ranges held only 67%, 60% and 57% of outcomes at 1, 5 and 21 days, and they chased trends ([Liu](https://arxiv.org/abs/2612.04972), 32,527 forecasts).
- **Our data.** Extremising by 1.73 changes the Brier score by +0.012 [+0.005, +0.020] in v2 and +0.004 [−0.001, +0.009] in v3; plus is worse. Our v3 average scores 0.2492, and saying 50% every time scores 0.2500.
- Two known biases do **not** show in our panel in v3. It is not too bullish (long share minus the share that rose: −0.5 points [−7, +6]), and it does not chase the 5-day run-up (within-day rank correlation 0.00 [−0.13, +0.10]).

## 5. Prompting and retrieval

- **Prompt wording barely matters.** 38 prompts on four models: the pre-registered main test found no prompt that helped. Mentioning base rates helped slightly; telling a model to reason in a Bayesian way hurt ([Schoenegger, Tetlock et al. 2025](https://arxiv.org/abs/2506.01578)).
- **The model matters more than the scaffolding**, says Metaculus from its own bots ([synthesis of 11 analyses](https://www.lesswrong.com/posts/a82q6yd8zKpYk56cF/ai-forecasting-in-2026-what-11-analyses-say)). Professionals led bots by 20.0 points in Q2 2025 and 0.26 in summer 2026, no clear winner.
- **Search and an explicit running belief both matter.** Removing either cost about 3 to 5 points on a 100-point accuracy index ([Murphy](https://arxiv.org/abs/2604.18576); the figures come from summaries that differ).
- **Market prices remain hard to beat.** Where markets are liquid, the market scored 0.1106 and the AI system 0.1258; mixing the two beat both ([AIA Forecaster](https://arxiv.org/abs/2511.07678)).

## 6. Stock returns specifically

| finding | effect | out of sample, costs | source |
|---|---|---|---|
| Reading the release and call to explain the reaction | Explained share up from about 8% (earnings surprise alone) to nearly 20%. Automatic prompt tuning mostly removed bias | Real time, about 1,850 announcements in Q4 2025 (count from a secondary write-up). **It sees the release, so it explains the move and does not forecast it** | [Koijen, Levy](https://www.nber.org/papers/w35431) |
| Nightly ranking of the Russell 1000 with live search | Top 20 earned 18.4 basis points a day, Sharpe 2.43. **Only winners could be picked**; the bottom names were ordinary | April 2025 to January 2026, live. Costs under 10% of the gain. A secondary write-up says a one-day delay leaves 1.6 basis points | [Chen, Pu](https://arxiv.org/abs/2601.11958) |
| News headlines, long minus short | 34 to 38 basis points a day, stronger in small stocks and after bad news. Strong for the first reaction, little drift, shrinking as use spreads | October 2021 to May 2024, after cutoff. Before costs; a secondary write-up says it is unprofitable at 20 basis points a round trip | [Lopez-Lira, Tang](https://arxiv.org/abs/2304.07619) |
| A deployed multi-agent stock picker | +2.18% a month against +1.15% (p 0.003) in the S&P 500; not significant in the S&P 100 (p 0.17) | 19 and 35 months, live signals; authors have a commercial interest; costs not seen | [Fatouros, Metaxas](https://arxiv.org/abs/2604.17327) |
| Models disagree about a stock | Higher disagreement, lower later returns; more drift after earnings in small firms | size not seen | [Cheng, Hu, Li](https://skbi.smu.edu.sg/sites/skbi.smu.edu.sg/files/2026-06/Day1_1115_Si%20Cheng%20(paper).pdf) |

**Our data against "only winners can be picked".** At `panel_pct` 80 or higher in v3, before costs, the opposite sign shows:

| side | names, days | mean | median | right | mean without the 3 largest moves |
|---|---|---|---|---|---|
| short | 37, 15 | +4.1% [−3.7, +10.2] | +6.7% | 68% | +6.6% |
| long | 21, 13 | +2.9% [−2.9, +7.9] | −2.3% | 43% | −0.8% |

Both intervals include zero, and v2 had shorts losing 2.2% (14 names). A market that fell would give the same picture. This is a question for December, not a rule.

## 7. What to test here

Ordered by expected value. Fix each rule before reading a result.

**H1. Split the evidence between the judges (best bet).** Give each judge the shared baseline plus a different, non-overlapping part of the findings, and average as now.
- *Cost*: no new search. Same four calls per name on packs we already build.
- *Step 1, about 10 run days*: the right/wrong correlation falls from 0.67 to 0.45 or lower. If it does not, stop.
- *Step 2*: within-day rank correlation with `mv_strategy`, paired by day against the live panel on the same names. Expect this to take many months: if skill per judge stayed equal, 0.67 to 0.45 is worth 13% more rank correlation, for example 0.11 to 0.12. Each judge also sees less, so skill per judge may fall.
- *Run it forward only*, on names after every judge's cutoff.

**H2. Send a supervisor only where the judges split.** On names at `panel_pct` 50 or higher where one or more judges take the other side, one agent reads all four reasonings, may search again, and must say who is wrong. Test: hit rate of its side against the panel's side on the same names. Null: no difference.

**H3. Never extremise.** December prediction: multiplying the log-odds of the pooled `p_up` by 1.73 does not lower the Brier score. If it holds, size positions from `panel_pct` as now and leave `p_up` alone.

**H4. Unanimity is not information.** December prediction: names on which all four judges agree on direction are right no more than 5 points more often than the rest. If it holds, no rule should require unanimity on direction.

**H5. Shorts against longs.** December prediction from our v3 data: at `panel_pct` 80 or higher, shorts beat longs **after subtracting the market's move on the same window**. The literature points both ways, so either outcome is useful.

**H6. Recall check for every re-judge.** Ask each judge model, from the ticker and date alone, what the stock did. Drop names it gets right with confidence, and report results with and without them. One short call per name, and it should come before believing any backtest that uses a newer model.

**Not worth doing**, on this evidence: more judges on the same pack, debate between copies of one model, more prompt wording trials, and trained weights. The trained combinations that worked had thousands of cases; we have 372 on v3, and the combination track already found fitted weights no better.

## What is unfinished

- No full text was read. First to open once `arxiv.org` is allowed: 2607.01661 (split evidence), 2511.07678 section 7.2 (supervisor numbers), 2611.38503 (why per-call and portfolio scoring disagree) and 2605.25894 (direction on earnings days from news before the release, whose accuracy I could not see).
- I tried 13 measures on each of the two samples in our data (26 numbers). None was tuned and none is corrected for the number tried.
