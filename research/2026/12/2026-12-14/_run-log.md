# Run log — 2026-12-14

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-11 14:37 UTC
- Fired 14:36 UTC 2026-12-11 (Fri), sealing for event date 2026-12-14 (Mon). Plan: universe, seal, hunters in waves of 5, score, four-judge panel, note, IBKR handoff.

## Stage EU — IBKR
- Logged at 2026-12-11 14:37 UTC
- mode: broker=IB Gateway on executor server (auth tws); 'would refuse: IBKR_ENVIRONMENT is None' expected in the cloud session, which only hands over.

## Stage EU — wave 1 launched
- Logged at 2026-12-11 14:49 UTC
- Universe: 7 scheduled, 3 eligible above $100k, 3 hunted (all, under cap): CEC (de, CECONOMY, bmo, vendor+eqs_events), ABVX (fr, Abivax, session_unresolved, vendor only), GSF (uk, Gore Street Energy Storage Fund, bmo, vendor+rns). Baselines sealed; provenance stamped (orchestrator claude-opus-5-5).

## Stage EU — wave 1 landed
- Logged at 2026-12-11 14:57 UTC
- 3 of 3 hunts written. CEC impact_sum 0 (JD.com EUR 4.60 delisting offer pins the price; FY pre-released 27 Oct). ABVX +0.7, hunter says session is AMC (22:05 Paris on every periodic release), so the true window is close 12-14 -> close 12-15, not the sealed bmo window. GSF +1.15 (30 Sep NAV is the main new line).

## Stage EU — panel STARTED
- Logged at 2026-12-11 14:57 UTC
- 3 packs, four -intl- judges

## Stage EU — IBKR handoff
- Logged at 2026-12-11 15:00 UTC
- Written: 0 names at panel_pct >= 70 with four judges (GSF 67.9, ABVX 52, CEC 2). Executor buys nothing.

## Stage EU — Europe researcher — DONE
- Logged at 2026-12-11 15:00 UTC
- 3 hunted, 3 ranked (GSF +1.15, ABVX +0.70, CEC 0.00); none above floor; panel selected none. ABVX hunter puts the session at amc (22:05 Paris): resolve on the close 12-14 -> close 12-15 window. Published to main with EARNINGS_DATA_BRANCH=main.

## Stage E-P amc exit — 2026-12-14
- Logged at 2026-12-14 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live and paper both exit 0 (amc_open, amc -> open as market DAY; matched on placement). verify --fix: live 24 exit legs all ok, paper 26 all ok; no UNFILLED, no rescues. close --today-only: live (21 runs) and paper (40 runs) sent nothing and refused nothing; no amc leg due 2026-12-14 (2026-12-11 E-P selected no names; its only name ZDGE bmo not bought).

## Edge hunt (panel) — 2026-12-14 amc + 2026-12-15 bmo — STARTED
- Logged at 2026-12-14 18:08 UTC
- Stage E-P fired 18:06 UTC (13:06 ET). Universe 11 names (ORCL ABVX KMTS PLAY ELVA CSBR HYFT ARKR amc; EH VNCE OGI bmo); baselines sealed 18:1x UTC (ORCL needed 4 retries on a transient Yahoo chart HTTPError). Plan: 1 edge-sweep, up to 11 unpriced-searchers (Opus 5.5), step 3s flatten live then paper, 4 blind judges, step 6b buy live then paper.

## Edge hunt (panel v3b) — 2026-12-14 amc + 2026-12-15 bmo — STARTED
- Logged at 2026-12-14 18:15 UTC
- Stage E-P v3b fired 18:10 UTC (13:10 ET). Universe 11 names (ORCL ABVX KMTS PLAY ELVA CSBR HYFT ARKR amc; EH VNCE OGI bmo); own baselines sealed 18:13-18:20 UTC (ORCL, EH, VNCE needed retries on transient Yahoo HTTPError). Plan: 1 edge-sweep, up to 11 unpriced-searcher-v3b (Opus 5.5) in waves of <=6, 4 blind panel-judge-v3b-* judges. No orders.

## Edge hunt (panel v3b) — wave 1 launched
- Logged at 2026-12-14 18:20 UTC
- Sweep confirmed 11 of 11, 0 phantom, ARKR session unsettled (amc 12-14 or pre-call 12-15; both inside the window). 11 hunted, none shed (cap 20). Wave 1 (6, amc): PLAY KMTS CSBR ELVA HYFT ORCL on unpriced-searcher-v3b. Wave 2 next turn: ARKR ABVX VNCE EH OGI.
## Edge hunt (panel) — wave 1
- Logged at 2026-12-14 18:14 UTC
- Sweep confirmed 11 of 11 (0 phantom; ARKR and ABVX hour not company-confirmed, kept as amc). Hunting all 11, none shed (cap 20). Wave 1 at ~18:20 UTC: 8 amc searchers (PLAY KMTS ELVA ORCL CSBR HYFT ARKR ABVX), unpriced-searcher agent type. Wave 2 (EH VNCE OGI, bmo) in the next orchestrator turn per the 8-per-turn rule.

