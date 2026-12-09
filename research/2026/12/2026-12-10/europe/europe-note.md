# Stage EU — Europe ranking for 2026-12-10 (Thu)

Sealed Wed 2026-12-09 ~14:40 UTC while the European markets were open, so every spot is an
**intraday price, not a close**. Window for every name: close(2026-12-09) → close(2026-12-10), all bmo.
Ranked on `impact_sum` (the `ranking_key` in `edge-scores.json`).

## Ranking

| # | ticker | market | company | session | impact_sum | above 2.8 floor | impact_scaled | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | WOSG | uk | Watches of Switzerland | bmo | **+0.70** (p61) | no | +0.21 | 3.5 | 53 |
| 2 | SYSR | se | Systemair | bmo | **+0.10** (p14) | no | +0.42 | 7.0 | 53 |
| 3 | 1SXP | de | SCHOTT Pharma | bmo | **+0.00** (p4) | no | +0.00 | 4.5 | 50 |
| 4 | NCC | uk | NCC Group | bmo (unresolved in baseline; hunter: 07:00 RNS precedent, 09:00 presentation) | **−0.30** (p33) | no | −0.45 | 4.5 | 45 |
| 5 | HDD | uk | Hardide | bmo | **−0.70** (p61) | no | −0.39 | 6.5 | 47 |
| 6 | PUUILO | fi | Puuilo | bmo (unresolved in baseline; issuer notice: ~08:30 EET) | **−1.10** (p77) | no | −0.68 | 8.5 | 46 |
| 7 | AFX | de | Carl Zeiss Meditec | bmo (inferred from the 07:00 Aug release) | **−1.50** (p86) | no | −1.08 | 9.0 | 44 |
| 8 | DOU | de | Douglas | bmo (07:30 CET per preview) | **−2.00** (p92) | no | −0.90 | 9.0 | 45 |

**No name clears the 2.8 conviction floor.** Over the whole US sample the sign below the floor was a coin flip.

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four ran on their pinned `-intl-` definitions, 8 of 8 ids each, with no retry and no fallback. Sonnet 5.5 says it applied the German hunter definition to all eight names; the other three read the de, uk and nordic definitions.

| rank | ticker | selected (3 of 4) | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | AFX | **yes** | 95 | short | 3 | 94S* | 90S* | 98S* | 98S* | 4 | −1.77 | −1.50 |
| 2 | DOU | **yes** | 90 | short | 6 | 80S* | 96S* | 93S* | 92S* | 4 | −1.19 | −2.00 |
| 3 | PUUILO | | 74 | short | 11 | 88S* | 58S | 70S | 81S* | 2 | −0.75 | −1.10 |
| 4 | NCC | | 58 | short | 6 | 58S | 56S | 52S | 67S | 0 | −0.52 | −0.30 |
| 5 | 1SXP | | 47 | long | 8 | 40L | 44L | 60L | 44L | 0 | +0.40 | +0.00 |
| 6 | WOSG | | 44 | long | 7 | 38L | 48L | 53L | 36L | 0 | +0.38 | +0.70 |
| 7 | HDD | | 17 | long | 43 | 30L | 48L | 46L | 56S | 0 | +0.30 | −0.70 |
| 8 | SYSR | | 27 | long | 12 | 47L | 18L | 21L | 24L | 0 | +0.18 | +0.10 |

Each judge's top 20% starts at: opus5 |1.05|, opus55 |0.70|, sonnet55 |0.66|, fable51 |0.90| (200 live sizes each).

**AFX (selected, 4 of 4 short, panel_pct 95).**
- **Nothing is pre-released.** There has been no ad-hoc or guidance change since May, so both the Q4 numbers and the first FY2026/27 guide are new in this release. The guide comes from a CEO about ten days in office.
- **The company's own pre-close aide memoire (29 Sep 2026) leans below consensus.** It sets the bar from Vara consensus: Q4 adjusted EBITA €59.6m (9.7%) and FY26/27 margin 9.2%. Against that it:
  - steers FY25/26 to "the lower part" of the 8–10% guide;
  - calls ProfitUp savings "limited";
  - calls the delayed China lens-tender relaunch "yet another headwind";
  - says margin improvement is "clearly not on a linear projection".
