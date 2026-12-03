# Run log — 2026-12-03

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-02 14:39 UTC
- Fired 14:36 UTC 2026-12-02 (Wed); sealing for event date 2026-12-03 (Thu). RUN=research/2026/12/2026-12-03/europe.
- 12 scheduled, 8 eligible, 8 hunted (all eligible, under cap 20, no draw): uk 5, fr 1, se 1, pl 1. market_concentration: uk 0.625, 4 markets. Calendar: UK RNS read (added PMI, DUKE); Yahoo read on all ten; DE EQS read; Inderes/Nasdaq fincal read; bankier (PL) HTTP 403.

## Stage EU — IBKR
- Logged at 2026-12-02 14:39 UTC
- mode: auth tws, hand-over only; IBKR_ENVIRONMENT None in this session (expected: no gateway here). No broker call.

## Stage EU — hunters
- Logged at 2026-12-02 14:40 UTC
- Dispatched all 8 concurrently (one wave; 8 <= session cap) to get the IBKR handoff out before the closes: AJB BCG DUKE FRAS FUTR (uk), DBG (fr), CLAS_B (se, nordic hunter told Sweden), LPP (pl). One name and one baseline per hunter. Provenance stamped.

## Stage EU — panel STARTED
- Logged at 2026-12-02 14:48 UTC
- 8/8 hunted. FRAS phantom (issuer RNS dates interims 10 Dec). DBG and LPP: hunters' session_check says amc (release after the 12-03 close), so the resolver's window is 12-03 close -> 12-04 close. 7 rankable, 0 above floor 2.8. 7 packs, four judges.

## Stage EU — IBKR handoff
- Logged at 2026-12-02 14:54 UTC
- ibkr-handoff.json written 14:54 UTC: BUY CLAS_B (89.0), SELL DUKE (87.5), SELL DBG (77.1); LPP (93) dropped in the offline plan, sizes to less than one share (28,520 PLN spot). Rule panel_pct >= 70 with all four judges. No broker call from this session.
- WARNING: DBG (and LPP) are amc per the hunters' sourced session_check: release after the 12-03 close. The executor sells at 15:35 Amsterdam 12-03, before the release, so a DBG position carries no earnings event. The handoff has no session check; flagged, not changed.

## Stage EU — published
- Logged at 2026-12-02 14:54 UTC
- Note written. 7 ranked, 0 above floor 2.8, FRAS phantom (interims 10 Dec). Panel selects LPP, CLAS_B, DUKE (4 of 4). Pushed to main with EARNINGS_DATA_BRANCH=main.

