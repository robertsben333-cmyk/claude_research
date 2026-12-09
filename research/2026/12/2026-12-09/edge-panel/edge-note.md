# Stage E-P — 2026-12-09 amc + 2026-12-10 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel. It trades the live and paper Alpaca accounts at step 6b, on `panel_pct` alone.**
All four judges ran on their pinned models (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1), no fallback, each covering 20 of 20 names on its first pass.
One day is an anecdote; the pooled record is the result.

Window: 27 names on the calendar (14 amc, 13 bmo). The sweep confirmed 26, with no phantoms. MEI was unconfirmed (no company date). Hunted 20 (cap): shed MEI, then AVGO, ADBE, LIVE, IMPP, COE and LITB, the lowest `hunt_priority`. 0 searchers unfinished.

## Panel table (every rankable name)

Percentiles 0-100 against each judge's own last 200 live sizes; `*` = in that judge's own top 20%. Side in its own column. Searcher = the searcher's own `impact_sum`. E[return] is the expected return at that percentile: gross, scorebord window, the same for every name at the same `panel_pct`, flat at about +0.3% below 50.

| # | ticker | sess | sel | pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | score | searcher | E[return] (80%) | p_right | w_eq | w_tilt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FEIM | amc | yes | 98 | long | 1 | 98L* | 100L* | 98L* | 96L* | 4 | +2.79 | +3.40 | +4.98% [+3.11, +6.65] | 0.73 | 1 | 1.18 |
| 2 | DLTH | bmo | yes | 98 | short | 2 | 96S* | 100S* | 96S* | 100S* | 4 | −2.55 | −0.50 | +4.95% [+3.08, +6.63] | 0.73 | 1 | 1.09 |
| 3 | VRA | bmo | yes | 98 | long | 1 | 98L* | 99L* | 97L* | 96L* | 4 | +2.47 | +4.40 | +4.93% [+3.04, +6.61] | 0.72 | 1 | 1.25 |
| 4 | SKIL | amc | yes | 95 | short | 5 | 87S* | 98S* | 97S* | 100S* | 4 | −2.42 | −4.00 | +4.76% [+2.78, +6.51] | 0.72 | 1 | 0.91 |
| 5 | OXM | amc | yes | 81 | short | 15 | 57S | 86S* | 96S* | 86S* | 3 | −1.35 | −0.30 | +2.79% [+0.77, +4.74] | 0.61 | 1 | 0.75 |
| 6 | HOFT | bmo | yes | 81 | long | 9 | 92L* | 86L* | 71L | 74L | 2 | +1.28 | +1.50 | +2.74% [+0.73, +4.69] | 0.61 | 1 | 0.75 |
| 7 | SPWH | amc | | 64 | long | 25 | 24L | 92L* | 71L | 68L | 1 | +0.99 | +1.10 | +1.10% | 0.56 | 0 | 0 |
| 8 | BIRK | bmo | | 61 | long | 18 | 90L* | 56L | 56L | 40L | 1 | +0.79 | +0.90 | +0.88% | 0.56 | 0 | 0 |
| 9 | MTN | amc | | 58 | long | 28 | 85L* | 60L | 12L | 76L | 1 | +1.01 | +0.80 | +0.68% | 0.56 | 0 | 0 |
| 10 | DAKT | amc | | 56 | long | 33 | 2L | 81L* | 85L* | 58L | 2 | +1.05 | +0.70 | +0.51% | 0.56 | 0 | 0 |
| 11 | ASYS | amc | | 52 | long | 14 | 75L | 48L | 36L | 51L | 0 | +0.75 | +1.70 | +0.34% | 0.56 | 0 | 0 |
| 12 | LEE | bmo | | 32 | short | 22 | 57S | 21S | 2S | 47S | 0 | −0.56 | −0.20 | +0.29% | 0.56 | 0 | 0 |
| 13 | RENT | bmo | | 30 | long | 20 | 55L | 38L | 0 | 28L | 0 | +0.52 | +1.50 | +0.29% | 0.56 | 0 | 0 |
| 14 | LOVE | bmo | | 30 | short | 46 | 5L | 67S | 82S* | 25L | 1 | −0.39 | −0.10 | +0.29% | 0.56 | 0 | 0 |
| 15 | JACK | amc | | 25 | short | 28 | 20L | 36S | 57S | 28S | 0 | −0.48 | −0.60 | +0.29% | 0.56 | 0 | 0 |
| 16 | KEQU | amc | | 9 | short | 12 | 0 | 3L | 12S | 28S | 0 | −0.12 | +0.20 | +0.29% | 0.56 | 0 | 0 |
| 17 | DLHC | amc | | 7 | short | 11 | 16S | 5S | 18S | 9L | 0 | −0.23 | −0.20 | +0.29% | 0.56 | 0 | 0 |
| 18 | CIEN | bmo | | 5 | long | 26 | 36S | 26L | 0 | 28L | 0 | +0.20 | +0.70 | +0.29% | 0.56 | 0 | 0 |
| 19 | UEC | bmo | | 2 | short | 10 | 20S | 4L | 0 | 6L | 0 | +0.06 | +0.40 | +0.29% | 0.56 | 0 | 0 |
| 20 | CULP | amc | | 0 | short | 12 | 18L | 13S | 0 | 6S | 0 | −0.10 | −0.10 | +0.29% | 0.56 | 0 | 0 |

