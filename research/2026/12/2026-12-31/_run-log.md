# Run log — 2026-12-31

## Stage E-P amc exit — 2026-12-31 — STARTED
- Logged at 2026-12-31 14:06 UTC
- 14:06 UTC: guard, verify --fix, close --today-only on live then paper

## Stage E-P amc exit — 2026-12-31
- Logged at 2026-12-31 14:07 UTC
- 14:07Z (09:07 ET). Guard live+paper: exit 0 (amc -> open as market DAY; matched on placement, auction_orders False). verify --fix --submit: live 29 exit legs all filled, paper 31 all filled; 0 UNFILLED, 0 rescues. close --today-only --submit: live 34 runs, paper 53 runs, 0 legs due, 0 orders sent, 0 refusals. Consistent with 2026-12-30 E-P (sweep 0 of 3 confirmed, no book bought).

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-31 14:32 UTC
- 14:32Z: fired 13:30 cron, markets still open. Sealing for the next European session. 2027-01-01 is New Year's Day (all ten closed) and 01-02/03 is a weekend, so the planned event date is 2027-01-04 (Mon), RUN research/2027/01/2027-01-04/europe/. Plan: ibkr mode, universe, seal, provenance, hunters in waves of 5, score, panel, note, handoff, publish.
- Note: origin/main was force-rewritten since the container's clone (local main diverged 50/50 on a shallow clone). Working on a local branch cut from origin/main; publish.sh pushes HEAD:main. Local stale main untouched.

## Stage EU — IBKR
- Logged at 2026-12-31 14:33 UTC
- mode: IBKR_ENVIRONMENT=None, IBKR_ACCOUNT_ID=missing; broker=IB Gateway on the executor's server (auth tws). 'would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is live' — expected here, this session makes no broker call.

## Stage EU — done
- Logged at 2026-12-31 14:42 UTC
- 14:42Z: sealed for event date 2027-01-04 (Mon; 01-01 holiday, 01-02/03 weekend). 0 eligible of 1 scheduled (KRPZ, AIM suspension 07:30 on 01-04, $0 turnover < $100k floor). All ten vendor calendars read. Yahoo calendar unavailable in all ten markets ('quote endpoint failed on every batch'). bankier.pl HTTP 403. No baselines, hunters, scores or panel.
- IBKR handoff not written: ibkr_trade.py handoff refuses without edge-scores-panel.json, and no panel can exist with 0 names. The executor buys nothing. Publishing to main (EARNINGS_DATA_BRANCH=main pinned) from a local branch cut from the force-rewritten origin/main.

## Edge hunt (panel) — 2026-12-31 — STARTED
- Logged at 2026-12-31 18:09 UTC
- 18:10Z (13:10 ET). Plan: universe --window (amc 12-31 + bmo 2027-01-04? next trading day), seal baselines in edge-panel/, sweep, <=20 unpriced-searcher, 3s flatten live+paper, score, grounded V2, panel 4 judges, note, 6b buy live+paper before 16:00 ET.

## Edge hunt (panel) — universe and baselines
- Logged at 2026-12-31 18:12 UTC
- 18:20Z edge_universe.py --window failed x2 (nasdaq ReadTimeout; finnhub/fmp no key); curl HTTP2 INTERNAL_ERROR. Substitute universe: earningswhispers 20261231 and 20270104 show no releases; stocktwits 2026-12-31 names SIDU, UXIN, LNAI (7 listed, 4 unnamed), 2027-01-04 names ZENA, CURR, DRVN (4 listed, 1 unnamed). Next trading day 2027-01-04. All session_unresolved. Baselines sealed by priced_in.py (LNAI only 1 usable bar; option chain only SIDU). 6 candidates.

## Edge hunt (panel) — sweep and wave
- Logged at 2026-12-31 18:16 UTC
- 18:15Z Sweep: 0 confirmed of 6, all unconfirmed/phantom (LNAI deregistered Form 25/15-12G; ZENA no period due, FY results after audit; UXIN no pre-announcement, always pre-announces; SIDU restating, late 10-Q, no date; DRVN restating, late 10-Q, no rescheduled call; CURR H1 due by 12-31 under Nasdaq rule but no date announced). 0 searchers launched, none shed, none unfinished. Provenance stamped US-P.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-31 18:16 UTC
- 18:16Z live: mode ok; flatten: 0 positions held, nothing closed. paper: flatten: 0 positions held, nothing closed. No amc leg was still held.

## Edge hunt (panel) — score and panel
- Logged at 2026-12-31 18:17 UTC
- 18:20Z edge_score: 0 of 6 rankable (no hunts). V2 written (0 grounded). panel_packs: 0 packs -> no judges run (all four members not run, not refused). edge_context ran. Stage E edge/ absent. Note written.

## Edge hunt (panel) — step 6b buy
- Logged at 2026-12-31 18:17 UTC
- 18:17Z (13:17 ET, market open) live then paper: plan and open both exit 'no edge-scores-panel.json: the panel has not been scored for this run' (0 packs day), nothing sent on either account. status: live all cash $2,962.06, 0 positions; paper all cash $20,819.14, 0 positions. Stage E edge/ absent at end of run, no comparison line. (Earlier lines stamped 18:15Z/18:20Z in text were written 18:16-18:17Z.)

## Holistic ensemble — 2026-12-31 — STARTED
- Logged at 2026-12-31 18:41 UTC
- 18:42 UTC (13:42 ET): pick from E-P sweep, 5 members per name, then score.

## Holistic ensemble — 2026-12-31 — empty day
- Logged at 2026-12-31 18:41 UTC
- E-P sweep on main confirmed 0 of 6 names (New Year's Eve window); pick wrote 0 names, no researchers launched.

## Holistic ensemble — scoring
- Logged at 2026-12-31 18:41 UTC
- resolve: 0 new, 0 pending, 4 in outcomes (2 days). Strong calls 0/2 right. v3=v5 sign 4/4, mean |diff| 4.0. Weights equal (gate 30 names/5 days per group, progress 4/2).

## Holistic research — 2026-12-31 — STARTED
- Logged at 2026-12-31 19:16 UTC
- 19:17Z (14:17 ET): stage H fire; pick from E-P sweep, research up to 12 names on hp.v5 + control hp.v1, then learning step. No orders.

## Holistic research — 2026-12-31 — empty day
- Logged at 2026-12-31 19:17 UTC
- pick: 0 names (E-P sweep confirmed 0 of 6). collect: 0 recommendations. No researchers launched.

## Holistic research — learning step
- Logged at 2026-12-31 19:18 UTC
- resolve: 0 new, 8 pending. Gate open: hp.v5 91/30 names, 13/3 days; no drift alarm (60 pairs, diff -0.01, t -1.55). Reflector: keep hp.v5, no ops (no new resolved names since 12-30; P4 risk bucket 10/15 views, below its pre-set trigger). Tomorrow: hp.v5.
