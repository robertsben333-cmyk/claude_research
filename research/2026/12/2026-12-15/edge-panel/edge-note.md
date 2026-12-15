# Stage E-P — 2026-12-15 amc + 2026-12-16 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel. It trades the Alpaca live and paper accounts in steps 3s and 6b only.**
All four judges ran: Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5 and Fable 5.1, each agent pinned.
**No name reached panel_pct 70, so today's book is empty and both accounts stay in cash.** One day is an anecdote.

## The panel

Seven names were in the window. The sweep confirmed 7 of 7, all 7 were hunted, all 7 searches completed, and all 7 are rankable.

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | P(right) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | JBL | bmo 12-16 | no | 62 | long | 18 | 92L* | 62L | 47L | 48L | 1 | +0.78 | +0.40 | +0.99% [-0.04, +2.52] | 0.56 |
| 2 | GNSS | amc 12-15 | no | 59 | short | 15 | 82S* | 42S | 59S | 55S | 1 | -0.78 | -0.90 | +0.77% [-0.14, +2.23] | 0.56 |
| 3 | TTC | bmo 12-16 | no | 52 | short | 9 | 39S | 58S | 47S | 63S | 0 | -0.70 | -0.80 | +0.32% [-0.37, +1.61] | 0.56 |
| 4 | WOR | amc 12-15 | no | 34 | long | 14 | 52L | 41L | 28L | 14L | 0 | +0.49 | +0.40 | +0.29% [-0.55, +0.86] | 0.56 |
| 5 | ABM | bmo 12-16 | no | 20 | short | 25 | 24S | 30S | 47S | 20L | 0 | -0.41 | -0.40 | +0.29% [-0.60, +0.82] | 0.56 |
| 6 | HEI | amc 12-15 | no | 20 | long | 20 | 14S | 39L | 28L | 28L | 0 | +0.41 | -0.20 | +0.29% [-0.60, +0.82] | 0.56 |
| 7 | NDSN | amc 12-15 | no | 7 | short | 11 | 24S | 10S | 8L | 2S | 0 | -0.11 | -0.40 | +0.29% [-0.71, +0.79] | 0.56 |

How to read the table:

- Each judge's column is its own percentile, 0 to 100, of its live range before today; the letter is its side, L or S. `*` means the size is in that judge's own top 20%.
- E[return] is the translation of the percentile. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50. It is not a separate forecast.
- `weight_equal` and `weight_precision_tilt` are zero everywhere, because nothing was selected. Both are in `edge-scores-panel.json`.

## Selected names

None. The rule is panel_pct ≥ 80 with all four judges present. The top-up band, 70 to 79, is empty too.

Two names had one judge in its own top 20% (k = 1):

- **JBL, long:** Opus 5 put it at 92.
- **GNSS, short:** Opus 5 put it at 82.

The other three judges sat between 42 and 62 on both names.

## Where the panel and the searcher disagree most

- **HEI:** the searcher's findings net −0.2, but three judges lean long. Their reading is that the Zacks segment bars sit below the Q3 run-rate and that the peer aftermarket prints were strong. Opus 5 alone leans short, on how the market sold the last beat and on the forward traffic risk.
- **JBL:** the searcher kept the sum small (+0.4) because the market sold the stock's last two beat-and-raise prints, and its put skew is +28 vol points. Opus 5 sized the counterparty prints (Nvidia, Broadcom, Foxconn) and the EMS peers' raises at +3.06, the largest size of the day.
- **NDSN:** the searcher has −0.4; Sonnet 5.5 leans slightly long. Every member is below 25, so this is a non-result.

## Stage E

Stage E's Routine is stopped. `<RUN>/edge/` does not exist today, so there is no overlap and no Spearman ρ to report.

## The searcher's own numbers

| ticker | session | pre-lessons | impact_sum (key) | scaled | V2 | floor | tradable | control −run_up_20d |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| JBL | bmo | +1.10 | +0.40 | +0.45 | +0.46 | no | yes, $264m/day | see baseline |
| WOR | amc | +1.20 | +0.40 | +0.33 | +0.14 | no | yes, $11.3m | see baseline |
| HEI | amc | -0.20 | -0.20 | +0.42 | -0.62 | no | yes, $159m | see baseline |
| ABM | bmo | -0.70 | -0.40 | -0.28 | +0.00 | no | yes, borrow ok | see baseline |
| NDSN | amc | -0.10 | -0.40 | +0.00 | -0.15 | no | yes, $105m | see baseline |
| TTC | bmo | -1.80 | -0.80 | -0.55 | -0.71 | no | yes, borrow ok | see baseline |
| GNSS | amc | -1.10 | -0.90 | -0.42 | -1.10 | no | thin, $0.08m/day, below the $200k floor | see baseline |

- **No name clears the 2.8 conviction floor.** Below the floor the sign is a coin flip on the evidence so far.
- **Pre-lessons, scaled and V2 are measured beside the key, not traded.** V2 is calibrated on 184 ledger observations.
- **The sign balance leans negative:** 2 positive, 5 negative.
- **Every name has an option chain.** GNSS is the exception: it has none, so its expected move is a historical median. ABM and WOR have chains, but they are thin.

## What the numbers are not

`expected_return_pct` is what names at that percentile have earned. Its out-of-sample record is weak, a +0.12 correlation with the realised return over 148 names, so it is not a forecast to size on. `p_up` is recorded and decides nothing.

Nothing checked the findings for factual error: there is no adversary pass. The key is not reproducible to better than its own size: when names were double-hunted, the median gap between the two hunters was 2.4 points, and 4 of 12 pairs had opposite signs.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
