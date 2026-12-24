# Run log — 2026-12-24

## Stage E-P amc exit — STARTED
- Logged at 2026-12-24 14:07 UTC
- 14:07 UTC: guard, verify, close --today-only on live then paper

## Stage E-P amc exit — 2026-12-24
- Logged at 2026-12-24 14:08 UTC
- 14:07 UTC (09:07 NY). Guard exit 0 on live and paper (amc open as day; auction_orders False, matched on placement). verify --fix --submit: live 28/28 exit legs ok, paper 30/30 ok, no UNFILLED, no rescue. close --today-only --submit: live and paper sent nothing — no leg due today; 2026-12-23 edge-panel entered no positions on either account (entries [] in alpaca-orders*.json). No refusals.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-24 14:32 UTC
- 2026-12-24T14:32:30Z fired 2026-12-24 (Thu). Next European trading day after Christmas is 2026-12-28 (Mon); sealing for EVENT-DATE 2026-12-28 pending per-market market_closed in universe.json. Plan: universe -> seal -> hunters in waves of 5 -> edge_score -> panel -> note -> IBKR handoff. Publishing to main (EARNINGS_DATA_BRANCH pinned).

## Stage EU — IBKR
- Logged at 2026-12-24 14:32 UTC
- mode: broker = IB Gateway on executor server (auth tws); this session only hands off. Last line: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected in the cloud session).

## Stage EU — Europe ranking for 2026-12-28 — EMPTY
- Logged at 2026-12-24 14:40 UTC
- 14:40 UTC. Sealed for event date 2026-12-28 (Mon), the first session after Christmas. Universe empty: 0 scheduled, 0 eligible, 0 hunted in all ten markets. uk market_closed (Boxing Day substitute bank holiday). The other nine are open, and the vendor plus the issuer calendars (EQS, Inderes, Nasdaq Nordic fincal, Euronext Oslo) read 0 rows for the date. Not read: Yahoo calendar in every market ('quote endpoint failed on every batch'), and pl bankier (HTTP 403). Nothing hunted, scored or judged. ibkr_trade.py handoff refused (no edge-scores-panel.json), so no ibkr-handoff.json was written and the server buys nothing. Publishing to main (EARNINGS_DATA_BRANCH=main).

