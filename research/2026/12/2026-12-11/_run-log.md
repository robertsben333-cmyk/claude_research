# Run log — 2026-12-11

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-10 14:37 UTC
- Fired 14:36 UTC 2026-12-10 (Thu), sealing for event date 2026-12-11 (Fri). Note: local clone's main had diverged from a force-updated origin/main; switched to origin/main e88825db6 (clean tree, no local work).

## Stage EU — IBKR
- Logged at 2026-12-10 14:37 UTC
- mode: IBKR_ENVIRONMENT=None IBKR_ACCOUNT_ID=missing broker=IB Gateway on executor server (auth tws); 'would refuse' line expected, cloud session only hands over.

## Stage EU — wave 1 launched
- Logged at 2026-12-10 14:46 UTC
- Universe: 4 scheduled, 1 eligible above $100k, 1 hunted: ALPUL (fr, Pullup Entertainment), session_unresolved (vendor time unknown, defaulted bmo). Yahoo calendar unavailable on every batch for all ten markets; bankier (pl) 403. Baseline sealed; provenance stamped.

## Stage EU — wave 1 landed
- Logged at 2026-12-10 14:50 UTC
- ALPUL: event_confirmed false. Issuer's own 2026-10-22 release dates H1 results 2026-12-16 after close; vendor date phantom. Not ranked; recommend event_occurred:false at resolve.

## Stage EU — panel
- Logged at 2026-12-10 14:50 UTC
- 0 packs (no rankable names); no judges spawned; edge-scores-panel.json not written.

## Stage EU — IBKR handoff
- Logged at 2026-12-10 14:50 UTC
- NOT written: ibkr_trade.py handoff refuses without edge-scores-panel.json, and a 0-pack day has none; not hand-fabricated. Executor has no book for today (would have been 0 names anyway). Tooling gap: handoff cannot express an empty-panel day.

## Stage EU — Europe researcher — DONE
- Logged at 2026-12-10 14:50 UTC
- 1 name hunted, 0 ranked. Yahoo calendar unavailable all ten markets; bankier 403. Publishing to main with EARNINGS_DATA_BRANCH=main.

## Stage E-P amc exit — 2026-12-11
- Logged at 2026-12-11 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live and paper both exit 0 (amc_open, amc -> open as day, matched on placement). verify --fix --submit: live 24 exit legs all ok, paper 26 all ok; nothing UNFILLED, no rescues. close --today-only --submit: live (20 runs) and paper (39 runs) sent nothing and refused nothing, because no edge-panel leg has an exit date of 2026-12-11. The 2026-12-10 E-P run bought nothing on either account (entries empty; its step 3s flattened DLTH, HOFT and VRA).

## Edge hunt (panel) — 2026-12-11 amc + 2026-12-14 bmo — STARTED
- Logged at 2026-12-11 18:08 UTC
- Fired 18:07 UTC / 13:07 ET (Fri). Window: 1 name (ZDGE bmo 12-14) of 30 calendar rows. Thin day (<10): session_resolve.py on 20 time-not-supplied rows killed 1, announced 0, carried 19 — none added (no company announcement; withholding --include-unknown per skill, as on 12-10). Baseline sealed 18:12 UTC (no option chain; expected move historical). Plan: 1 edge-sweep, then at most 1 searcher, 4 judges.

## Edge hunt (panel) — wave 1
- Logged at 2026-12-11 18:10 UTC
- Sweep 18:14 UTC: 1 of 1 confirmed (ZDGE bmo 2026-12-14, company release of 2026-12-03, session confirmed). 1 searcher launched; none shed.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-11 18:16 UTC
- Searcher returned 18:15 UTC, search_complete (hunt_status: 0 unfinished of 1). LIVE flatten: 0 positions held, account flat. PAPER flatten: 0 positions held, account flat (12-10 run bought nothing). No amc leg held.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-11 18:16 UTC
- 1 pack, four judges

## Edge hunt (panel) — panel and note
- Logged at 2026-12-11 18:18 UTC
- Panel 4/4 members on pinned models (opus5, opus55, sonnet55, fable51), 1 of 1 ids each. ZDGE panel_pct 58 short: none >= 80, none 70-79: no book, top-up not applicable. Stage E edge/ absent (Routine stopped): no comparison. Note published.

## Edge hunt (panel) — step 6b buy
- Logged at 2026-12-11 18:18 UTC
- 18:19 UTC, 161 min to the close. LIVE: equity $3,315, plan: ZDGE 58.2 at or below the 60 zero point, no name >= 80 or 70-79, nothing sent; all cash. PAPER: equity $25,037, same plan, nothing sent; all cash. No orders, no unfilled entries. DONE.

## Edge hunt (panel v3b) — 2026-12-11 amc + 2026-12-14 bmo — STARTED
- Logged at 2026-12-11 18:17 UTC
- Window has 1 timed name (ZDGE bmo 12-14, baseline sealed after two Yahoo crumb 429s). Thin day, so the 20 time-not-supplied rows were checked with session_resolve.py: 2 killed (CBAT, PFX already reported), 0 confirmed by press release, 18 carried. None of the 18 carried rows is confirmed by any source (cadence priors only; the TRT rule), so they stay out, as in stage E-P: the sweep runs on the one timed name. No orders, no shadow ledger.

## Edge hunt (panel v3b) — sweep
- Logged at 2026-12-11 18:20 UTC
- Sweep: 1 of 1 confirmed (ZDGE bmo 2026-12-14, company release 2026-12-03, session confirmed). 1 searcher (unpriced-searcher-v3b) launched; none shed.

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-11 18:26 UTC
- Searcher ZDGE returned, search_complete, v3b fields present (expectations, next_guide, evidence_type on 9 of 9). impact_sum -0.10, impact_scaled -0.40; V2 written before the print. 1 pack, four v3b judges.

## Edge hunt (panel v3b) — panel and note
- Logged at 2026-12-11 18:28 UTC
- Panel 4/4 v3b judges on pinned models. ZDGE panel_pct 37 short (E-P scale 37), not selected; opus5 52S opus55 60S sonnet55 32L fable51 66S. Stage E-P: 58 short, not selected. Overlap of selected sets: both empty; rho undefined on 1 name. No orders (stage places none). Note published.

## Holistic research — 2026-12-11 — STARTED
- Logged at 2026-12-11 19:16 UTC
- 14:17 ET fire. 1 name from E-P sweep (ZDGE bmo 2026-12-14), playbook hp.v5 + control hp.v1; 2 holistic-researchers, then learning step (gate open 37/30, 4/3).

## Holistic research — learning step
- Logged at 2026-12-11 19:24 UTC
- Resolved 14 new name-arms (10 pending). Gate OPEN: hp.v5 44/30 names, 5/3 days; no drift alarm (60 pairs, diff -0.003, t -0.45). Reflector: keep, no ops (one new day, paired Brier vs control -0.006, t -0.77). Tomorrow's run uses hp.v5.
