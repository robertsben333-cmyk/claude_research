# Run log — 2026-12-25

## Stage E-PX amc exit — STARTED
- Logged at 2026-12-25 14:06 UTC
- 2026-12-25 14:06 UTC (09:06 ET, Christmas, NYSE closed): guard live then paper, verify, close --today-only

## Stage E-P amc exit — 2026-12-25
- Logged at 2026-12-25 14:07 UTC
- 14:07 UTC, Christmas, NYSE closed. LIVE: guard ok (amc open as day); verify 28 exit legs all filled, 0 UNFILLED, 0 rescues; close --today-only: no legs due, nothing sent. PAPER: guard ok; verify 30 exit legs all filled, 0 UNFILLED, 0 rescues; close --today-only: no legs due, nothing sent. No refusals.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-25 14:32 UTC
- 2026-12-25T14:32:16Z fired on 2026-12-25 (Christmas; EU markets closed today). Plan: universe for next open European session (expected 2026-12-28, check market_closed per market), seal, hunt in waves of 5, score, panel, note, IBKR handoff. Publishing to main (EARNINGS_DATA_BRANCH=main).

## Stage EU — IBKR
- Logged at 2026-12-25 14:34 UTC
- ibkr_trade.py mode: broker=IB Gateway on the executor's server (auth tws); cloud only hands over. (Local mode line notes IBKR_ENVIRONMENT unset here, expected: no gateway in this session.) No flatten/open/check called.

## Stage EU — Europe researcher — 2026-12-28 (recheck, empty)
- Logged at 2026-12-25 14:34 UTC
- Sealed-for date 2026-12-28 (next open EU session; 12-25 holiday everywhere, 12-26 Saturday, UK closed 12-28). Yesterday's fire already published an empty 2026-12-28 run; re-ran eu_universe.py into europe/universe-recheck-2026-12-25.json: 0 scheduled/eligible/hunted in all ten. Yahoo firm dates read in all 9 open markets this time (failed on 12-24); issuer calendars read 0; bankier (pl) HTTP 403. No hunters, panel or ibkr-handoff.json. Published to main.

## Edge hunt (panel) — STARTED
- Logged at 2026-12-25 18:07 UTC
- 2026-12-25T18:07:33Z fired on 2026-12-25 (Christmas, NYSE closed). Plan: universe --window into edge-panel/, sweep, ≤20 searchers, 3s flatten live then paper, panel, note, 6b (open will refuse a closed market).

## Edge hunt (panel) — 2026-12-25 — EMPTY (holiday, calendar unavailable)
- Logged at 2026-12-25 18:09 UTC
- 18:07-18:12 UTC: edge_universe.py --window failed 3x and --date 2026-12-28 --session bmo 1x (nasdaq ReadTimeout; finnhub/fmp no_api_key), so there is no universe. NYSE closed (Christmas). 12-28 bmo Stocktwits rows (UXIN YRD ENGN CURR) were already swept unconfirmed on 12-24 and are not re-hunted. 0 sweep, 0 searchers, 0 packs, 0 judges. Step 3s: live and paper each held 0 positions, nothing closed. Step 6b follows the note: no edge-scores-panel.json, market closed.

## Edge hunt (panel) — 6b
- Logged at 2026-12-25 18:10 UTC
- plan/open refused on live and on paper (no edge-scores-panel.json); NYSE closed. status: live equity $3,260.46 all cash, paper $23,464.61 all cash, 0 positions.

## Edge hunt (panel v3b) — STARTED
- Logged at 2026-12-25 18:11 UTC
- 2026-12-25T18:11:16Z fired on 2026-12-25 (Christmas, NYSE closed). Plan: universe --window into edge-panel-v3b/, sweep, ≤20 v3b searchers (≤6/turn), v3b panel, two panel_score calls, note. No orders.

## Edge hunt (panel v3b) — 2026-12-25 — EMPTY (holiday, calendar unavailable)
- Logged at 2026-12-25 18:12 UTC
- 18:12 UTC: edge_universe.py --window and --date 2026-12-28 --session bmo --include-unknown both failed (nasdaq ReadTimeout; finnhub/fmp no_api_key). NYSE closed (Christmas). 0 universe, 0 sweep, 0 v3b searchers, 0 packs, 0 judges, panel_score not run, panel-history-v3b.json untouched. No alpaca calls. edge_grounded_score.py ran on edge-panel-v3b (see note).

## Holistic ensemble — 2026-12-25 — STARTED
- Logged at 2026-12-25 18:41 UTC
- 2026-12-25T18:41:36Z fired (Christmas, NYSE closed). Plan: pick from E-P sweep; E-P logged no universe (nasdaq timeout, holiday), so expect an empty day, then scoring step 5.

## Holistic ensemble — 2026-12-25 — EMPTY (holiday, no sweep)
- Logged at 2026-12-25 18:42 UTC
- 18:42 UTC: pick exit 3, no E-P sweep (E-P logged no universe). Fallback edge_universe.py --window also failed (nasdaq ReadTimeout; finnhub/fmp no_api_key). NYSE closed (Christmas). 0 names, 0 researchers. Running step 5 only.

## Holistic ensemble — scoring
- Logged at 2026-12-25 18:42 UTC
- resolve: 0 new, 0 pending, 2 in outcomes (KBH, SRXH from 12-22). Strong so far 1 (KBH, wrong, -0.8%). v3=v5 sign 2/2, mean |diff| 5.5. Weights equal for next run (needs 30 names/5 days per group).

## Holistic research — 2026-12-25 — STARTED
- Logged at 2026-12-25 19:16 UTC
- 2026-12-25T19:16:17Z fired (Christmas, NYSE closed). Plan: pick from E-P sweep (E-P logged no universe, expect exit 3), fallback universe once, then learning step.

## Holistic research — 2026-12-25 — EMPTY (holiday, no sweep)
- Logged at 2026-12-25 19:18 UTC
- 19:18 UTC: pick exit 3 (no E-P sweep; E-P logged no universe). Fallback edge_universe.py --window: no calendar (nasdaq ReadTimeout; finnhub/fmp no_api_key). NYSE closed (Christmas). 0 names, 0 researchers, no recommendations.

## Holistic research — learning step
- Logged at 2026-12-25 19:18 UTC
- resolve 0 new, 8 pending, 525 in outcomes. Gate OPEN: 89/30 names, 12/3 days on hp.v5; drift alarm no (60 pairs, diff -0.01, t -1.6). Reflector: keep (no new resolutions since 12-24 keep). Version tomorrow: hp.v5.
