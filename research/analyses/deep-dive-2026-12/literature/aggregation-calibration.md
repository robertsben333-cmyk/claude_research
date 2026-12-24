# Combining the four judges, calibration, abstention, and how long proof takes

Literature track, 2026-12-24. Question: does forecasting science offer a better way to
combine the four judges of stage E-P, and how many events do we need before we can say it
works?

**Source limit.** WebFetch could not reach arXiv or Wharton (not in this session's allowed
domains), so no paper was opened. Every literature number below was seen in a **search
snippet or a search summary, not in the paper**. "Not seen" means the number exists but I
could not read it. To finish the job, allow `arxiv.org` and `faculty.wharton.upenn.edu`.

**Own numbers** come from `aggregation_calibration_check.py` (output in
`aggregation-calibration-numbers.txt`): the discovery file only, v3 = run days 10-29 to
11-30, 374 names on 23 days, traded window, **gross of costs**, intervals from resampling
whole days. December was not opened.

## Short answer

1. The four judges are close to one judge: their scores correlate 0.82 on average.
   Cleverer averaging has almost nothing to work with.
2. Extremising (pushing the average probability away from 50) is the best-known trick, and
   it cannot help us pick names. It never changes a side or an order. On our data it does
   not improve the probabilities either.
3. Weights and "best judge" picks usually fail out of sample in the literature. Our data
   hold one striking exception, Opus 5 alone, which should get one fixed test on December
   and nothing more until then.
4. Abstaining is the idea with the best support, both in a finance study and in our data.
5. A 55% hit rate needs about 600 independent events to show at the ordinary 5% level. 60%
   needs about 150.

## What the literature says

