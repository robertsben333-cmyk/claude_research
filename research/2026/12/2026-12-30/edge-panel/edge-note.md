# Edge hunt (panel): 2026-12-30, window amc 12-30 + bmo 12-31

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel. Since 2026-10-19 it trades the panel's book on the Alpaca live and paper accounts.**
**No judges ran today**: zero names were confirmed, so there were zero packs to judge (Opus 5, Opus 5.5, Sonnet 5.5 and Fable 5.1 all not run).
One day is an anecdote, and an empty day says nothing about the panel.

## The answer

**There is nothing to rank.** The year-end window (2026-12-30 after the close plus 2026-12-31 before the open) has no confirmed US earnings print.

- **Universe**: a substitute was built by hand. `edge_universe.py --window` failed twice (Nasdaq ReadTimeout; no Finnhub or FMP key), and curl to api.nasdaq.com failed both over HTTP/2 and over HTTP/1.1. The rows came from https://www.earningswhispers.com/calendar/20261230, https://www.earningswhispers.com/calendar/20261231 ("No earnings releases are scheduled") and https://stocktwits.com/markets/calendar/2026-12-30. That gave three candidates: NRT, LNAI and UXIN.
- **The sweep found all three to be phantoms**, with 0 confirmed:
  - **NRT**: the trust's 2026-10-29 Q4 distribution release puts the 10-K "on or about January 15, 2027" (https://finviz.com/news/412188/north-european-oil-royalty-trust-announces-the-distribution-for-the-fourth-quarter-of-fiscal-2026). Its last 8-K Item 2.02 is dated 2026-11-10.
  - **LNAI**: it filed Form 25 on 2026-11-02 and Form 15-12G on 2026-11-12, so it has delisted and deregistered and no longer reports (https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001527728&type=&dateb=&owner=include&count=40).
  - **UXIN**: there is no company notice of a results date (https://www.prnewswire.com/news/uxin-limited/). Uxin pre-announces its dates, it has historically printed bmo, and the vendor dates disagree with each other. The September 2026 quarter is overdue but undated.
- **Searchers**: none launched and none shed. No search was cut off, so no name is unfinished.
- **Panel**: 0 packs (`panel_packs.py`), no judges, no `edge-scores-panel.json`.
- **V2**: `edge_grounded_score.py` ran before the first print; 0 of 3 names were grounded because there were no hunts.
- **Stage E comparison**: stage E's `research/2026/12/2026-12-30/edge/` did not exist when this note was written, so there is no overlap and no Spearman ρ. Its Routine is stopped.

## Book

- **Step 3s**: both accounts were already flat (live: 0 positions; paper: 0 positions).
- **Step 6b**: no name can enter. Entry needs panel_pct ≥ 80 with all four judges, and there is no panel. The plan and open outputs are in the run log.

## Context: retail, search and volatility (not used for selection)

These are context only; nothing ranks or trades on them.
- NRT: retail 53.2, vol 28.3, search failed.
- UXIN: retail 94.3, vol 79.8, search sparse.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
