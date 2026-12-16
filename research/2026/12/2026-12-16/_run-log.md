# Run log — 2026-12-16

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-15 14:32 UTC
- Fired 14:31 UTC 2026-12-15 (Tue), sealing for event date 2026-12-16 (Wed). Plan: universe, seal, hunters in waves of 5, score, four-judge panel, note, IBKR handoff.

## Stage EU — IBKR
- Logged at 2026-12-15 14:32 UTC
- mode: broker=IB Gateway on executor server (auth tws); 'would refuse: IBKR_ENVIRONMENT is None' expected in the cloud session, which only hands over.

## Stage EU — wave 1 launched
- Logged at 2026-12-15 14:41 UTC
- Universe: 4 scheduled, 2 eligible above $100k, 2 hunted (all, under cap): NCH2 (de, thyssenkrupp nucera, bmo, vendor+eqs_events, FY25/26 results; register reads a truncated zero, anchor_covered false; history estimated) and STEM (uk, SThree, session_unresolved, rns-added; anchor_covered true, short 1.61%). Yahoo calendar unavailable on all ten markets; bankier (pl) 403. Baselines sealed; provenance stamped (orchestrator claude-opus-5-5).

## Stage EU — wave 1 landed
- Logged at 2026-12-15 14:50 UTC
- 2 of 2 hunts written. NCH2 +0.5 (event confirmed: ad-hoc 20 Nov names 16 Dec 07:00 MEZ; FY25/26 pre-released 20 Nov, move rests on first FY26/27 guide, bar unsourced). STEM -0.4 (FY update confirmed by 9 Dec RNS; FY26 PBT ~GBP14m pre-released; bmo inferred from every prior update at 07:00 London; FY27 outlook is the new item).

## Stage EU — panel STARTED
- Logged at 2026-12-15 14:50 UTC
- 2 packs (NCH2, STEM), four -intl- judges

## Stage EU — IBKR handoff
- Logged at 2026-12-15 14:53 UTC
- Written: 2 names at panel_pct >= 70 with four judges: NCH2 long 89, STEM short 84. Executor places the orders.

## Stage EU — Europe researcher — DONE
- Logged at 2026-12-15 14:53 UTC
- 2 hunted, 2 ranked (NCH2 +0.50, STEM -0.40), none above floor. Panel selected both 4 of 4 (NCH2 long 89, STEM short 84); both handed to the IBKR executor. Yahoo calendar unavailable on all ten markets; bankier 403. Published to main with EARNINGS_DATA_BRANCH=main.

## Stage E-P amc exit — 2026-12-16
- Logged at 2026-12-16 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live and paper both exit 0 (amc -> open as day, matched on placement). Verify --fix: live 26 exit legs all ok, paper 28 all ok; nothing UNFILLED, no rescues. Close --today-only: nothing sent and nothing refused on either account; no amc leg is due today because the 2026-12-15 edge-panel run opened no positions (entries [] in alpaca-orders.json and alpaca-orders-live.json).

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-16 14:32 UTC
- Fired 2026-12-16 ~14:31 UTC (15:31 Amsterdam). Sealing for event date 2026-12-17 (Thu). Plan: universe -> baselines -> provenance -> hunters in waves of 5 -> score -> 4-judge panel -> note -> IBKR handoff. Note: local main had diverged from a force-updated origin/main; this session works on a branch cut from origin/main and pushes HEAD:main via publish.sh.

## Stage EU — IBKR
- Logged at 2026-12-16 14:32 UTC
- mode: environment config 'live', IBKR_ENVIRONMENT=None in this session (expected: no gateway here; executor server trades). No broker call made.

## Stage EU — wave 1 launched
- Logged at 2026-12-16 14:41 UTC
- Event date 2026-12-17. Universe: 8 scheduled, 2 eligible (uk 1, it 1), 2 hunted, all eligible (no draw). Largest market uk 50%. Hunters: CURY (unpriced-hunter-uk), SES (unpriced-hunter-it, session_unresolved). Baselines sealed; provenance stamped.

## Stage EU — wave 1 landed
- Logged at 2026-12-16 14:51 UTC
- CURY impact_sum +0.9 (6 findings; event confirmed by 10 Sep RNS, bmo assumed from 07:00 habit). SES +0.3 (4 findings); hunter found the release is AMC (call 18:15 CET 17 Dec, per sesa.it 14 Dec notice) so the true window is 12-17 close -> 12-18 close; baseline stays sealed as bmo (session_unresolved, resolver measures both windows).

## Stage EU — panel STARTED
- Logged at 2026-12-16 14:51 UTC
- 2 packs, four judges

## Stage EU — IBKR handoff
- Logged at 2026-12-16 14:55 UTC
- ibkr-handoff.json written for 2026-12-17: CURY long panel_pct 84 (4 judges). SES panel_pct 24, not in the book. Note: SES print is amc per issuer notice, so its true reaction window is 12-17 close -> 12-18 close.

## Edge hunt (panel) — 2026-12-16 amc + 2026-12-17 bmo — STARTED
- Logged at 2026-12-16 18:12 UTC
- Fired 18:06 UTC (13:06 ET). Universe 12 names (LEN.B folded into LEN): LEN MLKN amc; ACN CTAS GIS FDS KMX FCEL YB IA ARQQ OCC bmo. Baselines sealed for 10; CTAS and GIS bars_failed (Yahoo HTTPError) on 6 tries, retrying before hunters. Plan: 1 sweep, up to 12 searchers (cap 20), 4 judges; step 3s flatten live then paper after searchers; step 6b buy.