| # | Finding | Effect and sample | Out of sample / costs | Source |
|---|---|---|---|---|
| 1 | Averages of human forecasts are too cautious, so push them outward. The reason is that each person holds different information, plus noise. | Direction only; Brier gains not seen. Related Good Judgment data: 2,300+ forecasters, 166 events, two years | Factor usually tuned on past questions; no trading | [Baron et al. 2014](https://econpapers.repec.org/RePEc:inm:ordeca:v:11:y:2014:i:2:p:133-145), [Satopää et al. 2014](https://econpapers.repec.org/RePEc:eee:intfor:v:30:y:2014:i:2:p:344-356), [data](https://projecteuclid.org/download/pdfview_1/euclid.aoas/1404229533) |
| 2 | Teams of superforecasters, who share information, need "very little or no extremizing". | Qualitative | n/a | [Satopää et al.](https://arxiv.org/pdf/1406.2148) |
| 3 | Pushing toward 50 is sometimes right. A Bayesian combination did so in 18% to 73% of cases, depending on the data set. | Several public data sets | Out-of-sample status not seen | [Lichtendahl et al. 2022](https://arxiv.org/abs/1705.02391v2) |
| 4 | Theory gives a fixed factor: 1.29 for 2 forecasters, 1.41 for 3, 1.62 for 10, 1.73 for many. | On 899 Metaculus questions: Brier 0.106 for the theory-based method, 0.111 for a tuned factor of 1.55 | The 1.55 was tuned on the same questions; blog test | [Neyman and Roughgarden](https://arxiv.org/pdf/2111.03153v2.pdf), [test](https://forum.effectivealtruism.org/posts/biL94PKfeHmgHY6qe/principled-extremizing-of-aggregated-forecasts) |
| 5 | For language-model forecasts, recalibration helps a little and the method hardly matters. | Brier 0.1071 trained in-distribution, 0.1076 with a fixed factor, 0.1104 trained on other data; log-odds extremising 0.1085. Uncorrected score not seen | Includes an out-of-distribution test; no trading | [AIA Forecaster 2025](https://arxiv.org/pdf/2511.07678) |
| 6 | Trimmed means are "slightly more accurate" than the mean and cut the risk of large errors; trim 10-30%. | "Slightly"; size not seen | Economic forecasts, no trading | [Jose and Winkler 2008](https://econpapers.repec.org/RePEc:eee:intfor:v:24:y:2008:i:1:p:163-169) |
| 7 | Estimated weights rarely beat equal weights. Few schemes did for growth and unemployment; more did for inflation. After correcting for many comparisons the authors warn against expecting it to last. | ECB professional forecasters | Pseudo out of sample; no trading | [Genre et al. 2013](https://econpapers.repec.org/RePEc:eee:intfor:v:29:y:2013:i:1:p:108-121), [Claeskens et al. 2016](https://econpapers.repec.org/RePEc:eee:intfor:v:32:y:2016:i:3:p:754-762) |
| 8 | A middle road: average only the judges with the best recent record (about five). | 90 archival data sets; effect not seen | Not seen | [Mannes, Soll and Larrick 2014](https://scholars.duke.edu/individual/pub1040384) |
| 9 | Dependent sources are worth far fewer independent ones; the ceiling is "remarkably low". | Theory | n/a | [Clemen and Winkler 1985](https://ideas.repec.org/a/inm/oropre/v33y1985i2p427-442.html) |
| 10 | Language models repeat each other's mistakes: when two are both wrong they give the same wrong answer 60% of the time on one leaderboard. Better models and models from the same company are more alike. | 350+ models, three data sets | n/a | [Kim et al. 2025](https://arxiv.org/abs/2506.07962v1) |
| 11 | What an extra model adds is difference, not skill. One model ranked third alone but got the most weight. | Metaculus AI benchmark; Brier not seen. Counter-example: seven similar models gained only 0.0047 Brier over the average member | Weights possibly fitted in sample | [Aitchison et al. 2026](https://arxiv.org/pdf/2606.29661), [soccer study](https://arxiv.org/pdf/2607.24573) |
| 12 | Twelve language models together matched 925 human forecasters. | 31 questions, three months. Too few to separate good from equal | Real future events; no trading | [Schoenegger et al. 2024](https://arxiv.org/abs/2402.19379) |
| 13 | Averaging works almost entirely by removing noise. Training and tracking of forecasters also worked largely through noise. | Multi-year US intelligence tournament | n/a | [Satopää et al. 2023](https://econpapers.repec.org/RePEc:eee:intfor:v:39:y:2023:i:1:p:470-485), [2021](https://ideas.repec.org/a/inm/ormnsc/v67y2021i12p7599-7618.html) |
| 14 | **Closest to our problem.** Trading only a model's confident news calls raised the Sharpe ratio by about 20%; its unconfident calls earned nothing. Confidence was read from the model's token probabilities. The confidence the model *states* gave no comparable gain. | Top confidence tenth about 64.5% right, lower groups below 50% (from one draft) | Period and cost treatment not seen; versions differ | [Chen, Didisheim and Somoza 2026](https://www.nber.org/papers/w34965) |
| 15 | In one stock-ranking preprint, an uncertainty layer worked as a guard against bad tails and not as a way to size positions: Sharpe 1.877 with it, 1.886 without. | One preprint | Cost model mentioned, not seen | [Sanderink 2026](https://arxiv.org/html/2603.13252v1) |
| 16 | Disagreement between forecasters often goes with lower accuracy, but not always; in some US survey cases it reverses. | Macro surveys | n/a | [New York Fed](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr808.pdf?la=en), [Philadelphia Fed](https://www.philadelphiafed.org/the-economy/macroeconomics/forecast-accuracy-and-forecaster-disagreement-in-the-survey-of-professional-forecasters) |
| 17 | With many strategies tried, a new one should clear t = 3 and not 2. A later critique finds that bar stricter than needed. | Review of published return factors | n/a | [Harvey, Liu and Zhu 2016](https://nber.org/papers/w20592) |

## What our own data say

**The judges are nearly one judge.** Average correlation of the signed percentiles is 0.82
(0.75 to 0.88), and 0.85 for their probabilities. As a rough equivalent, four such judges
remove as much noise as 1.15 independent ones. All four are wrong together on 31% of names;
independent judges with the same hit rates would do that on 5%. They read the same evidence
pack, so this was to be expected. The v3b stage (0.64) and stage H (0.60), which collect
their own evidence, are more different from the panel than any two judges are from each other.

**Averaging methods.** Eight ways to score a name, top 75 names each (20%):

| score | within-day rank correlation (95%) | top 20%, mean return (95%) | median | without 3 largest moves |
|---|---|---|---|---|
| mean percentile (live) | +0.12 (0.02, 0.22) | +2.5 (-0.6, 5.8) | +3.5 | +3.6 |
| median, same as trimming | +0.10 (0.00, 0.21) | +2.6 (-1.2, 6.2) | +3.5 | +3.7 |
| mean log-odds | +0.11 (0.02, 0.20) | +3.7 (0.9, 6.2) | +2.7 | +3.5 |
| all four agree, weakest score | +0.10 (0.01, 0.19) | +4.6 (1.9, 7.7) | +3.8 | +3.4 |
| Opus 5 alone | +0.12 (0.01, 0.24) | +6.2 (3.3, 9.1) | +5.1 | +5.0 |
| Opus 5.5 alone | +0.11 (0.01, 0.22) | +4.0 (0.1, 7.7) | +4.1 | +3.9 |
| Sonnet 5.5 alone | +0.08 (-0.02, 0.19) | +1.8 (-1.8, 5.4) | +3.3 | +2.6 |
| Fable 5.1 alone | +0.07 (-0.03, 0.16) | +3.0 (-0.5, 6.3) | +3.8 | +4.1 |

As rankers they are the same thing. The ways of *combining* do not differ measurably.

**Opus 5 alone is a lead, and only a lead.**
- For: its top 75 beat the live top 75 by 3.7 points a name (1.2 to 6.9; still 0.6 to 8.3
  after allowing for seven alternatives). It led in both halves of v3 (+5.2 and +7.2 against
  +1.6 and +3.6).
- Against: it was picked after seeing the table. On the v2 days it did nothing (-1.0 on 37
  names). Its overall ranking is no better than the panel's. Under the rule we would really
  trade (percentile 80 or higher) it made +6.4 on 76 names against +3.6 on 58, but **without
  the three largest moves the two are equal (+5.2 each)**.

**Extremising does nothing.** The best stretch factor was 0.65 on v3_dev and 1.05 on v3_nov;
the interval runs from 0.1 to 1.7. The panel's probabilities beat a coin by 0.0026 Brier,
and that interval includes zero (-0.009 to +0.003). The theory factor for four forecasters,
1.49 (my calculation; the formula reproduces the published 2, 3 and 10 forecaster values),
was slightly worse than leaving them alone.

**Abstaining.** Return rises with the score, by 0.46 points per 10 points of percentile
(0.0 to 0.9). Keeping everything pays +0.8 (-0.3 to 1.9), the top half +1.7 (0.0 to 3.3),
the top 30% +3.4 (0.8 to 5.9), the top 20% +2.5 (-0.5 to 5.7), the top 10% +4.8 (0.6 to
10.1, 37 names). It is not smooth, so there is no reason to move the cut from 80.

**Disagreement is no help.** At the same score, 10 more points of spread between judges goes
with +0.3 points of return (-1.0 to 1.3).

## How many events before we know

Names on one day were not measurably alike once signed by the panel (within-day correlation
about zero), so names can be counted nearly one for one. A market shock day would break that.

| true hit rate | events for 80% power, one-sided 5% | same, at t = 3 |
|---|---|---|
| 55% | 616 | 1,473 |
| 57.5% | 273 | 653 |
| 60% | 152 | 366 |
| 65% | 67 | 161 |

The top 20% gives about 3.3 names per run day, so 152 events take about 47 run days and 616
about 190. Testing the average return is no quicker: single returns in the top 20% have a
standard deviation of 17 points, so a true +3% a name needs about 200 names and +2% about 450.

Costs move the bar. With an average move of 8.8% and wins as large as losses, a 1% round trip
needs a 55.7% hit rate just to break even, and 1.5% needs 58.5%. These costs are examples; we
have not measured ours. **A 55% strategy would then lose money and still take 600 events to
diagnose.** Fills are worth measuring before aggregation is worth tuning.

## Hypotheses to test

Fixed now, before December is opened by this track. Traded window, net of whatever cost the
main study adopts, day bootstrap.

- **H1, Opus 5 alone (December, once).** Names with `|ep_opus5_pct_signed| >= 80`, side from
  its sign, return more per name than names with `panel_pct >= 80`. Pass: the difference is
  positive with a one-sided 95% bound above zero **and** still positive without the three
  largest moves. If only the point estimate is positive: keep logging, change nothing.
- **H2, agreement of all four (December, once).** Score = the weakest `|pct|` where all four
  agree, else 0; take as many names as the live rule. Same pass rule. Expected: no difference.
- **H3, independent evidence.** Among live selections, names where stage v3b (or stage H)
  has the same side return more than names where it does not. About 150 to 200 names with
  both views are needed. This is where the literature says a gain could come from.
- **H4, sampled confidence (cheap addition).** Run one judge five times on the same pack and
  use the share of runs on one side as its confidence. Prediction: that share separates right
  from wrong better than its stated `p_up`. It imitates finding 14 without token probabilities.
- **H5, no extremising.** A stretch factor of 1.49 on the mean log-odds does not beat 1.0 on
  Brier in December. Bookkeeping only; it cannot change a trade.

**Do not spend time on:** fitted judge weights, trimming (with four judges it is just the
median), extremising, spread penalties, or a fifth judge reading the same pack.

## Count of variants

About 20 outcome comparisons: 8 scores, 5 stretch factors, 5 coverage cuts, 1 slope, 1
disagreement test, plus 2 follow-ups on Opus 5 and a split by period. Six correlations with
other stages used no outcomes.

## Unfinished

No paper was read in full. Missing: Brier gains in Baron, Satopää and Schoenegger; the noise
shares in the two BIN papers; period and costs in finding 14; and any source on the number
of events needed (that table is my own arithmetic).
