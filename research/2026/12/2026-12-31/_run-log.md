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
