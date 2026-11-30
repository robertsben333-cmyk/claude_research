# Stage EU — Europe ranking for 2026-12-01 (sealed 2026-11-30 ~14:40 UTC)

**Answer first:** eight rankable names, all bmo, **none above the 2.8 conviction floor**. The panel selects **OTB, GNC and VCT** (long). The hunters' own key puts the same three in its top three (OTB +1.10, GNC +1.00, VCT +0.60). Three of the eleven calendar rows had no print on 1 Dec.

## Ranked on `impact_sum` (ranking_key in edge-scores.json)

| # | ticker | market | session | impact_sum | impact_scaled (v3, not the key) | abs_move | p_up | above floor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | OTB On The Beach | uk | bmo | +1.10 (p77) | +0.60 | 6.0 | 55 | no |
| 2 | GNC Greencore | uk | bmo? | +1.00 (p74) | +0.78 | 6.5 | 56 | no |
| 3 | VCT Victrex | uk | bmo | +0.60 (p55) | +0.32 | 8.0 | 52 | no |
| 4 | MERC Mercia | uk | bmo? | +0.50 (p48) | +0.60 | 6.0 | 55 | no |
| 5 | PNN Pennon | uk | bmo | +0.20 (p23) | +0.36 | 4.5 | 54 | no |
| 6 | PAG Paragon | uk | bmo | +0.10 (p14) | −0.26 | 6.5 | 48 | no |
| 7 | CDA Cie des Alpes | fr | bmo? | −0.20 (p23) | +0.42 | 7.0 | 53 | no |
| 8 | OPT Optima Health | uk | bmo? | −0.30 (p32) | −0.12 | 3.0 | 48 | no |

## Panel — four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence; the panel ranks beside `impact_sum` and replaces nothing

All four members ran, no fallback.

```
rank ticker   session sel pct side    sd  members (own percentile, L/S)                 k  score
   1 OTB      bmo     yes  93 long     4  opus5: 94L* opus55: 95L* sonnet55: 86L* fable51: 98L*  4  +1.55
   2 GNC      bmo?    yes  87 long     2  opus5: 90L* opus55: 86L* sonnet55: 88L* fable51: 86L*  4  +1.01
   3 VCT      bmo     yes  85 long     6  opus5: 94L* opus55: 80L* sonnet55: 79L  fable51: 87L*  3  +0.96
   4 MERC     bmo?         59 long    20  opus5: 46L  opus55: 66L  sonnet55: 35L  fable51: 88L*  1  +0.50
   5 CDA      bmo?         72 long     6  opus5: 78L  opus55: 64L  sonnet55: 76L  fable51: 71L   0  +0.67
   6 PNN      bmo          50 long    12  opus5: 56L  opus55: 44L  sonnet55: 35L  fable51: 66L   0  +0.40
   7 OPT      bmo?         42 short   18  opus5: 42S  opus55: 46S  sonnet55: 15S  fable51: 67S   0  -0.33
   8 PAG      bmo           8 short   36  opus5: 38S  opus55: 31L  sonnet55: 26L  fable51: 50S   0  -0.06
```