## Edge hunt (panel v3b) — 2026-12-16 amc + 2026-12-17 bmo — STARTED
- Logged at 2026-12-16 18:13 UTC
- Fired 18:10 UTC (13:10 ET). Universe 12 names (LEN.B folded into LEN): LEN, MLKN amc 12-16; ACN, CTAS, GIS, FDS, KMX, FCEL, YB, IA, ARQQ, OCC bmo 12-17. 12 baselines sealed into edge-panel-v3b/baselines (LEN and MLKN needed retries after Yahoo HTTPError). Plan: one edge-sweep, up to 12 unpriced-searcher-v3b (<=6 per turn, amc first), four panel-judge-v3b judges, two panel_score calls. No orders.
## Edge hunt (panel) — baselines sealed
- Logged at 2026-12-16 18:15 UTC
- All 12 baselines sealed (CTAS and GIS succeeded on retry at ~18:13-18:15 UTC, before any searcher). Provenance stamped US-P. Sweep launched.

## Edge hunt (panel) — wave 1
- Logged at 2026-12-16 18:18 UTC
- Sweep: 12 of 12 confirmed, 0 phantom, 0 session unsettled. Hunting all 12 (cap 20, none shed). Wave 1 (8): LEN MLKN (amc) + IA FCEL OCC YB KMX FDS. Wave 2 next turn: ARQQ ACN CTAS GIS. OCC/CTAS/GIS baseline_history_trustworthy=false, searchers told.

## Edge hunt (panel v3b) — sweep
- Logged at 2026-12-16 18:23 UTC
- 12 of 12 confirmed, 0 phantom; ARQQ session not company-stated (bmo likely); OCC and ARQQ baseline histories flagged untrustworthy. Wave 1 (6): LEN, MLKN (amc), IA, FCEL, OCC, KMX. Wave 2 (6) next turn: ARQQ, YB, FDS, GIS, ACN, CTAS. None shed.
## Edge hunt (panel) — wave 2
- Logged at 2026-12-16 18:25 UTC
- Done: YB IA LEN FDS MLKN (all search_complete true). Running: FCEL OCC KMX ARQQ ACN CTAS GIS (wave 2 launched as slots freed; 8-concurrent ceiling hit once).


## Edge hunt (panel v3b) — wave 1 amc landed
- Logged at 2026-12-16 18:31 UTC
- LEN impact_sum -1.8 (10 findings), MLKN -0.5 (9 findings); both search_complete, both carry expectations/next_guide/evidence_type. Wave 2 part 1 launched: ARQQ, YB, FDS, GIS; ACN, CTAS when slots free.
## Edge hunt (panel) — step 3s flatten
- Logged at 2026-12-16 18:32 UTC
- All 12 searchers returned by 18:32 UTC; hunt_status check: 0 unfinished of 12, no retries. Live: mode ok (enabled, keys present, kill switch off); flatten -> 0 positions held, nothing sold. Paper: flatten -> 0 positions held, nothing sold. No amc leg held (2026-12-15 run bought nothing).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-16 18:32 UTC
- 12 packs, four judges

## Edge hunt (panel) — panel scored, note written
- Logged at 2026-12-16 18:40 UTC
- 4 of 4 judges on pinned agents, 12/12 coverage. Selected (panel_pct>=80, 4 judges): FCEL short 90. Next highest LEN short 61; no 70-79 names, so no top-up. Stage E edge-scores.json absent (Routine stopped).

## Edge hunt (panel) — step 6b book
- Logged at 2026-12-16 18:41 UTC
- ~18:41 UTC (13:41 ET). Book: FCEL short only (panel_pct 90), 50% of equity, rest cash (no 70-79 names, no top-up). LIVE: equity $2,988, 190 sh short FILLED @ 7.862. PAPER: equity $22,018, 1399 sh short FILLED @ 7.86. Same book on both; no refusals, no unfilled entries. Exit due 2026-12-17 (bmo).

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-16 18:41 UTC
- All 12 searchers finished (search_complete true, 0 unfinished, 0 retried); all 12 hunts carry expectations, next_guide and evidence_type on every finding (searcher unpriced-searcher-v3b, no fallback). edge_score: 12 rankable, 0 clear the 2.8 floor. V2 grounded written before first print. 12 packs, four v3b judges.

## Edge hunt (panel v3b) — done
- Logged at 2026-12-16 18:49 UTC
- Four v3b judges ran on pinned models (opus5, opus55, sonnet55, fable51), full coverage, no retry. Own history: FCEL short 84 selected (3 of 4 in own top 20%); 48 sizes appended to panel-history-v3b.json. E-P scale (dry run): FCEL short 87 selected. vs stage E-P: same single selection (FCEL), Spearman rho of panel_pct_signed +0.256 over 12 names; side disagreements MLKN, OCC, ARQQ, CTAS, IA. No orders, no alpaca_trade.py call, no shadow ledger. Note edge-panel-v3b/edge-note.md.

## Holistic research — 2026-12-16 — STARTED
- Logged at 2026-12-16 19:16 UTC
- 19:16 UTC (14:16 ET). 12 names from E-P sweep, playbook hp.v5 + control hp.v1 on all names, 24 researchers in 3 waves (amc first). No orders.

## Holistic research — learning step
- Logged at 2026-12-16 19:37 UTC
- 24/24 hunts ok (YB evolving relaunched once after a self-reported unfinished search; GIS control launched a few minutes after its pair because of the 8-subagent cap). 0 recommendations. Resolve: 14 new name-arms. Gate OPEN (hp.v5 63/30 names, 8/3 days), drift alarm off (60 pairs, -0.01, t -1.46). Reflector: keep, no ops; revise KEPT hp.v5. Tomorrow: hp.v5. Note: SEC_USER_AGENT unset; some researchers hit sec.gov 403 and two used a placeholder address; auto mode blocked one SEC fetch and one Yahoo retry.
