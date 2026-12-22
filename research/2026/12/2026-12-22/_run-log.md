# Run log — 2026-12-22

## Stage E-P amc exit — 2026-12-22
- Logged at 2026-12-22 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live and paper both exit 0 (amc -> open as market DAY, matched on placement). Verify --fix: live 26 legs all closed, paper 28 legs all closed, nothing UNFILLED, no rescue. Close --today-only: LIVE RFIL amc SELL market DAY queued for open, order a4dd4a10-7093-44ff-9dc3-7e0d0604227a; PAPER RFIL amc SELL market DAY queued for open, order 9170faac-226d-415d-b0a0-d11f7bde618a (both from 2026-12-21 edge-panel). No refusals, no bmo legs due.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-22 14:32 UTC
- Fired 14:31 UTC 2026-12-22 (15:31 Amsterdam). Sealing for event date 2026-12-23 (next European session). Plan: universe -> baselines -> provenance -> hunters in waves of 5 -> score -> four-judge panel -> note -> IBKR handoff. Publishing to main.

## Stage EU — IBKR
- Logged at 2026-12-22 14:33 UTC
- mode: IBKR_ENVIRONMENT=None IBKR_ACCOUNT_ID=missing; broker = IB Gateway on executor server (auth tws); this session only hands off. Last line: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected in the cloud session; the server holds credentials).

## Stage EU — Europe ranking for 2026-12-23 — EMPTY
- Logged at 2026-12-22 14:35 UTC
- Universe empty: 0 scheduled, 0 eligible across all ten markets for event date 2026-12-23 (pre-Christmas; no market_closed flag). Calendar sources read: vendor, UK RNS, Yahoo x10, EQS, Inderes/Nasdaq fincal, Euronext Oslo; bankier.pl HTTP 403 (PL issuer calendar unread). Nothing hunted, scored or judged. ibkr_trade.py handoff refused (no edge-scores-panel.json), so no ibkr-handoff.json was written and the server buys nothing. Publishing to main (EARNINGS_DATA_BRANCH=main).
