# Stage EU — Europe, prints landing 2026-12-02

Sealed 2026-12-01 at about 14:45 UTC, while the European markets were still trading. The sealed spots are intraday prices, not closes. Ranking key: `impact_sum` (from `edge-scores.json`), conviction floor 2.8.

**Answer first.** Seven names can be ranked and **none clears the conviction floor**. Eight of the fifteen calendar rows had no print in the window. The four-model panel selects one name, **DSCV long** (3 of 4 judges). Four names reach the IBKR rule of panel_pct ≥ 70 with all four judges: DSCV long, BOWL short, ZIG long and NDA long. They were handed to the executor at 15:04 UTC (`ibkr-handoff.json`). One day is not a result.

| # | ticker | market | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up | already public before the print | likely new in the release |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NDA Aurubis | de | bmo | **+1.10** | no | +0.38 | 3.8 | 55 | FY25/26 EBT and the FY26/27 guide (ad-hoc 24 Nov, −15% that day) | dividend, Q4 cash flow, Richmond detail |
| 2 | DSCV discoverIE | uk | bmo | **+0.90** | no | +0.50 | 5.0 | 55 | H1 sales and orders (TU 14 Oct, "ahead") | H1 profit and margin, Q3 trading, guide |
| 3 | ZIG ZIGUP | uk | bmo | **+0.80** | no | +0.70 | 7.0 | 55 | FY guide at the top of the range (AGM 29 Sep) | H1 numbers (not pre-released), guide |
| 4 | SOLI Solid State | uk | bmo | **+0.40** | no | +0.08 | 4.0 | 51 | H1 revenue and PBT floors (TU 16 Nov) | FY guide, net-debt figure |
| 5 | WAVE Wavestone | fr | amc | **−0.20** | no | +0.00 | 4.5 | 50 | H1 revenue and a margin of about 9.1% (29 Oct) | guide range narrowed or not, cash |
| 6 | ITX Inditex | es | bmo? | **−0.40** | no | −0.33 | 5.5 | 47 | nothing pre-released | Q3 numbers and start of Q4 trading |
| 7 | BOWL Hollywood Bowl | uk | bmo | **−1.00** | no | −0.40 | 5.0 | 46 | FY26 revenue and PBT "in line" (TU 7 Oct) | FY27 outlook, capital return |

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran on their pinned `panel-judge-intl-*` agents and none needed a fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | DSCV | **yes** | 85 | long | 8 | 95L* | 87L* | 72L | 86L* | 3 | +1.05 | +0.90 |
| 2 | BOWL | | 80 | short | 14 | 96S* | 65S | 92S* | 69S | 2 | −0.86 | −1.00 |
| 3 | ZIG | | 77 | long | 11 | 90L* | 84L* | 64L | 69L | 2 | +0.85 | +0.80 |
| 4 | NDA | | 74 | long | 14 | 95L* | 60L | 79L | 64L | 1 | +0.68 | +1.10 |
| 5 | SOLI | | 16 | short | 59 | 64S | 36L | 50L | 84S* | 1 | −0.14 | +0.40 |
| 6 | ITX | | 56 | short | 7 | 60S | 47S | 64S | 52S | 0 | −0.48 | −0.40 |
| 7 | WAVE | | 52 | short | 4 | 47S | 56S | 58S | 50S | 0 | −0.46 | −0.20 |

`*` marks a judge's own top 20%.

