# Stage EU — Europe ranking for 2026-12-09 (Wed)

Sealed Tue 2026-12-08 ~14:40 UTC while the European markets were open, so every spot is an
**intraday price, not a close**. Window for every bmo name: close(2026-12-08) → close(2026-12-09).
**MEDCL is amc** (issuer notice: results "following the closing of the Paris stock exchange"),
window close(2026-12-09) → close(2026-12-10). Ranked on `impact_sum` (the `ranking_key` in `edge-scores.json`).

## Ranking

| # | ticker | market | company | session | impact_sum | above 2.8 floor | impact_scaled | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CHRT | uk | Cohort | bmo | **+0.30** (p32) | no | +0.10 | 5.0 | 51 |
| 2 | VAC | fr | Pierre et Vacances | bmo | **+0.20** (p23) | no | +0.08 | 0.8 | 55 |
| 3 | MEDCL | fr | MedinCell | **amc** | **+0.10** (p14) | no | +0.28 | 7.0 | 52 |
| 4 | CREI | uk | Custodian Property Income REIT | bmo | **+0.00** (p4) | no | +0.00 | 2.5 | 50 |
| 5 | TUI1 | de | TUI AG | bmo | **−0.10** (p14) | no | −0.14 | 7.0 | 49 |
| 6 | BKG | uk | Berkeley Group | bmo | **−0.20** (p23) | no | +0.00 | 4.0 | 50 |
| 7 | IHP | uk | IntegraFin | bmo | **−0.20** (p23) | no | −0.10 | 5.0 | 49 |
| 8 | PCO | pl | Pepco Group | bmo | **−0.50** (p48) | no | −0.56 | 7.0 | 46 |

**No name clears the 2.8 conviction floor.** Over the whole US sample the sign below the floor was a coin flip. This is a day of near-non-results: four of eight names pre-released the period.

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence; the panel ranks beside `impact_sum` and replaces nothing. All four ran on their pinned `-intl-` definitions, 8/8 ids each, no retry, no fallback.

| rank | ticker | selected (3 of 4) | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | PCO | | 81 | short | 7 | 90S* | 74S | 73S | 85S* | 2 | −0.89 | −0.50 |
| 2 | MEDCL | | 61 | long | 19 | 46L | 79L | 38L | 80L* | 2 | +0.65 | +0.10 |
| 3 | TUI1 | | 42 | long | 25 | 53L | 61L | 0 | 56L | 0 | +0.52 | −0.10 |
| 4 | CHRT | | 58 | long | 14 | 79L | 59L | 43L | 50L | 0 | +0.51 | +0.30 |
| 5 | BKG | | 12 | long | 39 | 40L | 25L | 54S | 36L | 0 | +0.28 | −0.20 |
| 6 | VAC | | 8 | long | 1 | 10L | 7L | 6L | 8L | 0 | +0.07 | +0.20 |
| 7 | IHP | | 2 | long | 23 | 22S | 17L | 31L | 19S | 0 | −0.01 | −0.20 |
| 8 | CREI | | 2 | short | 4 | 0 | 9S | 0 | 0 | 0 | +0.00 | +0.00 |

Own top 20% starts at: opus5 |1.10|, opus55 |0.70|, sonnet55 |0.70|, fable51 |0.96| (200 live sizes each).

**No name is selected under the market panels' 3-of-4 rule.** PCO comes closest (2 of 4 in their own top 20%, all four short, panel_pct 81).

