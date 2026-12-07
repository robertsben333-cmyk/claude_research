# Run log — 2026-12-07

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-04 14:38 UTC
- Fired 2026-12-04 14:37 UTC (Fri, 15:37 Amsterdam, markets open). Sealing for EVENT DATE 2026-12-07 (Mon), next European session. Plan: universe -> seal -> provenance -> hunters in waves of 5 -> score -> four-model panel -> note -> publish -> IBKR handoff. Publishing to main (EARNINGS_DATA_BRANCH=main).

## Stage EU — IBKR
- Logged at 2026-12-04 14:38 UTC
- mode: IBKR_ENVIRONMENT=None IBKR_ACCOUNT_ID=missing; broker = IB Gateway on the executor's server (auth tws); this session only hands the book over at step 6b. Last line: 'would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is live' — expected, no gateway or credentials here.

## Stage EU — hunters
- Logged at 2026-12-04 14:47 UTC
- Universe for 2026-12-07: 8 scheduled, 6 eligible above $100k, 6 hunted (all eligible, under the cap of 20; no random draw needed): uk 4 (DUKE, IPX, SDI, TUN), de 2 (STM Stabilus, TKMS). Market concentration: uk 67%. Calendar sources: RNS notices read (5 dated, added IPX DUKE NTBR, confirmed SDI TUN), EQS events read for de (added STM); Yahoo calendar unavailable on every market; bankier (pl) HTTP 403. session_unresolved on 5 of 6 (all but SDI).
- Baselines sealed 2026-12-04 ~14:50 UTC (intraday spots, not closes): FCA register as_of 2026-12-03, Bundesanzeiger as_of 2026-12-03. Provenance stamped (orchestrator model flag omitted: get_session not called). Wave 1: 6 hunters (4 unpriced-hunter-uk, 2 unpriced-hunter-de) dispatched ~15:00 UTC.

## Stage EU — panel STARTED
- Logged at 2026-12-04 14:55 UTC
- All 6 hunters returned (wave 1, no retry, no fallback). edge_score: 4 of 6 rankable (DUKE and IPX: hunter found no results event on 2026-12-07, only investor webinars on already-published results), 0 above the 2.8 floor. 4 packs, four -intl- judges.

## Stage EU — published
- Logged at 2026-12-04 14:57 UTC
- Panel: four -intl- judges on pinned models, 4/4 ids each, no fallback. Selected 1: STM short (panel_pct 80, 3 of 4). 16 sizes appended to researcher_europe/analysis/panel-history.json. Ranking SDI +0.65, TUN +0.20, TKMS -1.20, STM -1.40; 0 above floor. DUKE/IPX not ranked (investor webinars, no print). Note written.

## Stage EU — IBKR handoff
- Logged at 2026-12-04 14:58 UTC
- ibkr-handoff.json written (no broker call): 1 name at or above panel_pct 70 with four judges — STM short (de, pct 79.5). Offline plan: SELL STM 402 @ 12.42 EUR (sealed spot) = 4,992.84 (49.9%, at the 50% cap) on a 10,000 EUR placeholder equity. The executor server buys; fills go to branch eu-ibkr-log. Published to main.

## Stage E-P amc exit — 2026-12-07
- Logged at 2026-12-07 14:07 UTC
- 14:07 UTC (09:07 ET). Guards: live and paper both exit 0 (amc -> open as market DAY, matched on placement). verify --fix --submit: LIVE 21 exit legs over 16 runs all ok, 0 UNFILLED, 0 rescues; PAPER 23 legs over 35 runs all ok, 0 UNFILLED, 0 rescues. close --today-only --submit: LIVE 0 legs due, 0 orders sent; PAPER 0 legs due, 0 orders sent; no refusals. Expected: 2026-12-04 step 6b bought nothing (MOMO panel_pct 29.6), both accounts all cash over the weekend.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-07 14:36 UTC
- Fired 2026-12-07 ~14:36 UTC (15:36 Amsterdam, markets open). Sealing for EVENT DATE 2026-12-08 (next European session). Plan: universe -> seal -> provenance -> hunters in waves of 5 -> score -> 4-judge panel -> note -> IBKR handoff.

