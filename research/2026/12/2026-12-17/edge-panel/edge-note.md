# Stage E-P — 2026-12-17 amc + 2026-12-18 bmo

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel. It trades the panel's book on the live and paper Alpaca accounts (step 6b).**
All four members ran on their pinned agents, with 10 of 10 packs each: Opus 5 (`claude-opus-5`), Opus 5.5 (`claude-opus-5-5`), Sonnet 5.5 (`claude-sonnet-5-5`) and Fable 5.1 (`claude-fable-5-1`).
**No name was selected today.** The highest `panel_pct` is BB at 60 (short). No name sits in the 70-79 top-up band, so the book is empty and both accounts stay in cash. One day is an anecdote.

**Calendar source: substituted.** `api.nasdaq.com` timed out or returned HTTP 503 on every attempt between 18:08 and 18:20 UTC, whether fetched with requests, curl or WebFetch. The window was therefore built from two other calendars:
- Yahoo Finance's calendar (`finance.yahoo.com/calendar/earnings?day=2026-12-17`, AMC column) gave 17 amc names.
- Earnings Whispers (`earningswhispers.com/calendar/20261218`, before the open) gave 8 bmo names. CUK was folded into CCL by hand.

That is 24 names in all. The sweep confirmed 10 and killed or failed to confirm 14:
- **Phantom:** DRVN and GSHD (restatements, calls postponed), DAVA (late 20-F), BZAI (last printed in November), UROY (already out), VZLA (explorer, no earnings event).
- **Aggregator-only, unconfirmed:** HERE, TKLF, AVXL, OTLK, DGNX, SIDU, RR, ZENA.

All 10 confirmed names were hunted. Every search completed (`hunt_status`: 0 unfinished).

## The panel

`panel_pct` is the mean of the four members' signed percentiles, each read against that member's own last 200 live sizes. A `*` marks a member's own top 20%. The expected return is what names at that percentile have earned: gross, on the scorebord's window, and flat at about +0.3% below a percentile of 50. It is the translation of the percentile, not a separate forecast.

| # | ticker | session | sel | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] (80% band) | P(right) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | BB | amc 12-17 | no | 60 | short | 50 | 90 S* | 86 S* | 26 L | 92 S* | 3 | -1.50 | -1.60 | +0.83% [-0.12, +2.30] | 0.56 |
| 2 | CSPI | bmo 12-18 | no | 55 | short | 11 | 58 S | 70 S | 42 S | 48 S | 0 | -0.78 | -0.80 | +0.38% [-0.29, +1.86] | 0.56 |
| 3 | NKE | amc 12-17 | no | 47 | long | 20 | 58 L | 66 L | 14 L | 48 L | 0 | +0.78 | +1.00 | +0.29% [-0.46, +1.22] | 0.56 |
| 4 | DRI | bmo 12-18 | no | 44 | long | 4 | 50 L | 42 L | 44 L | 38 L | 0 | +0.58 | +0.60 | +0.29% [-0.49, +1.05] | 0.56 |
| 5 | CCL | bmo 12-18 | no | 31 | long | 13 | 33 L | 51 L | 14 L | 24 L | 0 | +0.47 | +0.30 | +0.29% [-0.56, +0.85] | 0.56 |
| 6 | AVO | amc 12-17 | no | 30 | long | 12 | 40 L | 14 L | 24 L | 44 L | 0 | +0.47 | +0.60 | +0.29% [-0.56, +0.85] | 0.56 |
| 7 | FWDI | amc 12-17 | no | 8 | short | 10 | 7 S | 12 S | 20 S | 6 L | 0 | -0.21 | -0.00 | +0.29% [-0.70, +0.79] | 0.56 |
| 8 | SCHL | amc 12-17 | no | 1 | long | 26 | 42 S | 14 L | 7 L | 26 L | 0 | +0.21 | +0.30 | +0.29% [-0.76, +0.78] | 0.56 |
| 9 | MU | amc 12-17 | no | 1 | long | 20 | 12 S | 21 S | 6 L | 32 L | 0 | -0.08 | -0.60 | +0.29% [-0.76, +0.78] | 0.56 |
| 10 | WGO | bmo 12-18 | no | 0 | short | 36 | 50 L | 34 S | 34 S | 17 L | 0 | -0.04 | +0.40 | +0.29% [-0.76, +0.78] | 0.56 |

