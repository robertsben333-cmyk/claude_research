# Stage E-P — edge hunt (panel) — 2026-12-23 amc / 2026-12-24 bmo

**This is stage E-P: Opus 5.5 searchers, then a blind panel of four models. It trades the live and paper Alpaca accounts at step 6b, under the rule in `execution.panel`.**
**No judge ran today, because there was nothing to judge.** None of the 10 eligible names had a confirmed print in the window, so no searcher was launched, `panel_packs.py` wrote 0 packs and the panel step was skipped.
An empty day is a real answer: this is the week before Christmas, and 2026-12-24 is an NYSE early close.

## The answer

There is no ranking, no selection and nothing to buy. Step 3s found both accounts already flat. At step 6b `alpaca_trade.py` has no `edge-scores-panel.json` and no names to buy; its output is in the run log.

## How the window was built

api.nasdaq.com failed on every attempt for the fifth run in a row: HTTP/2 INTERNAL_ERROR, read timeouts, proxy disconnects. So `universe.json` was built by hand from four vendor calendars, and each row carries its source there:

- [stocktwits 12-23](https://stocktwits.com/markets/calendar/2026-12-23): 14 names on 12-23 and DRUG on 12-24.
- [Yahoo](https://finance.yahoo.com/calendar/earnings?day=2026-12-23): the same stale table it served on 12-22.
- [digrin](https://www.digrin.com/stocks/earnings_calendar/2026-12-23).
- [earningswhispers](https://www.earningswhispers.com/calendar/20261223).

[nextearningsdate](https://www.nextearningsdate.com/202612.html) lists nothing on 23 or 24 December.

What happened to the rows:

- **17 baselines sealed** with `priced_in.py`.
- **7 below the $200k turnover floor:** BLIN, GWH, JOB, MFCO, RIBT, UXIN and YRD, moved to `baselines/_below_floor/`.
- **10 eligible.**

## What the sweep found (`sweep.json`, a URL on every name)

| ticker | verdict | why |
| --- | --- | --- |
| BZAI | phantom | Filed an NT 10-Q, a 4.02 non-reliance and a Nasdaq 3.01. No results date. |
| CNTY | phantom | Preliminary Q3 came out 2026-11-17 (8-K 2.02). The 10-Q is held by a restatement. |
| CURR | phantom | Semi-annual 6-K filer. Its December 6-Ks are financing documents. |
| DRVN | phantom | Q3 came out 11-03 with a 4.02, then an NT 10-Q. Its Nasdaq plan is due 2027-01-19. |
| GSHD | phantom | Q3 came out 11-09 with a 4.02, then an NT 10-Q and a Nasdaq 3.01. |
| SIDU | phantom | The 10-Q is late after a 4.02. Its plan is due 2027-01-25. |
| ZENA | phantom | A foreign private issuer whose Q3 came out through 6-Ks in Oct–Nov. |
| ENGN | unconfirmed | Its FY ends Oct 31 and last year's results came 2025-12-22, so the cadence fits. There is no company date or hour. |
| DRUG | unconfirmed | Last year's annual results came 2025-12-23. The company does not pre-announce, and there is no company date. |
| LMNR | unconfirmed, probably phantom | It always pre-announces and has not this year. Benzinga lists 2027-01-04. |

Unconfirmed names were not hunted, as on 12-22: `edge_score.py` cannot rank an unconfirmed event, so an Opus searcher on one buys nothing. Most of these rows are the vendors' stale dates rolled forward a day from 12-21 and 12-22.

## Stage E comparison

Stage E's Routine is stopped and `<RUN>/edge/` does not exist, so there is no overlap and no ρ.

## Not ranked

All 10 eligible names are unranked, with the reason "no hunt" (see the table above). No research was unfinished and nothing was retried.

## What the numbers are not

Nothing was sized today, so there is nothing to misread. The standing caveats still apply:

- `expected_return_pct` is not a forecast to size on.
- `p_up` decides nothing.
- Nothing checks the findings for factual error.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
