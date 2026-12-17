# Run log — 2026-12-17

## Stage E-P amc exit — 2026-12-17
- Logged at 2026-12-17 14:07 UTC
- Fired 14:06 UTC / 09:06 ET. Guards: live and paper both exit 0 (amc -> open as day, matched on placement). verify --fix: live 26 exit legs all ok, paper 28 all ok; no UNFILLED, no rescues. close --today-only: no amc leg due today on either account, nothing sent. Refused on both accounts: FCEL (2026-12-16 run, bmo, day) 'market placement, and the market is closed' -- correct, left for stage E-P's own run.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-17 14:32 UTC
- Fired 14:31 UTC 2026-12-17 (15:31 Amsterdam, markets open; sealed spots are intraday). Sealing for event date 2026-12-18 (Fri). Plan: universe -> baselines -> provenance -> hunters in waves of 5 -> score -> 4-judge panel -> note -> IBKR handoff.

## Stage EU — IBKR
- Logged at 2026-12-17 14:32 UTC
- mode: execution_eu.auth tws, broker=IB Gateway on executor's server; local check line: 'would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is live' (expected here — no gateway/credentials in this session; only the handoff is ours).

## Stage EU — universe sealed for 2026-12-18
- Logged at 2026-12-17 14:41 UTC
- 7 scheduled, 2 eligible above $100k, 2 hunted (all eligible, no draw): TKCC (de, session_unresolved, bmo assumed) and SKIS_B (se, bmo). Concentration: de 1, se 1. DE register read (TKCC truncated zero, anchor_covered false); SE register returned 0 rows (not covered). Provenance stamped. One wave of 2 hunters launched.

## Stage EU — wave 1 done
- Logged at 2026-12-17 14:49 UTC
- 2 of 2 hunts written: TKCC (+0.10; 18 Dec is the Geschäftsbericht for results already released 7 Dec), SKIS_B (-1.0; Q1 bmo 07:00 CET confirmed). SKIS_B hunter reports FI moved its short register (baseline URL 'resource not found'; new: fi.se/sv/vara-register/fis-marknadsregister/blankning/register/) - eu_positioning's SE loader needs the new URL.

## Stage EU — panel STARTED
- Logged at 2026-12-17 14:50 UTC
- 2 packs, four judges

## Stage EU — IBKR handoff
- Logged at 2026-12-17 14:54 UTC
- ibkr-handoff.json for 2026-12-18: 1 name at panel_pct>=70 with four judges — SKIS_B short, pct 71.5 (offline plan: SELL 299 @ 189.3 SEK sealed spot, 49.9% of 10k EUR equity). Ranking: TKCC +0.10, SKIS_B -1.00, none above floor 2.8, panel selected none (3-of-4 rule). Note: last resolved EU run is 2026-10-16; SE short register URL moved (FI). Published to main.

## Edge hunt (panel) — 2026-12-17 amc + 2026-12-18 bmo — STARTED
- Logged at 2026-12-17 18:14 UTC
- Fired 18:07 UTC (13:07 ET). api.nasdaq.com timed out / 503 on every attempt (requests, curl, WebFetch), so the universe was built from Yahoo's calendar (17 amc) and Earnings Whispers (8 bmo; CUK folded into CCL by hand) — 24 names, source recorded in universe.json. 24 baselines sealed. Plan: one edge-sweep, up to 20 unpriced-searchers (amc first, <=8 per turn), flatten live then paper, panel of four, note, buy live then paper.

## Edge hunt (panel) — wave 1
- Logged at 2026-12-17 18:20 UTC
- Sweep: 10 of 24 confirmed, 14 phantom/unconfirmed (DRVN GSHD DAVA BZAI UROY VZLA phantom; HERE TKLF AVXL OTLK DGNX SIDU RR ZENA aggregator-only), 1 session unsettled (CSPI, bmo by pattern). Hunting all 10 (cap 20, the 14 unconfirmed shed per edge_degrade_order). Wave 1 (8): FWDI AVO SCHL BB NKE MU (amc) + CSPI WGO. Wave 2 next turn: CCL DRI.