Six names are selected (`panel_pct` ≥ 80 with all four judges). All three of the searcher's floor-clearers (|impact_sum| ≥ 2.8: VRA, FEIM, SKIL) are selected. DLTH and OXM are selected although the searcher's own sums are small: the judges sized the same evidence larger.

**Tradability (`alpaca_trade.py assets`).** SKIL is not lendable at Alpaca on this snapshot, so a short is not placeable here (check IBKR); it also trades about $0.07m a day. DLTH ($0.21m/day) and HOFT ($0.70m/day) are thin and will carry a limited-liquidity warning. FEIM, VRA and OXM clear $1m a day.

## Selected names

**FEIM, long, 98.** The evidence the judges lean on is the 10-Q's own backlog conversion rate: 67% of the $129m backlog converts within 12 months, about $21.6m a quarter, against a two-source revenue bar of about $18.4-18.8m. The company is capacity-constrained and one customer asked for more than 50% more monthly output. The FY29 targets were reaffirmed on 2026-10-21. *Against:* Q2 bookings look thin (about $12m of announced awards against $41.5m of bookings in Q1), so book-to-bill is likely below 1. A new CFO is closing his first quarter, and the EPS bar is disputed ($0.20 against $0.27).

**DLTH, short, 98.** Record-warm October hit every cold-weather apparel peer that reported since Duluth last spoke (Lands' End, Burlington, Gap, Boot Barn). Duluth's quarter includes October, and its last guide cut took the stock down 29.4%. Sentiment is crowded long: Earnings Whispers about 78% bullish, the stock up 92% off its low after three prints of +23% to +45%. *Against:* both analysts cut EPS in the last week, so the bar is already lower. Gross margin keeps expanding, peers said trends improved once it got cold, and the revenue bar is disputed ($110.9m against $113.1m). The name is thin and has no option chain.

**VRA, long, 98.** The FY27 operating guide is stale on the company's own numbers: "at least 50% better" than −$21.7m caps FY27 at −$10.85m, while H1 is already +$1.0m. A raise looks mechanically likely, and the last three prints were bought (+35.7%, +8.8%, +34.5%). *Against:* the bar has one source (Earnings Whispers). Underlying gross margin excluding the tariff refund fell. The stock is −36% over 20 sessions with no sourced cause, and the implied-move chain is 50% wide.

**SKIL, short, 95.** The print turns on the debt process, not the quarter. Equity is about $14m against about $575m of term loans due 2028; a special committee and advisers are in place, and Moody's has the company at Caa2 (snippet). The judges weight a debt-for-equity outcome. *Against:* an amend-and-extend would re-rate the stock sharply. It is already −49.5% in 20 days, and the range is −45 to +50. **Untradable short at Alpaca.**

**OXM, short, 81 (3 of 4 judges; Opus 5 at 57).** The move turns on the full-year guide, which needs flat-to-positive Q4 comps. Q3-to-date comps were "down slightly", J.Jill guided Q4 comps −6 to −8%, and Gap guided its holiday quarter down. *Against:* about 25% of shares are short at 7.3 days to cover, the stock is at its 52-week low, and an enterprise margin review was promised for December.

**HOFT, long, 81 (2 of 4 in own top 20%).** Hooker Branded backlog is +34.7% year on year with stock-outs eased, a lower Vietnam duty, and EPS estimates already cut. *Against:* hospitality backlog collapsed, October furniture retail was soft, and the name is thin ($0.70m a day).

## Where the panel and the searcher disagree most

- **DLTH:** searcher −0.50, panel 98 short. The judges sized the warm-October peer cluster larger than the searcher netted it.
- **OXM:** searcher −0.30, panel 81 short. Same direction, much larger size from three judges.
- **ASYS:** searcher +1.70, panel 52. The judges discount the peer-bookings proxy.
- **RENT:** searcher +1.50, panel 30. Sonnet 5.5 called it zero.
- **KEQU:** searcher +0.20, panel 9 short. Small either way.

## Stage E comparison

Stage E's `edge/` directory does not exist for 2026-12-09: its Routine is stopped, so there is no overlap and no ρ to report.

## What the numbers are not

`expected_return_pct` (and `expected_edge_pct` on a selected name) is what names at that percentile have earned, gross. Its out-of-sample record is weak: correlation +0.12 with the realised return over 148 names. It is not a forecast to size on. The weights in this table are research; the book is sized by `execution.panel` in `alpaca_trade.py`. `p_up` is recorded and decides nothing.

Nothing checked the findings for factual error: no adversary pass and no second searcher. Two of the window's catalysts are outside every company's own numbers: Broadcom reports tonight (CIEN and ASYS read-through), and the defense continuing resolution expires on 2026-12-11. 14 of the 20 hunted names carry an option chain. Sign balance of the searchers' sums is 11 up, 9 down; the panel's is 10 long, 10 short.

## Context: retail, search and volatility (not used for selection)

See `edge-context.json` and the score report columns. Context only; the panel decides nothing on them.

This is a forecasting exercise over public information. It is not investment advice.
