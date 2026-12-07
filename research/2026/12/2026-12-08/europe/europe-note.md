# Stage EU — Europe ranking for 2026-12-08 (Tue)

Sealed Mon 2026-12-07 ~14:45 UTC while the European markets were open, so every spot below is an
**intraday price, not a close**. Window for every bmo name: close(2026-12-07) → close(2026-12-08).
**FGA is amc** (see below): its true window is close(2026-12-08) → close(2026-12-09).
Ranked on `impact_sum` (the `ranking_key` in `edge-scores.json`).

## Ranking

| # | ticker | market | company | session | impact_sum | above 2.8 floor | impact_scaled | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CHG | uk | Chemring Group | bmo | **+0.80** (p65) | no | +0.20 | 5.0 | 52 |
| 2 | TKA | de | thyssenkrupp | bmo | **+0.30** (p32) | no | +0.90 | 9.0 | 55 |
| 3 | MOON | uk | Moonpig Group | bmo | **+0.10** (p14) | no | +0.30 | 5.0 | 53 |
| 4 | BTG | uk | BTG Consulting (ex-Begbies Traynor) | bmo | **+0.00** (p4) | no | +0.07 | 3.5 | 51 |
| 5 | RUSTA | se | Rusta AB | bmo | **+0.00** (p4) | no | +0.00 | 8.5 | 50 |
| 6 | VIC | uk | Victorian Plumbing | bmo | **−0.10** (p14) | no | −0.11 | 5.5 | 49 |
| 7 | FGA | fr | Figeac Aero | **amc** (sealed bmo?) | **−0.60** (p55) | no | −0.22 | 5.5 | 48 |
| 8 | KETL | uk | Strix Group | bmo | **−0.60** (p55) | no | −0.32 | 4.0 | 46 |
| 9 | SSPG | uk | SSP Group | bmo | **−1.20** (p80) | no | −0.85 | 8.5 | 45 |

**No name clears the 2.8 conviction floor.** Over the whole US sample the sign below the floor was a coin flip.

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four ran on their pinned `-intl-` definitions, 9/9 ids each, no retry, no fallback.

| rank | ticker | selected (3 of 4) | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SSPG | **yes** | 91 | short | 3 | 93S* | 92S* | 94S* | 86S* | 4 | −1.38 | −1.20 |
| 2 | FGA | **yes** | 78 | short | 13 | 86S* | 56S | 86S* | 86S* | 3 | −1.00 | −0.60 |
| 3 | CHG | | 68 | long | 14 | 78L | 64L | 82L* | 48L | 1 | +0.68 | +0.80 |
| 4 | KETL | | 65 | short | 11 | 81S* | 56S | 55S | 70S | 1 | −0.62 | −0.60 |
| 5 | RUSTA | | 42 | long | 8 | 55L | 44L | 32L | 39L | 0 | +0.36 | +0.00 |
| 6 | MOON | | 14 | short | 20 | 26S | 22S | 28S | 20L | 0 | −0.21 | +0.10 |
| 7 | VIC | | 15 | short | 27 | 49S | 11S | 24S | 24L | 0 | −0.16 | −0.10 |
| 8 | BTG | | 6 | short | 36 | 55S | 27S | 32L | 24L | 0 | −0.03 | +0.00 |
| 9 | TKA | | 3 | long | 31 | 49L | 11L | 12S | 36S | 0 | +0.00 | +0.30 |

Own top 20% starts at: opus5 |1.04|, opus55 |0.70|, sonnet55 |0.65|, fable51 |0.91| (200 live sizes each).

**SSPG (selected 4 of 4, short, panel_pct 91).** All of FY26 was published in the 9 Oct Q4 update, so the print turns on the **first FY27 guide** and Q1 current trading. The bar is SSP's own collated consensus of 3 Dec (11 brokers): FY27 EPS 16.2p, +16% growth. The judges' notes rest on WH Smith (same airport/rail estate) reporting flat LFL for its first 10 weeks on weaker North American passenger volumes (12 Nov), US TSA screenings down for a sixth straight month in October, a FY27 capex step-up on the cash-flow line, and the activist Parvus cutting from 15.0% to 9.0% in November. **Strongest case against:** Gulf traffic recovering and Avolta's October organic +4% across all regions give easy comparisons, and the Dec-2025 print on the same event type rose 11.3%. Short interest is only 1.81% (not crowded). Every judge put it in its own top 20%.

**FGA (selected 3 of 4, short, panel_pct 78). Its session is wrong in the baseline.** The issuer's 2026 financial calendar says all disclosures come after the Euronext Paris close, and last year's H1 results came at 17:44 Paris, so the release lands the evening of 12-08 and the scored bmo window (close 12-07 → close 12-08) **ends before the print**. `eu_resolve.py` measures both windows for an unresolved session; the amc window is the one that holds the reaction. Evidence: only H1 revenue (€230.9m, +8.9% organic) was pre-released on 18 Nov, so H1 EBITDA, free cash flow and net income are new; the company itself disclosed Q2 disruptions (Tunisian power cuts, French heatwaves at the Lot site, delivery shifts); and a non-cash charge on the ORNANE convertible is likely after the share rose over the half, the same pattern that produced a €−17.4m net loss and a −7.2% day last December. **Strongest case against:** EUR/USD at ~1.087 against the guide's 1.16 assumption is a real second-half tailwind with a small chance of a guidance raise; turnover is thin (~$176k a day). Opus 5.5 was the one member outside its own top 20%.

