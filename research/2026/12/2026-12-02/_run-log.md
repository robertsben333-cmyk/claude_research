# Run log — 2026-12-02

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-01 14:48 UTC
- Fired 14:36 UTC 2026-12-01 (Tue); sealing for event date 2026-12-02 (Wed). RUN=research/2026/12/2026-12-02/europe.
- 39 scheduled, 15 eligible, 15 hunted (all eligible, under cap 20, no draw): uk 5, de 3, pl 3, no 2, fr 1, es 1. market_concentration: uk 0.333, 6 markets. Calendar: UK RNS calendar read (added AXS, VCT; AXS did not survive the floor); Yahoo calendar unavailable on every market; DE EQS read; bankier (PL) HTTP 403.
- Registers: uk 2026-11-30, de 2026-11-30, fr 2026-11-27, no 2026-11-30; es/pl none. 15/15 baselines sealed, provenance stamped. IBKR mode: auth tws, hand-over only.

## Stage EU — hunters
- Logged at 2026-12-01 14:50 UTC
- Dispatched concurrently rather than in strict waves of 5 (8 at once, the session's subagent cap), to get the IBKR handoff out before the closes: first 8 = BOWL DSCV SOLI VCT ZIG NDA 1INN 1SMA; WAVE ITX BOHUS DVD ABE CRQ SCW as slots free. One name and one baseline per hunter.

## Stage EU — panel STARTED
- Logged at 2026-12-01 15:00 UTC
- 15/15 hunted. 8 phantoms by the hunters' own document checks (VCT reported 12-01; 1INN trading update is 12-03; CRQ reported 11-30 amc; SCW 11-30; 1SMA, BOHUS, DVD, ABE: no report due). 7 rankable, 0 above floor 2.8. 7 packs, four judges.

## Stage EU — IBKR handoff
- Logged at 2026-12-01 15:04 UTC
- ibkr-handoff.json written 15:04 UTC: BUY DSCV (85.0), SELL BOWL (80.5), BUY ZIG (77.0), BUY NDA (74.4); rule panel_pct >= 70 with all four judges; offline plan 32.5/26.6/22.1/17.7% of 10k EUR equity. No broker call from this session.
- Panel: four judges, all ran on their pinned agents; DSCV selected (3 of 4 in own top 20%).

## Stage EU — published
- Logged at 2026-12-01 15:05 UTC
- Note written (europe-note.md). 7 ranked, 0 above floor 2.8, 8 phantoms; panel selects DSCV; handoff DSCV/BOWL/ZIG/NDA. Pushed to main with EARNINGS_DATA_BRANCH=main.

## Stage E-P amc exit — 2026-12-02
- Logged at 2026-12-02 14:07 UTC
- Fired 14:07 UTC (09:07 ET). Guards: live exit 0, paper exit 0 (amc open as day, matched on placement). Verify: live 10 legs all ok, paper 12 legs all ok; nothing UNFILLED, no rescues. Close (run 2026-12-01, --today-only), market DAY queued for the open. LIVE: NCNO a121f93c-d8b3-455a-ad48-5508c794403c, CRDO 86ea793b-e5fb-4e34-bb29-0ea2b04ff887, CRNC 8a11681b-de3b-40b6-9441-9161251dc759, MRVL fb07f417-3ed9-4fbc-9a59-f0f543bcff76. PAPER: NCNO 859512fc-3c07-4965-8446-2559c8d01da9, CRDO 4613c47c-26df-4bbc-84d3-cb749b9fbf3e, CRNC 603efe41-6d93-4f5c-a18c-90c052986a65, MRVL 77fbc1b6-dd04-4b7f-8e8a-c191c5055580. Refused on both accounts: DCI (bmo) — market placement and the market is closed; left for stage E-P's own run (correct).

## Edge hunt (panel) — 2026-12-02 amc + 2026-12-03 bmo — STARTED
- Logged at 2026-12-02 18:09 UTC
- Fired 18:06 UTC (13:06 ET). Universe 34 names (11 amc 12-02, 23 bmo 12-03), 0 share classes folded by the script (BF.A/BF.B both present: hunt BF.B only, one issuer one event). 34 baselines sealed (RY/TD/CRM bars retried once, ok). CAL baseline reads suspect (last print 11-19), AOUT cadence_implausible. Plan: one edge-sweep, then up to 20 unpriced-searchers by hunt_priority, amc first, max 8 per turn.

## Edge hunt (panel) — sweep and waves
- Logged at 2026-12-02 18:16 UTC
- Sweep 18:14 UTC: 32 confirmed of 34, DDC phantom (semi-annual FPI), BF.A folded into BF.B; session unsettled but historically known: TD, DG (bmo), BLBD (amc). CAL baseline 'suspect' is wrong per sweep (11-19 was a preannouncement; print 12-03 bmo) - amend after searchers, before scoring, as on 12-01. Hunt 20 by hunt_priority: TLYS AOUT LE BBW PHR GCO HOV BLBD AI REX SAIC CSIQ AEO NTSK VSXY CAL FIVE PVH DXLG DSGX. Shed (lowest priority): DOO BF.B MNY DG HRL SNOW DSC KR CRM CM RY TD. Wave 1 (amc, 18:17 UTC): TLYS AOUT PHR BLBD AI AEO NTSK FIVE; wave 2: DSGX + 7 bmo; wave 3: 4 bmo.
## Edge hunt (panel v3b) — 2026-12-02 amc + 2026-12-03 bmo — STARTED
- Logged at 2026-12-02 18:16 UTC
- fired 18:12 UTC (13:12 ET); universe 34 names (11 amc, 23 bmo), baselines sealed in edge-panel-v3b/; plan: one edge-sweep, up to 20 unpriced-searcher-v3b (max 6 per turn), four panel-judge-v3b judges, no orders

## Edge hunt (panel v3b) — sweep and waves
- Logged at 2026-12-02 18:31 UTC
- Sweep 18:29 UTC: 32 confirmed of 34; DDC phantom (semi-annual FPI); BF.A folded into BF.B; session unsettled (company hour not read) on AEO BLBD AI REX GCO TLYS DSC MNY. CAL baseline 'suspect' is wrong per sweep (11-19 was a pre-announcement): amend after searchers, before scoring. Hunt 20 by hunt_priority: CSIQ BBW AI LE BLBD HOV PHR TLYS AEO PVH GCO NTSK AOUT VSXY REX CAL FIVE BF.B SAIC DXLG. Shed (lowest priority): DG DSGX SNOW HRL DOO KR CRM DSC MNY TD CM RY. Wave 1 (amc, 18:32 UTC, 6 per turn): AI BLBD PHR TLYS AEO NTSK; wave 2: AOUT FIVE + 4 bmo; then bmo.

## Edge hunt (panel) — searchers done, step 3s flatten
- Logged at 2026-12-02 18:38 UTC
- All 20 searchers returned by 18:38 UTC (13:38 ET), 0 unfinished (hunt_status check: 20 finished, search_complete true on all); no retries. CAL baseline amended suspect -> unknown (company-confirmed 12-03 bmo; 11-19 8-K was a preannouncement). Stray scratch-note.txt written by the PVH searcher removed. FLATTEN LIVE: held DCI 5 sh (bmo leg, +7.95%) -> closed, account flat. FLATTEN PAPER: held DCI 36 sh (+7.95%) -> closed, account flat. No amc leg was still held (E-PX had sold NCNO CRDO CRNC MRVL at the open).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-02 18:39 UTC
- 20 packs, four judges

## Edge hunt (panel) — panel and note
- Logged at 2026-12-02 18:49 UTC
- Four judges ran on their pinned agents (opus5 claude-opus-5, opus55, sonnet55, fable51), 20/20 coverage first pass. panel_score: selected TLYS 99 L, AOUT 88 L, VSXY 82 L (all four members). Next: HOV 76 S, NTSK 74 S. Searcher keys: 0 of 20 above 2.8. V2 grounded written before first print. Stage E files absent (Routine stopped): no comparison. Note published.

## Edge hunt (panel) — step 6b book
- Logged at 2026-12-02 18:52 UTC
- 18:52 UTC (13:52 ET). LIVE (equity $3,435): TLYS 369 @ 4.1175, AOUT 59 @ 18.1156, VSXY 8 @ 95.4732, all long, all filled; gross $3,351 (97.6%). PAPER (equity $24,596): TLYS 1266 @ 4.13 (capacity-capped at 21.1%, 1.00 of ADV), AOUT 600 @ 18.14, VSXY 88 @ 95.51, all filled. Rule: panel_pct>=80 with four judges, weight pct-60, 50% cap; top-up not applied (3 strong names). Exits due 2026-12-03 (TLYS/AOUT amc -> open via E-PX; VSXY bmo -> tomorrow's step 3s). No unfilled entries. Books differ in weights only (live TLYS 44%, paper TLYS 21% by capacity).

## Edge hunt (panel v3b) — CAL baseline amended
- Logged at 2026-12-02 18:59 UTC
- CAL event_plausibility suspect -> unknown (11-19 8-K was a pre-announcement; full release 12-03 bmo), by hand into edge-panel-v3b/baselines/CAL.json with amended_from kept; the shared AMENDMENTS table was not edited. Only hunted name reading suspect. Searchers done 18 of 20; SAIC DXLG running.

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-02 19:00 UTC
- All 20 searchers returned by 19:00 UTC, 0 unfinished, 20 of 20 hunts carry expectations, next_guide and evidence_type on every finding (no fallback used). Scored 20 rankable. Four v3b judges launching on panel/packs.json.

## Edge hunt (panel v3b) — done
- Logged at 2026-12-02 19:11 UTC
- Four v3b judges ran (opus5, opus55, sonnet55, fable51), 20/20 coverage each. E-P scale dry run -> edge-scores-panel-epscale.json; own history -> edge-scores-panel.json, 80 sizes appended to panel-history-v3b.json (E-P's history untouched). Selected (panel_pct>=80, 4 judges): NTSK S96, TLYS L93, AEO S90, BBW L90, CAL L86, HOV S82, PVH S81. vs stage E-P: 19 names in common, Spearman rho +0.75 on panel_pct_signed, selected overlap TLYS only (E-P: AOUT TLYS VSXY). No orders placed, no alpaca_trade.py call, no shadow ledger. V2 grounded written before the first print.

## Holistic research — 2026-12-02 — STARTED
- Logged at 2026-12-02 19:17 UTC
- 14:17 ET fire. 12 names from E-P sweep (TLYS AOUT LE BBW PHR GCO HOV BLBD AI REX SAIC CSIQ), evolving hp.v4 + control hp.v1 on all = 24 holistic-researchers in 3 waves of 8, amc first. No orders.

## Holistic research — learning step
- Logged at 2026-12-02 19:46 UTC
- 24/24 hunts ok (3 rate-limited hunts relaunched once, all finished); 1 rec: TLYS long conf 68 (control also long 65). resolve: 24 new name-arms, 32 pending. Gate closed: hp.v4 25/30 names, 3/3 days; drift alarm no (60 pairs, diff +0.009, t 1.54). Reflector not launched. Tomorrow: hp.v4.
