# Edge hunt (panel v3b) — 2026-12-11 amc + 2026-12-14 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts. It places no orders.**
All four judges ran on their pinned models: `panel-judge-v3b-opus5` (claude-opus-5), `-opus55` (claude-opus-5-5), `-sonnet55` (claude-sonnet-5-5) and `-fable51` (claude-fable-5-1). No fallback was used.
One day, one name: this is an anecdote. v3b is judged only pooled, by `v3b_compare.py`, after 20 run days.

## Panel table

| rank | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | panel_pct on E-P scale | mean p_clears_real_bar | guide_direction (mode) | searcher impact_sum | E[return] (80% band) | P(right) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ZDGE | bmo | no | 37 | short | 40 | 52 S | 60 S | 32 L | 66 S | 0 | -0.80 | 37 short | 42.5 | no_guide (4 of 4) | -0.10 | +0.29% [-0.53, +0.89] | 0.56 |

- None of the judges put ZDGE in their own top 20%, and the selection rule (panel_pct >= 80 with all four judges present) selects nothing.
- Judge sizes, for the record: Opus 5 -1.40, Opus 5.5 -1.12, Sonnet 5.5 +0.55, Fable 5.1 -1.44. Each judge's own percentile is in the table.
- `expected_return_pct` comes from stage E-P's calibration curve, not from one fitted on v3b. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50. It is the translation of the percentile, not a separate forecast.
- The weights are research. Nothing trades them.
- Context labels (nothing acts on them): retail tilt 74 (>= 50), search quiet (0.98x), 20-day volatility 50% (below 58).

## What the evidence says (ZDGE)

ZDGE is not selected, so the summary is short. The searcher filed nine items and tagged each with an evidence type.

**For:** the expectations block points up. The stock went in 17.5% down over 20 days and near its 52-week low. Its value is about $9M once its roughly $27M of cash (no debt) is taken off, and spot is below the insiders' September placement price of about $2.93.

**Against:**
- On the 2026-10-26 call, management spoke of more hiring and user-acquisition spend, the first full quarter under the new CEO. That pressures a $0.02 EPS bar set by a single analyst.
- There is no numerical guide (`no_guide`).
- The stock fell after 5 of its last 7 prints, including a 7.2% revenue beat in October.
- About 20% more shares after the September placement.

**Peers:** the peer reads (Alphabet's Google Network, Digital Turbine) carry weak links and were sized small.

**Where the judges split:** three judges lean short at mid percentiles. Sonnet 5.5 leans long on the depressed setup.

**The strongest case against the short lean:** a near-cash valuation into a print where a revenue beat is the base case.

## Searcher against panel

The searcher's `impact_sum` of -0.10 (p14 of Opus 5.5's own scale) is close to zero. The panel agrees on the side (short) at a low percentile. There is no disagreement worth a line.

## Comparison with stage E-P (same day, same name)

- **Names both ranked:** 1 (ZDGE).
- **Stage E-P:** panel_pct 58 short, not selected. Member percentiles: opus5 77 S, opus55 64 S, sonnet55 48 S, fable51 45 S. Searcher impact_sum -0.50.
- **Stage E-P v3b:** panel_pct 37 short, not selected. The figure is the same on E-P's scale.
- **Overlap of the selected sets:** both are empty.
- **Spearman ρ between the two `panel_pct_signed` columns:** undefined on one name.
- **Where they disagree:** both panels are on the same side and neither selects. v3b is weaker (37 against 58), mostly because Sonnet 5.5 flipped to long and Opus 5 eased.

## Universe and what was not hunted

- The window held one timed name.
- 20 `time-not-supplied` rows were checked with `session_resolve.py`. Two were killed as already reported (CBAT 6-K on 12-08, PFX 8-K item 2.02 on 12-11). None was confirmed by a press release, and 18 carried cadence priors only.
- The 18 carried rows were not hunted, as in stage E-P, because a cadence prior is not evidence that a print exists.
- Sweep: 1 of 1 confirmed, from the company release of 2026-12-03.
- Unfinished searches: none.
- v3b fields: present on the one hunt.

## What the numbers are not

`expected_return_pct` is what names at that percentile have earned. Its out-of-sample record is weak (+0.12 correlation over 148 names), so it is not a forecast to size on. `p_up` is recorded and decides nothing.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
