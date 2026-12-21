# Stage EU — Europe ranking for 2026-12-22 (Tuesday)

Sealed Monday 2026-12-21 at about 14:35 UTC, while the European markets were still open. Each sealed spot is an intraday price, not a close.

**Answer first.** Two names are ranked, and both are below the 2.8 conviction floor.
- The hunters found close to nothing on either name: LIKE +0.10, HBH 0.00.
- The four-judge panel puts **LIKE** (Likewise Group) at `panel_pct` 80, long. It is **not selected**: only Opus 5 put it in its own top 20% (2 of 4 needed 3). The other three judges sat at 76–78.
- **HBH** (Hornbach Holding) reads `panel_pct` 4. That is a non-result: the quarter and a raised guide were already released by ad-hoc on 2026-12-08.
- LIKE clears the IBKR executor's bar (`panel_pct` >= 70 with all four judges), so it is the only name in the handoff.

| # | ticker | market | company | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | LIKE | uk | Likewise Group Plc | bmo? (RNS-dated, time not stated; every prior trading update was 07:00) | **+0.10** (p14) | no | +0.70 (p78) | 7.0 | 55 |
| 2 | HBH | de | HORNBACH Holding AG & Co. KGaA | bmo | **+0.00** (p4) | no | +0.00 (p7) | 3.0 | 50 |

`ranking_key` = `impact_sum` (version 2).

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran, and none needed a fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | LIKE | no | 80 | long | 6 | 90L* | 78L | 77L | 76L | 2 | +0.85 | +0.10 |
| 2 | HBH | no | 4 | long | 17 | 9S | 16L | 26L | 14S | 0 | +0.04 | +0.00 |

Each judge's own top 20% starts at: opus5 |1.30|, opus55 |0.70|, sonnet55 |0.70|, fable51 |0.96|. Each is read against that judge's last 200 live sizes.

No name is selected, so there is no per-selected-name paragraph.

**LIKE, the panel's top name and the handoff's only name.**
- **The judges' sizes:**

  | judge | abs_move_pct | p_up | impact_sum |
  | --- | --- | --- | --- |
  | Opus 5 | 9.0 | 60 | +1.80 |
  | Opus 5.5 | 7.0 | 55 | +0.70 |
  | Fable 5.1 | 7.0 | 56 | +0.84 |
  | Sonnet 5.5 | 6.5 | 55 | +0.65 |

