# Stage EU — Europe, prints landing 2026-12-03

Sealed 2026-12-02 at about 14:40 UTC, while the European markets were still trading, so the sealed spots are intraday prices, not closes. Ranking key: `impact_sum` (from `edge-scores.json`). Conviction floor: 2.8.

**Answer first.**
- Seven names can be ranked. **None clears the conviction floor.** FRAS is a phantom: the issuer's own RNS dates its interims to 10 December.
- The four-model panel selects three names, all 4 of 4: **LPP long, CLAS_B long and DUKE short**.
- Four names reach the IBKR rule (panel_pct ≥ 70 with all four judges): LPP, CLAS_B, DUKE and DBG.
- **Two of those four, LPP and DBG, report AFTER the close on 3 Dec, not before the open as sealed.** Each hunter's sourced `session_check` says amc, so their event window is close 12-03 → close 12-04.
- A position the executor buys today and sells at 15:35 Amsterdam on 12-03 is therefore out **before** those two releases. It would carry no earnings event. The handoff rule has no session check, so this is flagged, not fixed.
- One day is not a result.

| # | ticker | market | session (hunter) | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up | already public before the print | likely new in the release |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | LPP LPP | pl | **amc** (sealed bmo?) | **+2.60** (p96) | no | +1.35 | 7.5 | 59 | Q3 estimates (RB 21/2026, 5 Nov): revenue +20% cc, GM ≥59%, EBIT ~+30% | FY26 guide update likely; Black Friday / Q4-to-date trading |
| 2 | CLAS_B Clas Ohlson | se | bmo | **+1.10** (p77) | no | +0.70 | 7.0 | 55 | Q2 net sales (monthly releases), +17% | gross margin and EBIT; November sales |
| 3 | BCG Baltic Classifieds | uk | bmo | **+0.30** (p32) | no | −0.39 | 6.5 | 47 | FY27 guide ~10% (July); company consensus (16 Nov) | H1 numbers, margin, guide reiteration |
| 4 | AJB AJ Bell | uk | bmo | **+0.20** (p23) | no | +0.15 | 7.5 | 51 | FY26 AUA, flows, customers (TU 22 Oct) | P&L; first FY27 margin guide; buyback |
| 5 | FUTR Future | uk | bmo | **+0.10** (p14) | no | −0.18 | 9.0 | 49 | FY26 in line (pre-close 30 Sep) | first FY27 guide; B2B sale update |
| 6 | DUKE Duke Capital | uk | bmo | **−0.60** (p55) | no | −0.52 | 6.5 | 46 | H1 cash revenue £14.0m, dividend (21 Oct) | NAV after Intec; Q3 guide; refinancing |
| 7 | DBG Derichebourg | fr | **amc** (sealed bmo?) | **−1.00** (p74) | no | +0.36 | 9.0 | 52 | 9M EBITDA €278m, FY "a minima partie haute" €350–370m (7 Sep) | first FY27 guide incl. Scholz; net debt |

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran on their pinned `panel-judge-intl-*` agents, with no fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | LPP | **yes** | 93 | long | 2 | 92L* | 92L* | 96L* | 92L* | 4 | +1.34 | +2.60 |
| 2 | CLAS_B | **yes** | 89 | long | 4 | 84L* | 91L* | 95L* | 86L* | 4 | +1.10 | +1.10 |
| 3 | DUKE | **yes** | 88 | short | 4 | 89S* | 82S* | 92S* | 86S* | 4 | −1.08 | −0.60 |
| 4 | DBG | | 77 | short | 2 | 76S | 76S | 76S | 80S* | 1 | −0.76 | −1.00 |
| 5 | FUTR | | 39 | long | 50 | 72L | 50L | 46S | 80L | 0 | +0.56 | +0.10 |
| 6 | BCG | | 50 | short | 21 | 63S | 56S | 14S | 66S | 0 | −0.55 | +0.30 |
| 7 | AJB | | 54 | long | 9 | 59L | 50L | 41L | 66L | 0 | +0.49 | +0.20 |

`*` marks a judge's own top 20%: opus5 from |0.98|, opus55 from |0.70|, sonnet55 from |0.64| and fable51 from |0.90|, each over 200 live sizes.

