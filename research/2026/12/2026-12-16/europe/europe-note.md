# Stage EU — Europe ranking for 2026-12-16 (Wednesday)

Sealed Tuesday 2026-12-15, around 14:40 UTC, while the European markets were still open. Each sealed spot is an intraday price, not a close.

**Answer first.** Two names are ranked, and both are below the 2.8 conviction floor.
- The four-judge panel selects **both** names, 4 of 4 judges, on the hunter's side:
  - **NCH2** (thyssenkrupp nucera): long, `panel_pct` 89.
  - **STEM** (SThree): short, `panel_pct` 84.
- Both clear the IBKR executor's bar (>= 70 with four judges), so both go into the handoff.
- On a two-name day, being in a judge's own top 20% says the evidence was sized large against that judge's own habit. It is not a measured edge.

| # | ticker | market | company | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NCH2 | de | thyssenkrupp nucera AG & Co. KGaA | bmo (issuer: 07:00 MEZ) | **+0.50** (p48) | no | +0.68 (p77) | 8.5 | 54 |
| 2 | STEM | uk | SThree plc | bmo? (inferred: every prior update 07:00) | **-0.40** (p41) | no | -0.45 (p63) | 7.5 | 47 |

`ranking_key` = `impact_sum` (version 2).

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran, and none needed a fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NCH2 | yes | 89 | long | 5 | 92L* | 83L* | 96L* | 86L* | 4 | +1.22 | +0.50 |
| 2 | STEM | yes | 84 | short | 4 | 82S* | 79S | 91S* | 84S* | 4 | -0.96 | -0.40 |

Each judge's own top 20% starts at: opus5 |1.20|, opus55 |0.70|, sonnet55 |0.70|, fable51 |0.96|. Each is read against that judge's last 200 live sizes.

