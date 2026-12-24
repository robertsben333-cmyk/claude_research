# Stage E-P — US edge hunt (panel) — 2026-12-24 — no confirmed event, nothing hunted

This is stage E-P: Opus 5.5 searchers, a blind four-model panel, trading live and paper. **Today the sweep confirmed 0 of 3 names, so no searcher or judge ran and nothing was bought.** One day is an anecdote, and this one has no data.

## Window and universe
- **Window:** amc 2026-12-24 plus bmo 2026-12-28. Christmas Eve, NYSE closed at 13:00 ET; 2026-12-25 is a holiday.
- **Calendar:** `edge_universe.py --window` failed 8 times from this session, 18:08–18:21 UTC (api.nasdaq.com ReadTimeout; Finnhub and FMP have no key). The calendar rows are the ones stage E-P v3b sourced from https://stocktwits.com/markets/calendar/2026-12-24 and https://stocktwits.com/markets/calendar/2026-12-28 (see `universe.json`). Every session on them is a vendor estimate. This stage sealed its own baselines with `priced_in.py`.
- **Rows:** DRUG (12-24 amc), UXIN, YRD, ENGN and CURR (12-28 bmo). UXIN (about $0.10m/day) and YRD (about $0.05m/day) are below the $200k turnover floor, in `baselines/_below_floor/`, and were not swept. None of the five has an option chain.

## Sweep (`sweep.json`): 0 confirmed, 0 phantom, 3 unsettled
| ticker | why unconfirmed |
| --- | --- |
| DRUG | The only date support is the Stocktwits row. The FY2026 40-F is not yet filed, and the Canadian deadline is about 2026-12-29. Last year's 40-F was filed 2025-12-23 ([EDGAR](https://www.sec.gov/Archives/edgar/data/1827401/000143774925038729/)). |
| CURR | The only date support is the Stocktwits row. H1 2026 is due by about 2026-12-31 under Nasdaq's six-month interim rule. A vendor date of 2026-11-13 already failed once ([EDGAR submissions](https://data.sec.gov/submissions/CIK0001862935.json)). |
| ENGN | The only date support is the Stocktwits row. Last year's annual release came 2025-12-22 at 16:03 ET, amc, which contradicts the bmo label. The baseline's 2026-11-12 "print" was the LEGEND data readout, not earnings ([8-K](https://www.sec.gov/Archives/edgar/data/1980845/000119312526456703/engn-20261111.htm)). |

`edge_score.py` makes an unconfirmed event not rankable, which also keeps it out of the packs, the panel and the book. So **no searcher was launched** and there is no `edge-scores.json`, no packs and no panel.

## Orders
- **Step 3s (sell):** live then paper. `flatten` read **0 positions held** on each account and closed nothing.
- **Step 6b (buy):** not possible. There is no `edge-scores-panel.json`, and `plan` refused on both accounts. The market had already closed at 13:00 ET, before the 13:06 ET fire. Status: live equity $3,260.46 and paper equity $23,464.61, both all cash.

## Not run
V2 (`edge_grounded_score.py`), `edge_context.py`, `score_report.py` and `panel_score.py`: there is nothing to score. Stage E's `<RUN>/edge/` does not exist (its Routine is stopped), so there is no overlap and no Spearman ρ.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