- **OTB (93, long, 4 of 4).** The members' notes name three things. First, a 5.32% disclosed short that is flat, not covering, worth about 19 days of turnover. Second, FY27 PBT guidance of £28–35m given ten weeks ago with no warning since. Third, about £60m of cash with no buyback running (FCA register; OTB RNS 24 Sep, 14 Oct). The stock is −18.6% over 20 days on sector news. **Case against:** Jet2 cut winter capacity by 240k seats on unhedged fuel (Jet2 H1, 18 Nov). OTB's results days have swung both ways: −20.4%, +12.4%, −13.5%, −18.2%, +7.2%.
- **GNC (87, long, 4 of 4).** Greencore promised a capital-allocation framework for this release. It also gives its first FY27 outlook against stated momentum: Q1 "started positively" and £30m of cross-sell wins (Q4 update, 13 Oct). FY26 itself is pre-released at about £248m adjusted operating profit. **Case against:** the 60-day run-up is +17%, shorts are covering (2.67% → 2.38%), and FY27 exceptional cash costs are unknown. The FY27 bar is unsourced.
- **VCT (85, long, 3 of 4; Sonnet 5.5 at 79).** On 5 Nov Syensqo reported Composites +27% and Specialty Polymers +6%, read across against a company-compiled FY27 consensus that looks stale: its table still carries a pre-CMD 42.4p dividend. **Case against:** the company warned in May about FY27 energy costs, and TTF has since gone from about 31 to 86. The disclosed short is building (0.96% → 1.17%).
- **Where the panel and the hunters disagree.** CDA: the hunters' sum is −0.20 but the panel says 72 long, and `impact_scaled` is +0.42 too. The hunter's findings net to slightly negative while its own p_up is 53. PAG: the panel spread is 36 (two judges short, two long), so it is a non-result. OPT is the only name both sides lean short on.
- **What these numbers are not.** `panel_score` ranks; it does not forecast. There is no `expected_edge_pct` off the US. `p_up` decides nothing. The EU member scales come from this market's own 200 live sizes per judge. In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established: 2026-10-21 gave ρ +0.22, p 0.19 on 45 names.
- **Two judge notes.** Sonnet 5.5 sized from hunter-core and LESSONS without opening the uk/fr hunter definitions. Fable 5.1 re-filed one item the hunter had rejected as `no_source` (PAG: OSB's August NIM cut, snippet only), at a small size.

## The top and bottom names
- **Top, OTB:** the board-change RNS of 20 Nov ties the founder's exit to "the release of the Group's full-year results" on 1 Dec, which confirms the event (https://www.investegate.co.uk/announcement/rns/on-the-beach-group--otb/board-change/9885197). The largest finding is +1.0 on the 5.32% short (https://www.fca.org.uk/publication/documents/aggregated-current-net-short-positions.csv).
- **Bottom, OPT:** a −0.4 inferred H1 cash bridge. Cash fell from £21.6m to £11.6m and debt from £116m to £82m against about £35m of open-offer proceeds (https://www.investegate.co.uk/announcement/rns/optima-health--opt/half-year-trading-update/9830619). This is inference, not a stated outflow.

## Not ranked — three phantoms (calendar rows with no print on 1 Dec)
- **CER Cerillion:** FY26 results came out 23 Nov at 07:00; 1 Dec is an investor webinar only. The chairman's death was announced 30 Nov at 07:00, before the window.
- **EAH Eco Animal Health:** interims came out 30 Nov at 07:00, before the window. 1 Dec is a retail webinar only (https://www.investegate.co.uk/announcement/rns/eco-animal-health-group--eah/results-for-the-six-months-ended-30-september-2026/9898522).
- **VCP Victoria:** 1 Dec was the date of a High Court hearing on a capital reduction, which the company applied on 30 Nov to adjourn to 23 Feb 2027. Its interims are probably mid-to-late December. It fell 11.5% on 30 Nov, before the seal.

All three came from the RNS calendar or the vendor feed (CER rns, EAH rns, VCP vendor).

## What the reader needs to know about this day
- **Selection:** all 11 eligible names were taken (the cap is 20), so no random draw cut the day. 14 rows were scheduled. By market: uk 10, fr 1.
- **Market concentration:** uk is 0.909 of the day. This is a UK day, and any pooled statement about it is a statement about the UK.
- **Spain and Poland:** 0 names. **Germany:** 0 names.
- **Session unresolved** per the vendor: CDA, GNC, MERC, OPT (plus the phantoms). Every hunter settled bmo from the issuer's own notice or 07:00 RNS history. CDA's release says "before stock market", and last year it hit the AMF at 06:29 UTC.
- **Options:** null in all ten markets, so Europe runs in the anchor-less regime (ρ +0.073, p 0.45 on the sealed corpus).
- **Short registers:** the UK register read as of 2026-11-27 and the French one as of 2026-11-25. **Ranked names with `anchor_covered: true`: 6 of 8** (GNC, OPT, OTB, PAG, PNN, VCT). MERC and CDA read 0.0 at the 0.5% truncation floor, which is not a measurement.
- **lean_vs_free_control_rho:** no resolved European run on disk to quote it from this session. The lean's weights are priors borrowed from the US runs and have been measured nowhere in Europe.
- **History basis:** the UK names are `observed_rns`. **CDA is `estimated_from_cadence`**, a scale and not a record of dates. Its event was confirmed separately from the issuer's own release.
- **Already public / new in release:** every confirmed name except MERC and PNN had pre-released its period: OTB (24 Sep pre-close), GNC (13 Oct Q4 update), VCT (9 Sep profit range), PAG (29 Jul, guidance reaffirmed), OPT (20 Oct H1 trading update), CDA (27 Oct sales plus guide raise). MERC's and PNN's H1 numbers are new. For OTB, GNC, VCT, PAG and CDA the move lives in a **first guide for the new year**, which is why the hunters' abs_move sits at 6–8 while the sums stay near zero.
- **Over the whole US sample the sign was a coin flip below the floor**, and every name here is below it. One day is not a result.

## Process
- Hunters were dispatched up to 8 at a time (the session's subagent limit), not in strict waves of 5, to get the IBKR handoff out before the 16:30 London close. Each hunter still had one name and one baseline.
- `language_note`: CDA's snow-depth series (TP ICAP Midcap, +68% vs the seven-season average) appeared **only in French**: « la profondeur moyenne de neige ... dépasse de 68% la moyenne des sept dernières saisons ». For the UK names, the domestic RNS record carried the dates that exposed all three phantoms.

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
