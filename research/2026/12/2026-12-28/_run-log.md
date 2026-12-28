# Run log — 2026-12-28

## Stage E-P amc exit — 2026-12-28 — STARTED
- Logged at 2026-12-28 14:07 UTC
- 14:07 UTC: guards passed on live and paper (amc open as day); running verify then close --today-only, live first.

## Stage E-P amc exit — 2026-12-28
- Logged at 2026-12-28 14:08 UTC
- 14:07 UTC (09:07 ET). Guards: live and paper both exit 0 (amc open as day; matched on placement, not literal tif). Verify --fix --submit: live 28 exit legs all ok, paper 30 all ok; no UNFILLED, no rescues. Close --today-only --submit: live (31 runs) and paper (50 runs) found no leg with exit date 2026-12-28; nothing sent, no refusals.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-28 14:32 UTC
- 2026-12-28T14:32:44Z fired 2026-12-28 (Mon; UK closed, Boxing Day substitute). Sealing for EVENT-DATE 2026-12-29 (Tue), pending per-market market_closed in universe.json. Plan: universe -> seal -> hunters in waves of 5 -> edge_score -> panel -> note -> IBKR handoff. Publishing to main (EARNINGS_DATA_BRANCH pinned).
