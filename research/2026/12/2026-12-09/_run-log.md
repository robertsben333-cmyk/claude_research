# Run log — 2026-12-09

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-08 14:37 UTC
- Fired 14:36 UTC 2026-12-08, sealing for event date 2026-12-09. (Heartbeat also in 2026-12-08/_run-log.md.) mode: IBKR via executor server, no broker call from this session.

## Stage EU — wave 1 launched
- Logged at 2026-12-08 14:50 UTC
- Universe: 13 scheduled, 8 eligible, all 8 hunted (uk 4, fr 2, de 1, pl 1); largest market uk 50%. Wave 1: BKG CHRT CREI IHP (unpriced-hunter-uk), TUI1 (unpriced-hunter-de). Wave 2 to follow: MEDCL VAC (fr), PCO (pl).

## Stage EU — wave 2 launched
- Logged at 2026-12-08 14:54 UTC
- BKG CHRT CREI landed (published). Wave 2 launched while IHP and TUI1 still run, keeping concurrency at 5: MEDCL VAC (unpriced-hunter-fr), PCO (unpriced-hunter-pl).

## Stage EU — panel STARTED
- Logged at 2026-12-08 15:01 UTC
- 8 hunts landed, 8 rankable, none above the 2.8 floor. 8 packs, four judges (-intl-).

## Stage EU — IBKR handoff
- Logged at 2026-12-08 15:06 UTC
- ibkr-handoff.json written at 15:06Z: 1 name, PCO (pl) short, panel_pct 80.6, offline plan 418 sh @ 53.24 PLN (sealed spot), ~50% cap. MEDCL 60.8 below the 70 floor.

## Stage EU — published
- Logged at 2026-12-08 15:06 UTC
- 8/8 hunted and rankable, none above the 2.8 floor; panel 4/4 members, no name selected 3-of-4 (PCO 2/4, panel_pct 81 short). Note, scores, panel and handoff pushed to main (EARNINGS_DATA_BRANCH=main).

## Stage E-P amc exit — 2026-12-09
- Logged at 2026-12-09 14:07 UTC
- Fired 14:06 UTC (09:06 ET). Guards: live exit 0, paper exit 0 (amc -> open as market DAY, matched on placement). Verify: live 21 legs all ok, paper 23 legs all ok, nothing UNFILLED, no rescues. Close --today-only: LIVE WOOF amc market DAY SENT 66802a2d-42e8-4739-83ff-b7277af0cdb9; PAPER WOOF amc market DAY SENT 96b20fb0-993f-4b66-875c-253e83b1ed6d (both from research/2026/12/2026-12-08/edge-panel). No bmo legs due today, no refusals.

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-09 14:37 UTC
- Fired 14:36 UTC 2026-12-09, sealing for event date 2026-12-10 (Thu). mode: IBKR via executor server, no broker call from this session. (Run dir: 2026-12-10/europe.)

## Edge hunt (panel) — 2026-12-09 amc + 2026-12-10 bmo — STARTED
- Logged at 2026-12-09 18:10 UTC
- Fired 18:09 UTC (13:09 ET, ~1h late vs 17:06 cron). 27 names in window (14 amc, 13 bmo), 27 baselines sealed in edge-panel/baselines. Plan: one edge-sweep, up to 20 unpriced-searchers (cap), amc first, max 8 per turn; step 3s flatten live then paper; 4 judges; step 6b buy.

## Edge hunt (panel v3b) — 2026-12-09 amc + 2026-12-10 bmo — STARTED
- Logged at 2026-12-09 18:12 UTC
- Fired 18:10 UTC (13:10 ET). 27 names in window (14 amc, 13 bmo), 27 baselines sealed in edge-panel-v3b/baselines. Plan: one edge-sweep, up to 20 unpriced-searcher-v3b (cap), amc first, max 6 per turn; 4 v3b judges; two panel_score calls; NO orders.
## Edge hunt (panel) — wave 1
- Logged at 2026-12-09 18:15 UTC
- Sweep: 26 confirmed, 0 phantom, 1 unconfirmed (MEI: no company date; shed). Cap 20: shed by hunt_priority MEI (unconfirmed), AVGO 17, ADBE 21, LIVE 24, IMPP 27, COE 30, LITB 33 (option-chain exception not used: 14 of the 20 hunted carry chains). Hunting 20: amc JACK OXM FEIM DAKT ASYS MTN KEQU SPWH SKIL CULP DLHC; bmo LOVE RENT VRA DLTH HOFT UEC BIRK CIEN LEE. Wave 1 (8 amc): JACK OXM FEIM DAKT ASYS MTN KEQU SPWH. Sweep rows split into sweep-rows/<T>.json per name.