## Edge hunt (panel) — step 3s flatten
- Logged at 2026-12-14 18:28 UTC
- All 11 searchers returned by 18:28 UTC (13:28 ET); hunt_status check: 0 unfinished of 11, none retried. Wave 2 (VNCE EH OGI) launched as slots freed (EH and OGI first refused at the 8-concurrent limit, relaunched). Live: mode ok (live enabled, kill switch off), flatten -> 0 positions held, nothing sold. Paper: flatten -> 0 positions held, nothing sold. No amc leg was still held.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-14 18:28 UTC
- 11 packs, four judges

## Edge hunt (panel) — panel and book
- Logged at 2026-12-14 18:36 UTC
- Panel 18:33 UTC: all four pinned judges ran (opus5, opus55, sonnet55, fable51), 11/11 coverage, no fallback. Selected 5 (panel_pct>=80, 4 of 4 top-20%): EH S91, VNCE L91, KMTS L90, CSBR S88, HYFT S86. Note published 18:35 UTC. Step 6b 18:36-18:38 UTC (13:36 ET): EH and HYFT dropped, not shortable at Alpaca; CSBR sized on capacity (1% ADV, 67 sh). LIVE (equity $3,315): VNCE L184 @8.1766, KMTS L53 @27.295, CSBR S67 @5.45 — all filled, gross $3,292. PAPER (equity $25,037): VNCE L1539 @8.18, KMTS L447 @27.42, CSBR S67 @5.38 — all filled. Same names on both books. No top-up (two or more strong names). No unfilled entry. Stage E has no run today (Routine stopped), so no E vs panel comparison; searcher impact_sum vs panel_pct_signed rho +0.685 (n 11).
## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-14 18:36 UTC
- 11 of 11 searchers returned (all unpriced-searcher-v3b, all search_complete, all 11 carry expectations + next_guide + evidence_type). edge_score: 11 ranked, KMTS +3.00 the only floor-clearer. V2 grounded written before the first print. 11 packs, four v3b judges. ABVX searcher disputes the session (Earnings Whispers 12-21 amc; one French agenda bmo 12-14); kept as amc per sweep.

## Edge hunt (panel v3b) — DONE
- Logged at 2026-12-14 18:44 UTC
- 4 of 4 v3b judges ran on pinned models, full coverage. Own history (panel-history-v3b.json, 44 sizes appended): selected 6 — HYFT S93, VNCE L90, EH S86, KMTS L85, ELVA S81, CSBR S80. E-P scale (dry-run, epscale file): same six. Versus stage E-P: 11 names both ranked, rho +0.81 on panel_pct_signed, overlap 5 of E-P's 5 selected; v3b adds ELVA (E-P S67). Side disagreements: PLAY (v3b L58 / E-P S30), ABVX, OGI. No orders; no alpaca_trade.py and no shadow ledger.

## Holistic research — 2026-12-14 — STARTED
- Logged at 2026-12-14 19:16 UTC
- Fired 19:15 UTC (14:16 ET). Pick from E-P sweep (11 confirmed), evolving hp.v5 + frozen control hp.v1 on every name, waves of <=8, amc first. No orders.

## Holistic research — wave 1
- Logged at 2026-12-14 19:17 UTC
- 19:17 UTC: 8 holistic-researcher launches (PLAY KMTS ELVA ORCL, evolving+control). Wave 2 (CSBR HYFT ARKR ABVX) and wave 3 (VNCE EH OGI) follow in later turns.

## Holistic research — wave 2
- Logged at 2026-12-14 19:23 UTC
- 19:23 UTC: rolling launches as slots free (8-concurrent cap): CSBR, HYFT, ARKR pairs launched. One ARKR launch went out with an empty placeholder prompt by orchestrator error and was stopped within seconds; it wrote nothing and was relaunched with the brief. Remaining: ABVX, VNCE, EH, OGI.

## Holistic research — ABVX launch
- Logged at 2026-12-14 19:24 UTC
- 19:24 UTC: ABVX pair launched. A second malformed launch (ABVX evolving, empty prompt) was stopped within seconds by the orchestrator, wrote nothing, and was relaunched with the brief. Remaining: VNCE, EH, OGI (bmo).

## Holistic research — all launched
- Logged at 2026-12-14 19:27 UTC
- 19:27 UTC: all 22 researchers launched (VNCE, EH, OGI pairs last). 14 returned so far (PLAY KMTS ELVA ORCL CSBR HYFT ARKR, both arms), all search_complete.

## Holistic research — learning step
- Logged at 2026-12-14 19:33 UTC
- resolve: 2 new name-arms, 8 pending. Gate OPEN on hp.v5 (45/30 names, 6/3 days); drift alarm off (60 pairs, diff -0.005, t -0.64). Reflector (holistic-reflector) proposed no change; revise: KEPT hp.v5. Tomorrow runs hp.v5. Collect 19:34 UTC: 0 recommendations, 21/22 hunts ok; EH evolving unfinished (one WebFetch 429 + blocked curl retry), relaunched once at 19:35 UTC.
