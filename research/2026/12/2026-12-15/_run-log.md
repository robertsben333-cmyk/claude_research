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
