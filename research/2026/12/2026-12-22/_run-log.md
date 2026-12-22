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

## Edge hunt (panel) — 2026-12-22 amc / 2026-12-23 bmo — STARTED
- Logged at 2026-12-22 18:13 UTC
- Fired 18:06 UTC (13:06 ET), first command 18:07. api.nasdaq.com read-timeout / HTTP2 INTERNAL_ERROR on every attempt (edge_universe.py x4, curl x5), fourth run in a row; universe built by hand from earningswhispers 12-22/12-23, digrin 12-22/12-23 and the Yahoo 12-22 table (sources in universe.json). 18 sealed, 6 below the $200k floor (BLIN CTXR GWH JOB MFCO RIBT -> baselines/_below_floor/), 12 eligible, all amc 2026-12-22 (10 session_unresolved; no bmo 12-23 name cleared the floor). Option chains usable on KBH, DRUG, SIDU only. Plan: one edge-sweep, up to 12 unpriced-searchers (<=8 per turn), flatten live then paper, four judges, note, buy live then paper.

## Edge hunt (panel) — sweep and wave
- Logged at 2026-12-22 18:16 UTC
- Sweep: 12 swept, 2 confirmed (KBH amc 12-22, SRXH amc 12-22, both company-sourced). Not hunted (unconfirmed, degrade order): ENGN, DRUG (cadence-only), LMNR AVXL ZENA DRVN GSHD SIDU BZAI (likely phantom), EPAC (company date 2027-01-05). Wave 1: 2 unpriced-searchers, KBH and SRXH, nothing shed by the cap of 20.

## Edge hunt (panel v3b) — 2026-12-22 amc / 2026-12-23 bmo — STARTED
- Logged at 2026-12-22 18:21 UTC
- Fired 18:10 UTC (13:10 ET). api.nasdaq.com unreachable from this session too (edge_universe.py x6, curl x3, empty reply/read timeout), so the calendar rows were COPIED from stage E-P's hand-built universe.json (calendar only; deviation from 'never read their files'). Baselines sealed by this stage with priced_in.py 18:31-18:36 UTC: 18 sealed, 6 below $200k (BLIN CTXR GWH JOB MFCO RIBT -> _below_floor), 12 eligible, all amc 2026-12-22. Plan: one edge-sweep, up to 12 unpriced-searcher-v3b (<=6 per turn), four v3b judges, two panel_score calls, note. No orders.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-22 18:23 UTC
- Both searchers finished (hunt_status: 0 unfinished of 2, no retry). LIVE flatten: 0 positions held, nothing sold. PAPER flatten: 0 positions held, nothing sold. No amc leg still held (RFIL went at the open via the 09:00 ET exit Routine).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-22 18:23 UTC
- 2 packs (KBH, SRXH), four judges

## Edge hunt (panel v3b) — sweep and wave
- Logged at 2026-12-22 18:25 UTC
- Sweep: 12 eligible, 2 confirmed (KBH amc 12-22, SRXH amc 12-22, company releases), 10 not reporting today (EPAC phantom: Q1 on 2027-01-05; LMNR DRUG ENGN GSHD DRVN AVXL ZENA SIDU BZAI no company date / already reported). Wave 1: 2 unpriced-searcher-v3b (KBH, SRXH), nothing shed.

## Edge hunt (panel) — panel and note
- Logged at 2026-12-22 18:28 UTC
- Four judges ran on pinned agents (opus5, opus55, sonnet55, fable51), full coverage. KBH panel_pct 78 short (3 of 4 in own top 20%), SRXH 58.5 short. None selected at >=80; KBH is the 70-79 top-up candidate. Stage E has no edge/ dir today (Routine stopped). V2 grounded written before the first print. Note published.

## Edge hunt (panel) — step 6b buy
- Logged at 2026-12-22 18:30 UTC
- No name at panel_pct >= 80; top-up APPLIED in no-strong mode (cap 33%): KBH short (78). LIVE: equity $3,276, KBH sell 27 sent and filled @ 38.714 (31.9% of equity), order f281728b. PAPER: KBH sell 200 sent and filled @ 38.70 (32.9% of equity), order 49937cb9. SRXH not traded (58.5, at or below the 60 zero point). No unfilled entries, no refusals; exit 2026-12-23 at the open (amc).

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-22 18:33 UTC
- Both searchers returned (KBH, SRXH), search_complete true, v3b fields present on both. edge_score.py: 2 rankable. V2 grounded written before the print. 2 packs, four v3b judges.

## Edge hunt (panel v3b) — 2026-12-22 — DONE
- Logged at 2026-12-22 18:37 UTC
- 4/4 v3b judges ran on pinned agents (opus5, opus55, sonnet55, fable51), full coverage. Own history: KBH 57 short, SRXH 46 short; E-P scale: 56 / 46. 0 selected. vs E-P: KBH 78S/SRXH 58.5S, same sides, rho +1.0 on n=2 (meaningless). v3b fields on 2/2 hunts. Universe calendar copied from E-P (nasdaq unreachable). No orders, no shadow ledger. Note: edge-panel-v3b/edge-note.md.

## Holistic ensemble — 2026-12-22 — STARTED
- Logged at 2026-12-22 18:41 UTC
- First scheduled fire (13:41 ET). Pick up to 8 names from E-P's sweep, 5 holistic-researchers per name (hp.v1-v5), collect by 15:45 ET, no orders.

## Holistic ensemble — views
- Logged at 2026-12-22 18:55 UTC
- E-P's sweep.json was a bare list today (not the usual dict); ensemble.py pick now accepts both (smoke test passed). 2 names (KBH, SRXH, amc), 10/10 researchers complete. Strong: KBH down (ens 86.6, 5/5). SRXH-v1 received its brief as a file path to /tmp because of a launcher quoting slip; same text, no other files.

## Holistic ensemble — scoring
- Logged at 2026-12-22 18:57 UTC
- First run of the stage: 0 resolved names (KBH, SRXH pending, amc, resolve at 12-23 open); v3/v5 pairs 0; weights equal for tomorrow (gate 30 names/5 days per group). Strong calls so far: 1 (KBH down, unresolved).

## Holistic research — 2026-12-22 — STARTED
- Logged at 2026-12-22 19:16 UTC
- Fired 14:15 ET. Pick from E-P's sweep, two arms (hp.v5 evolving + hp.v1 control) per name, collect before 15:45 ET, then learning step. No orders.

## Holistic research — learning step
- Logged at 2026-12-22 19:25 UTC
- Gate open: hp.v5 87/30 names, 11/3 days; no drift alarm (60 recent pairs, diff -0.011, t -1.84). Reflector proposed keep (no ops); hp.v5 stays for tomorrow. Today: 4/4 hunts ok, 1 rec (KBH short conf 65). Also fixed holistic.py pick to accept E-P's list-shaped sweep (ab65d7b6).