## Edge hunt (panel) — wave 1 progress
- Logged at 2026-12-17 18:27 UTC
- Done: BB CSPI MU FWDI (search_complete true). CCL launched in BB's slot, DRI in CSPI's (8-concurrent ceiling). CSPI session now confirmed bmo 8:30 ET (Earnings Whispers). MU searcher could not source two sweep-row claims (Wells Fargo downgrade 12-17, Apple $8.5B deal) and listed them in rejected_candidates.
## Edge hunt (panel v3b) — 2026-12-17 amc + 2026-12-18 bmo — STARTED
- Logged at 2026-12-17 18:22 UTC
- Fired 18:10 UTC (13:10 ET), first command 18:11. api.nasdaq.com timed out on every attempt (requests x5, curl) and Yahoo's visualization API returned total 0, so the universe was built by hand from finance.yahoo.com/calendar/earnings (17 amc, first 25 of 48 rows) and earningswhispers.com (7 bmo, CUK folded into CCL) — 24 names, sources in universe.json. 24 baselines sealed (options chain on MU NKE BB CCL DRI WGO). Plan: one edge-sweep, up to 20 unpriced-searcher-v3b (amc first, <=6 per turn), panel of four v3b judges, two panel_score calls, note. No orders.

## Edge hunt (panel) — step 3s flatten
- Logged at 2026-12-17 18:32 UTC
- All 10 searchers returned by 18:31 UTC; hunt_status check: 0 unfinished of 10, no retries. Live: mode ok (enabled, keys present, kill switch off); flatten closed FCEL -190 (bmo leg from 2026-12-16, due today; unrealised -0.61%). Paper: flatten closed FCEL -1399 (-0.57%). No amc leg was held.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-17 18:32 UTC
- 10 packs, four judges

## Edge hunt (panel) — panel scored, note written
- Logged at 2026-12-17 18:39 UTC
- 4 of 4 judges on pinned agents, 10/10 coverage. Selected (panel_pct>=80, 4 judges): none. Highest BB short 60 (k=3, Sonnet 5.5 dissents long), then CSPI short 55; no 70-79 names, so no top-up and an empty book. Stage E edge-scores.json absent (Routine stopped). V2 grounded written before the first print.
## Edge hunt (panel v3b) — wave 1
- Logged at 2026-12-17 18:32 UTC
- Sweep: 8 of 24 confirmed (AVO SCHL BB MU NKE amc; WGO CCL DRI bmo), 2 no-event from EDGAR (UROY VZLA), 14 unconfirmed by any company source (shed: unconfirmed first per edge_degrade_order). Note E-P's sweep confirmed 10 (also FWDI, CSPI). Hunting all 8 with unpriced-searcher-v3b. Wave 1 (6): AVO SCHL BB MU NKE WGO. Wave 2 next turn: CCL DRI.

## Edge hunt (panel) — step 6b book
- Logged at 2026-12-17 18:41 UTC
- ~18:41 UTC (13:41 ET). No name at panel_pct>=80 and none at 70-79, so no top-up: an empty book on both accounts. LIVE: plan + open sent nothing; equity $2,980.06, all cash. PAPER: plan + open sent nothing; equity $21,947.82, all cash. No orders, so no unfilled entries.

## Edge hunt (panel v3b) — AVO unfinished, retried
- Logged at 2026-12-17 18:43 UTC
- AVO searcher's WebSearch refused for the shared per-turn budget ~13:55 ET (search_complete false); hunt moved to hunts/_unfinished/, fresh unpriced-searcher-v3b launched in a later turn (~18:5x UTC). BB NKE MU SCHL WGO finished, all carrying expectations/next_guide/evidence_type.

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-17 18:49 UTC
- 8 packs (AVO BB MU NKE SCHL amc; CCL DRI WGO bmo), four v3b judges. All 8 hunts search_complete and carry the v3b fields (AVO on its retry). edge_score + V2 grounded written 18:48 UTC, before the first print.

## Edge hunt (panel v3b) — done
- Logged at 2026-12-17 18:56 UTC
- Four v3b judges ran (opus5, opus55, sonnet55, fable51; no fallback). No name selected: BB 79.6 short (3 of 4 consensus), WGO 69.9 long, CCL 60.4 long. E-P scale within 1.9 pts. Vs stage E-P on 8 common names: rho(panel_pct_signed) +0.33, neither stage selected any name. No orders placed.

## Holistic research — 2026-12-17 — STARTED
- Logged at 2026-12-17 19:16 UTC
- 14:16 ET fire; pick from E-P sweep, playbook hp.v5 vs control hp.v1 on every name, then learning step (gate open 63/30 names, 8/3 days).

## Holistic research — learning step
- Logged at 2026-12-17 19:36 UTC
- gate open: hp.v5 75 resolved names / 9 run days (needs 30/3); no drift alarm (60 recent pairs, diff -0.009, t -1.62). Reflector: keep, no ops. Tomorrow runs hp.v5. Today: 20/20 hunts ok, 0 recommendations.
