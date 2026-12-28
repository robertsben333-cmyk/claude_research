# Run log — 2026-12-28

## Stage E-P amc exit — 2026-12-28 — STARTED
- Logged at 2026-12-28 14:07 UTC
- 14:07 UTC: guards passed on live and paper (amc open as day); running verify then close --today-only, live first.

## Stage E-P amc exit — 2026-12-28
- Logged at 2026-12-28 14:08 UTC
- 14:07 UTC (09:07 ET). Guards: live and paper both exit 0 (amc open as day; matched on placement, not literal tif). Verify --fix --submit: live 28 exit legs all ok, paper 30 all ok; no UNFILLED, no rescues. Close --today-only --submit: live (31 runs) and paper (50 runs) found no leg with exit date 2026-12-28; nothing sent, no refusals.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-28 14:32 UTC
- 2026-12-28T14:32:44Z fired 2026-12-28 (Mon; UK closed, Boxing Day substitute). Sealing for EVENT-DATE 2026-12-29 (Tue), pending per-market market_closed in universe.json. Plan: universe -> seal -> hunters in waves of 5 -> edge_score -> panel -> note -> IBKR handoff. Publishing to main (EARNINGS_DATA_BRANCH pinned).

## Stage EU — IBKR
- Logged at 2026-12-28 14:32 UTC
- ibkr_trade.py mode: broker=IB Gateway on the executor's server (auth tws); cloud only hands over. Last line: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected: no gateway here). No flatten/open/check called.

## Stage EU — Europe ranking for 2026-12-29 — EMPTY
- Logged at 2026-12-28 14:44 UTC
- 14:44 UTC. Sealed for event date 2026-12-29 (Tue). Universe empty: 0 scheduled, 0 eligible, 0 hunted in all ten markets; market_closed null in all ten (UK closed today 12-28, open tomorrow). Vendor read 4,394 rows. Issuer calendars (UK RNS, EQS, Inderes, Nasdaq Nordic fincal, Euronext Oslo) read 0 for the date. Not read: Yahoo firm dates in every market ('quote endpoint failed on every batch'), pl bankier HTTP 403. ibkr_trade.py handoff refused (no edge-scores-panel.json), so no ibkr-handoff.json and the server buys nothing. One retry of the universe follows to close the Yahoo gap. Publishing to main (EARNINGS_DATA_BRANCH=main).

## Stage EU — 2026-12-29 recheck, still empty
- Logged at 2026-12-28 14:54 UTC
- 14:54 UTC. Re-ran eu_universe.py into europe/universe-recheck-2026-12-28.json: 0 scheduled/eligible/hunted in all ten. Yahoo firm dates failed again in every market (2 of 2 tries this fire). bankier (pl) HTTP 403. No handoff. Corrected the note's vendor count to 4,572 primary rows. Published to main.

## Edge hunt (panel) — 2026-12-28 — STARTED
- Logged at 2026-12-28 18:07 UTC
- 18:07Z fired. Plan: universe --window, seal baselines, sweep, <=20 unpriced-searchers, step 3s flatten live then paper, score, four-judge panel, note, step 6b buy live then paper. Writes only to edge-panel/.

## Edge hunt (panel v3b) — 2026-12-28 — STARTED
- Logged at 2026-12-28 18:13 UTC
- 18:13Z fired (13:10 ET). Plan: universe --window, seal own baselines, own edge-sweep, <=20 unpriced-searcher-v3b (<=6 per turn), score, four v3b judges, panel_score twice (E-P scale dry-run, then panel-history-v3b), note. No orders. Writes only to edge-panel-v3b/.

## Edge hunt (panel) — universe and baselines
- Logged at 2026-12-28 18:13 UTC
- 18:13Z edge_universe.py --window failed x7 (nasdaq ReadTimeout; finnhub/fmp no key). Substitute universe from https://stocktwits.com/markets/calendar/2026-12-28 (After Hours, US): ZENA RR DRUG LNAI BZAI CNTY DAVA LMNR DRVN OPHI; 12-29 Pre-Market empty. Baselines sealed by priced_in.py: ZENA bars_failed, LNAI 1 bar (no tape); OPHI $0.19m/day below the $200k floor -> _below_floor. Only LMNR has an option chain. Step 3s ran already: live and paper each 0 positions held, nothing closed.

