# Run log — 2026-12-03

## Stage EU — Europe researcher — STARTED
- Logged at 2026-12-02 14:39 UTC
- Fired 14:36 UTC 2026-12-02 (Wed); sealing for event date 2026-12-03 (Thu). RUN=research/2026/12/2026-12-03/europe.
- 12 scheduled, 8 eligible, 8 hunted (all eligible, under cap 20, no draw): uk 5, fr 1, se 1, pl 1. market_concentration: uk 0.625, 4 markets. Calendar: UK RNS read (added PMI, DUKE); Yahoo read on all ten; DE EQS read; Inderes/Nasdaq fincal read; bankier (PL) HTTP 403.

## Stage EU — IBKR
- Logged at 2026-12-02 14:39 UTC
- mode: auth tws, hand-over only; IBKR_ENVIRONMENT None in this session (expected: no gateway here). No broker call.

## Stage EU — hunters
- Logged at 2026-12-02 14:40 UTC
- Dispatched all 8 concurrently (one wave; 8 <= session cap) to get the IBKR handoff out before the closes: AJB BCG DUKE FRAS FUTR (uk), DBG (fr), CLAS_B (se, nordic hunter told Sweden), LPP (pl). One name and one baseline per hunter. Provenance stamped.

## Stage EU — panel STARTED
- Logged at 2026-12-02 14:48 UTC
- 8/8 hunted. FRAS phantom (issuer RNS dates interims 10 Dec). DBG and LPP: hunters' session_check says amc (release after the 12-03 close), so the resolver's window is 12-03 close -> 12-04 close. 7 rankable, 0 above floor 2.8. 7 packs, four judges.
