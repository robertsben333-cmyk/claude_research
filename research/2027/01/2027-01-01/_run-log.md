# Run log — 2027-01-01

## Stage E-P amc exit — STARTED
- Logged at 2027-01-01 14:06 UTC
- 2027-01-01 14:06 UTC (09:06 NY). New Year's Day, US market holiday. Running guard, verify, close on live then paper.

## Stage E-P amc exit — 2027-01-01
- Logged at 2027-01-01 14:07 UTC
- New Year's Day, US market closed. Guards: live exit 0, paper exit 0 (amc open as day, matched on placement). Verify --fix: live 29 exit legs all filled, paper 31 all filled, 0 UNFILLED, 0 rescues. Close --today-only: live (35 runs) and paper (54 runs) found no leg with exit date 2027-01-01; nothing sent, nothing refused.

## Stage EU — Europe researcher — STARTED
- Logged at 2027-01-01 14:32 UTC
- 2027-01-01 14:32 UTC: fired on New Year's Day (Fri, European markets closed). Sealing for next open European session, event date 2027-01-04 (Mon). Plan: mode, universe, seal, provenance, hunters in waves of 5, score, panel, note, handoff. Publishing to main (EARNINGS_DATA_BRANCH pinned).

## Stage EU — IBKR
- Logged at 2027-01-01 14:32 UTC
- mode: broker=IB Gateway on the executor's server (auth tws); session only hands over. Last line: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected here; no broker call made).

## Stage EU — done (empty, recheck)
- Logged at 2027-01-01 14:34 UTC
- Event date 2027-01-04 (Mon; all ten markets open) was already sealed empty by the 2026-12-31 fire; resumed rather than restarted. Recheck into europe/universe-recheck-2027-01-01.json: 0 scheduled/eligible/hunted in all ten markets; Yahoo read in all ten (gap from first run closed); EQS 404, bankier 403, Investegate 01-01 day page empty (UK holiday). No baselines/hunters/panel. handoff refused (no edge-scores-panel.json); no ibkr-handoff.json, executor buys nothing. Pushed to main (EARNINGS_DATA_BRANCH=main).

## Stage EU — publish confirmed
- Logged at 2027-01-01 14:34 UTC
- origin/main at 48c812723 (stage EU: Europe ranking for 2027-01-04 (empty, recheck)).

## Edge hunt (panel) — 2027-01-01 — STARTED
- Logged at 2027-01-01 18:07 UTC
- 18:07 UTC fire (13:06 NY, EST). New Year's Day, US market closed. Plan: universe (--window), sweep/searchers if any confirmed names, 3s flatten (expect market-closed/flat), panel, note; 6b buy cannot run on a closed market.

## Edge hunt (panel) — universe, 3s sell, score
- Logged at 2027-01-01 18:12 UTC
- 18:12Z edge_universe.py --window and --date 2027-01-04 bmo failed (nasdaq ReadTimeout x4; finnhub/fmp no_api_key; curl to api.nasdaq.com 000). No amc on a holiday; 01-04 bmo already swept empty by the 12-31 E-P run (ZENA/CURR/DRVN unconfirmed) and a WebSearch check found no release. Universe 0, sweep not run, 0 searchers, none shed or unfinished. 3s: live mode ok, flatten 0 held/0 closed; paper flatten 0 held/0 closed; no amc leg still held. edge_score 0 names; V2 not written (no datable print); panel_packs 0 packs, no judges run. Provenance US-P stamped. Note written.

## Edge hunt (panel) — step 6b buy
- Logged at 2027-01-01 18:13 UTC
- 18:13Z (market closed, New Year's Day) live then paper: plan and open both exit 'no edge-scores-panel.json: the panel has not been scored for this run' (0-pack day); nothing sent on either account. status: live all cash $2,971.24, paper all cash $20,819.14, 0 positions. Stage E edge/ absent at end of run: no comparison line.

## Holistic ensemble — 2027-01-01 — STARTED
- Logged at 2027-01-01 18:41 UTC
- 13:41 ET fire on New Year's Day (NYSE closed); pick from E-P sweep if any, else empty day and scoring only

## Holistic ensemble — names
- Logged at 2027-01-01 18:41 UTC
- Empty day: New Year's Day, NYSE closed. E-P published an empty note (universe 0, no sweep.json; edge_universe.py nasdaq ReadTimeout, no Finnhub/FMP keys; 01-04 bmo swept empty on 12-31). pick exit 3; step-1 fallback skipped because it calls the same failing edge_universe.py. 0 researchers launched.

## Holistic ensemble — scoring
- Logged at 2027-01-01 18:42 UTC
- resolved 0 new (4 names/2 days total), strong 0/2 right, v3=v5 sign 4/4, weights equal for next run

## Holistic research — 2027-01-01 — STARTED
- Logged at 2027-01-01 19:16 UTC
- 19:17 UTC (14:17 ET) fire on New Year's Day (NYSE closed). Plan: pick from E-P sweep (E-P published an empty day), else empty day; then learning step (resolve, evaluate, reflector if gate open).

## Holistic research — names
- Logged at 2027-01-01 19:17 UTC
- Empty day: NYSE closed (New Year's Day). pick exit 3 (no E-P sweep.json; E-P universe 0). Step-1 fallback tried: edge_universe.py --window -> no calendar (nasdaq ReadTimeout; finnhub/fmp no_api_key). 0 names, 0 researchers, no recommendations.

## Holistic research — learning step
- Logged at 2027-01-01 19:18 UTC
- resolved 0 new (8 pending). Gate open: hp.v5 91/30 names, 13/3 days; drift alarm off (60 pairs, -0.01, t -1.55). Reflector: keep (nothing resolved since 12-29; P4 fallen-stock lean watched against the pre-set 15-name trigger, bucket at 10). Tomorrow's run uses hp.v5.
