# Run log — 2026-11-30

## Stage EU — Europe researcher — STARTED
- Logged at 2026-11-27 14:37 UTC
- Fired 14:36 UTC 2026-11-27 (Fri). Sealing for event date 2026-11-30 (Mon). RUN=research/2026/11/2026-11-30/europe. Plan: universe (cap 20), seal, one hunter per name, score, 4-judge panel, note, IBKR handoff. Local main was a stale pre-force-push copy; reset to origin/main (clean tree).

## Stage EU — IBKR
- Logged at 2026-11-27 14:37 UTC
- mode: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected here: no broker env in the cloud session; the executor server trades)

## Stage EU — universe and baselines
- Logged at 2026-11-27 14:39 UTC
- 28 scheduled, 5 eligible above $100k, all 5 hunted (under cap): uk 2 (EAH, POLR), no 2 (CAPT, NORSE), se 1 (SIVE). Largest market uk 40%. bankier.pl 403 (PL issuer calendar unavailable). Registers read: no, se, uk. anchor_covered: POLR, SIVE. Session: SIVE amc; CAPT and POLR session_unresolved (bmo?).

## Stage EU — hunts launched
- Logged at 2026-11-27 14:40 UTC
- One wave of 5: EAH, POLR (unpriced-hunter-uk); CAPT, NORSE (nordic/no); SIVE (nordic/se).

## Stage EU — hunts banked (1)
- Logged at 2026-11-27 14:41 UTC
- POLR back: phantom as a results event (interims RNS 2026-11-24 07:00; 11-30 is an RNS Reach investor webinar at 11:00 London). event_confirmed false, impact_sum 0. Running: EAH CAPT NORSE SIVE.

## Stage EU — hunts banked (2)
- Logged at 2026-11-27 14:43 UTC
- NORSE back: solvency event, not an ordinary print. Operating subsidiary filed bankruptcy 27 Nov 13:00 UTC, all 12 leases terminated, Recovery Box, ~0.011 NOK after -95%/20d. Q3 still calendared bmo 30 Nov, may be postponed. impact_sum -13.0, abs_move 45, p_up 33. Running: EAH CAPT SIVE.

## Stage EU — hunts banked (3)
- Logged at 2026-11-27 14:45 UTC
- EAH back: real interims 30 Nov (date per 6 Nov RNS; 07:00 by convention). H1 pre-released 6 Nov (-12.1%). impact_sum -0.6, abs_move 5.0, p_up 50. Running: CAPT SIVE.