## Edge hunt (panel) — 2026-12-24 — STARTED
- Logged at 2026-12-24 18:07 UTC
- 18:07Z fired (13:07 NY, Christmas Eve: NYSE early close 13:00 ET, so step 6b's buy cannot run today). Plan: universe -> seal -> sweep -> searchers -> 3s flatten -> panel -> note.

## Edge hunt (panel v3b) — 2026-12-24 — STARTED
- Logged at 2026-12-24 18:12 UTC
- 18:12Z fired (13:10 NY, Christmas Eve early close 13:00 ET). Plan: universe -> seal -> sweep -> v3b searchers -> panel (v3b judges) -> note. No orders.

## Edge hunt (panel v3b) — universe and baselines
- Logged at 2026-12-24 18:19 UTC
- 18:19Z. Nasdaq calendar unreachable (read timeout x6, curl x4; no Finnhub/FMP keys): SUBSTITUTE universe from Stocktwits embedded calendar, sources in universe.json. Window DRUG (12-24 amc), UXIN YRD ENGN CURR (12-28 bmo). Sealed 5 baselines; UXIN ($0.10m) and YRD ($0.05m) below the $200k turnover floor -> _below_floor. Eligible 3: DRUG CURR ENGN. Baseline flags: DRUG cadence_implausible, ENGN fits_cadence but last print 2026-11-12 (46d), CURR no history. Sweep next.

## Edge hunt (panel) — 2026-12-24 — EMPTY (calendar unavailable)
- Logged at 2026-12-24 18:19 UTC
- 18:08-18:19 UTC: edge_universe.py --window failed 7 times: nasdaq ReadTimeout, finnhub/fmp no_api_key. curl to api.nasdaq.com also timed out (network_blocked/timeout from this environment). No universe, no sweep, no searchers, no judges. No hand-built universe.
- Step 3s: flatten live then paper, 0 positions held on each, nothing closed. Step 6b: plan refused on both accounts (no edge-scores-panel.json). The market was closed anyway (Christmas Eve early close 13:00 ET, before the 13:06 ET fire). Live equity $3,260.46 cash, paper $23,464.61 cash.
- Note: the Routine prompt's 17:06 UTC is summer time; it fired 18:06 UTC. On half-days (early close 13:00 ET) a 13:06 ET fire can never reach step 6b.

## Edge hunt (panel) — universe and baselines (supersedes EMPTY above)
- Logged at 2026-12-24 18:23 UTC
- 18:25Z. Nasdaq still timing out from this session. Took the calendar rows stage E-P v3b sourced from Stocktwits (its universe.json, URLs in edge-panel/universe.json): DRUG 12-24 amc, UXIN YRD ENGN CURR 12-28 bmo, every session vendor-estimated. Sealed own baselines (priced_in.py; UXIN/YRD/ENGN bars HTTPError on first try, ok on retry). UXIN $0.10m and YRD $0.05m turnover are below the $200k floor -> baselines/_below_floor, not hunted. Eligible: DRUG CURR ENGN; no option chains. Event check falls to the sweep. Buy impossible today (market closed 13:00 ET).

## Edge hunt (panel v3b) — 2026-12-24 — EMPTY
- Logged at 2026-12-24 18:26 UTC
- 18:26Z. Sweep confirmed 0 of 3 (DRUG CURR ENGN): each rests only on the Stocktwits vendor row, with no company date notice (sweep.json). No searchers, 0 packs, no judges, panel_score.py not run, panel-history-v3b.json untouched. edge_score + edge_grounded_score run (nothing rankable). Note in edge-panel-v3b/edge-note.md. No orders (by design; market closed 13:00 ET).

## Edge hunt (panel) — 2026-12-24 — DONE: 0 confirmed, nothing hunted
- Logged at 2026-12-24 18:28 UTC
- 18:3xZ sweep (edge-sweep, 1 agent): DRUG CURR ENGN all event_confirmed=false (Stocktwits-only date, no company source, session unsettled), 0 phantom. 0 searchers launched (unconfirmed names are not rankable), 0 packs, no judges, no panel_score, no V2. 3s: live and paper 0 positions held, nothing closed. 6b: plan refused on both accounts (no edge-scores-panel.json) and the market was closed since 13:00 ET. Live $3,260.46, paper $23,464.61, both all cash. Stage E <RUN>/edge absent.

## Holistic ensemble — 2026-12-24 — EMPTY
- Logged at 2026-12-24 18:42 UTC
- 18:45Z (13:45 ET). Stage E-P sweep on main confirmed 0 of 3 (DRUG CURR ENGN, Stocktwits-only dates; Nasdaq calendar timed out). pick: 0 names x 5 members = 0 researchers. Market closed 13:00 ET (Christmas Eve half day), so no entry possible either. Scoring step only.

## Holistic ensemble — scoring
- Logged at 2026-12-24 18:42 UTC
- resolve: KBH and SRXH (12-22 amc) resolved now Yahoo filled the 12-22 bar; 2 names / 1 day. KBH strong short (86.6, 5/5) wrong: 38.70 -> 39.01 (+0.8%). SRXH (47.6, 4/5 short) 0.603 -> 0.525 (-12.9%). v3=v5 sign 2/2, mean |diff| 5.5. Weights equal tomorrow (gate 30 names/5 days, progress 2/1). Noise.

## Holistic research — 2026-12-24 — STARTED
- Logged at 2026-12-24 19:16 UTC
- 19:17Z (14:17 ET, market closed 13:00 ET half day). E-P sweep confirmed 0 names; running pick, then learning step.

## Holistic research — learning step
- Logged at 2026-12-24 19:19 UTC
- resolve: 4 name-arms (KBH, SRXH 12-22). Gate OPEN: hp.v5 89/30 names, 12/3 days; no drift alarm (60 pairs, diff -0.01, t -1.6). Reflector: keep hp.v5, no ops (KBH short right on facts, wrong on reaction; stale-consensus-gap pattern pre-registered, not acted on). Tomorrow runs hp.v5.
