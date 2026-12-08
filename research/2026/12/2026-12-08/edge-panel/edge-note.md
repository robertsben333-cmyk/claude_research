# Edge hunt (panel) — 2026-12-08 amc + 2026-12-09 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel. It trades only the book `alpaca_trade.py` derives from the panel (step 6b), and today no name reaches 80. WOOF at 78.8 falls in the 70-79 top-up band, which applies on a day with no strong name.**
All four judges ran on their pinned models: opus5 (`claude-opus-5`), opus55 (`claude-opus-5-5`), sonnet55 (`claude-sonnet-5-5`) and fable51 (`claude-fable-5-1`), with no fallback. opus5 skipped WOOF on its first pass, was relaunched once for that id only, and the retry was merged into `opus5.json`. The other three judges returned all 17 ids.
One day is an anecdote.

## The panel

17 names are in the window: 11 amc on 12-08 and 6 bmo on 12-09. The sweep confirmed all 17, found no phantoms and could not settle one session (BRZE). Every name was hunted and every name is rankable. **No name was selected at `panel_pct` >= 80, and the 3-of-4 consensus selects WOOF (k = 3).** WOOF at 78.8 is the only name in the 70-79 band. Under `execution.panel.top_up` it takes the no-strong-name mode: equal weight, at most 33% of equity a name. Step 6b applies the rule; the plan is in `alpaca-plan*.json`.

Each member cell is that judge's own percentile (0-100) against its own live range: L/S gives the side, and `*` marks a name in that judge's own top 20%. E[return] is what names at that percentile have earned on the panel's side: gross, measured on the scorebord window, and flat at about +0.3% below a percentile of 50. It translates the percentile; it is not a separate forecast.

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] | p_right | w_equal | w_tilt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | WOOF | amc 12-08 | no (top-up band) | 78.8 | long | 17 | 100L* | 82L* | 52L | 80L* | 3 | +1.26 | +1.50 | +2.47% [+0.56, +4.38] | 0.59 | 0.00 | 0.00 |
| 2 | JILL | bmo 12-09 | no | 67.9 | long | 11 | 64L | 86L* | 56L | 66L | 1 | +0.95 | +1.40 | +1.40% [+0.14, +3.04] | 0.56 | 0.00 | 0.00 |
| 3 | CGNT | bmo 12-09 | no | 67.8 | long | 9 | 71L | 74L | 52L | 74L | 0 | +1.08 | +2.20 | +1.39% [+0.14, +3.03] | 0.56 | 0.00 | 0.00 |
| 4 | LULU | amc 12-08 | no | 65.5 | short | 8 | 56S | 60S | 74S | 72S | 0 | -0.93 | -1.40 | +1.22% [+0.06, +2.82] | 0.56 | 0.00 | 0.00 |
| 5 | MIND | amc 12-08 | no | 63.9 | short | 14 | 44S | 62S | 80S* | 70S | 1 | -0.95 | +0.40 | +1.10% [+0.01, +2.67] | 0.56 | 0.00 | 0.00 |
| 6 | BNED | amc 12-08 | no | 61.4 | long | 6 | 60L | 72L | 56L | 58L | 0 | +0.87 | +2.00 | +0.92% [-0.08, +2.42] | 0.56 | 0.00 | 0.00 |
| 7 | SNPS | amc 12-08 | no | 59.0 | long | 10 | 60L | 70L | 62L | 44L | 0 | +0.87 | +0.80 | +0.73% [-0.16, +2.20] | 0.56 | 0.00 | 0.00 |
| 8 | NAVN | amc 12-08 | no | 56.6 | short | 30 | 84S* | 46S | 12S | 84S* | 2 | -1.01 | -2.00 | +0.52% [-0.23, +2.01] | 0.56 | 0.00 | 0.00 |
| 9 | MAMA | amc 12-08 | no | 41.1 | long | 32 | 50L | 78L | 46L | 10S | 0 | +0.67 | +1.30 | +0.29% | 0.56 | 0.00 | 0.00 |
| 10 | PLAB | bmo 12-09 | no | 39.6 | short | 11 | 32S | 50S | 26S | 50S | 0 | -0.63 | +0.30 | +0.29% | 0.56 | 0.00 | 0.00 |
| 11 | CHWY | bmo 12-09 | no | 37.0 | short | 13 | 34S | 16S | 46S | 50S | 0 | -0.59 | -0.30 | +0.29% | 0.56 | 0.00 | 0.00 |
| 12 | PPIH | bmo 12-09 | no | 32.8 | short | 20 | 54S | 42S | 34S | 0 | 0 | -0.54 | +0.30 | +0.29% | 0.56 | 0.00 | 0.00 |
| 13 | CASY | amc 12-08 | no | 32.4 | long | 18 | 22L | 14L | 62L | 30L | 0 | +0.45 | +0.60 | +0.29% | 0.56 | 0.00 | 0.00 |
| 14 | GLOO | amc 12-08 | no | 27.4 | short | 13 | 12S | 40S | 42S | 17S | 0 | -0.42 | -0.50 | +0.29% | 0.56 | 0.00 | 0.00 |
| 15 | AVAV | amc 12-08 | no | 6.1 | short | 45 | 50L | 27L | 51S | 50S | 0 | -0.13 | +0.20 | +0.29% | 0.56 | 0.00 | 0.00 |
| 16 | CPB | bmo 12-09 | no | 4.4 | short | 5 | 4S | 8S | 10S | 4L | 0 | -0.17 | +0.40 | +0.29% | 0.56 | 0.00 | 0.00 |
| 17 | BRZE | amc 12-08 | no | 0.8 | long | 1 | 0L | 1L | 2L | 0 | 0 | +0.02 | +0.05 | +0.29% | 0.56 | 0.00 | 0.00 |