- **The case for:**
  - October revenue was +36.7% on top of Q3 +29.1%, and H1 showed operational gearing (PBT +79.5% on revenue +15.4%). Against that, the company's own FY26 floor of "a minimum of £6 million" PBT looks beatable (https://www.investegate.co.uk/announcement/rns/likewise-group--like/trading-update/9854484).
  - The house broker, Zeus, has FY27E EPS at 1.7p, only +13% on FY26. That is below the current run-rate (https://www.stockopedia.com/content/likewise-flooring-supplier-lifts-profit-guidance-by-20-as-headlam-assets-add-scale-1060137/).
- **The strongest case against:**
  - The stock is up 13% since the 16 Dec close (41.0p to 46.35p), including +6.6% on the day the update was announced.
  - The update was pre-announced as a scheduled "Pre-Close Statement" (https://www.investegate.co.uk/announcement/rns/likewise-group--like/notice-of-trading-update-and-investor-presentation/9931839). That is consistent with no undisclosed upgrade, so a statement that only confirms the floor risks being sold.
  - The company itself called FY27 "very difficult to predict".
  - Turnover is about $0.29m a day, on AIM, with one house broker.

**Panel against the hunter.**
- On LIKE the panel is much larger than the hunter (+0.85 against +0.10), with the same sign. The hunter's findings largely cancelled (+1.0, +1.0, −1.5, −0.4). The judges gave the floor-beat item more weight and the run-up item less.
- On HBH, Opus 5 and Fable 5.1 lean slightly short and Opus 5.5 and Sonnet 5.5 slightly long. The hunter's 0.0 sits in the middle.
- Neither name is above the conviction floor.

**What these numbers are not:**
- `panel_score` ranks and does not forecast.
- There is no `expected_edge_pct` off the US.
- `p_up` is recorded and decides nothing.
- The member scales are mostly the frozen E-P seed until this market has about 200 panel names of its own.
- The EU panel has no measured edge (2026-10-21: ρ +0.22, p 0.19 on 45 names).
- In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established.

## The top and bottom name

- **LIKE (top, +0.10).** The finding with the largest size is the "pre-announced update after a 13% run-up" positioning item, at −1.5. Against it sit two +1.0 items: a beat of the ≥£6m FY26 floor, and first colour on FY27.
  - Bar: FY26 underlying PBT ≥ £6m (company, 3 Nov) and Zeus FY26E adjusted EPS 1.5p.
  - Not pre-released: Nov–Dec trading and the FY27 outlook are new in the release (`new_in_release`: guidance, h2_trading).
  - The FY26 floor itself is `already_public`.
  - A live CEO presentation follows at 10:00 GMT on 22 Dec.
- **HBH (bottom, 0.00).** The period was **already public**:
  - The 2026-12-08 ad-hoc gave Q3 sales +7.8% to €1,659m, adjusted EBIT about €34m, and raised the FY guide to adjusted EBIT €265–285m. The stock rose about 2.5% and then 1.7% on it.
  - What is still new on 22 Dec is only net income, cash flow, net debt and the Q4 tone. A guidance change is not expected.
  - Findings: guide arithmetic +0.2, a sell-the-news setup at a 14-month high above the average target −0.3 (a 3% holder cut to 2.85% on 12-09), and the 9M cash flow inferred from H1 +0.1.

No name was left unranked: 2 of 2 rankable. Neither hunter hit a search limit.

## The day, and what every European note must say

- **Selection:** "all 2 eligible names (at or under the cap)", seed `eu-2026-12-22`.
  - Scheduled: 6. Eligible: 2. Hunted: 2. `by_market` uk 1, de 1, others 0.
  - It is a pre-Christmas day.
  - The floor was not lowered. Dropped below $100k/day were TAVI (UK), BYW, SIS (DE) and VUXEN (SE).
  - `market_concentration`: largest market uk at 0.5, 2 markets represented. Two names is not a pooled day.
- **Calendar sources:**
  - UK RNS calendar read (LIKE added by `rns`).
  - DE EQS events read (3 dated).
  - SE/DK/FI inderes and Nasdaq fincal read; NO Euronext Oslo read.
  - **PL bankier HTTP 403.**
  - **Yahoo's calendar was unavailable on every batch for all ten markets**, as on the 12-16, 12-17 and 12-18 runs.
- **`session_unresolved`:** LIKE. Its RNS notice gives no time. All prior Likewise trading updates were 07:00, and the hunter judged it `bmo`. `eu_resolve.py` measures both windows.
- **Options:** null in all ten markets. Europe runs in the anchor-less regime (ρ=+0.073, p=0.45 over 104 events on the sealed corpus).
- **Short registers:** the FCA (uk, as of 2026-12-18, 429 rows) and the Bundesanzeiger (de, as of 2026-12-18, 274 rows) both resolved. Neither names its issuer, so **0 of 2 names carry `anchor_covered: true`**. Both are truncated zeros, not anchors.
- **Spain / Poland:** 0 names. **Germany:** 1 name (HBH), so a German phantom cannot reach `event_occurred: false`. The event is confirmed by the issuer's own 12-08 ad-hoc and by EQS events.
- **`lean_vs_free_control_rho`:** no December European run has resolved, so there is no recent value to quote. The latest resolved European run on disk is 2026-10-16.
- **The lean's weights** are priors borrowed from the US runs and have been measured nowhere in Europe.
- **`history.basis`:**
  - HBH is `estimated_from_cadence`: a scale, not a record of dates.
  - LIKE is `observed_rns`.
- **Conviction floor:** neither name is above 2.8. Over the whole US sample the sign was a coin flip below it.
- **`language_note`:**
  - HBH: German sources added DZ Bank's "erneut positive Überraschung" ("another positive surprise") and the six named Hellweg sites with the 2026-10-22 cartel-office clearance.
  - LIKE: nothing the RNS and the English copy did not already carry.
- **One day is not a result**, and two names cannot be ranked against each other in any meaningful sense.

---

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