## Edge hunt (panel v3b) — sweep and waves
- Logged at 2026-12-09 18:22 UTC
- Sweep: 27/27 confirmed, 0 phantom, MEI session unsettled (reaction lands Dec 10 either way). AVGO and CIEN baselines had bars_failed: HTTPError at the first seal and were re-sealed at ~18:30 UTC, after the sweep and BEFORE any searcher launched (AVGO impl 7.89%, CIEN 11.25%). Cap 20: shed 7 by hunt_priority — LITB, LIVE, COE, IMPP, KEQU, CULP, LEE — keeping ADBE, AVGO, CIEN (lowest priority but live option chains, per the skill's judgement rule). Hunting 12 amc (JACK OXM FEIM ASYS SKIL DAKT MEI SPWH MTN DLHC ADBE AVGO) then 8 bmo (LOVE VRA DLTH RENT HOFT BIRK UEC CIEN), max 6 searchers per turn, agent unpriced-searcher-v3b.

## Edge hunt (panel) — step 3u/3s
- Logged at 2026-12-09 18:37 UTC
- 20 of 20 searchers returned by 18:36 UTC (amc first; relaunched as slots freed, max 8 concurrent), hunt_status: 0 unfinished, none retried. 3s flatten: live account 0 positions held (closed); paper account 0 positions held (closed). No amc leg still held (WOOF left at the open via E-PX).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-09 18:37 UTC
- 20 packs, four judges (opus5, opus55, sonnet55, fable51)

## Edge hunt (panel) — panel and note
- Logged at 2026-12-09 18:47 UTC
- Four judges on pinned models (opus5, opus55, sonnet55, fable51), no fallback, 20/20 coverage each on first pass. Selected at 80: FEIM L 98, DLTH S 98, VRA L 98, SKIL S 95 (not lendable at Alpaca), OXM S 81, HOFT L 81. Stage E dir absent (Routine stopped). Note written.

## Edge hunt (panel) — step 6b book
- Logged at 2026-12-09 18:49 UTC
- 18:49 UTC (13:49 ET). Selected 6, SKIL dropped (not shortable at Alpaca), 5 sent on each account as 1% marketable DAY limits. LIVE: equity $2,892, FEIM L 12 @58.3975, VRA L 135 @5.1299, OXM S 17 @22.14, HOFT L 27 @13.9259 filled; DLTH S 178 working, 0 filled at status. PAPER: equity $22,008, FEIM L 110 @58.52, VRA L 1233 @5.13, OXM S 162 @22.11, HOFT L 254 @13.93 filled; DLTH S 540 (capacity-capped) working, 0 filled. DLTH unfilled at status on both: thin, short limit expires at the close if not filled. Books differ only in size. No refusals.
## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-09 18:54 UTC
- 20 hunts in, all search_complete, all 20 carry expectations, next_guide and evidence_type on every item (no fallback used, no relaunch). edge_score: 20 rankable, 4 clear the 2.8 floor (VRA, FEIM, ASYS, SKIL). Packs built; four v3b judges next.

## Edge hunt (panel v3b) — published
- Logged at 2026-12-09 19:04 UTC
- Panel 4/4 judges (pinned models, 20/20 ids each). Own-history scoring selected 5: SKIL short 95, FEIM long 95, VRA long 94, ASYS long 86, CIEN long 82 (E-P scale: same five). vs stage E-P (its score file 18:45 UTC): 17 common names, selected overlap 3 (FEIM, SKIL, VRA), Spearman of panel_pct_signed +0.603. v3b fields present on 20/20 hunts. V2 and context written. No orders (none placed, no alpaca_trade.py call). Note at edge-panel-v3b/edge-note.md.

## Holistic research — 2026-12-09 — STARTED
- Logged at 2026-12-09 19:16 UTC
- Stage H fired 19:16 UTC (14:16 ET). Plan: pick from E-P sweep, evolving hp.v5 + control hp.v1 per name, collect before 15:45 ET, then learning step. No orders.

## Holistic research — names
- Logged at 2026-12-09 19:17 UTC
- 12 names from E-P sweep (shed 14), all on evolving hp.v5 + control hp.v1; 24 researchers in 3 waves of 8 (holistic-researcher found). Wave 1 (JACK OXM FEIM DAKT x2) launched ~19:19 UTC.

## Holistic research — researchers
- Logged at 2026-12-09 19:36 UTC
- 23 of 24 hunts in by 19:38 UTC. LOVE control came back search_complete:false (Google Trends 429, a site limit); relaunched once at ~19:39 UTC.

## Holistic research — recommendations
- Logged at 2026-12-09 19:40 UTC
- 24 of 24 hunts ok after LOVE control relaunch (p_up 45, search complete). 0 recommendations on hp.v5. E-P comparison appended to note.md.

## Holistic research — learning step
- Logged at 2026-12-09 19:41 UTC
- gate closed: hp.v5 has 25/30 resolved names, 3/3 run days; drift alarm off (60 recent pairs, diff -0.005, t -0.73). Reflector not launched. Tomorrow runs hp.v5.