**Where panel and hunter disagree most:** TKA — the hunter's +0.30 (and its +0.90 scaled number, p86) sits on a 9% expected move, but the panel puts it last at panel_pct 3 with the judges split on side (two long, two short). MOON — the hunter's +0.10 against the panel's mild short (three of four short). No name is above the conviction floor, so there is no floor-clearer the panel skipped.

What the numbers are not: `panel_score` ranks and does not forecast. There is no `expected_edge_pct` off the US. Certainty (`p_up`) is recorded and decides nothing. The member scales are mostly E-P's live range, not ~200 European panel names. In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established (2026-10-21: ρ +0.22, p 0.19 on 45 names).

## Top and bottom name

- **Top, CHG (+0.80):** FY26 was pre-released on 12 Nov (UOP c.£79m vs £80.3m consensus, net debt £145m vs £174m; [post-close trading update](https://www.investegate.co.uk/announcement/rns/chemring-group--chg/post-close-trading-update/9871225)), so the results day carries the first detailed FY27 guide ("will provide more detail on the key drivers with the full year results", +0.6) and the board's first answer to Palliser's break-up letter (+0.4), against a 10.15% disclosed short still building (FCA register 2026-12-04). Results days have mostly been sold (FY24 −13.0% on the outlook).
- **Bottom, SSPG (−1.20):** see the panel paragraph above. The largest single finding (−1.2) is the soft peer and traffic read for Q1: WH Smith flat LFL and TSA down six months in a row.

## Not ranked

None — 9 of 9 hunted names are rankable.

## Every-run facts

- **Selection:** "all 9 eligible names (at or under the cap)". No random draw (17 scheduled, 9 eligible above $100k, 9 hunted). By market: **uk 6, de 1, fr 1, se 1**, every other market 0. **Market concentration: uk 67%**, four markets represented — this is mostly a London day.
- **Calendar sources:** RNS notices read for uk (11 dated for the target, confirming 10 vendor rows; none added). EQS events read for de (1 dated, TKA). Inderes read for se/dk (1 dated each). Nasdaq Nordic financial calendar and Euronext Oslo read with 0 dated. **Yahoo's calendar was unavailable on every market.** bankier (pl) returned HTTP 403.
- **`session_unresolved`:** FGA and MOON. MOON's hunter confirmed 07:00 London from the issuer's Notice of Results. **FGA's hunter found it is amc** (issuer calendar), so its sealed bmo window is wrong; the baseline is left sealed as written.
- **Options:** null in all ten markets. Europe runs in the **anchor-less regime** (FINDINGS §33: ρ +0.073, p 0.45 over 104 events).
- **Short registers:** FCA (as of 2026-12-04), Bundesanzeiger, AMF and Finansinspektionen all read. **`anchor_covered: true` on 3 of 9:** CHG 10.15% (building +0.20pp), MOON 6.56% (building +0.19pp), SSPG 1.81%. BTG, KETL, VIC, FGA, RUSTA and TKA are truncated zeros (below 0.5%), not measurements. **TKA's sealed 0.0 hides a real covering:** the repo's own register cache shows disclosed shorts going 1.59% (21 Oct) → 1.00% → 0.50% → below threshold from 1 Dec.
- **Spain/Poland:** 0 names. **Germany:** 1 name (TKA), which cannot reach `event_occurred: false`.
- **`lean_vs_free_control_rho`:** the last resolved European run on disk is 2026-10-16 (se 0.60). None for uk/de/fr since.
- **The lean's weights** are priors borrowed from the US runs, measured nowhere in Europe.
- **`history.basis`:** **estimated (cadence) for TKA, FGA and RUSTA** — a scale, not a record of dates. The six UK names are `observed_rns`. **TKA's estimate is visibly wrong**: it places last December's print on 2025-12-18 (+2.6%), while the real day was 2025-12-09 (−6.5% close, more than −12% intraday); the hunter measured a median of about 8.9% across real results days. RUSTA's real print days moved ±12–13%, against a cadence scale of 2.93%.
- **Already public / new in release:** BTG (H1 pre-released 19 Nov; only the cash flow, the dividend and the acquisition's effect on guidance are new), KETL (half and FY guide pre-released 23 Nov), CHG (FY26 pre-released; first FY27 guide new), SSPG (FY26 pre-released; first FY27 guide new), VIC (FY26 pre-released; first FY27 guide and MFI loss guide new), FGA (H1 revenue only pre-released). MOON, RUSTA and TKA have not pre-released the period. **Likely guidance change (`new_in_release`):** the first next-year guide is the open line at CHG, SSPG, VIC and TKA.
- **`language_note` (interesting):** for TKA, the German sources carried the real reaction to last December's print, nucera's guide miss and Q4 cost overrun, and the dividend-cut framing. For FGA, the French sources settled the session (issuer calendar), carried the severity of the Tunisian power cuts and TP ICAP's FX-tailwind remark. For RUSTA, Swedish sources carried Clas Ohlson's result against Modular consensus and the FI insider register. The UK names' domestic sources added nothing beyond RNS.
- **One day is not a result.**

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