## Stage EU — hunts banked (4)
- Logged at 2026-11-27 14:45 UTC
- SIVE back: real Q3, amc (~18:00 CET 30 Nov per issuer's 20 Nov release, moved from 26 Nov). Window close(11-30)->close(12-01). impact_sum +0.8, abs_move 13, p_up 48 (scaled -0.52, sign disagrees). Running: CAPT.

## Stage EU — hunts
- Logged at 2026-11-27 14:46 UTC
- 5/5 hunted. CAPT back: real Q3 bmo (07:30 CET pattern; 23 Nov notice sets 30 Nov), impact_sum +0.6, abs_move 5.0, p_up 56. POLR phantom (webinar of 24 Nov interims). SIVE amc.

## Stage EU — panel STARTED
- Logged at 2026-11-27 14:46 UTC
- 4 packs (SIVE, CAPT, EAH, NORSE), four judges

## Stage EU — panel
- Logged at 2026-11-27 14:49 UTC
- 4/4 judges, no fallback. Selected: NORSE short, panel_pct 100, 4/4. Not selected: CAPT 68 long (1/4), EAH 49 long, SIVE 28 long (sd 68, fable51 short).

## Stage EU — IBKR handoff
- Logged at 2026-11-27 14:49 UTC
- handoff written 14:49 UTC, before the note: 1 name. Offline plan at sealed spot on EUR 10,000: SELL NORSE 2,261,668 sh @ 0.0115 NOK (24.3%). Not taken: CAPT 68.2 (<70). Caveat for the operator: NORSE is in the Oslo Recovery Box at ~0.011 NOK after its operating subsidiary's bankruptcy filing (27 Nov 13:00 UTC); borrow for a short is very unlikely and a suspension is possible. The executor's rules decide; this session did not change the rule.

## Stage EU — done
- Logged at 2026-11-27 14:50 UTC
- Note published after the handoff (handoff 14:49 UTC). Pushed to main (EARNINGS_DATA_BRANCH=main). Calendar phantom again: POLR dated on an RNS Reach webinar of 24 Nov interims. NORSE is a solvency event, not a print.

## Stage E-P amc exit — 2026-11-30
- Logged at 2026-11-30 14:09 UTC
- Fired 14:08 UTC (09:08 ET). Guard mode --require-exit-tif opg exited 0 on LIVE and PAPER (amc -> open as day). verify --fix --submit: LIVE 9 exit legs all filled, none held; PAPER 11 exit legs all filled, none held; no UNFILLED, no rescue. close --today-only --submit: LIVE nothing due, PAPER nothing due, no orders sent and no refusals (2026-11-27 E-P names HMR/BOSC/NAT are all 2026-11-30 bmo, left for E-P's own run).

## Edge hunt (panel) — 2026-11-30 amc + 2026-12-01 bmo — STARTED
- Logged at 2026-11-30 18:08 UTC
- Fired 18:07 UTC (13:07 ET). Universe 10 names (RBRK NNE CANG PXS MOB amc; CPRT NIO VSTS CTRN AMBR bmo), baselines sealed (CPRT on retry after a bars HTTPError). SEC_USER_AGENT not set in this environment, so www.sec.gov history reads may be empty (hist_n=0 on several). Plan: 1 sweep, up to 10 searchers, 4 judges.

## Edge hunt (panel) — wave 1
- Logged at 2026-11-30 18:12 UTC
- Sweep: 10 in window, 10 confirmed, 0 phantom, CANG session unsettled (release hour not stated, 9pm ET call; hunted as amc). Hunting all 10, none shed (cap 20). Wave 1 (8): RBRK NNE CANG PXS MOB VSTS CTRN NIO; wave 2 next turn: CPRT AMBR. CTRN baseline_history_trustworthy=false.
## Edge hunt (panel v3b) — 2026-11-30 amc + 2026-12-01 bmo — STARTED
- Logged at 2026-11-30 18:13 UTC
- Fired 18:11 UTC (13:11 ET). Universe 10 names (--window, no unknown-session rows). Baselines sealed into edge-panel-v3b/baselines before any agent. Plan: one edge-sweep, up to 10 unpriced-searcher-v3b (<=6 per turn, amc first), four panel-judge-v3b judges in one message. No orders.

## Edge hunt (panel v3b) — wave 1
- Logged at 2026-11-30 18:20 UTC
- Sweep: 10 in window, 10 confirmed, 0 phantom, 0 session unsettled, none shed (cap 20). Wave 1 (6 unpriced-searcher-v3b, agent form): RBRK NNE CANG MOB PXS (amc) + VSTS. Wave 2 next turn: CTRN NIO CPRT AMBR.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-11-30 18:26 UTC
- 18:26 UTC (13:26 ET): all 10 searchers returned, hunt_status 0 unfinished of 10 (none retried). LIVE: mode ok (enabled, kill switch off); flatten found 0 positions held, nothing sold, no amc leg left over. PAPER: flatten found 0 positions held, nothing sold.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-11-30 18:26 UTC
- 10 packs, four judges

## Edge hunt (panel) — panel
- Logged at 2026-11-30 18:31 UTC
- 4/4 judges on pinned models, no fallback, 10/10 coverage. Selected (panel_pct>=80, 4 present): NIO short 83, AMBR short 81. Next: CPRT 78 short, RBRK 76 short, PXS 76 long, CANG 74 short (70-79 band; top-up applies only on a 0- or 1-name day, so not today). Stage E files absent (Routine stopped).

## Edge hunt (panel) — step 6b buy
- Logged at 2026-11-30 18:35 UTC
- 18:35 UTC (13:35 ET), after the note. Selected NIO short 83 and AMBR short 81; AMBR not shortable at Alpaca (dropped before the split), so one strong name and top-up APPLIED with CPRT, RBRK, PXS (70-79). CANG also not shortable. LIVE (equity $3,272): NIO -567 50.0%, CPRT -16, RBRK -4, PXS +112; NIO/CPRT/RBRK filled, PXS buy limit still working (thin, 0.4m turnover) at status time. PAPER (equity $23,294): NIO -4037 50%, CPRT -119, RBRK -32, PXS +797; NIO/CPRT/RBRK filled, PXS working. Same names on both books. Any PXS limit that does not fill expires at the close.

## Edge hunt (panel) — done
- Logged at 2026-11-30 18:35 UTC
- Note, panel, book and status published. Stage E absent (no <RUN>/edge). SEC_USER_AGENT missing in this environment: FPI baselines had no reaction history. Merge needed once on publish (other stages pushing to main); resolved by merge, no force.

## Edge hunt (panel v3b) — searchers done
- Logged at 2026-11-30 18:38 UTC
- 10 of 10 hunts returned, all search_complete, all carry expectations/next_guide/evidence_type (no relaunch). No alpaca_trade.py call (stage places no orders; steps 3s/6b skipped). edge_score ranked 10; V2 grounded written before first print.

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-11-30 18:38 UTC
- 10 packs, four panel-judge-v3b judges

## Edge hunt (panel v3b) — panel
- Logged at 2026-11-30 18:44 UTC
- All four v3b judges ran on pinned models, 10/10 coverage each. Scored twice: --dry-run on E-P scale -> edge-scores-panel-epscale.json; own history -> edge-scores-panel.json (40 sizes appended to panel-history-v3b.json). Selected (panel_pct>=80): CTRN long 90, CANG short 88, CPRT short 86, NIO short 85, PXS long 81. vs E-P (selected AMBR, NIO): overlap NIO; rho panel_pct_signed +0.818 on 10 names. No orders.

## Holistic research — 2026-11-30 — STARTED
- Logged at 2026-11-30 19:16 UTC
- 14:17 ET. Pick from E-P sweep, playbook hp.v4 + control hp.v1 on every name, then resolve/evaluate.

## Holistic research — learning step
- Logged at 2026-11-30 19:34 UTC
- 20/20 hunts ok (holistic-researcher type, both arms per name, rolling pairs under the 8-concurrency cap), 0 recommendations, published 19:34 UTC. Comparison with E-P appended: sign disagreements RBRK, AMBR, MOB (evolving), VSTS (control). resolve: 0 new, 28 still pending (the 11-25 run's name-arms; not resolved by today). Gate CLOSED: hp.v4 has 3/30 resolved names over 1/3 run days; drift alarm off (60 recent pairs, diff +0.004, t 0.69). Reflector not launched. Tomorrow uses hp.v4.
