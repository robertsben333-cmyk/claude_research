# Run log — 2026-12-15

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-14 14:32 UTC
- Fired 14:31 UTC 2026-12-14 (Mon), sealing for event date 2026-12-15 (Tue). Plan: universe, seal, hunters in waves of 5, score, four-judge panel, note, IBKR handoff.

## Stage EU — IBKR
- Logged at 2026-12-14 14:32 UTC
- mode: broker=IB Gateway on executor server (auth tws); 'would refuse: IBKR_ENVIRONMENT is None' expected in the cloud session, which only hands over.

## Stage EU — wave 1 launched
- Logged at 2026-12-14 14:41 UTC
- Universe: 9 scheduled, 3 eligible above $100k, 3 hunted (all, under cap): PAAL_B (dk, Per Aarsleff, session_unresolved, vendor+inderes), GSF (uk, Gore Street, session_unresolved, rns -- the dated quote is a chair succession on 15 Dec, so the event may be a phantom; the hunter checks), RWS (uk, RWS Holdings, bmo, vendor+rns FY results notice). Baselines sealed; provenance stamped (orchestrator claude-opus-5-5).

## Stage EU — wave 1 landed
- Logged at 2026-12-14 14:51 UTC
- 3 of 3 hunts written. PAAL_B -1.6 (session confirmed bmo, 07:36-07:48 CET on every prior annual report; move rests on the first FY26/27 margin guide). RWS -0.2 (FY26 pre-released 27 Oct; FY27 guide signals offset). GSF 0.0 with event_confirmed false: the interims went out 07:00 2026-12-14 (yesterday's run), the 12-15 calendar row is the chair succession, so GSF is a phantom row for this window and should resolve event_occurred: false.

## Stage EU — panel STARTED
- Logged at 2026-12-14 14:51 UTC
- 2 packs (RWS, PAAL_B; GSF not rankable), four -intl- judges

## Stage EU — IBKR handoff
- Logged at 2026-12-14 14:54 UTC
- Written: 1 name at panel_pct >= 70 with four judges: PAAL_B short 74 (RWS 46 below). Executor places the order.

## Stage EU — Europe researcher — DONE
- Logged at 2026-12-14 14:55 UTC
- 3 hunted, 2 ranked (RWS -0.20, PAAL_B -1.60), GSF not ranked (phantom: interims 12-14, the 12-15 row is a chair succession; kill event_occurred false at resolve). None above floor; consensus selected none; PAAL_B panel_pct 74 short handed to IBKR executor. Yahoo calendar unavailable on all ten markets. Published to main with EARNINGS_DATA_BRANCH=main.

## Stage E-P amc exit — 2026-12-15
- Logged at 2026-12-15 14:06 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live and paper both exit 0 (amc -> open as day, matched on placement). Verify --fix: live 24 exit legs, paper 26, all ok, nothing UNFILLED, no rescues. Close --today-only (2026-12-14 edge-panel run): LIVE KMTS amc market DAY SENT 79a8352d-5066-44e2-a668-7dbfcad3571f, CSBR amc market DAY SENT 6d629043-2fd9-4d51-bc71-e06e816d7dfd; PAPER KMTS amc market DAY SENT 5496fd95-bfef-48d7-81d9-1681285e7440, CSBR amc market DAY SENT 862d914c-662d-40bf-89bb-5c6f5080a626; both accounts refused VNCE bmo ('market placement, and the market is closed'), left for stage E-P's own run.

## Edge hunt (panel) — 2026-12-15 amc + 2026-12-16 bmo — STARTED
- Logged at 2026-12-15 18:09 UTC
- Fired 18:06 UTC (13:06 ET). Window 7 names (HEI NDSN WOR GNSS amc 12-15; JBL TTC ABM bmo 12-16), HEI.A folded into HEI. Thin day: session_resolve checked 24 time-not-supplied rows, 0 killed, 0 confirmed by press release, none added. Baselines sealed (JBL/TTC retried after a bars HTTPError). Plan: 1 sweep, up to 7 searchers, 4 judges.

## Edge hunt (panel) — sweep + wave 1
- Logged at 2026-12-15 18:12 UTC
- Sweep: 7 of 7 confirmed, 0 phantom, all sessions sourced. Hunting all 7 (none shed), amc first: GNSS WOR NDSN HEI, then ABM TTC JBL. WOR baseline history flagged untrustworthy by the sweep (paired 8-K 2.02 filings).

## Edge hunt (panel v3b) — 2026-12-15 amc + 2026-12-16 bmo — STARTED
- Logged at 2026-12-15 18:12 UTC
- Fired 18:10 UTC (13:10 ET). Window 7 names (HEI NDSN WOR GNSS amc 12-15; JBL TTC ABM bmo 12-16), HEI.A folded. Own baselines sealed (HEI retried after bars HTTPError). Plan: 1 sweep, 7 unpriced-searcher-v3b, 4 panel-judge-v3b judges. No orders.

## Edge hunt (panel v3b) — sweep + wave 1
- Logged at 2026-12-15 18:17 UTC
- Sweep: 7 of 7 confirmed, 0 phantom, all sessions sourced. Hunting all 7, none shed. Wave 1 (6, cap per turn): GNSS WOR NDSN HEI amc, then ABM JBL; TTC in wave 2. WOR baseline history flagged untrustworthy by the sweep. GNSS turnover ~$75k/day per sweep.

## Edge hunt (panel) — step 3s flatten
- Logged at 2026-12-15 18:21 UTC
- All 7 searchers returned by 18:21 UTC, search_complete true on all 7, 0 unfinished. LIVE: held VNCE 184 (bmo leg of 12-14, -10.42% unrealised), flatten closed it, re-run reads 0 held. PAPER: held VNCE 1539 (-10.76%), flatten closed it. No amc leg was still held (KMTS/CSBR went at the open via E-PX).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-15 18:21 UTC
- 7 packs, four judges

## Edge hunt (panel) — 2026-12-15 — DONE
- Logged at 2026-12-15 18:28 UTC
- Panel: 4 of 4 judges (opus5, opus55, sonnet55, fable51, all pinned agents). 7 ranked, 0 selected; top JBL long 62 (opus5 92*), GNSS short 59 (opus5 82*), none in the 70-79 top-up band. Step 6b: plan/open on LIVE and PAPER both 'nothing to trade', 0 orders sent; both accounts flat in cash (live equity $2,988.29, paper $22,018.47). Stage E edge/ absent (Routine stopped), no comparison. Note publish first failed on a non-fast-forward (concurrent stages pushing main) and was merged and re-pushed.
## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-15 18:27 UTC
- 7 searchers returned (all unpriced-searcher-v3b, all search_complete, all 7 carry expectations + next_guide + evidence_type on every item; none unfinished, none shed). 7 packs, four v3b judges. edge_grounded_score written before the first print. No orders, no alpaca_trade.py call.

## Edge hunt (panel v3b) — DONE
- Logged at 2026-12-15 18:33 UTC
- 7 hunted, 7 ranked, all 7 with v3b fields. Four v3b judges ran (pinned opus5/opus55/sonnet55/fable51, 7/7 coverage each). Selected: none (top JBL long 69). E-P scale dry-run in edge-scores-panel-epscale.json; own history panel-history-v3b.json appended (28 sizes). vs E-P: 7 names both, neither selected, rho 0.321 on panel_pct_signed; sides differ HEI, ABM, TTC. V2 written before the first print. No orders, no alpaca_trade.py, no shadow ledger.

## Holistic research — 2026-12-15 — STARTED
- Logged at 2026-12-15 19:16 UTC
- 14:16 ET; pick from E-P sweep, playbook hp.v5 vs control hp.v1 on every name, then learning step (gate open 45/30, 6/3)

## Holistic research — learning step
- Logged at 2026-12-15 19:32 UTC
- 7 names x 2 arms, 14/14 ok, 0 recommendations. Gate open: hp.v5 56 resolved names / 7 days (needs 30/3); no drift alarm (60 pairs, diff -0.009, t -1.37). Reflector: keep hp.v5, no ops (consensus-gap route 9 right/8 wrong on 17 hunts, no direction to fix). Tomorrow: hp.v5.
