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
