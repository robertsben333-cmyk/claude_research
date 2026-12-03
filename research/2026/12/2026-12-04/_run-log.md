# Run log — 2026-12-04

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-03 14:37 UTC
- Fired 14:36 UTC Thu 2026-12-03 (15:36 Amsterdam, markets open). Sealing for EVENT DATE 2026-12-04 (Fri). RUN = research/2026/12/2026-12-04/europe. Plan: universe -> seal -> provenance -> hunters in waves of 5 -> score -> 4-judge panel -> note -> publish -> IBKR handoff.
- Local main had diverged from a force-updated origin/main; local copy kept as branch backup/local-main-pre-sync, working tree set to origin/main be5219028.

## Stage EU — IBKR
- Logged at 2026-12-03 14:37 UTC
- mode: broker=IB Gateway on the executor's server (execution_eu.auth tws); the cloud Routine only hands the book over (step 6b handoff). Last line: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected here: no broker credentials in this session).

## Stage EU — hunters
- Logged at 2026-12-03 14:46 UTC
- Universe: 3 scheduled (uk), 2 eligible above $100k, 2 hunted: DUKE (vendor, session_unresolved, rns_redated_to 2026-12-03 -- likely already reported), SERE (vendor+rns notice, FY results 4 Dec, bmo). ROAD dropped below floor ($62k). Yahoo calendar unavailable in all ten markets; bankier (pl) 403. Market concentration: uk 100%.
- Baselines sealed (FCA register covered, as_of 2026-12-02; both history observed_rns). Provenance stamped. 2 unpriced-hunter-uk dispatched in one wave.

## Stage EU — panel STARTED
- Logged at 2026-12-03 14:50 UTC
- 2/2 hunted. DUKE phantom for 12-04 (interims 07:00 12-03, -29% that day; not ranked). SERE ranked, impact_sum +0.00, 0 above floor 2.8. 1 pack, four judges.

## Stage EU — published
- Logged at 2026-12-03 14:53 UTC
- Note written. 1 ranked (SERE +0.00), 0 above floor 2.8, DUKE phantom (interims 12-03 07:00). Panel (4 of 4 members, no fallback) selects nothing; SERE panel_pct 5 short.

## Stage EU — IBKR handoff
- Logged at 2026-12-03 14:53 UTC
- ibkr-handoff.json written 14:53 UTC: 0 names at or above panel_pct 70 with all four judges; no name to trade. No broker call from this session. Pushed to main with EARNINGS_DATA_BRANCH=main.