**PCO (panel_pct 81, short, all four judges short).** FY26 was fully pre-released on 29 Sep (revenue >€4.5bn, EBITDA growth mid-teens, unlevered FCF >€350m), so the print turns on the **first FY27 guide** against a company-compiled consensus of FY27 EBITDA €1,068m (+9.4%) ([pepcogroup.eu](https://www.pepcogroup.eu/investors/analysts-coverage/)). Pepco opened last December with a conservative "at least" guide and fell 4.69% that day, and it goes into this one up ~30% over 60 days. **Strongest case against:** LPP's November LFL +4.6% in the same CEE markets, the CEO's "very good momentum" comment, and a capital-return framework (all levered FCF returned from FY27) that may be quantified. Poland has **no short register**, so the lean is the run-up.

**Where panel and hunter disagree most:** TUI1, where the hunter's −0.10 sits against a panel long (three of four judges long on lower fuel and German summer-27 bookings, Sonnet at zero); BKG, hunter −0.20 against a mild panel long (three long, Sonnet short) on a possible quantified capital return at 0.73× NAV. No floor-clearer exists, so there is no skipped one.

What the numbers are not: `panel_score` ranks and does not forecast. There is no `expected_edge_pct` off the US. Certainty (`p_up`) is recorded and decides nothing. In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established (2026-10-21: ρ +0.22, p 0.19 on 45 names).

## Top and bottom name

- **Top, CHRT (+0.30):** the only name whose half is not pre-released. Results date set by the issuer's own 16 Nov RNS; the H1 FY26 comparison is soft (adj. operating profit £9.7m, 7.5% margin), set against a working-capital / net-debt line that cost 6.3% on the same release last year (−0.4). Bar: six-analyst consensus on Cohort's own site (FY27 adj. EPS 66.9p).
- **Bottom, PCO (−0.50):** see the panel paragraph; the driver is the first-FY27-guide finding (−1.2), source [pepcogroup.eu analyst coverage](https://www.pepcogroup.eu/investors/analysts-coverage/) and the issuer's Polish ESPI pre-close ([strefainwestorow.pl](https://strefainwestorow.pl/wiadomosci/20260929/pepco-group-wstepne-wyniki-za-rok-obrotowy-2026)): "Wstępne wyniki ... środa, 9 grudnia 2026 r." ("Preliminary results ... Wednesday, 9 December 2026").

## Not ranked

None: 8 of 8 hunted names are rankable.

## Every-run facts

- **Selection:** "all 8 eligible names (at or under the cap)". No random draw (13 scheduled, 8 eligible above $100k, 8 hunted). By market: **uk 4, fr 2, de 1, pl 1**, every other market 0. **Market concentration: uk 50%**, four markets represented.
- **Calendar sources:** RNS notices read for uk (6 dated for the target, confirming CHRT, BKG, IHP and PROC; added SYS1). EQS events read for de (1, TUI1). Inderes read (1 Danish row, AGAT). **Yahoo's calendar was unavailable on every market. bankier (pl) returned HTTP 403.**
- **`session_unresolved` in the baselines:** BKG, CHRT, CREI, VAC. The hunters settled all four as bmo: BKG and CHRT from every earlier 07:00 London results RNS, CREI from precedent only (no notice for this date was found, so its date rests on the vendor and on a 22-day cadence), and VAC from the issuer's agenda and webcast (release either after the 12-08 close or before the 12-09 open, both inside the window).
- **Options:** null in all ten markets. Europe runs in the **anchor-less regime** (FINDINGS §33: ρ +0.073, p 0.45 over 104 events).
- **Short registers:** FCA (as of 2026-12-07), Bundesanzeiger (2026-12-07) and AMF (2026-12-04) read; Poland has none. **`anchor_covered: true` on 5 of 8:** BKG 4.61% (−0.02pp), CHRT 1.37% (−0.10pp), IHP, TUI1 8.46% (flat, 8 sellers), MEDCL 0.61% (one seller, flat). CREI and VAC are truncated zeros (below 0.5%), not measurements.
- **Spain/Poland:** 1 name (PCO), with no positioning anchor and no way to be confirmed after the fact. **Germany:** 1 name (TUI1), which cannot reach `event_occurred: false` either.
- **`lean_vs_free_control_rho`:** the last resolved European run on disk is 2026-10-16 (se 0.60). None for uk/de/fr/pl since.
- **The lean's weights** are priors borrowed from the US runs, measured nowhere in Europe.
- **`history.basis`:** **estimated (cadence) for MEDCL, PCO, TUI1 and VAC**: a scale, not a record of dates. The four UK names are `observed_rns`. CREI's hunter notes the sealed history dates (2024-12-13, 2025-12-10) are not its interim dates (2024-12-05, 2025-12-05).
- **Already public / new in release:** CREI (whole H1 in the 17 Nov Q2 update), BKG (half and FY27 profit target cut on 2 Dec, −10.1% that day; FY28 guide deferred to June 2027), IHP (FY26 revenue in the 13 Oct Q4 update), TUI1 (FY26 EBIT narrowed 22 Sep), PCO (FY26 in the 29 Sep pre-close), VAC (FY revenue and EBITDA 22 Oct; stock pinned by Mubadala's agreed €1.90 cash offer, 80.13% committed). CHRT has not pre-released the half; MEDCL's royalties are inferable from Teva's UZEDY sales. **Likely guidance change (`new_in_release`):** first FY27 guide at TUI1 and PCO; the profitability-timing outlook at MEDCL; possible withdrawal of the FY27–30 plan at BKG.
- **`language_note` (interesting):** TUI1: the DRV summer-2027 bookings +8% and TUI Suisse summer-27 prices +5–10% appeared only in German ("Deutlich positiver falle die vorläufige Bilanz für den Sommer 2027 aus …"). PCO: the FCF, leverage and capital-return lines, the CEO interview and LPP's November LFL appeared only in Polish. MEDCL: the AMF PDFs carried the exact sentence tying profitability timing to the dollar. VAC: the AMF filings carried the exact offer conditions. The UK names' domestic sources added nothing beyond RNS.
- **Data caveats:** TUI1's Jet2 figures are search snippets (ITV returned 503). Several PCO sources (pepcogroup.eu media page, Bankier articles, pb.pl) could not be fetched.
- **One day is not a result.**

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