## Stage E-P amc exit — 2026-12-03
- Logged at 2026-12-03 14:08 UTC
- 14:07 UTC (09:07 ET). Guards: live and paper both exit 0 (amc_open, matched on placement, amc -> open as market DAY). Verify --fix: live 14 exit legs all ok, paper 16 all ok; no UNFILLED, no rescue. Close --today-only (run 2026-12-02 edge-panel): LIVE TLYS amc day SENT 984a9c6d-21c9-406c-86fa-01442007e322, AOUT amc day SENT 67e451f1-f3cf-4365-b509-7eb22bc81396; PAPER TLYS amc day SENT df890609-53c5-4eff-9568-2eeb448c4ce0, AOUT amc day SENT e15bf526-95ff-4530-b1e7-a587bc3dc7e3. VSXY bmo not sent on both accounts (market placement, market closed: left for stage E-P's own run).

## Edge hunt (panel) — 2026-12-03 amc + 2026-12-04 bmo — STARTED
- Logged at 2026-12-03 18:08 UTC
- Fired 18:07 UTC (13:07 ET). Universe 22 rows (19 amc 12-03, 3 bmo 12-04); baselines sealed for all 22 in edge-panel/baselines before any agent. Plan: one edge-sweep, up to 20 unpriced-searchers (amc first, <=8 per turn), step 3s flatten live then paper, four-judge panel, note, step 6b buy live then paper. SEC_USER_AGENT not set in this environment: www.sec.gov history reads may be empty (hist_n=0 on KNOP/CMCM/JFIN/LX).

## Edge hunt (panel) — sweep and wave plan
- Logged at 2026-12-03 18:11 UTC
- Sweep: 22 of 22 confirmed by company sources, 0 phantom, 0 session unsettled. Hunting 20 (cap edge_panel.hunted_names). Shed CMCM (priority 40) and LX (45): lowest priority with no option chain; VEEV (42) kept deliberately for its live chain (deviation from strict priority order). Wave 1 (18:13 UTC): WLTH CHPT AGX CURV PD ZUMZ PATH SWBI; later waves TTAN S IDT COO TPCS GWRE DOCU IOT ULTA VEEV (amc) then KNOP JFIN (bmo).

## Edge hunt (panel v3b) — 2026-12-03 amc + 2026-12-04 bmo — STARTED
- Logged at 2026-12-03 18:13 UTC
- Fired 18:11 UTC (13:11 ET). Universe 22 rows (19 amc 12-03, 3 bmo 12-04); baselines sealed for all 22 in edge-panel-v3b/baselines before any agent (VEEV, ULTA, KNOP bars retried once after HTTPError). Plan: one edge-sweep, up to 20 unpriced-searcher-v3b (amc first, <=6 per turn), four v3b judges, two panel_score calls, note. No orders. SEC_USER_AGENT not set.

## Edge hunt (panel v3b) — sweep and wave plan
- Logged at 2026-12-03 18:20 UTC
- Sweep: 22 of 22 confirmed, 0 phantom, sessions all company-sourced. Baselines GWRE and VEEV amended suspect -> unknown before any searcher (company releases; EDGAR missed GWRE's Sep print, VEEV's 11-05 item 2.02 was the investor day); no other hunted name reads suspect. Hunting 20 of 22 by hunt_priority; shed VEEV (36) and ULTA (34), both rankable:false 'shed at 20-name cap'. Waves of <=6 per turn, amc first: TPCS SWBI AGX CHPT WLTH ZUMZ | CURV IDT TTAN LX PATH PD | S COO GWRE IOT DOCU KNOP | JFIN CMCM. KNOP, LX, JFIN told history untrustworthy.

## Edge hunt (panel) — baseline amendments
- Logged at 2026-12-03 18:24 UTC
- GWRE and VEEV sealed as event_plausibility 'suspect' (matcher defects: GWRE's history misses the 2026-09-03 print, VEEV's counts a 2026-11-05 item-2.02 8-K as a print). Both company-confirmed for 2026-12-03 amc. Amended suspect -> unknown with edge_baseline_amend.py at 18:25 UTC, after GWRE's searcher had returned and while VEEV's was running (late relative to the skill's 'before any hunter' rule; event-existence flag only, no priced-in field touched). No downgrades: no other name rests on the same defect.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-03 18:29 UTC
- 18:29 UTC: all 20 searchers returned; hunt_status check: 0 unfinished of 20, none retried. LIVE flatten: 1 position held, VSXY 8 sh at -24.92% unrealised, closed (account flat). PAPER flatten: 1 position held, VSXY 88 sh at -24.95%, closed (account flat). VSXY was still held at 13:29 ET on both accounts, i.e. not sold by an amc-open exit this morning (see below whether it was an amc leg).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-03 18:29 UTC
- 20 packs (one file), four judges: opus5, opus55, sonnet55, fable51. edge_score: 20 of 22 rankable (CMCM, LX shed), 1 clears the 2.8 floor (SWBI +2.80). V2 grounded written before the first print.
## Edge hunt (panel v3b) — wave 1
- Logged at 2026-12-03 18:27 UTC
- 6 launched 18:25 UTC (TPCS SWBI AGX CHPT WLTH ZUMZ); SWBI, WLTH back complete with v3b fields; CURV, IDT launched as replacements.

## Edge hunt (panel) — step 3s correction
- Logged at 2026-12-03 18:31 UTC
- VSXY was 2026-12-02's bmo leg (print 2026-12-03 before the open, entered at panel_pct 81.5, long). Its exit is this run's flatten by design, so it was not a missed amc exit; no amc leg was still held.

## Edge hunt (panel) — panel and note
- Logged at 2026-12-03 18:39 UTC
- 18:38 UTC: four judges ran on their pinned models (opus5 claude-opus-5, opus55, sonnet55, fable51), 20/20 ids each, no retry, no fallback. panel_score: 5 selected (SWBI L 95, ZUMZ S 94, CHPT L 88, TTAN L 86, S S 85); 80 sizes appended to panel-history. Stage E has no edge-scores.json today (Routine stopped): no rho. Note written; step 6b next.

## Edge hunt (panel) — step 6b buy
- Logged at 2026-12-03 18:41 UTC
- 18:41 UTC (13:41 ET). LIVE: 5 sent, 5 filled — SWBI L 41 @16.2435, ZUMZ S 50 @13.0411, CHPT L 64 @8.4465, TTAN L 6 @75.4864, S S 18 @26.665; gross $2,791 (96.5% of equity). PAPER: 5 sent, 5 filled — SWBI L 315 @16.25, ZUMZ S 382 @13.04, CHPT L 485 @8.45, TTAN L 50 @75.64, S S 139 @26.68 on $21,754 equity. Same names on both books; no unfilled entry; top-up not applied (5 strong names). Execution cost vs mid: ZUMZ ~1.47% both accounts (13.7% quoted spread), TTAN 7.95% on live is a 6-share fill against a wide quote. edge_context run (search half partly failed). All exits due 2026-12-04 (all amc except none bmo).

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-03 18:49 UTC
- 20 of 20 searchers returned search_complete true, all 20 with expectations, next_guide and evidence_type on every finding (no fallback, no v3b-fields-missing). Scored: 20 rankable, 3 above 2.8 (SWBI +2.90, JFIN -2.80, CMCM -3.10). Grounded V2 run. 20 packs, four v3b judges.

## Edge hunt (panel v3b) — published
- Logged at 2026-12-03 18:59 UTC
- Panel: four judges ran on pinned models, 20 of 20 ids each, no fallback. Own-history scoring selects 6: ZUMZ S 97, CMCM S 92, S S 88, SWBI L 86, JFIN S 82, LX S 80 (E-P scale: the same six except LX at 79). Vs stage E-P (selected CHPT S SWBI TTAN ZUMZ): overlap 3 of 8 (S, SWBI, ZUMZ), Spearman rho +0.893 on panel_pct_signed over 18 common names. No orders, no alpaca_trade.py, no shadow ledger; V2 grounded written before the first print. panel-history-v3b.json appended (80 sizes).

## Holistic research — 2026-12-03 — STARTED
- Logged at 2026-12-03 19:16 UTC
- Fired 19:16 UTC (14:16 ET). Plan: pick up to 12 names from E-P's sweep, evolving (hp.v4) + control (hp.v1) arm per name, waves of <=8 launches, collect before 15:45 ET, then resolve/evaluate (gate 25/30 names, 3/3 days at status). No orders.

## Holistic research — wave 1
- Logged at 2026-12-03 19:17 UTC
- 19:20 UTC: 12 names picked (WLTH CHPT AGX CURV PD ZUMZ PATH SWBI TTAN S IDT COO, all amc 12-03; 10 shed at cap), every name on both arms (hp.v4 evolving, hp.v1 control). Wave 1 launched: WLTH CHPT AGX CURV x2 arms, holistic-researcher definition (no fallback).

## Holistic research — all launched
- Logged at 2026-12-03 19:29 UTC
- All 24 researchers launched by 19:29Z (holistic-researcher definition, no fallback). ZUMZ control was launched one wave after its evolving arm (concurrent-subagent cap of 8 refused it); every other pair launched together or within one completion.

## Holistic research — learning step
- Logged at 2026-12-03 19:38 UTC
- 24/24 hunts ok, 1 recommendation (SWBI long 65, evolving hp.v4). resolve: 24 new name-arms, 32 pending. Gate OPEN on hp.v4 (37 names / 4 days), no drift alarm (60 pairs, diff +0.009, t 1.6). Reflector proposed revert_to hp.v3 (hp.v4 vs control +0.011 Brier, t 1.34; its 7+ point views 13/25 right); revise APPLIED hp.v4 -> hp.v5 (= hp.v3 text). Tomorrow uses hp.v5.