**DSCV (selected, long).** The judges cite:
- H1 profit and margin were not pre-released.
- Organic orders were up 22% (book-to-bill 1.12), and the company has said earnings are "ahead of the Board's expectations" twice in a row ([RNS 14 Oct](https://www.investegate.co.uk/announcement/rns/discoverie-group--dscv/first-half-trading-update/9821280)).
- The stock is about 10% below its post-update close with no negative RNS.
- Prior interim days moved +16.4% and +16.0% after a pre-release.

The strongest case against: the stock sold its October upgrade (−1.7%, then −5.8%). The mix and capacity investment (Bangalore) weigh on the H1 margin. And the H1 bar rests on the company's "ahead" statement plus one Edison estimate.

**Where the panel and the hunter disagree.**
- **SOLI:** the hunter is +0.40, the panel short at 16 with the widest spread of the day (sd 59). Fable and Opus 5 weight the working-capital warning and BGF's exit; Opus 5.5 and Sonnet lean long.
- **NDA:** the hunter's top name, but only one judge puts it in its own top 20%.

**What these numbers are not.**
- `panel_score` ranks; it does not forecast.
- There is no `expected_edge_pct` off the US.
- `p_up` is recorded and decides nothing.
- The member scales are still largely the frozen E-P seed until Europe has about 200 panel names of its own.
- In the four-model re-judge the judges ranked Europe better than the live hunt, yet **the EU panel has no measured edge** (2026-10-21: ρ +0.22, p 0.19 on 45 names).

## Top and bottom name

- **Top, NDA +1.10:** five small positives once the profit and guide were already public. The two largest, +0.3 each:
  - The new payout policy (up to 30%) gives about €2.66 a share against a pre-cut consensus DPS of €2.34 ([Aurubis consensus page](https://www.aurubis.com/en/investor-relations/aurubis-aktie/consensus)).
  - Q4 needs only about €+28m to meet the break-even FCF guide.

  The German filing carried Rossmann's build to 17.96% of voting rights (22.88% with instruments, including 900k calls to 18.12.2026): "Stimmrechtsmitteilung", [EQS](https://www.eqs-news.com/news/voting-rights/rossmann-beteiligungs-gmbh-burgwedel-deutschland/67fb1d2d-5bef-41b0-9f52-1c388a6936c0_de).
- **Bottom, BOWL −1.00:** the largest finding (−0.6) is that the £5m H2 buyback stopped after the 28 July transaction report. Net cash fell from £26.0m to £13.5m, which makes a new buyback (the line behind May's +15%) less likely ([buyback RNS](https://www.investegate.co.uk/announcement/rns/hollywood-bowl-group--bowl/share-buyback-programme-/9645699)). The hunter found this only by reading the RNS list directly.

## Not ranked: eight phantoms, each established by a document

| ticker | market | why |
| --- | --- | --- |
| VCT | uk | Results came out 01 Dec 07:00, one session before the window (RNS calendar row; the issuer's notice dated it 1 Dec) |
| 1INN | de | The issuer's Finanzkalender puts the Q3 trading update on 03 Dec |
| 1SMA | de | On Scale, which only requires half-yearly reporting; nothing on the Finanzkalender for 2 Dec |
| BOHUS | no | Calendar: Q3 on 29.10, Q4 on 18.02.2027 |
| DVD | no | Calendar: Q4 on 11.02.2027; a cash shell, up 15.6% on 01 Dec with no disclosure |
| ABE | pl | Fiscal year runs Oct–Sep; the annual report is due 2027-01-07 |
| CRQ | pl | Q3 report published 30 Nov at 19:02 Warsaw, before the window |
| SCW | pl | Q3 report published 30 Nov; results pre-released 24 Nov |

Eight of fifteen vendor/RNS rows were phantoms for this window, three of them one session off. The RNS-sourced VCT row was among them: the issuer's own notice dated the release to 1 Dec. A phantom rate this high is a calendar problem worth reading before trusting tomorrow's universe.

## What every note must say

- **Selection:** "all 15 eligible names (at or under the cap)". No random draw was needed. By market: uk 5, de 3, pl 3, no 2, fr 1, es 1. 39 rows were scheduled.
- **Market concentration:** the largest market is the UK at 0.333, across 6 markets. Of the ranked seven, four are UK.
- **Calendar sources:**
  - The UK RNS calendar was read. It confirmed four vendor rows and added AXS and VCT; AXS did not clear the floor.
  - The EQS events calendar was read for DE.
  - Inderes, Nasdaq Nordic and Euronext Oslo were read and added nothing for the date.
  - **The Yahoo calendar was `unavailable` on every market**, and **bankier (PL) answered HTTP 403**.
- **`session_unresolved`:** ITX, VCT, 1INN, 1SMA, BOHUS, DVD, ABE, CRQ and SCW carried it. Of the ranked names only ITX did: its 09:00 CET presentation and last year's open gap make bmo likely, but no timestamp was read (CNMV 403). Getting the session wrong roughly halves the move.
- **No option anchor:** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ +0.073, p 0.45 over 104 events on the sealed corpus).
- **Short registers:**
  - Resolved: uk (as of 2026-11-30), de (11-30), fr (11-27), no (11-30). Spain and Poland have none.
  - **`anchor_covered: true` on 6 of 15** (BOWL, DSCV, ZIG, VCT, NDA, DVD); **4 of the 7 ranked** (BOWL, DSCV, ZIG, NDA).
  - SOLI and WAVE were read and are not named, which is a truncated zero, not an anchor.
- **Spain and Poland:** 4 names (ITX, ABE, CRQ, SCW) have no positioning anchor and can never be confirmed or killed afterwards. ITX is the only one of them ranked.
- **Germany:** 3 names cannot reach `event_occurred: false`.
- **`lean_vs_free_control_rho`:** the last resolved European run (2026-10-16) reports only se 0.60. Nothing is available for today's markets.
- **Lean weights:** priors borrowed from the US runs, measured nowhere in Europe.
- **`history.basis` estimated (a scale, not a record of dates):** NDA, ITX, WAVE, 1INN, 1SMA, ABE, CRQ, SCW. ITX's hunter measured the estimated dates as wrong: a 1.71% median against about 3.6% on the real Q3 dates. UK (`observed_rns`) and Norwegian (`observed_newsweb`) histories are observed.
- **Floor:** none above 2.8. Over the whole US sample the sign was a coin flip below the floor.
- **Pre-released periods:** NDA, DSCV, SOLI, WAVE and BOWL had already pre-released the period (`already_public`). ZIG and ITX had not. The live guidance question per name is in the table above.
- **`language_note` highlights (not evidence):**
  - NDA: the Rossmann filing and the realised 27% payout came only from German sources.
  - ITX: the Q3 bar (sales about €10.6bn, start of Q4 about 7% in constant currency) came only from Spanish previews (Bolsamanía, El Correo Gallego).
  - SOLI: BGF's 3.43% sell-down and Raymond James' build to 11.04% were visible only in the RNS stream.
  - The Polish phantoms were settled entirely by Polish sources.
- **Execution:** the four names handed over are all below the conviction floor. The book rests on the panel alone, which has no measured European edge.

## Run notes

- Hunters ran concurrently (8 at once, the session's cap), not in waves of 5, to get the handoff out before the closes.
- This session briefly wrote today's universe and baselines into `2026-12-01/europe` (yesterday's run). They were moved before anything was committed, and yesterday's `universe.json` and `baselines/VCT.json` were restored from git.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
