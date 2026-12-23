# Run log — 2026-12-23

## Stage E-P amc exit — 2026-12-23
- Logged at 2026-12-23 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live and paper both exit 0 (amc -> open as market DAY, matched on placement). verify: live 27 exit legs all ok, paper 29 all ok, no UNFILLED, no rescue. close --today-only: LIVE KBH (2026-12-22 run) amc market DAY SENT 89fdbc03-e314-4b9f-8605-391dd5ec55e4; PAPER KBH amc market DAY SENT 76e6b429-a96c-4b28-842b-7e465ba1483b. No other legs due today, no refusals.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-23 14:32 UTC
- Fired 14:31 UTC 2026-12-23 (15:31 Amsterdam). Sealing for event date 2026-12-24 (next European session; Christmas Eve, many venues shut - per-market market_closed decides). Plan: universe -> baselines -> provenance -> hunters in waves of 5 -> score -> four-judge panel -> note -> IBKR handoff. Publishing to main.

## Stage EU — IBKR
- Logged at 2026-12-23 14:35 UTC
- mode: broker = IB Gateway on executor server (auth tws); this session only hands off. Last line: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected in the cloud session).

## Stage EU — Europe ranking for 2026-12-24 — EMPTY
- Logged at 2026-12-23 14:35 UTC
- Universe empty: 0 scheduled, 0 eligible in all ten markets for event date 2026-12-24 (Christmas Eve). market_closed 'exchange holiday' for de se dk no fi it es pl (the es entry has not been checked: BME has traded on 24 Dec in past years). uk and fr open: vendor 0 rows, UK RNS calendar read 0, Yahoo calendar unavailable for uk and fr. Nothing hunted, scored or judged. ibkr_trade.py handoff refused (no edge-scores-panel.json), so no ibkr-handoff.json; the server buys nothing. Publishing to main (EARNINGS_DATA_BRANCH=main).

## Edge hunt (panel) — 2026-12-23 — STARTED
- Logged at 2026-12-23 18:10 UTC
- Fired 18:06 UTC (13:06 ET; the routine prompt's 17:06 UTC is summer time). Plan: universe (window amc 12-23 + bmo 12-24) -> sealed baselines -> one edge-sweep -> up to 20 unpriced-searchers (<=8 per turn) -> 3s flatten live then paper -> score -> four judges -> note -> 6b buy live then paper.

## Edge hunt (panel v3b) — 2026-12-23 — STARTED
- Logged at 2026-12-23 18:14 UTC
- Fired 18:10 UTC (13:10 ET). Plan: universe (amc 12-23 + bmo 12-24) -> own sealed baselines -> one edge-sweep -> up to 20 unpriced-searcher-v3b (<=6 per turn) -> score -> four v3b judges -> two panel_score calls -> note. No orders. First universe fetch timed out on api.nasdaq.com; retrying.

## Edge hunt (panel v3b) — 2026-12-23 — NOT RUN
- Logged at 2026-12-23 18:39 UTC
- edge_universe.py --window failed 17 times 18:11-18:38 UTC: api.nasdaq.com read timeouts / proxy errors through the agent proxy; WebFetch of the same URL returned HTTP 503; no FMP/Finnhub keys, so no fallback. No universe, no baselines, no sweep, no searchers, no judges. No substitute improvised and stage E-P's universe not read. Stage E-P's commit messages say its sweep confirmed 0 names for this holiday window. No orders (stage never places any).