## Edge hunt (panel) — 2026-12-28 — EMPTY (sweep confirmed 0 of 10)
- Logged at 2026-12-28 18:22 UTC
- 18:22Z Sweep: 0 confirmed, 3 phantom (LMNR 2027-01-11, DAVA no date, LNAI delisted), 7 unconfirmed (DRUG DRVN CNTY ZENA RR BZAI OPHI). 0 searchers, 0 packs, 0 judges, panel_score not run, panel-history untouched. edge_score/V2/context ran (all 'no hunt'). Note published; 6b follows.

## Edge hunt (panel) — 6b
- Logged at 2026-12-28 18:22 UTC
- 18:22Z plan and open refused on live and paper: no edge-scores-panel.json (0 confirmed names). Nothing sent. Status: live equity $3,260.46, all cash; paper equity $23,464.61, all cash. Stage E's edge/ is absent, so no comparison.

## Edge hunt (panel v3b) — universe and baselines
- Logged at 2026-12-28 18:22 UTC
- 18:22Z edge_universe.py --window failed x6 (nasdaq ReadTimeout; finnhub/fmp no key); curl --http1.1 also timed out (proxy ~30s). Substitute universe from embedded data of https://stocktwits.com/markets/calendar/2026-12-28 (After Hours): ZENA RR DRUG LNAI BZAI CNTY DAVA LMNR DRVN OPHI; 12-29 Pre-Market empty. Built independently of stage E-P's files. Baselines sealed by priced_in.py: LNAI only 1 usable bar (no tape); OPHI $0.19m/day below the $200k floor -> _below_floor. Only LMNR has an option chain (impl 9.16%). Cadence verdicts: CNTY suspect (41d after last print), BZAI/DAVA/DRUG/OPHI/ZENA cadence_implausible, RR unknown, DRVN/LMNR fits_cadence.

## Edge hunt (panel v3b) — 2026-12-28 — EMPTY (sweep confirmed 0 of 10)
- Logged at 2026-12-28 18:28 UTC
- 18:28Z Own sweep: 0 confirmed, 3 phantom (LMNR 2027-01-11, ZENA FY ends 12-31, LNAI delisting), 7 unconfirmed (RR DRUG DRVN CNTY BZAI DAVA OPHI; OPHI also below floor). 0 unpriced-searcher-v3b, 0 packs, 0 judges, panel_score.py not run (neither call); panel-history-v3b.json untouched. edge_score/V2 (before first print)/context ran, all 'no hunt'. No orders, no alpaca_trade.py call. Note published.

## Holistic ensemble — 2026-12-28 — STARTED
- Logged at 2026-12-28 18:42 UTC
- 13:42 ET fire. pick on E-P sweep: 0 confirmed names, empty day; running scoring step only.

## Holistic ensemble — scoring
- Logged at 2026-12-28 18:42 UTC
- Empty day (E-P sweep 0 of 10 confirmed). Resolved 0 new; 2 names/1 day in outcomes; v3=v5 sign 2/2; strong calls so far 1 (KBH short, wrong); weights equal for tomorrow.

## Holistic research — 2026-12-28 — STARTED
- Logged at 2026-12-28 19:16 UTC
- 19:16Z (14:16 ET) fire. E-P sweep confirmed 0 of 10; running pick, then learning step.

## Holistic research — learning step
- Logged at 2026-12-28 19:17 UTC
- Empty day (0 names). Resolved 0 new, 8 pending. Gate OPEN: hp.v5 89 names/12 days (needs 30/3); no drift alarm (60 pairs, diff -0.01, t -1.6). Reflector: keep (no new resolutions since 12-24 review). Tomorrow: hp.v5.
