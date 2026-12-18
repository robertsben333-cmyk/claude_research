# Run log — 2026-12-18

## Stage E-P amc exit — 2026-12-18
- Logged at 2026-12-18 14:07 UTC
- Fired 14:06 UTC / 09:06 ET. Guards: live and paper both exit 0 (amc_open, amc -> open as market DAY, matched on placement). verify --fix --submit: live 26 exit legs all ok, paper 28 all ok; nothing UNFILLED, no rescue sent. close --today-only --submit: live (25 runs) and paper (44 runs) sent nothing and refused nothing — no amc leg due today, because the 2026-12-17 E-P run entered no positions on either account (entries: []; its flatten closed FCEL short on both). No orders placed.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-18 14:32 UTC
- Fired 14:31 UTC 2026-12-18 (15:31 Amsterdam, markets open; sealed spots are intraday). Sealing for event date 2026-12-21 (Mon, next European session). Plan: universe -> baselines -> provenance -> hunters in waves of 5 -> score -> 4-judge panel -> note -> IBKR handoff.

## Stage EU — IBKR
- Logged at 2026-12-18 14:32 UTC
- mode: execution_eu.auth tws, broker=IB Gateway on executor's server; local line 'would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is live' (expected here: no gateway/credentials in this session; only the handoff is ours).

## Stage EU — empty day for 2026-12-21
- Logged at 2026-12-18 14:41 UTC
- Universe for event date 2026-12-21 (Mon): 1 scheduled, 0 eligible, 0 hunted. The only row was RBLN_B (dk, Roblon A/S, inderes-dated annual report, session_unresolved), dropped below the turnover floor ($19,793 < $100,000/day). No market_closed flagged. Calendar sources read: uk RNS, de EQS, se/dk/fi inderes + Nasdaq fincal, no Euronext Oslo; pl bankier HTTP 403; Yahoo quote endpoint failed on every batch for all ten (same as the 12-16/17/18 runs). Pre-Christmas quiet Monday; floor not lowered. No baselines, hunters, scores or panel. Stopped per skill step 1.
- IBKR handoff NOT written: ibkr_trade.py handoff refuses without edge-scores-panel.json (same tooling gap as 2026-12-11); not hand-fabricated. Executor has no book for 2026-12-21 (would be 0 names anyway); its 15:35 Amsterdam flatten runs regardless.
- Publishing to main with EARNINGS_DATA_BRANCH=main pinned.
