# Run log — 2026-12-29

## Stage E-P amc exit — 2026-12-29 — STARTED
- Logged at 2026-12-29 14:06 UTC
- 14:06Z: guards pass on live and paper; running verify then close --today-only, live first.

## Stage E-P amc exit — 2026-12-29
- Logged at 2026-12-29 14:07 UTC
- 14:07Z (09:07 ET). Guards: live exit 0, paper exit 0 (amc open as day, matched on placement). Verify --fix: live 28 exit legs all filled, paper 30 all filled; 0 UNFILLED, 0 rescues. Close --today-only: live 0 legs sent, paper 0 legs sent, 0 refusals. Nothing due: the 2026-12-28 E-P run confirmed 0 names and placed no entries on either account (flatten found no positions).

## Edge hunt (panel) — 2026-12-29 — STARTED
- Logged at 2026-12-29 18:07 UTC
- 18:07Z: universe --window, seal baselines, one edge-sweep, up to 20 unpriced-searchers, sell at 3s, four blind judges, buy at 6b (live then paper).

## Edge hunt (panel) — universe and baselines
- Logged at 2026-12-29 18:11 UTC
- 18:11Z edge_universe.py --window failed x2 (nasdaq ReadTimeout; finnhub/fmp no key), curl HTTP2 INTERNAL_ERROR. Substitute universe from earningswhispers.com/calendar/20261229 + 20261230 and the Stocktwits headline lists for 12-29/12-30: amc 12-29 AVXL ZENA DRUG; bmo 12-30 TAYD YRD UXIN ENGN (IH bmo 12-29 and NRT amc 12-30 out of window; 5+1 Stocktwits names unnamed). All session_unresolved. Baselines sealed by priced_in.py (AVXL bars failed twice, ok on the third try; options chain only on AVXL, impl 55.6%). UXIN $0.13m/day below the $200k floor -> _below_floor. 6 eligible.

## Edge hunt (panel) — sweep and wave
- Logged at 2026-12-29 18:17 UTC
- 18:17Z Sweep: 2 confirmed (AVXL amc 12-29, YRD bmo 12-30), 0 phantom, 4 unconfirmed (ENGN TAYD DRUG ZENA, vendor rows only), not hunted. One wave: 2 unpriced-searchers, none shed for budget. Provenance stamped US-P (us-searcher.v4, claude-opus-5-5). Sweep could not fetch morningstar.com or businesswire.com (403).

## Edge hunt (panel) — 3s sell
- Logged at 2026-12-29 18:26 UTC
- 18:26Z Both searchers returned with search_complete true (hunt_status: 0 unfinished of 2). flatten: live held 0 positions and closed none; paper held 0 positions and closed none. No amc leg was still held.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-29 18:26 UTC
- 18:26Z 2 packs (AVXL, YRD), four judges. edge_score: YRD -6.50 clears the 2.8 floor, AVXL +1.00 does not. V2 written (before the first print).

## Edge hunt (panel) — panel and note
- Logged at 2026-12-29 18:29 UTC
- 18:29Z 4/4 judges ran on pinned agents (opus5, opus55, sonnet55, fable51), full coverage. Selected: YRD 100 short (k=4), AVXL 90 long (k=4). YRD not lendable at Alpaca on the assets snapshot and thin ($0.32m/day). Stage E edge/ absent, so no comparison. Note: edge-panel/edge-note.md.

## Edge hunt (panel) — 6b buy
- Logged at 2026-12-29 18:30 UTC
- 18:30Z Live: AVXL long 2295 sh filled @ 0.71 ($1,630, 50% of $3,260 equity). Paper: AVXL long 16522 sh filled @ 0.7101 ($11,732, 50% of $23,465). YRD (100 short) dropped on both: not shortable at Alpaca. Top-up enabled, 1 strong tradable name, no 70-79 candidates, so the other 50% stays cash on both accounts. No unfilled entries. Shadow ledger not run (by design).

## Holistic ensemble — 2026-12-29 — STARTED
- Logged at 2026-12-29 18:41 UTC
- 13:41 ET fire; pick from E-P sweep, 5 members per name, collect by 15:45 ET, then score.

## Holistic ensemble — scoring
- Logged at 2026-12-29 18:50 UTC
- 10/10 hunts ok; YRD strong short (ens 94.5, 5/5), AVXL 35.0 up 5/5; views published 18:50 UTC. Resolved 2 names/1 day (0 new, AVXL/YRD pending); strong calls so far 1, 0 right; v3=v5 sign 2/2; weights equal. Stage H not yet published at compare time. Researchers note SEC_USER_AGENT unset (sec.gov 403 for curl).

## Holistic research — 2026-12-29 — STARTED
- Logged at 2026-12-29 19:16 UTC
- 19:17Z (14:17 ET) fire; pick from E-P sweep (2 confirmed names), evolving hp.v5 + control hp.v1 per name in one wave, collect by 15:45 ET, then learning step (gate open).

## Holistic research — learning step
- Logged at 2026-12-29 19:24 UTC
- Recs published 19:23Z (YRD short 67; AVXL none). resolve: 0 new (12 pending). Gate open: hp.v5 89/30 names, 12/3 days; drift alarm off (60 pairs, -0.01, t -1.6). Reflector: keep (no new resolved data since 12-22). Tomorrow uses hp.v5.
