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
## Edge hunt (panel) — 2026-12-23 — universe sealed
- Logged at 2026-12-23 18:15 UTC
- api.nasdaq.com HTTP2 INTERNAL_ERROR / timeout / proxy disconnect on every attempt (edge_universe.py x4, curl x4), fifth run in a row; universe built by hand from stocktwits 12-23 (14 + DRUG 12-24), the stale Yahoo table, digrin and earningswhispers (sources in universe.json). nextearningsdate shows nothing on 23-24 Dec. 17 sealed 18:21-18:24 UTC, 7 below the $200k floor (BLIN GWH JOB MFCO RIBT UXIN YRD -> _below_floor), 10 eligible: BZAI CNTY CURR DRVN ENGN GSHD LMNR SIDU ZENA (amc 12-23) + DRUG (bmo 12-24, early-close day). Eight of the ten were event_confirmed false in yesterday's sweep; baseline cadence reads CNTY ENGN GSHD suspect. Only LMNR has an option-implied move. The sweep decides.

## Edge hunt (panel) — 2026-12-23 — sweep
- Logged at 2026-12-23 18:19 UTC
- edge-sweep: 0 of 10 confirmed. Phantom 7 (BZAI CNTY CURR DRVN GSHD SIDU ZENA: results already out / 10-Qs held by restatements / semi-annual), unconfirmed 3 (ENGN, DRUG: cadence only, no company date; LMNR: no pre-announcement, Benzinga 2027-01-04). Sources in sweep.json. Wave: 0 hunted, 0 shed for budget; no searcher launched (unconfirmed names are not hunted, as on 12-22). provenance stamped US-P (us-searcher.v3).

## Edge hunt (panel) — 3s flatten
- Logged at 2026-12-23 18:19 UTC
- 18:20 UTC. LIVE: mode ok, flatten: 0 positions held, nothing sent. PAPER: mode ok (execution.enabled true), flatten: 0 positions held, nothing sent. KBH (amc 12-22) was already sold at the open by stage E-PX on both accounts; no amc leg still held here.

## Edge hunt (panel) — 2026-12-23 — EMPTY
- Logged at 2026-12-23 18:20 UTC
- edge_score.py: 0 of 10 rankable (no hunt). edge_grounded_score.py ran (V2 written, nothing rankable). panel_packs.py: 0 packs, judges not launched, panel_score.py not run. edge_context.py ran. Note: edge-panel/edge-note.md.

## Edge hunt (panel) — 6b buy
- Logged at 2026-12-23 18:21 UTC
- 18:21 UTC. LIVE plan/open and PAPER plan/open all refused with 'no edge-scores-panel.json: the panel has not been scored for this run' (0 names, 0 packs), so no orders were sent. status: LIVE equity $3,260.46, all cash; PAPER equity $23,464.62, all cash. Both accounts are flat into 12-24.

## Edge hunt (panel v3b) — 2026-12-23 — NOT RUN
- Logged at 2026-12-23 18:39 UTC
- edge_universe.py --window failed 17 times 18:11-18:38 UTC: api.nasdaq.com read timeouts / proxy errors through the agent proxy; WebFetch of the same URL returned HTTP 503; no FMP/Finnhub keys, so no fallback. No universe, no baselines, no sweep, no searchers, no judges. No substitute improvised and stage E-P's universe not read. Stage E-P's commit messages say its sweep confirmed 0 names for this holiday window. No orders (stage never places any).

## Holistic ensemble — 2026-12-23 — STARTED
- Logged at 2026-12-23 18:41 UTC
- Fired 13:41 ET; E-P sweep on main; pick up to 8 names, 5 holistic-researchers each (hp.v1-v5), no orders.

## Holistic ensemble — 2026-12-23 — empty day
- Logged at 2026-12-23 18:42 UTC
- Stage E-P's sweep confirmed 0 of 10 names (Christmas window: 7 phantom, 3 unconfirmed), so pick took 0 names and no researcher was launched. collect wrote an empty ensemble.json and note.md.

## Holistic ensemble — scoring
- Logged at 2026-12-23 18:42 UTC
- resolve: 0 new, 2 pending (KBH, SRXH from 12-22: Yahoo's 12-22 daily bar is still null, the 12-23 open exists; they resolve on a later fire), 0 in outcomes. v3=v5 reproducibility: 0 pairs. Strong calls so far: KBH short (12-22, unresolved). Weights for next run: equal (0 of 30 names per group).

## Holistic research — 2026-12-23 — STARTED
- Logged at 2026-12-23 19:16 UTC
- Fired 14:16 ET; E-P sweep on main (0 of 10 confirmed); pick then learning step. No orders.

## Holistic research — learning step
- Logged at 2026-12-23 19:17 UTC
- Empty day (E-P sweep 0/10 confirmed, 0 picked, 0 researchers). resolve: 0 new, 12 pending (incl. KBH/SRXH 12-22, Yahoo bar null). Gate open: hp.v5 87/30 names, 11/3 days; drift alarm off (60 pairs, -0.011, t -1.84). Reflector: keep, no ops (no new resolved names since 12-22 keep). Tomorrow: hp.v5.
