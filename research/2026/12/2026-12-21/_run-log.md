# Run log — 2026-12-21

## Stage E-P amc exit — 2026-12-21
- Logged at 2026-12-21 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live and paper both exit 0 (amc -> open as market DAY, matched on placement). verify --fix --submit: live 26 exit legs all ok, paper 28 exit legs all ok; no UNFILLED leg, no rescue. close --today-only --submit: live and paper sent nothing and refused nothing — no edge-panel leg has an exit date of 2026-12-21 (the 2026-12-18 E-P run bought no book on either account: entries [], flatten found no positions).

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-21 14:32 UTC
- Fired 14:31 UTC 2026-12-21 (15:31 Amsterdam, markets open; sealed spots are intraday). Sealing for event date 2026-12-22 (Tue, next European session). Plan: universe -> baselines -> provenance -> hunters in waves of 5 -> score -> 4-judge panel -> note -> IBKR handoff.

## Stage EU — panel STARTED
- Logged at 2026-12-21 14:46 UTC
- Hunts done: HBH (de) impact_sum 0.0, LIKE (uk) +0.1. 2 packs, four judges.

## Stage EU — IBKR handoff
- Logged at 2026-12-21 14:49 UTC
- mode: execution_eu.auth tws; local 'would refuse: IBKR_ENVIRONMENT is None' as expected (no gateway here). Handoff written for 2026-12-22: 1 name, LIKE (uk) long, panel_pct 80.2, all four judges (offline plan 4,931 sh @ 0.4635 GBP on a placeholder 10k EUR equity; the server sizes against the real account). HBH panel_pct 4, not in the book.

## Stage EU — Europe ranking for 2026-12-22 — DONE
- Logged at 2026-12-21 14:49 UTC
- 6 scheduled, 2 eligible, 2 hunted (uk LIKE, de HBH); impact_sum LIKE +0.10, HBH 0.00, none above 2.8. Panel 4/4 members, no fallback: LIKE pct 80 long (k=2, not selected), HBH pct 4. Yahoo calendar unavailable all ten markets; PL bankier 403. Published to main with EARNINGS_DATA_BRANCH=main pinned.

## Edge hunt (panel) — 2026-12-21 amc + 2026-12-22 bmo — STARTED
- Logged at 2026-12-21 18:15 UTC
- Fired 18:06 UTC (13:06 ET), first command 18:07. api.nasdaq.com read-timeout/proxy error on every attempt (requests x4, curl), third day running; universe built from finance.yahoo.com/calendar/earnings (Dec 21, 25 of 35 rows) + digrin.com 12-21 and 12-22, sources in universe.json. 28 sealed, 9 below the $200k turnover floor (ASPU BLIN CLGN CTOR CTXR DGNX GWH JOB SEAC, moved to baselines/_below_floor/), 19 eligible (18 amc incl. 11 session_unresolved from digrin; PAYX bmo 12-22). Options chain only on RFIL and PAYX. Plan: one edge-sweep, up to 19 unpriced-searchers (amc first, <=8 per turn), flatten live then paper, panel of four, note, buy live then paper.
## Edge hunt (panel v3b) — 2026-12-21 amc + 2026-12-22 bmo — STARTED
- Logged at 2026-12-21 18:19 UTC
- Fired 18:10 UTC (13:10 ET), first command 18:11. api.nasdaq.com timed out / HTTP2 INTERNAL_ERROR on every attempt (requests x4, curl), as on 12-17 and 12-18, so the universe was built by hand: 17 amc from finance.yahoo.com/calendar/earnings?day=2026-12-21 (first 25 of 35 rows; BMO/TAS/TNS/OTC rows excluded) and 1 bmo (PAYX) from earningswhispers.com/calendar/20261222 — 18 names, sources in universe.json. 18 baselines sealed (option chains on RFIL and PAYX; CLGN only 1 usable bar; PLCE spot 0.17 and GWH 0.001 look delisted/stale). Plan: one edge-sweep, up to 18 unpriced-searcher-v3b (amc first, <=6 per turn), panel of four v3b judges, two panel_score calls, note. No orders.