**NCH2, selected long.**
- **What the judges sized:**
  - All four rest on item 0: the first numeric FY2026/27 guide. It starts from an EBIT base that is mechanically much better than FY25/26's −€136m.
  - About €110m of one-offs drop out, the issuer itself quantified them in the 20 Nov ad-hoc, and up to €10m of SOEC savings start (https://www.eqs-news.com/news/ad-hoc/).
  - The stock is at a record low (−13.2% over 20 days, −18.6% over 60).
  - The name's last two December report days were +16.3% and +6.5%.
- **The judges' sizes:**

  | judge | abs_move_pct | p_up | impact_sum |
  | --- | --- | --- | --- |
  | Opus 5 | 10.0 | 60 | +2.0 |
  | Opus 5.5 | 8.0 | 55 | +0.8 |
  | Sonnet 5.5 | 8.0 | 58 | +1.3 |
  | Fable 5.1 | 7.0 | 58 | +1.12 |

- **The strongest case against:**
  - No dated FY26/27 consensus was retrievable, so the bar is unsourced.
  - Fixing supplier-caused component defects at the first gH2 plants cost almost €40m in Q4, and commissioning was still running, which leaves room for a cautious guide.
  - Turnover is $0.34m a day, a thin name in which to place a 50% book.

**STEM, selected short.**
- **What the judges sized:**
  - FY26 PBT of about £14m was pre-released on 9 Dec, and the company called the upside "not expected to recur" (https://www.investegate.co.uk/announcement/rns/sthree--stem/trading-update/9915445).
  - The live line is a probable first FY27 outlook against a stale ~14.3p EPS consensus. That implies about £22–23m PBT, against an underlying FY26 near £10–12m.
  - The stock has roughly doubled since June and is +9.45% over 20 days.
  - This name sold off hard on its last two next-year guides (−26.6%, −25.3%).
- **The judges' sizes:**

  | judge | abs_move_pct | p_up | impact_sum |
  | --- | --- | --- | --- |
  | Opus 5 | 7.0 | 40 | −1.4 |
  | Opus 5.5 | 7.0 | 45 | −0.7 |
  | Sonnet 5.5 | 7.5 | 44 | −0.9 |
  | Fable 5.1 | 6.5 | 42 | −1.04 |

- **The strongest case against:**
  - Net fees have improved every quarter (−8%, −6%, −2%), and the order book is up 5%.
  - Hays said on 18 Nov that Germany is returning to growth.
  - The consensus figure is snippet-only, because sthree.com returned 403.
  - Opus 5 notes the full FY27 detail may only come with the January finals.
  - The disclosed short is 1.61% and covering.

**Panel against the hunter.**
- The panel and the hunter agree on sign for both names. Neither name is above the conviction floor.
- The judges sized both names larger than the hunters did: ~1.2 against 0.5, and ~1.0 against 0.4.

**What these numbers are not:**
- `panel_score` ranks and does not forecast.
- There is no `expected_edge_pct` off the US.
- `p_up` is recorded and decides nothing.
- The EU panel has no measured edge (2026-10-21: ρ +0.22, p 0.19 on 45 names).
- In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established.

**IBKR handoff.** Two names go to the executor:
- NCH2, long, `panel_pct` 89.
- STEM, short, `panel_pct` 84.

The operator's server sizes and places the orders; see `ibkr-handoff.json` and the `eu-ibkr-log` branch.

## Top and bottom

**NCH2, +0.50.**
- **The event is confirmed.** The 20 Nov ad-hoc says the annual report comes out "am 16. Dezember 2026 um 07:00 Uhr MEZ" ("on 16 December 2026 at 07:00 CET").
- **FY25/26 is already out:**
  - Sales of about €450m, at the low end of the guide.
  - EBIT of −€136m, against a guide of −105 to −75.
  - Order intake of €559m.
  - So `print_vs_bar_pct` is 0.
- **The 11 Dec Tarragona 150 MW order** moved the stock only +1.16% that day.
- **Findings:**

  | sign | size | line |
  | --- | --- | --- |
  | + | 1.0 | Guide base improves |
  | − | 0.8 | gH2 rectification costs |
  | + | 0.4 | Tarragona supports order intake |
  | − | 0.1 | Parent's Decarbon Technologies segment guides only 1–4% sales growth |

**STEM, −0.40.** Six findings; the largest is the FY27-outlook guidance line, capped at −1.2 because the consensus is second-hand.
- **The event is confirmed** by the 9 Dec RNS: "will issue a full year trading update on Wednesday, 16 December 2026".
- **The session is not timestamped.** bmo is inferred from every SThree update at 07:00 London.
- **The buyback stopped** at £13m of the £20m, to keep capital for working capital (https://www.investegate.co.uk/announcement/rns/sthree--stem/conclusion-of-share-buyback-programme/9901033).
- **The Circle8 bid ended** on 18 Nov, and Circle8 is barred until about May 2027. It sits under `outside_window`.

**Names that could not be ranked:** none.

## The day, and its limits

- **Selection:** 4 scheduled, 2 eligible above $100k a day, both hunted. The cap of 20 was not reached, so the random draw was not needed.
  - By market: uk 1, de 1, the other eight 0.
  - `market_concentration`: the largest market is uk at 0.50, with 2 markets represented.
- **Calendar sources:** NCH2 from vendor + EQS events; STEM from RNS alone.
  - **Yahoo's calendar endpoint failed on every batch in all ten markets**, the second day running.
  - bankier (PL) returned 403.
- **Unresolved sessions:** STEM is `session_unresolved`. The hunter infers bmo from timestamps, and the release time is not stated.
- **No option anchor:** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ=+0.073, p=0.45 over 104 events on the sealed corpus).
- **Short registers:** the uk and de registers read (as of 2026-12-14). 1 of 2 names is `anchor_covered`:
  - STEM: 1.61%, down from 1.90%.
  - NCH2: the Bundesanzeiger register was read but names no position. That is a truncated zero at the 0.5% floor, not an anchor.
- **Spain/Poland:** 0 names.
- **Germany:** 1 name (NCH2), which cannot reach `event_occurred: false`. Its event is confirmed by the issuer's own ad-hoc, so that limit costs nothing today.
- **`lean_vs_free_control_rho`:** the last resolved European run is 2026-10-16 (se 0.60), so there is nothing for uk or de. The lean's weights (NCH2 0.66, STEM 1.07) are priors borrowed from the US runs and have been measured nowhere in Europe.
- **History basis:**
  - NCH2's history is an **estimated** cadence: a scale, not dates. Opus 5 treated its 3.57% proxy as a lower bound.
  - STEM's is `observed_rns`.
- **Above `conviction_floor` (2.8):** none. Over the whole US sample the sign was a coin flip below the floor.
- **`already_public` / `new_in_release` by name:**
  - **NCH2:** FY25/26 fully pre-released on 20 Nov. The new item is the first numeric FY26/27 guide.
  - **STEM:** FY26 PBT pre-released on 9 Dec. The new items are Q4 net fees and a probable first FY27 outlook.
- **`language_note`:**
  - NCH2: Börsen-Zeitung and dpa-AFX reported that the stock had already fallen 7% in Xetra on 20 Nov, before the after-close ad-hoc. German broker wires carried the target cuts (Oddo 8.50, MWB 13, Goldman 8.50).
  - STEM: the domestic RNS record carried the reason the buyback stopped and the 07:00 timestamps, which the English wire coverage did not.
- **One day is not a result.** Two ranked names cannot say anything on their own; judge this day only pooled.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
