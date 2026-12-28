# Stage E-P — US edge hunt (panel) — 2026-12-28 — no confirmed event, nothing hunted

This is stage E-P: Opus 5.5 searchers and a blind four-model panel, trading live and paper. **Today the sweep confirmed 0 of 10 names. No searcher or judge ran, and nothing was bought.** One day is an anecdote, and this one has no data.

## Window and universe
- **Window:** amc 2026-12-28 plus bmo 2026-12-29, the Monday and Tuesday between Christmas and New Year.
- **Calendar:** `edge_universe.py --window` failed 7 times from this session between 18:07 and 18:20 UTC. api.nasdaq.com gave a ReadTimeout, and curl got an HTTP/2 INTERNAL_ERROR and a timeout over --http1.1. Finnhub and FMP have no key. The substitute rows are the US "After Hours" names in the embedded data of https://stocktwits.com/markets/calendar/2026-12-28: ZENA, RR, DRUG, LNAI, BZAI, CNTY, DAVA, LMNR, DRVN and OPHI. The 2026-12-29 Pre-Market list is empty. Every session is a vendor estimate, and the same vendor had listed DRUG for 2026-12-24 too (see `universe.json`).
- **Baselines** were sealed by `priced_in.py` at about 18:12 UTC:
  - ZENA and LNAI have no tape: the price bars failed.
  - OPHI turns over about $0.19m a day, below the $200k floor, so its baseline is in `baselines/_below_floor/`.
  - Only LMNR has an option chain.

## Sweep (`sweep.json`): 0 confirmed, 3 phantom, 7 unconfirmed, every session unsettled
| ticker | verdict | why |
| --- | --- | --- |
| LMNR | phantom | The company has announced its results for 2027-01-11 amc ([release](https://www.financialcontent.com/article/bizwire-2026-12-28-limoneira-to-announce-fourth-quarter-and-full-fiscal-year-2026-financial-results-on-january-11-2027)). |
| DAVA | phantom | The company said the date is not set and the 20-F follows the revolver documentation ([release](https://www.businesswire.com/news/home/20261222243609/en/)). |
| LNAI | phantom | Voluntarily delisted from Nasdaq and deregistering ([source](https://www.stocktitan.net/news/LNAI/lunai-bioworks-announces-receipt-of-nasdaq-determination-and-qjfl8u5kp1ai.html)). |
| DRUG | unconfirmed | The FY2026 40-F is unfiled. A deadline around 12-29 is the sweep's own inference, not sourced. The only date support is the vendor row. |
| DRVN | unconfirmed | Fiscal Q4 cannot be the event, because the year ends 12-26. The delayed Q3 is pending a restatement, with no call notice. |
| CNTY | unconfirmed | The Q3 10-Q and the call are pending a restatement, and no date has been announced. |
| ZENA | unconfirmed | No Q3 6-K and no date have been announced. There is no tape. |
| RR | unconfirmed | The 10-K deadline is about 12-29, but the company has filed in January after an NT 10-K for three years running. |
| BZAI | unconfirmed | A 4.02 non-reliance notice and a Special Committee investigation are open, so the Q3 10-Q is far off. |
| OPHI | unconfirmed | No Q3 6-K and no date. The name is also below the turnover floor. |

An unconfirmed event is not rankable, and that also keeps it out of the packs, the panel and the book. So **no searcher was launched**. `edge_score.py` lists all 10 as "no hunt", `panel_packs.py` wrote 0 packs, and no judge ran: opus5, opus55, sonnet55 and fable51 are all `not run`. `panel_score.py` was not run, and `panel-history.json` is untouched.

## Orders
- **Step 3s (sell)** ran live first, then paper, at about 18:10 UTC, before the sweep instead of after the searchers, because there were none. `flatten` read **0 positions held** on each account and closed nothing.
- **Step 6b (buy):** there is no `edge-scores-panel.json` and no selected name. The outcome is in the run log.

## Comparison with stage E
Stage E's `<RUN>/edge/` does not exist; its Routine is stopped. There is no overlap and no Spearman ρ.

## V2 and context
`edge_grounded_score.py` and `edge_context.py` ran on this directory. Neither has a ranked name to label.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