## Edge hunt (panel) — sweep + wave 1
- Logged at 2026-12-21 18:21 UTC
- Sweep: 2 confirmed (RFIL amc 12-21, PAYX bmo 12-22), 11 phantom (OCC OPXS VZLA already reported; DAVA 20-F unfiled, no date; VENU nothing announced; OPHI vendor row only; DRVN GSHD CNTY SIDU BZAI late 10-Q/restatement, no date set), 6 session-unsettled/unconfirmed (OPTT MSS AVXL YCBD ZENA OTLK). Hunting 2 of 2 confirmed, 0 shed; one wave (RFIL first).
## Edge hunt (panel v3b) — sweep
- Logged at 2026-12-21 18:26 UTC
- 12 eligible (6 below the $200k floor set aside: BLIN CLGN DGNX GWH JOB PLCE). Sweep confirmed 2 from company releases: RFIL amc 12-21, PAYX bmo 12-22. Not confirmed (shed as unconfirmed, budget.edge_degrade_order): AVXL GSHD CNTY BZAI SIDU ZENA DAVA (late filers, no announced date); phantoms DRVN VZLA OPHI. Hunting 2 names with unpriced-searcher-v3b (named agent).

## Edge hunt (panel) — step 3s flatten
- Logged at 2026-12-21 18:28 UTC
- 18:28 UTC: both searchers returned search_complete (RFIL impact_sum -0.2, PAYX -0.8); hunt_status 0 unfinished of 2. Live: mode ok (live.enabled true, kill switch off), flatten held 0 positions, nothing to sell. Paper: flatten held 0 positions, nothing to sell. No amc leg still held.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-21 18:28 UTC
- 2 packs (RFIL, PAYX), four judges. edge_grounded_score.py ran before the first print and wrote edge-scores-grounded.json.

## Edge hunt (panel) — panel + note
- Logged at 2026-12-21 18:33 UTC
- Panel 4/4 members on pinned models, no fallback. RFIL panel_pct 90 short (opus5 99, opus55 72, sonnet55 92, fable51 96; k=3) SELECTED; PAYX 42 short, not selected. No stage E run today (edge/ absent). Note published; buying next.

## Edge hunt (panel) — step 6b book
- Logged at 2026-12-21 18:34 UTC
- ~18:35 UTC (13:35 ET). Book: RFIL short only (panel_pct 90; no 70-79 names, so no top-up; PAYX 42 not traded). LIVE: equity $2,980, 168 sh short sent and FILLED @ 8.8106 ($1,487, 49.9%). PAPER: equity ~$21.9k, 1,239 sh short sent and FILLED @ 8.80 ($10,965, 50.0%). Same name both accounts; no unfilled entry. Exit 2026-12-22 (amc -> open via the 09:00 ET E-PX Routine; E-P flatten is the net).
## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-21 18:35 UTC
- 2 hunts back, both search_complete and both with expectations/next_guide/evidence_type (named agent unpriced-searcher-v3b, no fallback): RFIL +0.60, PAYX -1.10, none above 2.8. 2 packs, four v3b judges.

## Edge hunt (panel v3b) — 2026-12-21 amc + 2026-12-22 bmo — DONE
- Logged at 2026-12-21 18:39 UTC
- 4/4 v3b judges on pinned agents, no fallback; coverage 2/2 each. panel_score dry-run on E-P scale -> edge-scores-panel-epscale.json (RFIL 85.0 S, PAYX 15.9 L); own history -> edge-scores-panel.json (8 sizes appended to panel-history-v3b.json; panel-history.json untouched): RFIL 84.4 short SELECTED (k=3), PAYX 16.8 long. vs E-P: RFIL selected in both (E-P 89.9 S); PAYX side differs (E-P 42.5 S). V2 written before the print; edge_context run. No orders, no alpaca_trade.py, no shadow ledger.

## Holistic research — 2026-12-21 — STARTED
- Logged at 2026-12-21 19:16 UTC
- Fired 19:16 UTC (14:16 ET). E-P sweep on main; pick: 2 names (RFIL amc, PAYX bmo), both arms each, playbook hp.v5 vs control hp.v1. 4 holistic-researchers in one wave.

## Holistic research — learning step
- Logged at 2026-12-21 19:22 UTC
- Resolve: 0 new, 8 pending. Gate OPEN (hp.v5 85/30 names, 10/3 days), no drift alarm (60 pairs, -0.011, t -1.78). Reflector: keep, no ops (nothing new resolved since the 12-18 keep). Tomorrow: hp.v5. Today: 4/4 hunts ok, 0 recommendations.
