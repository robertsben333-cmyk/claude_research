# Stage EU — Europe ranking for 2026-12-31

**No name can be ranked: all 7 hunted rows turned out to be phantoms.** Every hunter found that
2026-12-31 is the issuer's fiscal period end or year-end, not a release date. None found a
results notice or trading-update date for that day. `edge-scores.json` (ranking key
`impact_sum`) holds 0 rankable names, 0 clear the conviction floor of 2.8, and the panel had
0 packs, so no judge ran. The IBKR handoff carries no names.

Sealed 2026-12-30 ~14:45 UTC, for event date **2026-12-31**, the next session on which the
European markets are open. The sealed spots are **intraday prices, not closes**, because the
run fires while the markets are trading.

## Not ranked, and why

| ticker | market | hunter's finding | abs_move | p_up | source |
| --- | --- | --- | --- | --- | --- |
| SMWH | uk | no release; next is the revenue trading update on 2027-01-26 | 1.9 | 50 | https://www.investegate.co.uk/announcement/rns/wh-smith--smwh/preliminary-results-announcement/9871364 |
| ENOG | uk | 2026-12-31 is the vendor's period-end field; FY results 2027-03-25; January trading statement due on past cadence | 1.5 | 50 | https://www.investegate.co.uk/company/ENOG |
| FRAS | uk | half-year report already out 2026-12-10; no notice for 31 Dec | 1.2 | 50 | https://www.investegate.co.uk/announcement/rns/frasers-group--fras/half-year-report/9917802 |
| MCG | uk | interims out 2026-11-25; live 46p cash scheme (approved 17 Dec). The one finding, the hybrid-bond election deadline on 31 Dec, is sized 0.0 | 0.5 | 50 | https://www.investegate.co.uk/announcement/rns/mobico-group--mcg/hybrid-election-deadline-extension/9935059 |
| SBRE | uk | 31 Dec is the year-end; FY results expected March 2027 | 1.5 | 50 | https://www.investegate.co.uk/company/SBRE |
| 1947 | uk | first accounts made up to 2026-12-31, due 2027-06-30 | 3.0 | 50 | https://find-and-update.company-information.service.gov.uk/company/17070975 |
| KREATE | fi | FY2026 release on 2027-02-05 per the issuer's calendar | 2.8 | 50 | https://view.news.eu.nasdaq.com/view?id=bfe0b315090f333a7c0a9151787a61214&lang=en&src=listed |

Each `abs_move_pct` is the scale of an ordinary session, not an event move. Every hunter
reports `already_public` and `new_in_release` as nothing in the window. Every `language_note`
reads "nothing the English sources did not already carry". In every case `pre_lessons`
equals the final output.

**Why this matters upstream:** six of the seven names came from the RNS calendar (`rns`) and
one from Nasdaq Nordic's financial calendar (`nasdaq_fincal`). All seven landed on a year-end
date, which points to a calendar source reading period-end dates as event dates around
31 December. That is worth checking before the next quarter-end.

**Possible calendar error:** the KREATE hunter found, from search snippets only, that Nasdaq
Helsinki is closed on 2026-12-31. `eu_market.exchange_holidays('fi')` lists Finland as open
that day. The holiday entries are entered by hand, so the operator should check this one. The
same question applies to Poland, also listed open.

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) normally re-size the hunters'
evidence; the panel ranks beside `impact_sum` and replaces nothing. **Today it did not run:
`market_panel.py packs` reported 0 packs**, because no name was rankable.

## What the note must say every time

- **Selection:** `all 7 eligible names (at or under the cap)`, seed `eu-2026-12-31`. 24 were
  scheduled and 7 were eligible. `by_market` was uk 6 and fi 1; every other market had 0.
  DE, SE, DK, NO, IT and ES were `market_closed` for the exchange holiday. No random draw was
  needed, because 7 is under the cap of 20.
- **Market concentration:** UK 6 of 7 (0.857), with 2 markets represented. This was a UK day.
- **Calendar sources:** RNS was read and dated 27 notices for the target day. Yahoo firm dates
  were `unavailable` in all ten markets ("Yahoo quote endpoint failed on every batch").
  bankier (pl) returned HTTP 403. Inderes and nasdaq_fincal (fi) were read, and nasdaq_fincal
  added KREATE.
- **`session_unresolved`:** all 7, on the bmo default.
- **Options:** null in all ten markets. Europe runs in the anchor-less regime.
- **Short registers:** the FCA (uk) and FIN-FSA (fi) registers resolved. **`anchor_covered: true`
  for 5 of 7**: ENOG, FRAS, MCG, SBRE and SMWH. 1947 and KREATE are truncated zeros below the
  0.5% threshold.
- **Spain and Poland:** 0 names. **Germany:** 0 names.
- **`lean_vs_free_control_rho`:** the latest resolved run on file is 2026-10-16, which reports
  only se at 0.6.
- **Lean weights:** they are priors borrowed from the US runs and have been measured nowhere
  in Europe.
- **History basis:** KREATE is `estimated_from_cadence`, which is a scale and not a record of
  dates. The six UK names are `observed_rns`.
- **Conviction floor:** no name is above it. Over the whole US sample, the sign below the
  floor was a coin flip.
- **One day is not a result**, and an empty day least of all.

This is research, not financial advice. Earnings reactions are highly uncertain and can be
driven by market positioning, guidance, macro conditions, and management commentary rather
than reported results alone.