`weight_equal` and `weight_precision_tilt` are zero on every row because nothing was selected.

## Selected names

None. BB is the nearest case at 60. Three of the four members put it in their own top 20% on the short side, so `consensus_k` is 3 and the old 3-of-4 rule would have selected it. Sonnet 5.5 sits at 26 on the long side, which pulls the mean down to 60. That rule was retired on 2026-10-14 and is still recorded.
- **The members' case for a short:** a 36% run in 20 days on a narrative (an NSA advisory that named no vendor) and call-heavy positioning. Q3 headline revenue should revert about 9% quarter on quarter as Q2's $22M one-time licensing lump drops out. The Secure Communications guide has already been cut and is back-loaded into Q4. The same quarter last year beat and fell 13.7%.
- **The case against:** a three-quarter beat habit, a consensus sitting only at the guide midpoint, and a QNX guide that may be raised a third time.

## Where the panel and the searcher disagree

- **WGO:** the searcher's findings sum to +0.40. The panel splits two long and two short, for a mean of 0 with the widest spread of the day (sd 36).
- **MU:** the searcher's findings sum to -0.60. The panel nets to about 0: Opus 5 and Opus 5.5 lean short, Sonnet 5.5 and Fable 5.1 lean long.
- **SCHL:** the searcher is at +0.30 and three members lean long, but Opus 5 is short at 42 (K-12 peer weakness, two prior misses).

## Stage E comparison

Stage E's `edge-scores.json` does not exist for today: its Routine has been stopped since 2026-10-19. So there is no overlap and no Spearman ρ.

## Searcher key (`impact_sum`)

No name clears the 2.8 conviction floor. The largest is BB at -1.60 (p88 of Opus 5.5's reference). Hunts leaned positive 6, negative 3 and zero 1.

The free control is `-run_up_20d_pct`, in `edge-scores.json`. Six names have an option chain (MU, NKE, BB, CCL, DRI, WGO; WGO's ATM spread is 42% of mid, so its implied move is indicative only). The rest fall back to historical reaction medians.

## What the numbers are not

- **`expected_return_pct`** is what names at that percentile have earned. Its out-of-sample record is weak: a correlation of +0.12 with the realised return over 148 names. It is not a forecast to size on.
- **The weights** are research. Nothing trades them.
- **`p_up`** is recorded and decides nothing.
- **Nothing checked the findings.** There is no adversary pass.
- **The key is not reproducible to better than its own size.** In the old double hunt, 4 of 12 pairs came back with opposite signs.
- **The sweep row carried claims the searchers could not source.** The MU searcher rejected two: a Wells Fargo downgrade and an Apple $8.5B deal. The SCHL searcher found that last year's Q2 "guidance cut" was in fact an affirmed outlook.

## Unfinished searches

None.

## Context: retail, search and volatility (not used for selection)

These labels come from `score_report.py`. They are context only, and nothing selects on them.
- **NKE:** retail yes; search quiet no (1.30x); vol ≥58 no.
- **AVO:** retail no; search sparse; vol no.
- **DRI:** retail no; search quiet no; vol no.
- **WGO:** retail yes; search sparse; vol no.
- **CCL:** retail yes; search quiet yes; vol no.
- **SCHL:** retail no; search quiet yes; vol no.
- **FWDI:** retail yes; search sparse; vol yes.
- **MU:** retail yes; search quiet yes; vol yes.
- **CSPI:** retail yes; search sparse; vol yes.
- **BB:** retail yes; search quiet yes; vol yes.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
