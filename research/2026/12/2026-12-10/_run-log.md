# Run log — 2026-12-10

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-09 14:37 UTC
- Fired 14:36 UTC 2026-12-09, sealing for event date 2026-12-10 (Thu). mode: IBKR via executor server, no broker call from this session.

## Stage EU — IBKR
- Logged at 2026-12-09 14:37 UTC
- mode: IBKR_ENVIRONMENT=None IBKR_ACCOUNT_ID=missing broker=IB Gateway on executor server (auth tws); 'would refuse' line is expected here, the cloud session only hands over.

## Stage EU — wave 1 launched
- Logged at 2026-12-09 14:46 UTC
- Universe: 15 scheduled, 9 eligible, all 9 hunted (uk 4, de 3, se 1, fi 1); largest market uk 44%. Wave 1: HDD NCC SREI WOSG (uk), 1SXP (de). Wave 2: AFX DOU (de), SYSR (nordic/se), PUUILO (nordic/fi).

## Stage EU — wave 2 started
- Logged at 2026-12-09 14:49 UTC
- SREI landed: event_confirmed false (interims were 2026-11-26; 10 Dec is only an investor presentation). AFX launched while 4 wave-1 hunters run.

## Stage EU — wave 1 landed
- Logged at 2026-12-09 14:53 UTC
- HDD -0.7, NCC -0.3, WOSG +0.7, 1SXP 0.0 (ad-hoc pre-released FY26 and FY27 guide on 12-08, -13.4%), SREI not an event. Wave 2 running: AFX DOU SYSR PUUILO.

## Stage EU — panel STARTED
- Logged at 2026-12-09 14:58 UTC
- 9 hunted, 8 rankable (SREI no event), none above the 2.8 floor. 8 packs, four judges (-intl-).

## Stage EU — IBKR handoff
- Logged at 2026-12-09 15:03 UTC
- ibkr-handoff.json written 15:03Z: 3 names, all short: AFX (de) pct 94.8 ~44%, DOU (de) 90.2 ~38%, PUUILO (fi) 74.1 ~18%; offline plan at sealed spots on EUR 10,000 offline equity.

## Stage EU — published
- Logged at 2026-12-09 15:03 UTC
- 9 hunted, 8 rankable (SREI: no release, interims were 26 Nov), none above the 2.8 floor; panel 4/4 members, AFX and DOU selected 4 of 4 (short). Note, scores, panel and handoff pushed to main (EARNINGS_DATA_BRANCH=main).

## Stage E-P amc exit — 2026-12-10
- Logged at 2026-12-10 14:07 UTC
- Fired 14:06 UTC / 09:06 ET. Guards: live and paper both exit 0 (amc -> open as market DAY, matched on placement). verify --fix: live 22 exit legs all filled, paper 24 exit legs all filled; nothing UNFILLED, no rescues. close --today-only, LIVE: FEIM amc SELL market DAY SENT 4f283482-10a1-407a-927e-5108e2ed9228; OXM amc SELL market DAY SENT 31ab661c-4320-4131-9c6a-16454adaf4f6. PAPER: FEIM amc DAY SENT 68b46416-36c3-4a58-8a39-e245ca239c92; OXM amc DAY SENT af385b53-b301-4d16-bc34-ba13e6220b4c. Refused on both accounts (correct): DLTH, VRA, HOFT (bmo, 2026-12-09 run) — market placement while the market is closed; they exit on stage E-P's own run. All orders queued for the 09:30 ET open; fills not awaited.

## Edge hunt (panel) — 2026-12-10 amc + 2026-12-11 bmo — STARTED
- Logged at 2026-12-10 18:13 UTC
- Fired 18:07 UTC / 13:07 ET. Window: 8 names (COST PL RH MITK SFIX LAKE CMTL amc 12-10; JOUT bmo 12-11). Thin day (<10): session_resolve.py on 30 time-not-supplied rows killed 0, announced 0, carried 30 — none added (no company announcement; withholding --include-unknown per skill). Baselines sealed 18:15 UTC. Yahoo getcrumb answered 429 all run while the chart endpoint answered 200: priced_in.py patched to read chart bars without the crumb, so every baseline has spot/history but NO option chain (implied move unavailable, lean falls back to -0.05 x run-up). Plan: 1 edge-sweep, then up to 8 searchers in one wave (amc first), 4 judges.

## Edge hunt (panel) — wave 1
- Logged at 2026-12-10 18:16 UTC
- Sweep 18:16 UTC: 7 of 8 confirmed (LAKE SFIX MITK PL RH JOUT COST; MITK session unsettled, amc likely), CMTL not confirmed (calendar row likely a vendor projection) and not hunted. 7 searchers launched in one wave (amc first, then JOUT bmo); none shed.
## Edge hunt (panel v3b) — 2026-12-10 amc + 2026-12-11 bmo — STARTED
- Logged at 2026-12-10 18:18 UTC
- Fired 18:11 UTC (13:11 ET). Window: 8 names (COST PL RH MITK SFIX LAKE CMTL amc 12-10, JOUT bmo 12-11). session_resolve on the 30 time-not-supplied rows: 1 killed, 29 carried, 0 confirmed by press release; not hunted (thin day checked). Baselines: Yahoo chart answered 429 for COST/PL/RH on three tries (stages E-P/E-PF fetching the same afternoon); retrying. Plan: 1 edge-sweep, up to 8 unpriced-searcher-v3b, 4 panel-judge-v3b-*. No orders.

