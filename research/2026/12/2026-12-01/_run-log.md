# Run log — 2026-12-01

## Stage EU — Europe researcher — STARTED
- Logged at 2026-11-30 14:37 UTC
- Fired 14:36 UTC 2026-11-30 (Mon). Sealing for event date 2026-12-01 (Tue). RUN=research/2026/12/2026-12-01/europe. Plan: universe (cap 20), seal, one hunter per name in waves of 5, score, 4-judge intl panel, note, IBKR handoff. Local main was a stale pre-force-push copy (diverged 52/51); re-pointed local main at origin/main (old commits live on remote branches).

## Stage EU — IBKR
- Logged at 2026-11-30 14:42 UTC
- mode: auth tws, cloud session only hands over (step 6b). 'would refuse: IBKR_ENVIRONMENT is None' is expected here: no gateway in this session; the server trades.

## Stage EU — universe + seal
- Logged at 2026-11-30 14:42 UTC
- 14 scheduled, 11 eligible, 11 hunted (all eligible, under cap 20): uk 10, fr 1. market_concentration: uk 0.909. Registers: uk as_of 2026-11-27, fr 2026-11-25. Baselines sealed 11/11; provenance stamped.
- Hunters dispatched concurrently rather than in strict waves of 5 (8 at once, the session's subagent limit; remaining 3 as slots free), to get the IBKR handoff out before the 16:30 London close. Same isolation: one name, one baseline per hunter.

## Stage EU — panel STARTED
- Logged at 2026-11-30 14:51 UTC
- 11/11 hunted. 3 phantoms (CER webinar, EAH results out 11-30 07:00, VCP court hearing). 8 rankable, 0 above floor 2.8. 8 packs, four judges.

## Stage EU — IBKR handoff
- Logged at 2026-11-30 14:56 UTC
- ibkr-handoff.json written: BUY OTB (92.9), GNC (87.1), VCT (85.1), CDA (72.0); rule panel_pct >= 70 with all four judges; offline plan 33.9/27.9/25.8/12.2% of 10k EUR equity. No broker call from this session.
- Ranking: 8 rankable, 0 above floor 2.8; panel selects OTB, GNC, VCT (consensus); 3 phantoms CER/EAH/VCP.

## Stage EU — published
- Logged at 2026-11-30 14:56 UTC
- Pushed to main (EARNINGS_DATA_BRANCH=main); origin/main head 8d9d9d897 'stage EU: IBKR handoff for 2026-12-01' confirmed via git log.

## Stage E-P amc exit — 2026-12-01
- Logged at 2026-12-01 14:08 UTC
- Fired 14:07 UTC (09:07 ET). Guards: live exit 0, paper exit 0 (amc open as day, matched on placement). verify --fix --submit: live 9 legs all ok, paper 11 legs all ok, nothing UNFILLED, no rescues. close --today-only: RBRK (amc, 2026-11-30 run) SENT market DAY queued for the open — live d1829dcf-4c32-40b3-a531-adb2289017c3, paper cb56f5a6-32d0-40c8-836b-9a5e54e66f38. PXS (amc) not sent on either account: no open position at Alpaca (404); its 2026-11-30 entry was a day LIMIT buy at 4.91 on a stale, 29%-wide quote and evidently never filled. NIO, CPRT (bmo) refused by design: market placement, market closed — left for stage E-P's own run.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-01 14:37 UTC
- Sealing for event date 2026-12-02 (Wed, next European session). Universe -> baselines -> one hunter per name in waves of 5 -> score -> four-model panel -> note -> IBKR handoff. Session working on branch eu-run-20261201 from origin/main (local main was stale after a remote force-update); publish.sh pushes HEAD to main.

## Stage EU — IBKR
- Logged at 2026-12-01 14:38 UTC
- mode: broker=IB Gateway on the executor's server (auth tws); this session only hands over. Last line: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected here — no credentials in the Routine).

## Stage EU — correction
- Logged at 2026-12-01 14:48 UTC
- The two sections above (STARTED 14:37, IBKR 14:38 on 2026-12-01) belong to the run sealed for 2026-12-02; its run directory is research/2026/12/2026-12-02/europe and its log continues in that day's _run-log.md. This session briefly wrote today's universe and baselines into 2026-12-01/europe (yesterday's run); they were moved out and yesterday's universe.json and baselines/VCT.json restored from git before anything was committed.

## Edge hunt (panel) — 2026-12-01 amc + 2026-12-02 bmo — STARTED
- Logged at 2026-12-01 18:09 UTC
- Stage E-P fired 18:08 UTC (13:08 ET). Universe 24 of 71 rows (14 amc 12-01, 10 bmo 12-02); 24 baselines sealed in edge-panel/baselines before any agent. Plan: one edge-sweep, up to 20 unpriced-searchers (amc first, <=8 per turn), flatten at 3s (live then paper), four judges, book at 6b (live then paper).

## Edge hunt (panel v3b) — 2026-12-01 amc + 2026-12-02 bmo — STARTED
- Logged at 2026-12-01 18:14 UTC
- Stage E-P v3b fired 18:11 UTC (13:11 ET). Own universe 24 of 71 rows (14 amc 12-01, 10 bmo 12-02); 24 baselines sealed in edge-panel-v3b/baselines before any agent. Plan: one edge-sweep, up to 20 unpriced-searcher-v3b (amc first, <=6 per turn), four panel-judge-v3b judges, two panel_score calls. No orders.

## Edge hunt (panel v3b) — sweep
- Logged at 2026-12-01 18:18 UTC
- edge-sweep: 23 of 24 confirmed, 0 phantom, RGCO unconfirmed (no results date found). Cap 20: hunting CBRL SIG CRNC CRDO OOMA ASAN MDB GTLB CXM M MRVL BOX HQY NCNO OKTA NTAP SY TCOM VFS DCI; shed by hunt_priority: WDH (26), BMO (20), BNS (18), plus RGCO unconfirmed. Searchers launch amc first, <=6 per turn.
## Edge hunt (panel) — sweep and waves
- Logged at 2026-12-01 18:15 UTC
- Sweep: 24 names, 22 company-confirmed, 0 phantom, 2 unconfirmed (VFS, RGCO). Cap 20: shed VFS, RGCO (unconfirmed) and BNS (20), BMO (18) (lowest hunt_priority). Hunting 20: 13 amc first (CRNC ASAN CRDO OOMA GTLB NCNO HQY TCOM | BOX MDB OKTA NTAP MRVL), then 7 bmo (CBRL CXM SIG M SY DCI WDH); <=8 launches per turn. ASAN session unsettled (likely amc). SEC_USER_AGENT unset: FPI 6-K histories empty.

## Edge hunt (panel) — searchers
- Logged at 2026-12-01 18:30 UTC
- All 20 searchers launched by 18:31 UTC (13 amc, 7 bmo; launches spread over turns, never >8 at once). Done so far, all search_complete true: OOMA GTLB NCNO CRNC TCOM ASAN CRDO HQY BOX NTAP CXM OKTA. Running: MDB MRVL CBRL SIG M SY DCI WDH.

## Edge hunt (panel) — baseline amendment
- Logged at 2026-12-01 18:32 UTC
- MRVL event_plausibility amended suspect -> unknown after the searchers, before scoring (2026-11-18 precedent): the 2026-11-02 'print' was the Lumentum merger 8-K with a preliminary revenue reaffirmation; the event is company-confirmed amc 12-01. Only hunted name reading suspect; no other verdict changed. Original kept in amended_from.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-01 18:40 UTC
- All 20 searchers returned by 18:39 UTC, hunt_status check: 0 unfinished of 20 (none retried). LIVE: mode OK (live enabled, kill switch off); flatten held 2 (CPRT -16 sh short, unrealised +4.25%; NIO -567 sh short, +9.86%) -> closed at market, account flat. PAPER: flatten held 2 (CPRT -119 short +4.26%; NIO -4037 short +9.55%) -> closed, flat. Both were the 2026-11-30 E-P book (shorts), still held at 3s.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-01 18:40 UTC
- 20 packs, four judges (opus5, opus55, sonnet55, fable51), one wave. edge_score: 20 rankable, 0 clear the 2.8 floor; V2 written before the first print.

## Edge hunt (panel v3b) — hunts scored, panel STARTED
- Logged at 2026-12-01 18:52 UTC
- 20 of 20 unpriced-searcher-v3b hunts returned (named agent, no fallback), all search_complete, all 20 carry expectations, next_guide and evidence_type on every item; 0 unfinished. edge_score: 0 of 20 clear 2.8. 20 packs, four panel-judge-v3b judges launching in one message.
## Edge hunt (panel) — panel, note and step 6b buy
- Logged at 2026-12-01 18:49 UTC
- Panel: all four judges ran on pinned models (opus5, opus55, sonnet55, fable51), 20/20 coverage each. Selected (pct>=80, 4 members): NCNO 86 long. One strong name -> top-up with 70-79: CRDO 72 L, CRNC 72 S, DCI 72 L, MRVL 71 L. Note published 18:48 UTC. LIVE (18:50 UTC): plan gross $3,295 (93.0% eq) — NCNO 85 sh 49.5%, CRDO 3, CRNC -63, DCI 5, MRVL 2; all 5 SENT and filled (NCNO 85@20.6424, CRDO 3@121.855, CRNC -63@7.0334, DCI 5@85.3186, MRVL 2@153.4393); mean cost vs mid +0.26%. PAPER: gross $24,819 (99.1% eq) — NCNO 606, CRDO 25, CRNC -445, DCI 36, MRVL 20; all filled (NCNO @20.65, CRDO @121.96, DCI @85.32, CRNC @7.04, MRVL @153.46); mean cost +0.09%. No unfilled entries. Stage E has no edge/ run today (Routine stopped), so no comparison.

## Edge hunt (panel v3b) — done
- Logged at 2026-12-01 19:02 UTC
- Four v3b judges ran (opus5, opus55, sonnet55, fable51), 20/20 coverage. Own history: selected CRDO long 84 (E-P scale 81); MDB 79, VFS short 78 below. vs stage E-P: 19 names both ranked, Spearman panel_pct_signed +0.640, selected overlap none (E-P selected NCNO). No orders; alpaca_trade.py not called; shadow ledger not run; V2 grounded written before the first print.

## Holistic research — 2026-12-01 — STARTED
- Logged at 2026-12-01 19:17 UTC
- Fired 19:16 UTC (14:16 ET). 12 names from E-P sweep, playbook hp.v4 + control hp.v1 on all 12 = 24 holistic-researchers in 3 waves of 8, amc first. No orders.

## Holistic research — learning step
- Logged at 2026-12-01 19:37 UTC
- All 24 holistic-researchers (12 names x evolving hp.v4 + control hp.v1) returned ok, 0 recommendations from the evolving arm (control: OOMA long 65). Published 19:37 UTC (14:37 ET), before 16:00 ET. Resolved 20 new name-arms. Gate closed: hp.v4 13/30 names, 2/3 days; drift alarm off (60 recent pairs, Brier diff +0.008, t 1.22). Reflector not launched. Tomorrow's playbook: hp.v4.
