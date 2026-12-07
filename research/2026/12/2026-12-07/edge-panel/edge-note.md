# Edge hunt (panel) — 2026-12-07 amc + 2026-12-08 bmo

**This is stage E-P: Opus 5.5 searchers, a blind four-model panel; it trades only the book `alpaca_trade.py` derives from the panel (step 6b), and today that rule selects nothing at 80+.**
All four members ran on their pinned models: opus5 (`claude-opus-5`), opus55 (`claude-opus-5-5`), sonnet55 (`claude-sonnet-5-5`), fable51 (`claude-fable-5-1`); 18/18 ids each, no fallback, no retry.
One day is an anecdote.

## The panel

18 rankable names (19 in the window after WLYB was folded into WLY; VERU shed: the sweep could not confirm it — Veru's own release puts the call on "Monday, December 8, 5:00 p.m. ET", a date that is a Tuesday, and a 5 pm call means after the close, outside this window). **No name selected**: nobody reached `panel_pct` 80, and the highest, DBI at **69.8**, sits just under the 70 floor of the top-up band, so on the rule as written the book is empty and stays in cash. The 3-of-4 consensus also selects nothing (max k = 2, DBI).

Member cells are each judge's own percentile 0-100 against its own live range, L/S for side, `*` = in its own top 20%. E[return] is what names at that percentile have earned on the panel's side, gross, on the scorebord window, flat at about +0.3% below a percentile of 50; it is the percentile translated, not a separate forecast.

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | p_right | w_equal | w_tilt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DBI | bmo 12-08 | no | 69.8 | long | 27 | 68L | 94L* | 26L | 90L* | 2 | +1.33 | +0.20 | +1.53% [+0.21, +3.22] | 0.56 | 0.00 | 0.00 |
| 2 | SAIL | bmo 12-08 | no | 66.9 | short | 7 | 66S | 72S | 56S | 74S | 0 | -0.98 | -0.80 | +1.32% [+0.11, +2.95] | 0.56 | 0.00 | 0.00 |
| 3 | ODC | amc 12-07 | no | 66.5 | short | 7 | 68S | 72S | 72S | 54S | 0 | -1.01 | -0.50 | +1.29% [+0.10, +2.91] | 0.56 | 0.00 | 0.00 |
| 4 | TOL | amc 12-07 | no | 63.6 | short | 6 | 56S | 65S | 72S | 62S | 0 | -0.89 | -1.80 | +1.08% [-0.00, +2.64] | 0.56 | 0.00 | 0.00 |
| 5 | WLY | bmo 12-08 | no | 60.4 | long | 6 | 66L | 65L | 52L | 58L | 0 | +0.87 | +1.50 | +0.85% [-0.11, +2.32] | 0.56 | 0.00 | 0.00 |
| 6 | YEXT | bmo 12-08 | no | 56.0 | short | 9 | 71S | 46S | 52S | 54S | 0 | -0.75 | -1.20 | +0.47% [-0.25, +1.96] | 0.56 | 0.00 | 0.00 |
| 7 | GIII | bmo 12-08 | no | 54.2 | short | 6 | 60S | 60S | 52S | 44S | 0 | -0.77 | +0.30 | +0.37% [-0.30, +1.81] | 0.56 | 0.00 | 0.00 |
| 8 | SUNB | bmo 12-08 | no | 54.2 | long | 9 | 50L | 70L | 46L | 50L | 0 | +0.73 | +1.30 | +0.37% [-0.30, +1.81] | 0.56 | 0.00 | 0.00 |
| 9 | THO | bmo 12-08 | no | 45.6 | short | 29 | 7S | 70S | 76S | 30S | 0 | -0.72 | -0.40 | +0.29% [-0.48, +1.15] | 0.56 | 0.00 | 0.00 |
| 10 | ASO | bmo 12-08 | no | 38.5 | long | 21 | 50L | 58L | 2L | 44L | 0 | +0.70 | +0.60 | +0.29% [-0.52, +0.91] | 0.56 | 0.00 | 0.00 |
| 11 | AZO | bmo 12-08 | no | 36.4 | short | 11 | 44S | 38S | 18S | 46S | 0 | -0.60 | -0.80 | +0.29% [-0.54, +0.88] | 0.56 | 0.00 | 0.00 |
| 12 | ANTA | bmo 12-08 | no | 36.2 | short | 39 | 44S | 33S | 89S* | 20L | 1 | -0.56 | -1.50 | +0.29% [-0.54, +0.88] | 0.56 | 0.00 | 0.00 |
| 13 | CNM | bmo 12-08 | no | 30.8 | short | 7 | 28S | 33S | 41S | 20S | 0 | -0.48 | +0.10 | +0.29% [-0.56, +0.85] | 0.56 | 0.00 | 0.00 |
| 14 | BRC | bmo 12-08 | no | 28.2 | long | 16 | 15L | 38L | 10L | 50L | 0 | +0.43 | +0.70 | +0.29% [-0.57, +0.85] | 0.56 | 0.00 | 0.00 |
| 15 | KFY | bmo 12-08 | no | 18.8 | long | 10 | 12L | 16L | 36L | 11L | 0 | +0.29 | +0.20 | +0.29% [-0.61, +0.82] | 0.56 | 0.00 | 0.00 |
| 16 | UNFI | bmo 12-08 | no | 15.6 | short | 11 | 5S | 29S | 4S | 24S | 0 | -0.30 | -0.80 | +0.29% [-0.65, +0.81] | 0.56 | 0.00 | 0.00 |
| 17 | OLLI | bmo 12-08 | no | 3.2 | long | 26 | 15S | 37L | 18L | 27S | 0 | -0.01 | +0.30 | +0.29% [-0.74, +0.78] | 0.56 | 0.00 | 0.00 |
| 18 | SGU | amc 12-07 | no | 1.6 | short | 1 | 0S | 2S | 2S | 2S | 0 | -0.07 | -0.30 | +0.29% [-0.75, +0.78] | 0.56 | 0.00 | 0.00 |

## Selected names

None. The closest:

- **DBI (69.8 long, sd 27)** — the split is the story: opus55 (94) and fable51 (90) put it in their own top 20%, opus5 at 68, sonnet55 at 26. All four lean long on the same item: a 34% five-session collapse (from $5.98 on 11-30 to $3.955) after a UBS preview that quantified a guide cut to $0.40-0.45, worth roughly 13% off the EPS midpoint, into a short at 12.1 days to cover (11-13 settlement) and a board that declared the regular dividend on 11-24 after the quarter closed; the same print in Dec 2025 rose 48% on a squeeze. The case against: three footwear peers that reported after DBI last spoke (Caleres, Shoe Carnival, Genesco) all point down, the EPS bar is disputed ($0.30 Earnings Whispers vs $0.24 Finviz), the option chain is thin ($1.93m/day turnover, 32.9% implied move off a wide chain), and sonnet55 calls the sign a coin flip.
- **SAIL (66.9 short, sd 7)** and **ODC (65.9 short, sd 7)** — the tightest agreement of the day, but no judge has either in its own top 20%. SAIL: a ~30% sector-driven run-up (the 12-03 post-quantum rally, no SailPoint news) into a name that sold its last three beat-and-raise prints, plus euro translation against ARR; against it, ~27% of float short and a call-bid skew. ODC: diesel ~70% above its five-year median with lagged pricing, corroborated by competitor MTX's segment margin falling from 13.5% to 8.9%; against it, no consensus at all and a stock already −7.2% over 20 days.

## Where the panel and the searcher disagree most

- **DBI**: searcher +0.20 (near non-result), panel 69.8 long, the day's top. The judges sized the positioning item larger than the searcher netted it.
- **GIII**: searcher +0.30, panel 54 short. Three judges weight the Marc Jacobs dilution (8-K/A of 11-18) and department-store caution above the crowded short.
- **OLLI**: searcher +0.30, panel 3 (judges split both ways, net zero).
- **WLY**: searcher +1.50 (the searcher's top), panel 60 long: same direction, but no judge reaches its own top 20%.
- **TOL**: searcher −1.80 (its most negative), panel 64 short: agreement on sign, middling strength.

## Stage E

Stage E's Routine is stopped and `research/2026/12/2026-12-07/edge/` does not exist, so there is no stage E ranking to compare against today.

## Searcher numbers and context

The searchers' own `impact_sum` ranges +1.50 (WLY) to −1.80 (TOL); **0 of 18 clear the 2.8 conviction floor**. Sign balance: 9 positive, 9 negative. The V2 grounded score was written before the first print (`edge-scores-grounded.json`). Context labels (retail ≥ 50, search quiet, vol ≥ 58) are in `edge-context.json` and the closing report; they are context only and decide nothing.

Options anchor: 12 of 19 sealed baselines carry an option-implied move (YEXT and DBI off thin, wide chains); ODC, SGU, KFY, BRC, ANTA and VERU do not, and AZO's baseline failed on price bars entirely (no spot, no implied move, no history; its searcher sourced a ±6.3% implied move from Market Chameleon). CNM's baseline was amended from `suspect` to `unknown` before scoring: the cadence matcher read the 11-10 pre-announcement as a print, and the company's 11-23 release confirms the 12-08 bmo event (symmetric check: no other name read `suspect`). ANTA carries no print history (`baseline_history_trustworthy: false`).

Tradability (Alpaca, asked live): ANTA is thin ($0.02m/day) and not lendable at Alpaca; SGU is thin ($0.20m/day); AZO's 20-day volume is unknown because its bars failed.

## What the numbers are not

`expected_return_pct` is what names at that percentile have earned, with a weak out-of-sample record (correlation +0.12 with the realised return over 148 names), not a forecast to size on. The weights are research. `p_up` is recorded and decides nothing. Nothing checked the searchers' findings for factual error (no adversary pass), and the key is not reproducible to better than its own size: when the stage double-hunted, 4 of 12 paired names came back with opposite signs.

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone. 
