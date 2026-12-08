# Run log — 2026-12-08

## Stage E-P amc exit — 2026-12-08
- Logged at 2026-12-08 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guard mode --require-exit-tif opg: live exit 0, paper exit 0 (matched on placement, amc -> day). verify --fix --submit: live 21 exit legs over 17 runs all ok, nothing UNFILLED, no rescue; paper 23 exit legs over 36 runs all ok, nothing UNFILLED, no rescue. close --today-only --submit: live and paper sent nothing and refused nothing — no leg has exit date 2026-12-08, because the 2026-12-07 edge-panel run bought no entries on either account (alpaca-orders.json and alpaca-orders-live.json carry 0 entries).
