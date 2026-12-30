# Run log — 2026-12-30

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-29 14:32 UTC
- Fired 14:32Z on 2026-12-29 while the European markets are open (intraday spot). Sealing for event date 2026-12-30 (next session). Plan: universe, then baselines, then hunters in waves of 5, then score, then the four-judge panel, note and IBKR handoff. Publishing to main.

## Stage EU — IBKR
- Logged at 2026-12-29 14:33 UTC
- mode: IBKR_ENVIRONMENT=None IBKR_ACCOUNT_ID=missing; broker = IB Gateway on the executor's server (auth tws). 'would refuse' line: IBKR_ENVIRONMENT None vs execution_eu.environment live, as expected in this session. No broker call made.

## Stage EU — universe and baselines
- Logged at 2026-12-29 14:42 UTC
- eu_universe.py --date 2026-12-30: 4 scheduled, 2 eligible, 2 hunted (uk 1 ENET via rns; de 1 GXI via eqs_events). selection.method 'all 2 eligible names (at or under the cap)'. Both session_unresolved (bmo default). Yahoo firm dates unavailable in all ten markets; bankier (pl) HTTP 403. Baselines sealed 14:42Z on intraday spot.

## Stage EU — wave 1 STARTED
- Logged at 2026-12-29 14:43 UTC
- 2 hunters launched 14:43Z: GXI (unpriced-hunter-de), ENET (unpriced-hunter-uk). provenance.json stamped without --orchestrator-model (get_session not callable here).

## Stage EU — wave 1 done
- Logged at 2026-12-29 14:52 UTC
- GXI hunt complete (search_complete true). ENET hunt complete, event_confirmed false: no results notice on Investegate for 2026-12-30.

## Stage EU — panel STARTED
- Logged at 2026-12-29 14:52 UTC
- 1 pack (GXI), four judges

## Stage EU — IBKR handoff
- Logged at 2026-12-29 14:55 UTC
- ibkr-handoff.json written: 0 names at or above panel_pct >= 70 with all four judges (GXI 39). The server buys nothing.

## Stage EU — done
- Logged at 2026-12-29 14:55 UTC
- Sealed for event date 2026-12-30. 2 hunted, 1 rankable (GXI -0.25), panel 4/4 members, none selected. Published to main (EARNINGS_DATA_BRANCH=main pinned).

## Stage E-P amc exit — STARTED
- Logged at 2026-12-30 14:06 UTC
- 2026-12-30T14:06:38Z guard, verify, close --today-only on live then paper

## Stage E-P amc exit — 2026-12-30
- Logged at 2026-12-30 14:07 UTC
- 2026-12-30T14:07:37Z guard ok on live and paper (amc open as day, matched on placement). verify: live 28 legs ok, paper 30 legs ok, no UNFILLED, no rescues. close --today-only: LIVE AVXL amc market DAY SENT c995a13c-4597-42b6-8e75-deec7ed9926f; PAPER AVXL amc market DAY SENT a9ddd18a-f60b-4b3c-a4e7-e06f7a1c4da0. No refusals, no bmo legs due.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-30 14:32 UTC
- 2026-12-30T14:32:52Z fired; sealing for event date 2026-12-31 (next session; eu_market holidays: uk/fr/fi/pl open, de/se/dk/no/it/es closed). Plan: universe, seal, hunt in waves of 5, score, panel, note, handoff.

## Stage EU — IBKR
- Logged at 2026-12-30 14:33 UTC
- mode: would refuse: IBKR_ENVIRONMENT is None but execution_eu.environment is 'live' (expected here: no gateway in this session; the server trades).

## Stage EU — universe + seal
- Logged at 2026-12-30 14:37 UTC
- eu_universe.py --date 2026-12-31: 24 scheduled, 7 eligible, 7 hunted (uk 6 via rns, fi 1 KREATE via nasdaq_fincal). All session_unresolved (bmo default). Yahoo firm dates unavailable all markets; bankier (pl) 403. Baselines sealed 14:37Z on intraday spot. provenance stamped.

## Stage EU — wave 1 STARTED
- Logged at 2026-12-30 14:38 UTC
- 14:38Z 5 hunters: SMWH, ENOG, FRAS, MCG, SBRE (all unpriced-hunter-uk).

## Stage EU — wave 1 done
- Logged at 2026-12-30 14:40 UTC
- 14:40Z SMWH, ENOG, FRAS, SBRE: event_confirmed false (phantom: 31 Dec is a period end / no RNS notice; next real events Jan-Mar 2027). MCG see hunts/MCG.json.

## Stage EU — wave 2 STARTED
- Logged at 2026-12-30 14:40 UTC
- 14:40Z 2 hunters: 1947 (unpriced-hunter-uk), KREATE (unpriced-hunter-nordic, fi).

## Stage EU — wave 2 done
- Logged at 2026-12-30 14:42 UTC
- 14:42Z 1947 and KREATE: event_confirmed false (period-end phantoms). KREATE hunter: Nasdaq Helsinki appears CLOSED on 2026-12-31 (snippet only) while eu_market.exchange_holidays('fi') lists it open -- possible wrong hand-entered entry, for the operator to check.

## Stage EU — panel
- Logged at 2026-12-30 14:45 UTC
- market_panel.py packs: 0 packs (no rankable name); no judges run; 'score' reports no panel verdicts, so no edge-scores-panel.json.