- **Brokers preview a miss.** Barclays has adjusted EBIT −8% against consensus and JPMorgan −7%.
- **Strongest case against:**
  - the May 2026 reset-plus-plan rose +12.4% on the day;
  - Millennium's short is squeeze fuel (built from 0.59% to 1.12%, 1.09% on 12-08);
  - Carl Zeiss AG is buying up to €200m of shares on the market through Feb 2027, a standing bid inside the window;
  - 9M operating cash flow was €146m against €66m.

**DOU (selected, 4 of 4 short, panel_pct 90).**
- **The year looks inside guidance.** FY25/26 guidance was confirmed in August after two ad-hoc cuts, and there has been no ad-hoc since year-end other than the CEO change. The hunter therefore puts `print_vs_bar` at 0.
- **The release turns on the first guide from Jean-Marc Bellaiche, CEO since 1 Nov.** The December 2025 mid-term targets look stale. Add the strategy and store review, and a weak start to German Christmas trading (HDE survey, 29–30 Nov).
- **Strongest case against:**
  - there is no sourced FY27 consensus, so the reset thesis is inference and the guidance findings are capped;
  - the stock is already −18.5% on the month and at record lows;
  - the Bundesanzeiger register does not name Douglas, so there is no positioning anchor (a truncated zero).

**Where the panel and the hunter disagree most:**
- **HDD:** the hunter's −0.70 sits against a mild panel long. Three judges are long; Fable is short; sd 43.
- **WOSG:** the hunter's top name (+0.70) is only panel_pct 44.
- **1SXP:** the hunter has 0.00; the panel is a mild long (47).

No name clears the floor, so no floor-clearer was skipped by the panel.

**What the numbers are not:**
- `panel_score` ranks and does not forecast.
- There is no `expected_edge_pct` off the US.
- Certainty (`p_up`) is recorded and decides nothing.
- The member scales are still mostly the frozen E-P seed.
- In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established (2026-10-21: ρ +0.22, p 0.19 on 45 names).
- Both selected names are German first guides under new CEOs. That is one correlated theme, not two independent calls.

## Top and bottom name