## Stage EU — IBKR
- Logged at 2026-12-07 14:48 UTC
- ibkr_trade.py mode: broker=IB Gateway on the executor's server (auth tws); this session only hands over. Last line: 'would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is live' — expected here, no gateway in this session; no broker call made.
- Universe for EVENT DATE 2026-12-08: 17 scheduled, 9 eligible, 9 hunted (uk 6, de 1, fr 1, se 1); all eligible, no draw. 9 baselines sealed; provenance stamped.

## Stage EU — wave 1 launched
- Logged at 2026-12-07 14:49 UTC
- Event 2026-12-08: wave 1 = BTG CHG KETL MOON SSPG (unpriced-hunter-uk). Wave 2 = VIC (uk), TKA (de), FGA (fr), RUSTA (nordic, se).

## Stage EU — wave 2 launched
- Logged at 2026-12-07 14:54 UTC
- Wave 1: BTG 0.0, CHG +0.8, KETL -0.6, MOON +0.1 returned; SSPG still running. Wave 2 launched early (VIC uk, TKA de, FGA fr, RUSTA nordic/se) while SSPG finishes, to save time before the handoff.

## Stage EU — FGA session
- Logged at 2026-12-07 14:59 UTC
- FGA hunter found the release is AMC (issuer calendar: all disclosures after the Euronext Paris close; H1 last year 17:44 Paris). Baseline was sealed bmo/session_unresolved and is NOT revised; the correct window is close(12-08)->close(12-09). eu_resolve.py measures both windows for an unresolved session.

## Stage EU — panel STARTED
- Logged at 2026-12-07 15:03 UTC
- 9 of 9 hunts returned, 9 rankable, 0 above the 2.8 floor (largest |impact_sum| SSPG -1.20). 9 packs; four intl judges: opus5, opus55, sonnet55, fable51.

## Stage EU — panel and note
- Logged at 2026-12-07 15:07 UTC
- Four intl judges ran (opus5, opus55, sonnet55, fable51), 9/9 ids each, no fallback. Selected (3 of 4): SSPG 91 short (4/4), FGA 78 short (3/4). 0 names above the 2.8 floor. Note written.

## Stage EU — IBKR handoff
- Logged at 2026-12-07 15:07 UTC
- ibkr-handoff.json written for 2026-12-08: 1 name, SSPG short (panel_pct 91.2), 2338 sh @ 1.789 GBP sealed spot, ~4,999 EUR = 50% cap of the offline 10,000 EUR equity. FGA skipped on turnover ($0.18m < $0.20m execution floor); CHG 67.9 and KETL 65.4 below 70. No broker call from this session.

## Stage EU — published
- Logged at 2026-12-07 15:08 UTC
- All work for event 2026-12-08 pushed to origin/main (EARNINGS_DATA_BRANCH=main pinned); handoff commit ba60c20d2, panel history 623f67adf.

## Edge hunt (panel) — 2026-12-07 amc + 2026-12-08 bmo — STARTED
- Logged at 2026-12-07 18:09 UTC
- Fired 18:07 UTC (13:07 ET). Universe 20 rows; WLYB not folded by share_class.py, dropped by hand as WLY's second class (one issuer one event) -> 19 names. Baselines sealed for 19; AZO bars_failed (HTTPError x3, no spot). Sweep next, then up to 19 searchers, amc first (TOL, ODC, SGU).

