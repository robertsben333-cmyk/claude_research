# Stage EU — Europe researcher — 2027-01-04 (sealed Thu 2026-12-31, ~14:40 UTC)

**No ranking today: zero eligible names across all ten markets.**

- Event date: **Monday 2027-01-04**, the next European trading session after Thursday 2026-12-31. Friday 2027-01-01 is New Year's Day and 01-02/03 is a weekend. No market reported `market_closed` for 2027-01-04.
- All ten vendor calendars were read (universe sizes: uk 1060, pl 674, se 657 (after 100 off-primary NGM rows filtered), fr 577, de 418, it 369, no 267, es 231, fi 187, dk 134). So this is an empty calendar, not a failed fetch.
- Supplementary calendars: UK RNS calendar read (1 dated row, KRPZ). Issuer calendars read for DE (EQS), NO (Euronext Oslo), SE/DK/FI (Inderes, Nasdaq Nordic fincal), all with 0 rows for the date. **Yahoo's firm-date calendar was `unavailable` in all ten markets** ("Yahoo quote endpoint failed on every batch"). **bankier (PL) returned HTTP 403.** Recall for Poland and the Yahoo-only paths is therefore lower than usual today.
- `scheduled_today`: **1**. Kropz Plc (KRPZ.L, uk, `calendar_source: rns`, `session_unresolved`, defaulted to bmo). Its notice is a half-yearly report delay with **trading suspended on AIM from 07:30 on 2027-01-04** ([RNS](https://www.investegate.co.uk/announcement/rns/kropz--krpz/half-yearly-report-update-suspension-of-trading/9942351)). It was dropped below the turnover floor: median 20-day turnover **$0 a day against the $100,000 floor**. The floor was not lowered.
- `selection.method`: all 0 eligible names (at or under the cap of 20). Seed `eu-2027-01-04` unused. `by_market` is all zeros. `market_concentration` is null.
- No baselines were sealed, no hunters were spawned, nothing was scored, and the panel did not run (0 packs). There is nothing to resolve for this date. No names came from Spain, Poland or Germany.
- **IBKR handoff: not written.** `ibkr_trade.py handoff` refuses without `edge-scores-panel.json`, which cannot exist on a day with no names. With no handoff on main, the executor buys nothing. Its 15:35 Amsterdam flatten happens on the operator's server, whatever this session does.

The first session of the year falls between the December year-ends and the January trading updates, so a thin calendar is expected.

*This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.*
