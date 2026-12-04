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

## Stage E-P amc exit — 2026-12-04
- Logged at 2026-12-04 14:07 UTC
- Fired 14:06 UTC / 09:06 ET. Guards: live exit 0, paper exit 0 (amc -> open as market DAY, matched on placement). verify --fix: live 16 legs all ok, paper 18 legs all ok, no UNFILLED, no rescues. close --today-only (2026-12-03 edge-panel, amc, market DAY queued for the open). LIVE: SWBI d183b784-30eb-47cb-b231-3701edbbaac3, ZUMZ 5a5852dd-59c1-4206-9bc2-adbb654d4b00, CHPT aaf70b32-782b-4858-8471-bd3a43433eae, TTAN 736e4e84-9900-45b4-81d5-662b3d6641aa, S 273baa7f-5913-4ae6-8946-860962117450. PAPER: SWBI dc630a8a-176d-4198-b43b-10b0a5c07bb4, ZUMZ 2e9d57cd-505e-46ac-a13d-c2329a82fd50, CHPT fcee1463-8533-46c1-91fa-7f646fdc2618, TTAN 8f9fdfad-e345-48cd-9c9a-950d704ed959, S 4fa9f381-6fed-4d09-87b8-de6ffdaf59ae. No refusals on either account (no bmo legs due today).

## Edge hunt (panel) — 2026-12-04 amc + 2026-12-07 bmo — STARTED
- Logged at 2026-12-04 18:10 UTC
- Fired 18:07 UTC (13:07 ET). --window gives 1 name (MOMO 12-07 bmo). Thin day, so the 17 time-not-supplied rows were checked with session_resolve.py: 0 killed, 0 confirmed, 17 carried as session_unresolved (SEC_USER_AGENT is not set in this environment, so www.sec.gov reads may be degraded). One edge-sweep over all 18 rows; only names it confirms with a sourced in-window session get a baseline and a searcher. MOMO baseline sealed (no option chain, hist_n=0).

## Edge hunt (panel v3b) — 2026-12-04 amc + 2026-12-07 bmo — STARTED
- Logged at 2026-12-04 18:18 UTC
- Fired 18:13 UTC (13:13 ET). Own universe into edge-panel-v3b/: --window gives 1 name (MOMO 12-07 bmo). Thin day, so the time-not-supplied rows were checked with session_resolve.py --apply: 1 killed (ENLV), 16 carried session_unresolved (SEC_USER_AGENT not set; www.sec.gov reads degraded). One edge-sweep over all 17 rows; only names it confirms with a sourced in-window session get a baseline and an unpriced-searcher-v3b. MOMO baseline sealed (no option chain, hist_n=6). No orders, no shadow ledger.

## Edge hunt (panel) — sweep and wave plan
- Logged at 2026-12-04 18:13 UTC
- Sweep: 1 of 18 confirmed by company source (MOMO 2026-12-07 bmo, PR 2026-11-05); 17 not confirmed (AIV, GDEV, PVL, TOUR established non-events; LOT near-certain phantom; 12 with the vendor row as the only evidence). Hunting 1: MOMO, one unpriced-searcher, launched 18:13 UTC. Nothing shed.

## Edge hunt (panel v3b) — sweep and wave plan
- Logged at 2026-12-04 18:23 UTC
- Own sweep: 1 of 17 confirmed by company source (MOMO 2026-12-07 bmo, PR 2026-11-05); 16 dropped (phantoms: HTT, AIV, AREC, LOT, GDEV, SIDU, PVL, AAME, SCLX, IPST, CBAT; TOUR dated 12-16 outside window; unconfirmed rather than proven absent: TORO, CURR, CELU, GDC). Hunting 1: MOMO, one unpriced-searcher-v3b (agent form, not fallback), launched ~18:22 UTC. Nothing shed.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-04 18:20 UTC
- 18:20 UTC: 1 of 1 searcher returned, hunt_status 0 unfinished, none retried. LIVE flatten: 0 positions held, nothing to close. PAPER flatten: 0 positions held. No amc leg was still held (the 09:00 ET E-PX run sold 2026-12-03's five amc legs at the open).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-04 18:20 UTC
- 1 pack (MOMO), four judges: opus5, opus55, sonnet55, fable51. edge_score: 1 of 1 rankable, 0 clear 2.8 (MOMO -0.40). V2 grounded written before the first print (MOMO -0.60).

## Edge hunt (panel) — panel and note
- Logged at 2026-12-04 18:22 UTC
- 18:22 UTC: four judges ran on pinned models (opus5, opus55, sonnet55, fable51), 1/1 ids each, no retry, no fallback. panel_score: MOMO panel_pct 30 short (sd 2.3), not selected, no 70-79 name, so the book is empty. 4 sizes appended to panel-history. Stage E has no edge-scores.json today: no rho. Note written.

## Edge hunt (panel) — step 6b buy
- Logged at 2026-12-04 18:22 UTC
- 18:23 UTC (13:23 ET). LIVE: plan empty (MOMO panel_pct 29.6, at or below the 60 zero point; no 80+ name, no 70-79 top-up), 0 orders sent; account all cash, equity $3,081.50. PAPER: same, 0 orders sent; equity $23,285.55 all cash. No positions carried over the weekend.

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-04 18:31 UTC
- MOMO hunted (search_complete true; v3b fields present: expectations, next_guide, evidence_type on 9/9 findings). edge_score: impact_sum -1.40, below floor. V2 grounded written before the first print. 1 pack, four v3b judges.

## Edge hunt (panel v3b) — panel and note
- Logged at 2026-12-04 18:33 UTC
- Four v3b judges ran on pinned models (opus5, opus55, sonnet55, fable51), 1/1 ids each, no retry, no fallback. panel_score dry-run on E-P scale: MOMO 52 short. Own history (panel-history-v3b.json, 4 sizes appended): MOMO 58 short, sd 7, not selected. Three-part: p_clears_real_bar mean 36, guide cut 4/4. E-P: MOMO 30 short, not selected; same side, overlap of selected sets empty, rho undefined (n=1). No orders, no shadow ledger. Note written.

## Holistic research — 2026-12-04 — STARTED
- Logged at 2026-12-04 19:16 UTC
- 14:17 ET fire; pick from E-P sweep, evolving (hp.v5) + control (hp.v1) on every name, then learning step.

## Holistic research — learning step
- Logged at 2026-12-04 19:23 UTC
- 1 name (MOMO), both arms ok, 0 recs. Resolved 24 new name-arms (10 pending). Gate closed: 0/30 names, 0/3 days on hp.v5; drift alarm off (60 pairs, diff +0.006, t 0.87). Reflector not launched; tomorrow runs hp.v5.