## Edge hunt (panel) — step 3s sell
- Logged at 2026-12-10 18:23 UTC
- All 7 searchers returned by 18:22 UTC, all search_complete (hunt_status: 0 unfinished of 7). LIVE flatten: held DLTH -178 (+13.92%), HOFT 27 (-13.47%), VRA 135 (+16.57%) — all bmo legs of the 12-09 run, closed; account flat. PAPER flatten: held DLTH -540 (+13.80%), HOFT 254 (-13.50%), VRA 1233 (+16.64%), closed; account flat. No amc leg still held (FEIM, OXM went at the open via E-PX).

## Edge hunt (panel) — panel STARTED
- Logged at 2026-12-10 18:23 UTC
- 7 packs, four judges
## Edge hunt (panel v3b) — sweep
- Logged at 2026-12-10 18:26 UTC
- Baselines sealed for all 8 after Yahoo 429 retries (COST/PL/RH resealed 18:2x UTC; the sweep read COST/PL/RH while still bars_failed, so its baseline_history_trustworthy=false on those three reflects the missing file, not a bad history). Sweep: 8 of 8 confirmed, 0 phantom, MITK and CMTL session unsettled (both read amc on balance). Hunting all 8: wave 1 LAKE SFIX MITK RH CMTL PL, wave 2 COST JOUT (max 6 searchers a turn). None shed.

## Edge hunt (panel) — panel and note
- Logged at 2026-12-10 18:29 UTC
- Panel 4/4 members on pinned models (opus5, opus55, sonnet55, fable51), 7 of 7 ids each. Top panel_pct RH 56 long; none >= 80, none 70-79: no book, top-up not applicable. Stage E edge/ absent (Routine stopped): no comparison. Note published.

## Edge hunt (panel) — step 6b buy
- Logged at 2026-12-10 18:31 UTC
- 18:31 UTC, 149 min to the close. LIVE: equity $3,315, plan: no name at panel_pct >= 80 and none at 70-79 (top RH 55.5), nothing sent; account all cash. PAPER: equity $25,037, same plan, nothing sent; all cash. No orders, no unfilled entries. Note: the priced_in.py chart-without-crumb patch used to seal today's baselines was lost in a rebase and is NOT on main; re-apply if getcrumb keeps returning 429.

## Edge hunt (panel v3b) — panel STARTED
- Logged at 2026-12-10 18:43 UTC
- 8 of 8 searchers returned complete (search_complete true, 0 unfinished, 0 retried), all 8 hunts carry expectations, next_guide and evidence_type on every finding. edge_score: 8 rankable, 0 clear the 2.8 floor. V2 run before the first print. 8 packs, four v3b judges.

## Edge hunt (panel v3b) — done
- Logged at 2026-12-10 18:49 UTC
- Four v3b judges ran on pinned models (opus5, opus55, sonnet55, fable51), 8 of 8 ids each. panel_score dry-run on E-P scale -> edge-scores-panel-epscale.json; own history (panel-history-v3b.json, 32 sizes appended) -> edge-scores-panel.json. Selected: PL short (panel_pct 82). E-P (same day) selected none; 7 names both ranked (CMTL not hunted by E-P), Spearman rho of panel_pct_signed 0.286; sides differ on SFIX and COST. V2 and edge_context run. No orders, no alpaca_trade.py call.

## Holistic research — 2026-12-10 — STARTED
- Logged at 2026-12-10 19:16 UTC
- 14:17 ET. Pick from E-P sweep, two arms (hp.v5 evolving, hp.v1 control) per name, collect by 15:45 ET, then learning step (gate 25/30 names, 3/3 days).

## Holistic research — wave 1
- Logged at 2026-12-10 19:17 UTC
- 19:17Z launched 8 holistic-researcher (native agent): LAKE SFIX MITK PL x evolving/control. Wave 2 (RH COST JOUT x2) next turn.

## Holistic research — wave 2
- Logged at 2026-12-10 19:21 UTC
- 19:21Z 5 of 8 wave-1 back (MITK x2, PL x2, SFIX evolving). Launched RH x2, COST x2, JOUT evolving; JOUT control waits on the 8-subagent concurrency limit.

## Holistic research — research done
- Logged at 2026-12-10 19:30 UTC
- 19:30Z 14/14 hunts ok, 0 recommendations; published 14:28 ET. resolve: 24 new name-arms. Gate OPEN (hp.v5 37 names/4 days), no drift alarm; holistic-reflector launched.

## Holistic research — learning step
- Logged at 2026-12-10 19:30 UTC
- gate open (hp.v5 37/30 names, 4/3 days), no drift alarm; reflector: keep (no ops); revise logged; tomorrow runs hp.v5.