## Edge hunt (panel) — wave 1
- Logged at 2026-12-07 18:13 UTC
- Sweep: 18 confirmed, 0 phantom; VERU not confirmed (company says call 'Monday Dec 8 5pm ET', date mismatch, likely amc 12-08 outside window), shed; WLYB folded into WLY. Hunting 18 (cap 20). Wave 1 at 18:13 UTC: TOL ODC SGU (amc) + DBI GIII YEXT UNFI SAIL. Wave 2 next turn: ASO SUNB WLY OLLI KFY THO BRC ANTA AZO CNM.
## Edge hunt (panel v3b) — 2026-12-07 amc + 2026-12-08 bmo — STARTED
- Logged at 2026-12-07 18:12 UTC
- Fired 18:11 UTC (13:11 ET). Universe 20 names (3 amc 12-07, 17 bmo 12-08); 20 baselines sealed into edge-panel-v3b/baselines before any agent. WLY/WLYB not folded by share_class.py: WLYB treated as the folded class and not hunted (one issuer, one event). Plan: one edge-sweep, up to 19 v3b searchers (<=6 a turn), four v3b judges in one message. No orders.

## Edge hunt (panel v3b) — sweep
- Logged at 2026-12-07 18:17 UTC
- Sweep: 17 of 19 confirmed; WLY unconfirmed (no scheduling release), VERU phantom for window (after-close 12-08). SUNB session unconfirmed (bmo from third-party preview), hunted. WLYB folded. Hunting 17, none shed; amc first, <=6 searchers a turn.

## Edge hunt (panel) — step 3u/3s
- Logged at 2026-12-07 18:30 UTC
- 18 of 18 searchers returned by 18:29 UTC, hunt_status: 0 unfinished. 3s flatten: live account 0 positions held (closed, nothing to sell); paper account 0 positions held (closed). No amc leg was still held. CNM baseline amended suspect -> unknown (company-confirmed event; matcher read the 11-10 pre-announcement as a print); symmetric check: no other suspect.

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-07 18:30 UTC
- 18 packs, four judges (opus5, opus55, sonnet55, fable51)

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-07 18:39 UTC
- 17 searchers returned, all search_complete, all 17 carry expectations, next_guide and evidence_type on every item. CNM baseline amended suspect->unknown from the sweep's company source (after the hunts, event-existence only). 17 rankable; SAIL alone clears the 2.8 floor. V2 written. 17 packs, four v3b judges.
## Edge hunt (panel) — panel and note
- Logged at 2026-12-07 18:37 UTC
- Four judges ran on pinned models (opus5, opus55, sonnet55, fable51), 18/18 ids each, no fallback. Selected: none (max panel_pct DBI 69.8 long; next SAIL 66.9 S, ODC 65.9 S). 0 of 18 above the 2.8 floor. Note written. Stage E dir absent (Routine stopped).

## Edge hunt (panel) — step 6b book
- Logged at 2026-12-07 18:38 UTC
- 18:38 UTC. Live: plan equity $3,082, no name at panel_pct >= 80, top-up not applied (no 70-79 name with four judges; DBI 69.8 just under), open sent nothing; status cash $3,081.50, flat. Paper: equity $23,285, same empty book, nothing sent; status flat. Both accounts stay in cash today.

## Edge hunt (panel v3b) — panel and note
- Logged at 2026-12-07 18:50 UTC
- Four v3b judges on pinned models (opus5, opus55, sonnet55, fable51), 17/17 ids each, every row with parts, no fallback. Scored twice: dry-run on E-P scale (edge-scores-panel-epscale.json) and own history (panel-history-v3b.json appended; panel-history.json untouched). Selected: DBI 96 long, SAIL 92 short (same two on E-P scale). Stage E-P selected none on the same day; rho(panel_pct_signed) v3b vs E-P +0.681 over 17 common names. No orders, no alpaca_trade.py, no shadow ledger. Note written.

## Holistic research — 2026-12-07 — STARTED
- Logged at 2026-12-07 19:16 UTC
- 14:17 ET: 12 names from E-P sweep (shed 6), evolving hp.v5 + control hp.v1 on all 12, 24 holistic-researchers in 3 waves of 8 (amc first)

## Holistic research — learning step
- Logged at 2026-12-07 19:35 UTC
- 24/24 hunts ok, 0 recommendations. Gate closed: 1/30 names, 1/3 days on hp.v5; drift alarm off (60 pairs, diff 0.007, t 0.97). Reflector not launched. Tomorrow runs hp.v5.
