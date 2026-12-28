# Edge hunt (panel v3b) — 2026-12-28 amc + 2026-12-29 bmo — EMPTY DAY

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.**
Today no judge ran and no searcher ran: the sweep confirmed **0 of 10** names in the window.
One day is an anecdote, and an empty one says nothing about the v3b prompts.

## What happened

- **Universe.** `edge_universe.py --window` failed six times from 18:13 to 18:21 UTC: api.nasdaq.com
  gave a ReadTimeout, and there are no Finnhub or FMP keys. curl with `--http1.1` also timed out.
  I built a substitute universe from the embedded earnings data of
  https://stocktwits.com/markets/calendar/2026-12-28. It lists 10 After Hours names for 2026-12-28:
  ZENA RR DRUG LNAI BZAI CNTY DAVA LMNR DRVN OPHI. It lists no Pre-Market names for 2026-12-29.
  AVXL is listed for 12-29 After Hours, which is outside the window. Stocktwits times are vendor
  estimates, so every row was marked `session_unresolved`.
- **Baselines.** All were sealed by `priced_in.py` before the sweep. LNAI had only 1 usable bar (no tape).
  OPHI trades about $0.19m a day (3.63 × 53,339), below the $200k floor, so its baseline was moved to `baselines/_below_floor/`.
  Only LMNR has an option chain (implied move 9.16%).
- **Sweep** (`sweep.json`, this stage's own run): **0 confirmed, 3 phantom, 7 unconfirmed.**
  - LMNR is a phantom. On 12-28 the company announced its FY2026 Q4 results for **2027-01-11** amc
    (https://www.stocktitan.net/news/LMNR/limoneira-to-announce-fourth-quarter-and-full-fiscal-year-2026-x0zz3fx83kf9.html).
  - ZENA is a phantom. Its FY ends 31 Dec, and the 12-15 release gave only a preliminary revenue outlook
    (https://finviz.com/news/433803/zenatech-expects-2026-revenue-to-exceed-c40-million-as-drone-services-drive-growth).
  - LNAI is a phantom. The company is voluntarily delisting and will deregister
    (https://finviz.com/news/407047/lunai-bioworks-announces-receipt-of-nasdaq-determination-and-intention-to-voluntarily-delist-and-deregister).
  - DRVN, CNTY, BZAI and DAVA are unconfirmed. Each has delayed filings or a restatement, and none has announced a date.
  - RR and DRUG are unconfirmed. Each has only the calendar row; a year-end filing is plausible, but no company date or hour was found.
  - OPHI is below the floor, and no date was found for it.
  - Earnings Whispers' confirmed week lists none of these names on 12-28 or 12-29
    (https://www.earningswhispers.com/calweek/20261228).
- **Hunt and panel.** 0 `unpriced-searcher-v3b` runs, 0 hunts, so no hunt could be checked for the v3b fields.
  There were 0 packs and 0 judges. `panel_score.py` was not run, either the E-P-scale dry run or the
  `panel-history-v3b.json` call, so that history was not changed.
- `edge_score.py`, `edge_grounded_score.py` (run before the first print) and `edge_context.py` all ran. Every name reads `no hunt`.
- **Orders:** none. This stage places no orders, and no `alpaca_trade.py` call of any kind was made.

## Comparison with stage E-P

Stage E-P's `edge-panel/edge-scores-panel.json` does not exist. Its run log records an empty day with
0 of 10 confirmed. It reached the same three phantoms and seven unconfirmed names. Selected-set overlap: none
on either side. There is no Spearman ρ: neither stage had any names to rank.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by
market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
