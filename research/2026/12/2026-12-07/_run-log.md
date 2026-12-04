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
