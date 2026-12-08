# Run log — 2026-12-08

## Stage E-P amc exit — 2026-12-08
- Logged at 2026-12-08 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guard mode --require-exit-tif opg: live exit 0, paper exit 0 (matched on placement, amc -> day). verify --fix --submit: live 21 exit legs over 17 runs all ok, nothing UNFILLED, no rescue; paper 23 exit legs over 36 runs all ok, nothing UNFILLED, no rescue. close --today-only --submit: live and paper sent nothing and refused nothing — no leg has exit date 2026-12-08, because the 2026-12-07 edge-panel run bought no entries on either account (alpaca-orders.json and alpaca-orders-live.json carry 0 entries).

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-08 14:37 UTC
- Fired 14:36 UTC 2026-12-08 (15:36 Amsterdam). Sealing for event date 2026-12-09 (Wed). Plan: universe -> baselines -> provenance -> hunters in waves of 5 -> score -> 4-model panel -> note -> IBKR handoff. Note: origin/main had been force-pushed and the container's local main had diverged (58 local-only commits whose content is on the remote under rewritten history); switched local main to origin/main, old tip kept as local branch backup/local-main-before-1208 (not pushed).

## Stage EU — IBKR
- Logged at 2026-12-08 14:37 UTC
- mode: broker=IB Gateway on the executor's server (execution_eu.auth tws); would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected here: no broker env in this session).

## Edge hunt (panel) — 2026-12-08 amc + 2026-12-09 bmo — STARTED
- Logged at 2026-12-08 18:08 UTC
- Fired 18:07 UTC (13:07 ET). 17 names in window (11 amc, 6 bmo), baselines sealed. Plan: 1 edge-sweep, up to 17 unpriced-searchers (cap 20), 4 judges. Sell at step 3s, buy at step 6b, live then paper.

## Edge hunt (panel v3b) — 2026-12-08 amc + 2026-12-09 bmo — STARTED
- Logged at 2026-12-08 18:14 UTC
- Fired 18:10 UTC (13:10 ET). 17 names in window (11 amc, 6 bmo). Baselines sealed into edge-panel-v3b/baselines (SNPS, CASY bars_failed on Yahoo 429, retrying). Plan: 1 edge-sweep, up to 17 unpriced-searcher-v3b (cap 20, max 6 per turn), 4 panel-judge-v3b-* judges. No orders.
## Edge hunt (panel) — wave 1
- Logged at 2026-12-08 18:11 UTC
- Sweep: 17 confirmed, 0 phantom, 1 session unsettled (BRZE: pending Salesforce cash takeover at $47.50, no calls/guidance; amc from Nasdaq calendar only; history untrustworthy). GLOO history untrustworthy (cadence_implausible). Hunting all 17 (cap 20), none shed. Wave 1 (amc, 8): NAVN LULU MAMA GLOO WOOF AVAV BNED MIND. Wave 2 next turn: CASY SNPS BRZE + PPIH JILL CGNT PLAB CHWY CPB.

## Edge hunt (panel v3b) — wave 1
- Logged at 2026-12-08 18:20 UTC
- Sweep: 17 confirmed, 0 phantom, 0 session unsettled. BRZE pinned to the Salesforce $47.50 cash deal (priority 4). History untrustworthy: GLOO, BNED, CGNT, BRZE. Hunting all 17, none shed. Wave 1 (amc, 6): MAMA GLOO WOOF NAVN AVAV BNED; then CASY LULU MIND SNPS BRZE JILL; then PLAB PPIH CHWY CGNT CPB.

## Edge hunt (panel) — step 3u/3s
- Logged at 2026-12-08 18:27 UTC
- 17 of 17 searchers returned by 18:28 UTC (one wave of 8, then relaunched as slots freed; no relaunch needed), hunt_status: 0 unfinished. 3s flatten: live account 0 positions held (closed); paper account 0 positions held (closed). No amc leg was still held.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-08 18:27 UTC
- 17 packs, four judges (opus5, opus55, sonnet55, fable51)

## Edge hunt (panel) — panel and note
- Logged at 2026-12-08 18:37 UTC
- Four judges on pinned models (opus5, opus55, sonnet55, fable51), no fallback; opus5 missed WOOF on its first pass, re-launched once for that id, merged. Selected at 80: none. WOOF 78.8 long (3 of 4 in own top 20%) is the only 70-79 name -> top-up no-strong mode. 0 of 17 above the 2.8 floor. Stage E dir absent (Routine stopped). Note written.

## Edge hunt (panel) — step 6b book
- Logged at 2026-12-08 18:39 UTC
- 18:40 UTC. No name at panel_pct >= 80; top-up APPLIED in no-strong mode on WOOF (78.8 long, four judges), 33% cap. LIVE: equity $3,082, WOOF long 445 sh filled @ 2.2879 ($1,018, 33.0%). PAPER: equity $23,285, WOOF long 3362 sh filled @ 2.29 ($7,699, 33.0%). No unfilled entries; no refusals. Exit 2026-12-09 (amc leg, E-PX at the open).

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-08 18:43 UTC
- 17 searchers finished (search_complete true on all 17, v3b fields on all 17, unpriced-searcher-v3b agent, no fallback, none unfinished or retried). edge_score: 17 rankable, MAMA and LULU clear the 2.8 floor. 17 packs, four panel-judge-v3b-* judges.

## Edge hunt (panel v3b) — done
- Logged at 2026-12-08 18:53 UTC
- Four judges ran on pinned models (opus5, opus55, sonnet55, fable51), 17/17 coverage each, no fallback. Own history: LULU short 86 and MAMA long 82 selected; AVAV long 76 next. E-P scale (dry run): LULU 86, MAMA 80. Stage E-P same day selected none; rho(panel_pct_signed) v3b vs E-P +0.67 over 17 names; opposite sides on AVAV, BNED, CGNT. 68 sizes appended to panel-history-v3b.json. No orders, no alpaca_trade.py, no shadow ledger. V2 grounded written before the first print.

## Holistic research — 2026-12-08 — STARTED
- Logged at 2026-12-08 19:16 UTC
- Stage H fired 19:16 UTC (14:16 ET); picking names from E-P's sweep, two arms per name (hp.v5 evolving, hp.v1 control).

## Holistic research — waves
- Logged at 2026-12-08 19:17 UTC
- Wave 1 launched 19:2x UTC: NAVN LULU MAMA GLOO x2 arms (holistic-researcher definition found). Waves 2 (WOOF AVAV BNED MIND) and 3 (PPIH JILL CGNT PLAB) follow; shed by cap: CHWY CASY CPB SNPS BRZE.

## Holistic research — all names launched
- Logged at 2026-12-08 19:29 UTC
- All 12 names launched on both arms by ~19:29 UTC (8-concurrent limit, pairs launched as slots freed). MIND control returned search_complete:false (Yahoo 429); one relaunch pending a free slot.

## Holistic research — learning step
- Logged at 2026-12-08 19:36 UTC
- 24/24 hunts ok (MIND control relaunched once after a Yahoo 429; second run complete), 0 recommendations, published 19:36 UTC. Resolved 24 name-arms. Gate closed: 13/30 names, 2/3 days on hp.v5; drift alarm off (60 pairs, diff -0.001). Reflector not launched; tomorrow runs hp.v5.
