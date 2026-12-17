# Stage E-P v3b — 2026-12-17 amc + 2026-12-18 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts. It places no orders.**
All four judges ran: Opus 5, Opus 5.5, Sonnet 5.5 and Fable 5.1, on their pinned agents with no fallback. One day is an anecdote, and v3b is judged only pooled, by `v3b_compare.py`, after 20 run days.

**No name selected.** BB is the closest at `panel_pct` 79.6 short, just under the 80 bar. It is 3 of 4 on the old consensus rule (Sonnet 5.5 at 45).

## Universe
`api.nasdaq.com` timed out on every attempt, and Yahoo's visualization API returned 0 rows. So the universe was built by hand from two calendars:
- 17 amc names from finance.yahoo.com/calendar/earnings?day=2026-12-17. Only the first 25 of its 48 rows could be read, so small names may be missing.
- 7 bmo names from earningswhispers.com/calendar/20261218, with CUK folded into CCL.

That makes 24 names. The sweep confirmed 8 of them from a company source. UROY and VZLA are non-events per EDGAR. The other 14 had no company source and were shed. Stage E-P's sweep confirmed 10, adding FWDI and CSPI.

## Panel (judges as percentiles of their own range; side apart)
`panel_pct` is read against the v3b history, which is still mostly the 2026-11-14 seed copied from stage E-P. "E-P scale" reads the same v3b judges against stage E-P's history. The three-part forecast columns are the judges' mean `p_clears_real_bar` and their most common `guide_direction`.

| # | ticker | sess | sel | panel_pct | side | sd | E-P scale | opus5 | opus55 | sonnet55 | fable51 | k | p_clears (mean) | guide (mode) | searcher impact_sum | E[return] (80% band) | p_right |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BB | amc | no | 79.6 | short | 20 | 79.5 | 94S* | 90S* | 45S | 88S* | 3 | 40 | raise (4/4) | -0.70 | +2.56% [+0.60, +4.49] | 0.60 |
| 2 | WGO | bmo | no | 69.9 | long | 18 | 70.2 | 92L* | 44L | 66L | 78L | 1 | 54 | maintain (4/4) | +0.80 | +1.54% [+0.21, +3.23] | 0.56 |
| 3 | CCL | bmo | no | 60.4 | long | 13 | 60.9 | 68L | 62L | 74L | 38L | 0 | 56 | initiate (4/4) | +0.90 | +0.85% [-0.11, +2.32] | 0.56 |
| 4 | DRI | bmo | no | 44.8 | long | 6 | 44.2 | 49L | 52L | 37L | 42L | 0 | 55 | maintain (4/4) | +0.10 | +0.29% | 0.56 |
| 5 | AVO | amc | no | 38.5 | long | 10 | 37.5 | 49L | 40L | 22L | 43L | 0 | 53 | no_guide (4/4) | +0.60 | +0.29% | 0.56 |
| 6 | NKE | amc | no | 21.0 | long | 13 | 19.2 | 14L | 40L | 5L | 25L | 0 | 51 | maintain (4/4) | +0.30 | +0.29% | 0.56 |
| 7 | MU | amc | no | 14.8 | short | 24 | 17.1 | 43S | 35S | 8L | 12L | 0 | 46 | raise (3/4) | -0.50 | +0.29% | 0.56 |
| 8 | SCHL | amc | no | 14.0 | long | 34 | 12.2 | 43S | 40L | 18L | 40L | 0 | 48 | maintain (4/4) | +1.10 | +0.29% | 0.56 |

`*` marks a judge's own top 20%.

`E[return]` translates the percentile into a return, using **stage E-P's calibration curve, not one fitted on v3b**. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50. Its out-of-sample record is weak (correlation +0.12 over 148 names), so it is not a forecast to size on.

## The names near the top
- **BB, short 79.6.** Three judges put it in their own top 20%. Their case:
  - expectations are stretched: +36.5% in 20 days, spot about 17% above the mean target, RSI ~77;
  - the December 2025 analog, a QNX-deceleration guide that sold off 13.7%;
  - the full-year QNX guide implies only about +4% y/y in Q4.

  The judges expect a guide *raise* that is sold anyway (mean p_clears_real_bar 40). The strongest case against: a beat-and-raise pattern in Q1 and Q2, short interest down to about 2.4 days to cover, and a mid-quarter RBC-conference comment of a "similarly strong QNX quarter". Sonnet 5.5 saw this as a large but directionless move.
- **WGO, long 69.9.** Driven by Opus 5 (92):
  - a washed-out price, down about 27% since 11-27 and 6% above the 52-week low;
  - the stock rallied on its last two bad prints (+13.2% and +10.7%);
  - short interest is about 11%.

  Against it: towable shipments fell 24.6% in October, Thor's motorized backlog fell 42.5%, and the put skew is +14 vol points.
- **CCL, long 60.4.** The first FY27 guide comes after Brent fell from about $104 to about $85. The street FY27 bar has a single source, and the stock is already +19% since the September print.

## Where the panel and the searcher disagree most
- **SCHL:** the searcher's largest positive (+1.10) gets the panel's lowest `panel_pct` (14). Opus 5 leans short (43S) on the sold-beat history.
- **BB:** the searcher has a small negative (-0.70), while the panel is near-selected short (79.6). The judges weight the expectations block more heavily.

## Comparison with stage E-P (`edge-panel/edge-scores-panel.json`, read at the end)
- **Names both ranked:** 8 (AVO BB CCL DRI MU NKE SCHL WGO). E-P also ranked CSPI and FWDI.
- **Selected:** none in v3b and none in E-P, so the overlap is empty.
- **Spearman ρ** between the two `panel_pct_signed` columns is **+0.33** over 8 names.
- **Side disagreements:**
  - WGO: v3b +69.9 long, E-P -0.5 (flat, a hair short).
  - MU: v3b -14.8 short, E-P +1.1 (flat).
- **Strength differences:**
  - BB: v3b 79.6 short, E-P 60.2 short. Both have k=3 on the consensus rule.
  - CCL: v3b 60.4, E-P 30.8.
  - NKE: v3b 21.0, E-P 46.6.

## Hunts
- 8 hunts, all with `search_complete: true`. All 8 carry the `expectations` and `next_guide` blocks and an `evidence_type` on every finding.
- AVO's first searcher hit the shared per-turn WebSearch budget. That hunt is in `hunts/_unfinished/`, and the name was re-searched in a later turn.
- No hunt carries the flag `v3b fields missing`.
- No name clears the 2.8 conviction floor on `impact_sum`.

## What the numbers are not
- `expected_return_pct` is what names at a given percentile have earned, not a forecast.
- `p_up` is recorded and decides nothing.
- This stage trades nothing: no `alpaca_trade.py` call was made.
- V2 (grounded) was written at 18:48 UTC, before the first print.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
