# Edge hunt (panel): 2026-12-31, window amc 12-31 + bmo 2027-01-04

**This is stage E-P: Opus 5.5 searchers and a blind four-model panel. Since 2026-10-19 it trades the panel's book on the Alpaca live and paper accounts.**
**No judges ran today.** The sweep confirmed zero names, so there were zero packs to judge. Opus 5, Opus 5.5, Sonnet 5.5 and Fable 5.1 all did not run.
One day is an anecdote, and an empty day says nothing about the panel.

## The answer

**There is nothing to rank.** The New Year window has no confirmed US earnings print. It covers 2026-12-31 after the close and 2027-01-04 before the open; 2027-01-01 is a market holiday and 01-02/03 is a weekend.

- **Universe**: a substitute was built by hand. `edge_universe.py --window` failed twice (Nasdaq ReadTimeout; no Finnhub or FMP key), and curl to api.nasdaq.com failed with HTTP/2 INTERNAL_ERROR. Sources:
  - https://www.earningswhispers.com/calendar/20261231 and https://www.earningswhispers.com/calendar/20270104 both say no earnings releases are scheduled.
  - https://stocktwits.com/markets/calendar/2026-12-31 names SIDU, UXIN and LNAI (7 listed, 4 unnamed).
  - https://stocktwits.com/markets/calendar/2027-01-04 names ZENA, CURR and DRVN for Monday (4 listed, 1 unnamed).
  - That gives six candidates, all with an unresolved session. The unnamed rows could not be recovered.
- **The sweep confirmed 0 of 6:**
  - **LNAI**: it filed Form 25 (2026-11-02) and Form 15-12G (2026-11-12), so it has delisted and deregistered (https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001527728&type=&dateb=&owner=include&count=10).
  - **ZENA**: no period is due. Preliminary FY2026 revenue was out on 2026-12-15, and full-year results come after the audit (https://finviz.com/news/433685/zenatech-nasdaq-zena-expects-2026-revenue-to-exceed-c40m-more-than-triple-2025-revenue).
  - **UXIN**: Uxin always pre-announces its date, and there is no notice for the September 2026 quarter (https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001729173&type=&dateb=&owner=include&count=20). The row was rolled forward from 12-30.
  - **SIDU**: it is restating 2024-09-30 through 2026-06-30 and filed its Q3 10-Q late. It received a Nasdaq notice on 2026-11-30 (https://www.morningstar.com/news/pr-newswire/20261130fl07827/sidus-space-receives-nasdaq-notice-regarding-late-filing-of-form-10-q, snippet_only), and no date has been announced.
  - **DRVN**: preliminary Q3 2026 came out on 2026-11-03 with an Item 4.02 restatement (https://www.sec.gov/Archives/edgar/data/0001804745/000162828026069090/q3prelimpressrelease_prnwf.htm). It received a Nasdaq 3.01 notice with a plan due by 2027-01-19, and nothing dates a release to 01-04.
  - **CURR**: its H1 2026 interim is due by 2026-12-31 under the Nasdaq rule, but there is no announced date and no results 6-K yet (https://www.heygotrade.com/en/news/currenc-curr-first-half-2026-earnings-due/). The 01-04 row is a vendor guess.
- **Searchers**: none launched and none shed. No search was cut off, so no name is unfinished.
- **Panel**: 0 packs (`panel_packs.py`), no judges, no `edge-scores-panel.json`.
- **V2**: `edge_grounded_score.py` ran before the first print; 0 of 6 names were grounded because there were no hunts.
- **Stage E comparison**: stage E's `research/2026/12/2026-12-31/edge/` did not exist when this note was written, so there is no overlap and no Spearman ρ. Its Routine is stopped.

## Book

- **Step 3s**: both accounts were already flat (live: 0 positions; paper: 0 positions).
- **Step 6b**: no name can enter. Entry needs panel_pct ≥ 80 with all four judges, and there is no panel. The plan and open outputs are in the run log.

## Context: retail, search and volatility (not used for selection)

These are context only; nothing ranks or trades on them.
- CURR: retail 99.3, vol 301.2, search 0.93x.
- DRVN: retail 59.6, vol 39.5, search 0.44x.
- LNAI: n/a.
- SIDU: retail 95.7, vol 97.6, search sparse.
- UXIN: retail 89.9, vol 62.7, search sparse.
- ZENA: retail 99.0, vol 130.8, search sparse.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
