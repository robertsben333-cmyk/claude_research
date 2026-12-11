# Stage EU — Europe ranking for 2026-12-14 (Monday)

Sealed Friday 2026-12-11, ~14:45 UTC, with the European markets still open. Each sealed spot is an intraday price, not a close.

**Answer first.** We hunted three names. None is above the 2.8 conviction floor, and the four-judge panel selected none of them. Read the table as a ranking of near-zeros, not as a set of calls.

| # | ticker | market | company | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GSF | uk | Gore Street Energy Storage Fund | bmo | **+1.15** (p78) | no | +0.14 | 7.0 | 51 |
| 2 | ABVX | fr | Abivax | bmo? (hunter says **amc**) | **+0.70** (p61) | no | +0.20 | 5.0 | 52 |
| 3 | CEC | de | CECONOMY | bmo | **+0.00** (p4) | no | -0.05 | 0.5 | 45 |

`ranking_key` = `impact_sum` (version 2).

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran, none through a fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GSF | no | 68 | long | 22 | 90L* | 33L | 83L* | 66L | 2 | +0.77 | +1.15 |
| 2 | ABVX | no | 52 | long | 16 | 74L | 62L | 36L | 36L | 0 | +0.46 | +0.70 |
| 3 | CEC | no | 2 | short | 3 | 0 | 0 | 6S | 0 | 0 | +0.00 | +0.00 |

- **No name was selected.** GSF had 2 of 4 judges in their own top 20%, where selection needs 3.
- **The panel and the hunters agree on sign and order.** There is no disagreement to report.
- **What these numbers are not:**
  - `panel_score` ranks; it does not forecast.
  - There is no `expected_edge_pct` off the US.
  - `p_up` is recorded and decides nothing.
  - The member scales still lean on the frozen E-P seed until Europe has about 200 panel names of its own.
  - Nothing about this market's panel is established. In the 2026-10-21 measurement the EU panel read rho +0.22, p 0.19 on 45 names.

**IBKR handoff.** No name reaches the executor's bar (`panel_pct` >= 70 with all four judges), so the handoff carries zero names and the server buys nothing.

## Top and bottom

**GSF, +1.15.** The interim results on 14 Dec carry the 30 Sep NAV. It is the first NAV since March to update revenue curves, discount rate and inflation. The last two such updates cut NAV by 10.2p and 19.0p, and the stock fell 10.17% and 7.2% on those days.
- **Largest positive:** Modo's July GB forecast lifted merchant battery revenues 8–10% against April (+0.5; https://modoenergy.com/research/july-2026-gb-forecast-bess-update-modelling-non-physical-trading).
- **Supporting:** realised GB revenues hit a record in September (+0.4; https://modoenergy.com/research/gb-bess-revenues-september-2026-wholesale-record-gas-wind-spreads).
- **Against:**
  - Peer GRID's 30 Sep valuation cited weaker forecasts and a +25bp discount rate (−0.5; https://quoteddata.com/2026/11/gresham-house-energy-storage-focused-on-boosting-cash-generation-with-improved-batteries-as-recovery-slows-in-q3/).
  - GSF has fallen on its last five results days.
- **Outside the window, not counted:** Saba's cash-settled swap on 11.08% expires on 15 Dec, the day after the print.
- **Event confirmed:** Notice of Interim Results, https://www.investegate.co.uk/announcement/rns/gore-street-energy-storage-fund--gsf/notice-of-interim-results-/9906211

**CEC, 0.00.**
- JD.com and Convergenta hold 85.2%, and an unconditional €4.60 cash delisting offer stands (EQS ad-hoc, 30 Nov). The stock has closed between 4.59 and 4.64 since 12 Nov.
- The FY2025/26 headline was pre-released on 27 Oct, so the 14 Dec print is noise against the offer.
- **Event confirmed:** APA/trend.at, "Endgültige Zahlen gibt es am 14. Dezember" ("final figures on 14 December").

**ABVX, +0.70.** Q3 2026 results for a pre-revenue biotech whose runway and NDA timing are already public.
- **Findings, both inferences:**
  - A promised fuller rebuttal of the Scorpion Capital short report (+0.5). Source: the issuer's 20 Nov filing, https://fr.ftp.opendatasoft.com/datadila/INFOFI/EQS/2026/11/FCEQS008945_20261120.pdf, quote "prévoyons de communiquer de nouvelles informations à ce sujet" ("we plan to communicate further information on this subject").
  - The NDA timing put in writing (+0.2).
- **The session is wrong in the baseline.** Every recent Abivax periodic release went out at **22:05 Paris, after the close**, according to the AMF flux timestamps. The relevant window is therefore close 12-14 → close 12-15, not the sealed bmo window. `eu_resolve.py` measures both windows for a `session_unresolved` name. Use the amc one.

## The day, and its limits

- **Selection:** all 3 eligible names were hunted (under the cap of 20, so the random draw was not needed). 7 were scheduled.
  - By market: uk 1, de 1, fr 1; the other seven markets had 0.
  - `market_concentration`: the largest market is uk at 0.33, with 3 markets represented.
- **Calendar sources:** CEC came from vendor plus EQS events, GSF from vendor plus RNS, ABVX from the vendor alone.
- **Unresolved session:** ABVX carries `session_unresolved`. Its hunter puts it at amc (see above), and getting the window wrong roughly halves the move.
- **No options anchor:** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ=+0.073, p=0.45 over 104 events on the sealed corpus).
- **Short registers:** the uk, de and fr registers all read (as of 2026-12-10). **2 of 3 names are `anchor_covered`:**
  - GSF: 0.2% short.
  - ABVX: 4.62% across 4 holders, down 0.2pt in ten days.
  - CEC: register read, but no position is named. That is a truncated zero, not an anchor.
- **Spain/Poland:** 0 names. **Germany:** 1 name (CEC), which cannot reach `event_occurred: false`. France cannot reach it either since 2026-09-28.
- **`lean_vs_free_control_rho`:** the last resolved European run is 2026-10-16, which read se 0.60. That run had no uk, de or fr name to compare. The lean's weights are priors borrowed from the US runs and have been measured nowhere in Europe.
- **History basis:**
  - Estimated from cadence for CEC and ABVX: a scale, not a record of dates.
  - Observed (`observed_rns`) for GSF.
- **Above `conviction_floor` (2.8):** none. Over the whole US sample the sign was a coin flip below the floor.
- **`already_public` / `new_in_release` by name:**
  - **CEC:** FY numbers already pre-released; the possible new items (a first FY26/27 guide and any dividend) are capped by the cash offer.
  - **ABVX:** runway and NDA guidance already public; the reiteration expected in the release is new only in form.
  - **GSF:** not pre-released. The 30 Sep NAV and the curve update are genuinely new; the dividend is expected to be paid.
- **`language_note`:**
  - ABVX: the French AMF texts carried the 22:05 release times and the promised Scorpion follow-up, which English summaries dropped.
  - CEC: the German APA copy carried the date confirmation.
  - GSF: the UK domestic sources added nothing the English ones did not already carry.
- **Unreachable sources:** the CECONOMY and Abivax IR calendars both returned 403 to curl and WebFetch. The LSE news API returned 502 to the GSF hunter.
- **One day is not a result.** Three names cannot be ranked meaningfully on their own; judge this day only pooled.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
