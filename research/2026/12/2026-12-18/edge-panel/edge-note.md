# Stage E-P — 2026-12-18 (amc) + 2026-12-21 (bmo): empty day

**This is stage E-P: Opus 5.5 searchers, a blind four-model panel, trading the panel's book on Alpaca (live, then paper).**
**Today no judge ran and nothing was bought: the sweep confirmed none of the four calendar rows, so there was nothing to search or judge.**
One day is an anecdote; an empty day is not even that.

## The window

api.nasdaq.com failed on every attempt (proxy error or 30-second timeout, 18:08–18:14 UTC), the same as on 2026-12-17. The universe was built by hand:

- **amc 2026-12-18**: [Yahoo's calendar](https://finance.yahoo.com/calendar/earnings?day=2026-12-18) lists four AMC rows: UROY, RR, PLCE and SGMO. Its TAS rows (CCL, DRI, WGO, NWCL) are this morning's reports and were excluded. [Earnings Whispers](https://www.earningswhispers.com/calendar/20261218) lists no after-close names for the day.
- **bmo 2026-12-21**: none. [Earnings Whispers](https://www.earningswhispers.com/calendar/20261221) shows 0 before the open, and [Digrin](https://www.digrin.com/stocks/earnings_calendar/2026-12-21) says "No earnings on this date".

## What the sweep found (`sweep.json`): 0 confirmed, 4 phantom

| ticker | finding | source |
| --- | --- | --- |
| UROY | Fiscal Q2 FY27 already reported: 10-Q filed 2026-12-08 | [10-Q](https://www.sec.gov/Archives/edgar/data/0002143673/000119312526490027/uroy-20261031.htm) |
| RR | No company source for any 2026-12-18 date; the only December filing is a Nasdaq minimum-bid deficiency notice (8-K of 2026-12-16); last year's fiscal Q4 print came in January | [8-K](https://www.sec.gov/Archives/edgar/data/1963685/000121390026130133/ea0315789-8k_richtech.htm) |
| PLCE | Chapter 11 filed 2026-11-08, NT 10-Q 2026-12-14, Form 25 delisting 2026-12-16; the shares now trade OTC as PLCEQ | [EDGAR](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001041859&type=&dateb=&owner=include&count=40) |
| SGMO | In bankruptcy; suspended from Nasdaq 2026-05-05, Form 25 filed 2026-10-07, no 10-Q since 2026-05-14 | [EDGAR](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001001233&type=&dateb=&owner=include&count=40) |

All four Yahoo AMC rows were stale or projected, the same phantom pattern as the `time-not-supplied` rows. No searchers were launched and `panel_packs.py` built 0 packs, so no judge ran and `edge-scores-panel.json` was not written. All four names are in `edge-scores.json` as not rankable ("no hunt").

## Money

- **Step 3s (sell):** the live and paper accounts were both already flat (0 positions held). Nothing was sold. The 2026-12-17 run had entered no positions.
- **Step 6b (buy):** there are no panel names, so there is no book. `plan` refuses because there is no `edge-scores-panel.json`, and both accounts stay in cash over the weekend.

## Stage E comparison

There is no `<RUN>/edge/` for today, because stage E's Routine has been stopped since 2026-10-19. There is nothing to compare.

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