## Selected names

None at 80 or above. The top-up name:

- **WOOF (78.8 long, sd 17, three of four judges in their own top 20%).** The judges named three items.
  - The bar is low and the company set it: the Q3 adj. EBITDA guide of $100-103M asks only +1-4% on last year's $98.6M, after Q2 beat its own $110-112M guide by about 10% ($122.2M) (finviz 388258 and 388635).
  - The short position is large: 19.7M shares, 13.1 days to cover at the 2026-07-15 FINRA settlement, with call-heavy open interest.
  - The stock fell 25.7% in 20 sessions with no company-specific cause found.

  The case against:
  - The short-interest figure is five months old.
  - The Q2 EBITDA beat still closed −4.18% on day one.
  - Pet counterparties were weak in the same quarter: Central Garden pet organic sales −5% and its FY27 outlook cut; Smucker US pet food −2%.
  - Chewy prints bmo 12-09, inside the window.
  - This is a $2.30 stock with a 21.7% implied move.
  - sonnet55 sits at 52, an even call.

## Where the panel and the searcher disagree most

- **NAVN**: the searcher's most negative name (−2.00). The panel puts it at 56.6 short with the day's widest spread among the leading names: opus5 and fable51 are at 84S\* and sonnet55 at 12S. Two judges size the run-up into the print (+35% since September) and the thin Q4 operating income that FY27 guidance implies; one treats it as noise.
- **MIND**: searcher +0.40 against panel 63.9 short. The judges weight the missing orders and the weak marine peers above the receivable and buyback items.
- **CGNT**: the searcher's top name (+2.20) is only 67.8 long on the panel. No judge places it in its own top 20%.
- **BNED**: searcher +2.00 against panel 61.4 long. Same side, middling strength.
- **CPB**: searcher +0.40 against panel 4.4. The judges see the evidence cancelling out.
- **MAMA**: searcher +1.30; the panel is split (opus55 78L, fable51 10S).

## Stage E

Stage E's Routine is stopped and `research/2026/12/2026-12-08/edge/` does not exist, so there is no stage E ranking to compare against today.

## Searcher numbers and context

- **Range.** The searchers' own `impact_sum` runs from +2.20 (CGNT) to −2.00 (NAVN), and **0 of 17 clear the 2.8 conviction floor**.
- **Sign balance.** 13 names are positive and 4 negative. Below the floor the sign is a coin flip on the evidence so far.
- **Grounded score.** The V2 grounded score was written before the first print (`edge-scores-grounded.json`).
- **Context labels.** Retail ≥ 50, search quiet and vol ≥ 58 are in `edge-context.json` and the closing report. They are context only and decide nothing.

Options anchor: 10 of 17 sealed baselines carry an option-implied move. BRZE, BNED, GLOO, MIND, CGNT, JILL and PPIH do not, and several of those that do (WOOF, MAMA, AVAV) come from wide chains. Three baselines are weak:
- CGNT's has no reaction history, because the EDGAR 6-K read is refused without `SEC_USER_AGENT`. Its searcher rebuilt the history from articles.
- GLOO and BRZE carry `baseline_history_trustworthy: false`.
- BRZE is under a pending Salesforce cash takeout at $47.50 (DEFM14A of 2026-11-30), so the print is near-irrelevant to it.

Tradability (Alpaca, asked live): MIND is thin ($0.19m/day). GLOO is thin ($0.63m/day) and not lendable at Alpaca, so its short would have to be checked at IBKR.

## What the numbers are not

`expected_return_pct` is what names at that percentile have earned, and its out-of-sample record is weak: a correlation of +0.12 with the realised return over 148 names. It is not a forecast to size on. The weights are research, and `p_up` is recorded but decides nothing. No adversary pass checked the searchers' findings for factual error. The key is not reproducible to better than its own size: when the stage double-hunted, 4 of 12 paired names came back with opposite signs.

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
