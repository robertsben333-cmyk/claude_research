# Stage EU — Europe, prints landing 2026-12-04

Sealed 2026-12-03 at about 14:40 UTC while the European markets were still trading, so the sealed spots are intraday prices, not closes. Ranking key: `impact_sum` (from `edge-scores.json`). Conviction floor: 2.8.

**Answer first.**
- **Only one name can be ranked: SERE, at `impact_sum` +0.00.** It is a near non-result and well below the floor.
- **DUKE is a phantom for this date.** Duke Capital released its interims at 07:00 on 2026-12-03 (the day before this window), and the stock fell about 29% that day. The vendor date of 12-04 was wrong; the RNS calendar had already re-dated it (`rns_redated_to: 2026-12-03`).
- The four-model panel selects nothing. SERE sits at `panel_pct` 5, with the judges split two long and two short.
- **No name reaches the IBKR rule** (`panel_pct` ≥ 70 with all four judges), so the handoff buys nothing.
- One day is not a result, and a one-name day is not even a ranking.

| # | ticker | market | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up | already public before the print | likely new in the release |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SERE Schroder European Real Estate IT | uk | bmo (issuer notice; 07:00 last year) | **+0.00** (p4) | no | −0.18 | 4.5 | 48 | 30 Sep valuation €181.9m, −1.7% (RNS 12 Oct); Q3 NAV 109.3 cps, dividend 80% covered (17 Sep); wind-down approved (3 Sep) | fourth dividend / FY27 policy (a cut is the lean); capital-return framework or first disposal; French tax appeal (€14.9m) update |

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunter's evidence. The panel ranks beside `impact_sum` and replaces nothing. All four ran on their pinned `panel-judge-intl-*` agents, with no fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SERE | | 5 | short | 38 | 44S | 32L | 34L | 43S | 0 | −0.06 | +0.00 |

Each judge's own top 20% starts at: opus5 |1.04|, opus55 |0.70|, sonnet55 |0.66| and fable51 |0.90|, each measured over its last 200 live sizes. No name was selected.

**Where the judges and the hunter agree and split.**
- They agree on the structure:
  - the year-end NAV is worth 0, because the 12 Oct valuation pre-released it;
  - the dividend reset is the negative line (between −0.5 and −1.3);
  - the wind-down framework or a first disposal is the positive line (+0.3 to +0.8);
  - the French tax appeal widens the move without giving it a sign.
- They split only on which of those two lines is larger, so the net sign is noise.
- Opus 5 adds that this name has fallen on its last three final results: −0.60% (2023), −0.59% (2024) and −3.48% (2025).

**What these numbers are not.**
- `panel_score` ranks; it does not forecast.
- There is no `expected_edge_pct` off the US, and `p_up` is recorded and decides nothing.
- Each member's scale is read against its last 200 live sizes, which are mostly not European.
- In the four-model re-judge the judges ranked Europe better than the live hunt did. Even so, **the EU panel has no measured edge** (2026-10-21: ρ +0.22, p 0.19 on 45 names).

## Top and bottom name

SERE is both. Its findings sum to 0.0:
- **Dividend reset, −0.8.** Cover has fallen from 93% to 80%, and KPN's lease (about 20% of rent) ends 31 Dec. The board has said dividends "will decline" ([Q3 NAV RNS](https://www.investegate.co.uk/announcement/rns/schroder-european-real-estate-investment-trust--sere/announcement-of-nav-and-quarterly-dividend/9776235), [KPN notice](https://www.investegate.co.uk/announcement/rns/schroder-european-real-estate-investment-trust--sere/kpn-formal-notice-to-terminate-lease/9300286)).
- **Wind-down capital-return framework or first-tranche sale, +0.8.** The shares trade at about a 36% discount to the hunter's own NAV estimate. The June wind-down announcement moved the stock +8% ([wind-down RNS](https://www.investegate.co.uk/announcement/rns/schroder-european-real-estate-investment-trust--sere/proposed-managed-wind-down/9633056)).
- **NAV and the French tax appeal, 0.0 each.** The tax claim is €14.9m, about 17% of market cap, and could resolve either way.

No sell-side analyst covers SERE, so the bar is the hunter's own NAV arithmetic from two company RNSs, and findings that rest on it are capped small.

## Not ranked

| ticker | market | why |
| --- | --- | --- |
| DUKE | uk | No event in the window. "Interim Financial Results" came out 07:00 on 2026-12-03 ([RNS](https://www.investegate.co.uk/announcement/rns/duke-royalty-limited--duke/interim-financial-results-/9906235)), with the dividend cut 0.70p → 0.35p and NAV down 34.72p → 29.69p. The stock went from 21.0p to about 15.0p at seal. That reaction falls in yesterday's window, where DUKE was hunted and the panel selected it short at 88; it was in the 12-02 handoff as SELL. The 7 Dec presentation and the two undated exits fall outside this window. |

## What every note must say

- **Selection:** "all 2 eligible names (at or under the cap)", so no random draw was needed.
  - By market: uk 2. Three rows were scheduled.
  - ROAD (a trading update) was dropped below the $100k floor at $62k/day.
- **Market concentration:** the UK at 1.0, one market. Nothing pooled can be said about this day.
- **Calendar sources:**
  - The UK RNS calendar was read. It confirmed SERE, added ROAD, and re-dated DUKE to 12-03.
  - **Yahoo's calendar was unavailable on all ten markets** ("quote endpoint failed on every batch").
  - The EQS (DE), Inderes, Nasdaq Nordic and Euronext Oslo calendars were read, and none dated anything for 12-04.
  - **bankier (PL) answered HTTP 403.**
- **`session_unresolved`:** DUKE (moot: no event). SERE's bmo is confirmed by the issuer's notice.
- **No option anchor:** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ +0.073, p 0.45 over 104 events on the sealed corpus).
- **Short registers:** the FCA register resolved (as of 2026-12-02, 428 rows). **`anchor_covered: true` on 0 of 2.** Both names were read and are not named, which is a truncated zero, not an anchor.
- **Spain and Poland:** 0 names. Germany: 0 names.
- **`lean_vs_free_control_rho`:** the last resolved European run (2026-10-16) reports only se 0.60. There is no UK figure.
- **Lean weights:** priors borrowed from the US runs, measured nowhere in Europe.
- **`history.basis`:** both names are `observed_rns` (real dates); none is estimated.
- **Floor:** no name is above 2.8. Over the whole US sample the sign was a coin flip below the floor.
- **Pre-released period:** SERE had already pre-released its NAV driver (the 12 Oct valuation). A guidance-type change is likely in the dividend policy and the wind-down framework.
- **`language_note`:** SERE: "nothing the English sources did not already carry". DUKE: the domestic sources added nothing.
- **Execution:** no name is at or above `panel_pct` 70, and the handoff is written with an empty book.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
