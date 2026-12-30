# Run log — 2026-12-30

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-29 14:32 UTC
- Fired 14:32Z on 2026-12-29 while the European markets are open (intraday spot). Sealing for event date 2026-12-30 (next session). Plan: universe, then baselines, then hunters in waves of 5, then score, then the four-judge panel, note and IBKR handoff. Publishing to main.

## Stage EU — IBKR
- Logged at 2026-12-29 14:33 UTC
- mode: IBKR_ENVIRONMENT=None IBKR_ACCOUNT_ID=missing; broker = IB Gateway on the executor's server (auth tws). 'would refuse' line: IBKR_ENVIRONMENT None vs execution_eu.environment live, as expected in this session. No broker call made.

## Stage EU — universe and baselines
- Logged at 2026-12-29 14:42 UTC
- eu_universe.py --date 2026-12-30: 4 scheduled, 2 eligible, 2 hunted (uk 1 ENET via rns; de 1 GXI via eqs_events). selection.method 'all 2 eligible names (at or under the cap)'. Both session_unresolved (bmo default). Yahoo firm dates unavailable in all ten markets; bankier (pl) HTTP 403. Baselines sealed 14:42Z on intraday spot.

## Stage EU — wave 1 STARTED
- Logged at 2026-12-29 14:43 UTC
- 2 hunters launched 14:43Z: GXI (unpriced-hunter-de), ENET (unpriced-hunter-uk). provenance.json stamped without --orchestrator-model (get_session not callable here).

## Stage EU — wave 1 done
- Logged at 2026-12-29 14:52 UTC
- GXI hunt complete (search_complete true). ENET hunt complete, event_confirmed false: no results notice on Investegate for 2026-12-30.

## Stage EU — panel STARTED
- Logged at 2026-12-29 14:52 UTC
- 1 pack (GXI), four judges

## Stage EU — IBKR handoff
- Logged at 2026-12-29 14:55 UTC
- ibkr-handoff.json written: 0 names at or above panel_pct >= 70 with all four judges (GXI 39). The server buys nothing.

## Stage EU — done
- Logged at 2026-12-29 14:55 UTC
- Sealed for event date 2026-12-30. 2 hunted, 1 rankable (GXI -0.25), panel 4/4 members, none selected. Published to main (EARNINGS_DATA_BRANCH=main pinned).

## Stage E-P amc exit — STARTED
- Logged at 2026-12-30 14:06 UTC
- 2026-12-30T14:06:38Z guard, verify, close --today-only on live then paper