**LPP (selected, long, amc).** The judges cite four things:
- The standing FY26 gross-margin guide of 56.5–57.0% implies a Q4 margin about 2.8pp below Q4 2025, once H1 at 58.0% and Q3 at ≥59% are in. That makes a raise likely ([H1 report](https://www.lpp.com/wp-content/uploads/2026/09/GK_LPP-Skonsolidowany-raport-polroczny-za-1H26-sig-sig-sig-sig-sig.pdf)).
- Management has raised that guide repeatedly this year.
- The Q2 final beat its own estimate (EBIT +57% against "over 40%").
- Full reports carrying a guide update moved +7.95%, +15.3% and +12.7% the next day.

The case against: 13 analysts can do the same arithmetic, and the stock is at a record high after +29% over 60 days. There is no short register for Poland and no Q3 consensus was reachable, so the bar is the company's own estimate.

**CLAS_B (selected, long).** The judges cite two things:
- Consensus has the Q2 gross margin up only 0.9pp, while the NOK/SEK tailwind is larger than in Q1, when the margin rose 1.8pp and beat consensus by 1.1pp ([Q1 report](https://view.news.eu.nasdaq.com/view?id=b37e106a1ec0abae18e0dd6fdc3c7f64f&lang=en&src=listed); consensus from the Modular Finance survey of 7 analysts).
- November faces a soft comparison (+6% organic last year), and Cyber Monday falls inside the month this year.

The case against: Handelsbanken cut to hold on 11 Nov after a ~30% rise, the stock is +25% over 60 days, and the company flagged larger NOK hedge losses in Q2.

**DUKE (selected, short).** The judges cite three things:
- Companies House filings show Duke has taken control of Tristone Healthcare: a PSC change on 30 Sep, new articles and an allotment on 16 Oct, and the founding officer out on 30 Nov. The company has never named it, so a second partner writedown may land in these interims, beside Intec's £10.9m FY25 loss.
- The pre-warned lower UK revenue in H2 ([RNS 21 Oct](https://www.investegate.co.uk/announcement/rns/duke-royalty-limited--duke/response-re-share-price-operational-update/9832836)) points to a Q3 guide below £7.0m.
- The fully drawn £100m Fairfax facility bullets in January 2028.

The case against: the CEO and CIO bought shares at 18.3p on 2 Nov, two exits are in late-stage sale processes, and the Tristone reading is an inference that may be one of the reorganisations already disclosed. The stock rose 13% on 1 Dec with no news found. Only two analysts cover it.

**Where the panel and the hunter disagree.**
- **BCG:** the hunter is +0.30, but all four judges lean short. Sonnet 5.5 barely does (14S); the others put it at 56–66S. They weight the four straight sold results days and Autotrader's in-line-and-sold H1.
- **DBG:** the hunter's −1.00 is the day's bottom, and the panel agrees on the side (77S). The hunter's own `impact_scaled` is +0.36, the opposite sign.
- **FUTR:** the widest spread of the day (sd 50); Sonnet 5.5 is mildly short, the others long.

**What these numbers are not.**
- `panel_score` ranks; it does not forecast.
- There is no `expected_edge_pct` off the US, and `p_up` is recorded and decides nothing.
- The member scales are read against each judge's last 200 live sizes, which are mostly not European.
- In the four-model re-judge the judges ranked Europe better than the live hunt, yet **the EU panel has no measured edge** (2026-10-21: ρ +0.22, p 0.19 on 45 names).

## Top and bottom name

- **Top, LPP +2.60.** The largest finding, +2.0, is the Q4-margin arithmetic above: the H1 report's own guide makes a full-year raise likely at the 3 Dec report. The Polish ESPI annex RB 21/2026 carried the full estimate ("marża brutto na poziomie nie niższym niż 59%", gross margin no lower than 59%).
- **Bottom, DBG −1.00.** The largest finding, −1.0, is that the first FY2026/27 guide, including a full year of Scholz, lands into weakening scrap markets. German scrap prices were cut by €10/t in early November on energy costs ([gmk.center](https://gmk.center/en/news/scrap-prices-in-germany-fell-by-e10-t-in-early-november-due-to-rising-energy-costs-bvse/)), and EU steel output was −5% in September. This is macro evidence, with no FY27 consensus behind it. The 9M numbers and the "a minima dans la partie haute de la fourchette 350 à 370 M€" guide (at minimum the upper part of the €350–370m range) were in the AMF filing of 7 Sep. Only the French source carried them.

## Not ranked

| ticker | market | why |
| --- | --- | --- |
| FRAS | uk | No event in the window. Frasers' RNS of 10 Nov ([closed-period purchases](https://www.investegate.co.uk/announcement/rns/frasers-group--fras/purchases-of-shares-during-closed-period/9866483)) says interims are "currently expected to be announced on 10 December 2026". The vendor's date looks like last year's 4 Dec carried forward. |

## What every note must say

- **Selection:** "all 8 eligible names (at or under the cap)". No random draw was needed. By market: uk 5, fr 1, se 1, pl 1. 12 rows were scheduled and 4 were dropped.
- **Market concentration:** the UK at 0.625, across 4 markets. Of the ranked seven, four are UK.
- **Calendar sources:**
  - The UK RNS calendar was read. It confirmed FUTR, AJB, BCG and FVA, and added PMI and DUKE; FRAS came from the vendor and was a phantom.
  - Yahoo was read on all ten markets. The EQS (DE), Inderes, Nasdaq Nordic and Euronext Oslo calendars were read.
  - **bankier (PL) answered HTTP 403.**
- **`session_unresolved`:** DBG, LPP, DUKE, FRAS and FUTR carried it in the baselines.
  - The hunters settled DUKE and FUTR as bmo (07:00 RNS history).
  - They settled **DBG and LPP as amc**, from the issuer calendar and past filing timestamps. The resolver reads `session_check` and will score those two on close 12-03 → close 12-04.
- **No option anchor:** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ +0.073, p 0.45 over 104 events on the sealed corpus).
- **Short registers:**
  - Resolved: uk (as of 2026-12-01), fr (11-30) and se (12-02). Poland has none (LPP `register_unreadable`).
  - **`anchor_covered: true` on 4 of 8** (AJB, BCG, FRAS, FUTR), and on **3 of the 7 ranked**.
  - DUKE, CLAS_B and DBG were read and are not named, which is a truncated zero, not an anchor.
- **Spain and Poland:** 1 name, LPP. It has no positioning anchor, and it can never be confirmed or killed afterwards. Germany: 0 names.
- **`lean_vs_free_control_rho`:** the last resolved European run (2026-10-16) reports only se 0.60.
- **Lean weights:** priors borrowed from the US runs, measured nowhere in Europe.
- **`history.basis` estimated (a scale, not a record of dates):** CLAS_B, DBG and LPP. Two hunters found the estimated history understates their real report days:
  - DBG's real days moved +10.9, −8.6, +16.4 and +6.4, against a sealed 4.0% median.
  - CLAS_B's moved +6.8, −4.9, +8.8, −15.8 and +13.6.

  UK histories are `observed_rns`.
- **Floor:** no name is above 2.8. Over the whole US sample the sign was a coin flip below the floor.
- **Pre-released periods:**
  - LPP (Q3 estimates), CLAS_B (Q2 sales), AJB (FY KPIs), FUTR (FY26 in line), DUKE (H1 cash revenue) and DBG (9M and the FY range) had already pre-released the period (`already_public`).
  - BCG had not.
  - First FY27 guides are due from AJB, FUTR and DBG.
- **`language_note` highlights (not evidence):**
  - DBG: the 7 Sep AMF filing's numbers came only from French sources.
  - LPP: the RB 21/2026 detail came only from Polish sources.
  - CLAS_B: the Q2 consensus and the report-day history came only from Swedish sources.
  - DUKE: Companies House and an ADVFN board post carried the Intec and Tristone trail.
  - The other UK hunters found the domestic sources added nothing.
- **Unexplained run-ins:**
  - FUTR +8.4% on 12-02 and DUKE +13% on 12-01, with no filing found.
  - DBG +6.6% on 12-01 and +11% over five sessions.
- **Execution:**
  - Every name handed over is below the conviction floor; the book rests on the panel alone, which has no measured European edge.
  - LPP and DBG are amc names in an executor whose exit falls before their release.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