- **Top, WOSG (+0.70).** H1 FY27 was pre-released on 10 Nov (revenue £974m, adjusted EBIT £87–89m, net debt £24m) and the FY27 guide was narrowed upward ([RNS](https://www.investegate.co.uk/announcement/rns/watches-of-switzerland-group--wosg/h1-fy27-trading-update/9866387)). The largest finding (+0.6) is that a capital return is possible: net debt is near zero and the board's stated policy is to return surplus capital. This is inference, not an announcement.
- **Bottom, DOU (−2.00).** The largest finding (−1.0) is that the new CEO likely resets the guide and the mid-term targets; source the EQS / IR call notice for 10 Dec and the 12 Aug guidance confirmation. See the panel paragraph.

## Not ranked

- **SREI (Schroder REIT): not an event.** Its interim results came out by RNS on 26 Nov 2026 ([Investegate](https://www.investegate.co.uk/announcement/rns/schroder-real-estate-investment-trust-ltd--srei/half-year-financial-report/9894434)). The 10 Dec date is only an Investor Meet Company presentation (RNS Reach, non-regulatory, 11:00 GMT; [notice](https://www.investegate.co.uk/announcement/rns/schroder-real-estate-investment-trust-ltd--srei/notice-of-results-and-investor-presentation-/9903621)).
  - The name came from the RNS calendar (`calendar_source: rns`), which read that notice as a results date.
  - The hunter also found that the baseline's 2026-09-29 "Half-year Financial Report" history row was a mis-headlined date notice, so only one of its two "observed" reactions was a print.

## Every-run facts

- **Selection:** "all 9 eligible names (at or under the cap)". There was no random draw: 15 scheduled, 9 eligible above $100k, 9 hunted, 8 ranked.
- **By market:** uk 4, de 3, se 1, fi 1; every other market 0.
- **Market concentration:** uk 44%, four markets represented. The two panel selections are both German.
- **Calendar sources:**
  - RNS for uk: 5 dated for the target; confirmed HDD, NCC and WOSG; added SREI and KZG.
  - EQS events for de: 4 dated.
  - Inderes: se (2 dated, added SIBEK), dk (DATA, RIAS_B) and fi (PUUILO).
  - Nasdaq financial calendar: fi 1.
  - Euronext Oslo read, 0 rows.
  - **Yahoo's calendar was unavailable on every market. bankier (pl) returned HTTP 403.**
- **`session_unresolved` in the baselines:** NCC, PUUILO and SREI. The hunters settled NCC as bmo (07:00 RNS precedent) and PUUILO as bmo (issuer notice, ~08:30 EET, before the Helsinki open). SREI has no release.
- **Session caveats:**
  - AFX is bmo only by inference: the company gives no clock time for 10 Dec.
  - SYSR's Q1 came out at 12:30, during trading, but the issuer's own invitation puts this release at 07:00 CET.
- **Options:** null in all ten markets. Europe runs in the **anchor-less regime** (FINDINGS §33: ρ +0.073, p 0.45 over 104 events).
- **Short registers:** FCA, Bundesanzeiger (both as of 2026-12-08), FI (FI, 2026-12-07) and Finansinspektionen (SE, 2026-12-09) all read.
- **`anchor_covered: true` on 4 of 8 ranked names:**
  - AFX 1.09% (−0.03pp)
  - NCC 2.38% (+0.01pp)
  - WOSG 1.10% (+0.01pp)
  - SREI 0.34%, not ranked
- **Truncated zeros (not measurements):** 1SXP, DOU, HDD, PUUILO and SYSR, all below 0.5%.
- **Spain/Poland:** 0 names. **Germany:** 3 names (1SXP, AFX, DOU), which cannot reach `event_occurred: false`.
- **Nordic:** SYSR and PUUILO must be resolved within about a week.
- **`lean_vs_free_control_rho`:** the last resolved European run on disk is 2026-10-16 (se 0.60). There is none for uk, de or fi since.
- **The lean's weights** are priors borrowed from the US runs, measured nowhere in Europe.
- **`history.basis`:** **estimated (cadence) for 1SXP, AFX, DOU, PUUILO and SYSR.** That is a scale, not a record of dates. Two hunters measured the real report-day moves as much larger than the cadence scale:
  - PUUILO: real report days +7.1, +4.2, +9.4, −8.0, +9.7 and +14.2%, against a 1.84% cadence median;
  - SYSR: +12.8, −6.7, +8.1, +2.7 and −6.3% (Finwire), against 2.86%.
  - The UK names are `observed_rns`.
- **Already public / new in release:**
  - **Pre-released the period:**
    - 1SXP: FY26 and the FY27 guide (2–5% organic against 5.9% consensus) in the 12-08 ad-hoc, −13.43% that day;
    - HDD: FY26 in the 21 Oct trading update;
    - NCC: FY26 on 27 Oct, FY27 outlook "unchanged";
    - WOSG: H1 on 10 Nov.
  - **Not pre-released:** AFX, DOU, PUUILO and SYSR.
  - **Likely guidance change (`new_in_release`):**
    - first FY26/27 guides under new CEOs at AFX and DOU;
    - a possible guide narrowing at PUUILO (last year's narrowing: −8%);
    - mid-term targets confirmed or cut at 1SXP;
    - the new CEO's strategy update at NCC.
- **`language_note` (interesting):**
  - SYSR: the FactSet bar (sales SEK 3,471m, adjusted EBIT SEK 403m, 7 estimates) and the report-day reaction table appeared only in Swedish Finwire copy. So did Analysguiden's "mycket sannolikt" ("very likely") sale of the ebm-papst stake, which is outside the window.
  - 1SXP: the reading that the mid-term targets were left untouched, and the post-ad-hoc targets (JPM €27.10, RBC €25, UBS €22.30), were German only.
  - DOU: the 07:30 release time and the HDE Christmas survey were German only.
  - PUUILO: the consumer-confidence path was Finnish only.
  - AFX: the Aier Eye Hospital read-through came from a Chinese source.
  - UK names: domestic sources added nothing beyond RNS.
- **Data caveats:**
  - AFX's aide memoire is an encrypted PDF, read with `pdftotext`.
  - SYSR: the Nasdaq Nordic news API returned 0 items (MFN and the issuer site were used) and the FI insider register timed out.
  - HDD's IR pages returned 403.
- **One day is not a result.**

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