## Stage EU — IBKR handoff
- Logged at 2026-12-30 14:45 UTC
- NOT WRITTEN: ibkr_trade.py handoff exits 'no edge-scores-panel.json: the panel has not been scored for this run' on a 0-pack day. The skill asks for a handoff even with no name; the code cannot produce one when there are no packs. No file was hand-crafted. Effect: the server finds no handoff for today and buys nothing, which is the same book an empty handoff would give. Code gap for the operator: handoff should accept a missing panel when packs.json is empty.

## Stage EU — done
- Logged at 2026-12-30 14:45 UTC
- Sealed for event date 2026-12-31. 7 hunted (uk 6, fi 1), 0 rankable: all 7 phantoms (31 Dec period/year-end read as event date by rns/nasdaq_fincal). Panel 0 packs. No handoff (see above). Possible holiday error: Nasdaq Helsinki likely closed 2026-12-31 but eu_market lists fi open. Published to main (EARNINGS_DATA_BRANCH=main pinned).

## Edge hunt (panel) — 2026-12-30 — STARTED
- Logged at 2026-12-30 18:07 UTC
- 18:07Z stage E-P fired; plan: universe --window, seal baselines, sweep, <=20 searchers, 3s flatten live+paper, panel, note, 6b buy live+paper.

## Edge hunt (panel) — universe and baselines
- Logged at 2026-12-30 18:10 UTC
- 18:10Z edge_universe.py --window failed x2 (nasdaq ReadTimeout; finnhub/fmp no key); curl HTTP2 INTERNAL_ERROR, http1.1 empty reply. Substitute universe from earningswhispers.com/calendar/20261230 + 20261231 (none on 12-31) and stocktwits.com/markets/calendar/2026-12-30: NRT amc 12-30 (EW expected), LNAI and UXIN 12-30 no time (stocktwits). TAYD/YRD bmo 12-30 out of window. All session_unresolved. Baselines sealed by priced_in.py (NRT bars HTTPError first try, ok on second; LNAI only 1 usable bar; no options chain on any). 3 candidates.

## Edge hunt (panel) — sweep and wave
- Logged at 2026-12-30 18:14 UTC
- 18:14Z Sweep: 0 confirmed, 3 phantom (NRT: 10-K due ~2027-01-15, next 2.02 ~Feb; LNAI: delisted/deregistered Form 25 2026-11-02 + 15-12G 2026-11-12; UXIN: no company date notice, history bmo, vendor dates disagree). 0 searchers launched, none shed. Provenance stamped US-P.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-30 18:14 UTC
- 18:14Z live: mode ok (live enabled, kill switch off); flatten: 0 positions held, nothing closed. paper: flatten: 0 positions held, nothing closed. No amc leg was still held.

## Edge hunt (panel) — score and panel
- Logged at 2026-12-30 18:15 UTC
- 18:15Z edge_score: 0 of 3 rankable (no hunts). V2 written (0 grounded). panel_packs: 0 packs -> no judges run (all four members not run, not refused). Stage E edge/ absent. Note written.

## Edge hunt (panel) — step 6b buy
- Logged at 2026-12-30 18:15 UTC
- 18:15Z live then paper: plan and open both exit 'no edge-scores-panel.json: the panel has not been scored for this run' (0 packs day), nothing sent on either account. status: live all cash, 0 positions; paper all cash, 0 positions. Stage E edge/ absent at end of run, no comparison line.

## Holistic ensemble — 2026-12-30 — STARTED
- Logged at 2026-12-30 18:41 UTC
- 18:41Z fired 13:41 ET; E-P sweep on main (0 confirmed of 3); pick, then score past days.

## Holistic ensemble — 2026-12-30 — empty day
- Logged at 2026-12-30 18:41 UTC
- 18:41Z E-P sweep 0 of 3 confirmed (NRT, LNAI, UXIN phantom); pick 0 names, 0 researchers; collect wrote empty note. Steps 2-4 skipped.

## Holistic ensemble — scoring
- Logged at 2026-12-30 18:41 UTC
- resolved 2 new (YRD 12-29 strong short, +9.44% wrong; AVXL 12-29 up lean, -17.95% wrong); 4 resolved names/2 days; strong calls 2, 0 right, mean -5.12% (t -1.19, p 0.45); v3=v5 sign 4/4, mean |diff| 4.0; weights equal for next run (gate 30 names/5 days, progress 4/2).

## Holistic research — 2026-12-30 — STARTED
- Logged at 2026-12-30 19:16 UTC
- 19:16Z fired 14:16 ET; hp.v5 vs control hp.v1; pick from E-P sweep (E-P reports 0 confirmed of 3), then learning step.

## Holistic research — 2026-12-30 — empty day
- Logged at 2026-12-30 19:16 UTC
- 19:18Z pick 0 names (E-P sweep 0 of 3 confirmed), 0 researchers launched; collect wrote empty note; no E-P panel to compare.

## Holistic research — learning step
- Logged at 2026-12-30 19:22 UTC
- resolve 4 new name-arms (529 rows, 8 pending); gate OPEN 91/30 names, 13/3 days on hp.v5, no drift alarm (60 pairs, diff -0.01, t -1.55); reflector proposed no change (P4 big-lean shorts on fallen names flagged, triggers unmet); revise kept hp.v5; tomorrow uses hp.v5.
