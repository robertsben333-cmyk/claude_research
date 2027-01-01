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

## Recheck on Fri 2027-01-01, ~14:32 UTC: still empty

- The Routine fired again on New Year's Day. European markets are closed today. `eu_universe.py --date 2027-01-04` was re-run into `universe-recheck-2027-01-01.json`. The original `universe.json` from 2026-12-31 was left unchanged.
- The result is 0 scheduled, 0 eligible and 0 hunted in every market. `market_closed` is null in all ten, so all ten are open on Monday 2027-01-04. The vendor calendars read 4,666 primary-listing rows, after filtering out 100 off-primary rows.
- **The Yahoo gap from the first run is closed.** Yahoo firm dates read in all ten markets this time: uk 192, se 245, de 176, fr 129, no 121, fi 83, it 71, dk 52, es 45 and pl 35 dated symbols. None of them fall on 2027-01-04.
- Inderes, the Nasdaq Nordic fincal (se/dk/fi) and Euronext Oslo all read, with 0 rows for the date.
- Three sources were **unavailable** this time:
  - EQS events (de) returned HTTP 404.
  - bankier (pl) returned HTTP 403.
  - Investegate's 2027-01-01 day page returned no rows. That is a UK bank holiday, so no rows is expected.
- KRPZ, which is suspended and below the turnover floor, does not reappear.
- No baselines, hunters or panel were run. `ibkr_trade.py handoff` refused again because there is no `edge-scores-panel.json`. No handoff was written, so the executor buys nothing for this session.
- Europe runs in the anchor-less regime (`options` null in all ten markets). That is moot on an empty day. One day is not a result, and an empty one is not a day at all.

*This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.*
