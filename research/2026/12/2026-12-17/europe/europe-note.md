# Stage EU — Europe ranking for 2026-12-17 (Thursday)

Sealed Wednesday 2026-12-16 at about 14:35 UTC, while the European markets were still open. Each sealed spot is an intraday price, not a close.

**Answer first.** Two names are ranked, and both are below the 2.8 conviction floor.
- The four-judge panel selects **CURY** (Currys), long, `panel_pct` 84, 3 of 4 judges in their own top 20%. Sonnet 5.5 sat at 78, just below its own top 20%.
- It does not select **SES** (SeSa): `panel_pct` 24, long.
- Only CURY clears the IBKR executor's bar (>= 70 with four judges), so it is the only name in the handoff.
- **SES's window is probably wrong in the baseline.** The hunter found SeSa's own notice of 14 Dec (https://www.sesa.it/wp-content/uploads/2026/12/Press-Release-Sesa-14th-December-2026-Conference-Call-ENG.pdf): the call is at 18:15 CET on 17 Dec, after the Milan close. So the reaction most likely falls 17 Dec close → 18 Dec close, not inside the sealed bmo window. The baseline stays sealed. It carries `session_unresolved`, so `eu_resolve.py` measures both windows.

| # | ticker | market | company | session | impact_sum (key) | floor | impact_scaled (v3) | abs_move | p_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CURY | uk | Currys PLC | bmo (interims set by the 10 Sep RNS; 07:00 habit) | **+0.90** (p69) | no | +0.50 (p67) | 5.0 | 55 |
| 2 | SES | it | SeSa S.p.A. | bmo? sealed; **amc** per the issuer's call notice | **+0.30** (p33) | no | +0.36 (p55) | 6.0 | 53 |

`ranking_key` = `impact_sum` (version 2).

## Panel

Four blind judges (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1) re-sized the hunters' evidence. The panel ranks beside `impact_sum` and replaces nothing. All four members ran, and none needed a fallback.

| rank | ticker | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | impact_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CURY | yes | 84 | long | 4 | 89L* | 84L* | 78L | 85L* | 3 | +1.04 | +0.90 |
| 2 | SES | no | 24 | long | 13 | 9L | 44L | 26L | 18L | 0 | +0.20 | +0.30 |

Each judge's own top 20% starts at: opus5 |1.20|, opus55 |0.70|, sonnet55 |0.70|, fable51 |0.96|. Each is read against that judge's last 200 live sizes.

**CURY, selected long.**
- **What the judges sized:**
  - The H1 bar is about £32m adjusted PBT against £22m last year. It is a single-broker figure (Panmure Liberum, via https://uk.finance.yahoo.com/news/currys-shares-undervalued-ahead-interim-133000571.html), and it looks undemanding next to the company's own disclosed +7% group like-for-like over 17 of the 26 weeks with stable margins.
  - Currys' Nordic subsidiaries said Peak beat last year, in Swedish, Danish and Norwegian press releases the English previews did not carry. Example: "Efter fjolårets rekordförsäljning blev årets Black Friday ännu starkare för Elgiganten" ("After last year's record sales, this year's Black Friday was even stronger for Elgiganten"), https://via.tt.se/pressmeddelande/4672419/rekordstark-black-friday-elgiganten-summerar-arets-forsaljning-och-trender?lang=sv
  - Opus 5 called this the clearest instance of the stage's thesis in either pack.
- **The judges' sizes:**

  | judge | abs_move_pct | p_up | impact_sum |
  | --- | --- | --- | --- |
  | Opus 5 | 8.0 | 61 | +1.76 |
  | Opus 5.5 | 6.0 | 57 | +0.84 |
  | Sonnet 5.5 | 5.5 | 56 | +0.66 |
  | Fable 5.1 | 5.5 | 60 | +1.1 |

- **The strongest case against:**
  - The UK Peak backdrop was weak: BRC-KPMG +0.6% in the four weeks to 28 Nov, and AO World said the consumer is cautious (https://www.investegate.co.uk/announcement/rns/ao-world--ao./interim-results/9889949). This is mostly priced, after −7.3% over the two sessions following AO.
  - The full-year profit update is deferred until after Peak, normally a January statement, so the item most likely to move the stock is outside the window.
  - The H1 bar rests on one broker.
  - Opus 5 and Fable 5.1 filed Panmure's £195m full-year PBT estimate, against a £202m compiled consensus, as a small negative. The hunter had rejected it.
  - The stock fell 4.7% on 15 Dec, and the hunter found no cause.

**Panel against the hunter.**
- The panel and the hunter agree on sign for both names.
- The panel sized CURY a little larger than the hunter (+1.04 against +0.90) and SES a little smaller (+0.20 against +0.30).
- Neither name is above the conviction floor.

**What these numbers are not:**
- `panel_score` ranks and does not forecast.
- There is no `expected_edge_pct` off the US.
- `p_up` is recorded and decides nothing.
- The EU panel has no measured edge (2026-10-21: ρ +0.22, p 0.19 on 45 names).
- In the four-model re-judge the judges ranked Europe better than the live hunt, but nothing about this market's panel is established.

**IBKR handoff.** One name goes to the executor: CURY, long, `panel_pct` 84. The operator's server sizes and places the order; see `ibkr-handoff.json` and the `eu-ibkr-log` branch.

## Top and bottom

**CURY, +0.90.** Six findings:

| sign | size | line |
| --- | --- | --- |
| + | 0.4 | H1 profit beat against the single-broker bar |
| + | 0.6 | Nordic Black Friday records (local-language subsidiary releases) |
| − | 0.6 | Weak UK Peak backdrop |
| + | 0.2 | Gaming demand: PS5 units +149%, GTA VI launched 19 Nov (low margin) |
| + | 0.2 | Capital returns: £176m net cash against a £100m floor (https://www.investegate.co.uk/announcement/rns/currys--cury/transaction-in-own-shares/9854516) |
| + | 0.1 | JPMorgan AM crossed 5% on 9 Dec (https://www.investegate.co.uk/announcement/rns/currys--cury/holding-s-in-company/9923461) |

- **The event is confirmed** by Currys' 10 Sep RNS, which sets the interims for 17 Dec.
- **The baseline's reaction history is wrong for this name.** Its two rows are "Annual Financial Report" filing days (0.62% and 0.12%). The real results and trading-update days moved a median of about 7.6% (+10.7, +7.1, +15.7, +7.5, +7.7, +15.3, −1.3, −2.4).

**SES, +0.30.** Four findings that nearly cancel:

| sign | size | line |
| --- | --- | --- |
| + | 0.4 | Italian IT distribution +9% and European PC prices rising (https://www.contextworld.com/blog/-/blogs/italy-s-distribution-market-navigating-an-uneven-q2-recovery) |
| − | 0.3 | Working-capital risk, read across from Esprinet |
| + | 0.2 | A possible third buyback tranche |
| 0 | 0.0 | Unexplained −3.86% on 14 Dec, on about twice normal volume |

- **The Esprinet read-across:** Esprinet's net debt went to −€417.8m from −€287.2m. Teleborsa, in Italian: "Esprinet, nove mesi in crescita a doppia cifra" ("Esprinet, nine months of double-digit growth"), https://www.teleborsa.it/DettaglioNews/253_2026-11-11_TLB/Esprinet-nove-mesi-in-crescita-a-doppia-cifra-confermata-guidance-Ebitda-per-il-2026.html
- **No Q2 consensus was found**, so the sizes are capped small.
- **The actual print-day history** is −15.5, +10.7, −14.8, +10.8, +4.5, −2.0, −12.6, −1.7. That is why `abs_move_pct` is 6.0 against the baseline's estimated 2.49.

**Names that could not be ranked:** none.

## The day, and its limits

- **Selection:** 8 scheduled, 2 eligible above $100k a day, both hunted. The cap of 20 was not reached, so the random draw was not needed.
  - By market: uk 1, it 1, the other eight 0.
  - Dropped on turnover: AYM, TMO (uk), BIOVIC_B (se), LUXOR_B, HARB_B (dk), AKOBO (no).
  - `market_concentration`: the largest market is uk at 0.50, with 2 markets represented.
- **Calendar sources:**
  - CURY: vendor + RNS.
  - SES: vendor only.
  - **Yahoo's calendar endpoint failed on every batch in all ten markets**, the third day running.
- **Unresolved sessions:** SES is `session_unresolved`, and the issuer's own notice points to amc (see above). Getting the session wrong roughly halves the move being measured.
- **No option anchor:** `options` is null in all ten markets, so Europe runs in the anchor-less regime (ρ=+0.073, p=0.45 over 104 events on the sealed corpus).
- **Short registers:** the FCA register read (as of 2026-12-14). CONSOB's did not at seal time: the WAF served a captcha page on all 8 tries. 1 of 2 names is `anchor_covered`:
  - CURY: 1.44%, up from 1.22%.
  - SES: the hunter later downloaded CONSOB's register, current to 12-15 with 114 positions, and it does not name SeSa. That is a truncated zero, not an anchor, and the sealed baseline is unchanged.
- **Spain/Poland:** 0 names.
- **Germany:** 0 names.
- **`event_occurred: false`:** unreachable for Italy (eMarket STORAGE is not universal), so SES can be confirmed but never killed.
- **`lean_vs_free_control_rho`:** no resolved run exists for uk or it to quote. The lean's weights (CURY 0.78, SES 0.29) are priors borrowed from the US runs and have been measured nowhere in Europe.
- **History basis:**
  - SES's history is an **estimated** cadence: a scale, not dates.
  - CURY's is `observed_rns`, but its two rows are the wrong event type (see above).
- **Above `conviction_floor` (2.8):** none. Over the whole US sample the sign was a coin flip below the floor.
- **`already_public` / `new_in_release` by name:**
  - **CURY:** 17 of 26 weeks pre-released on 10 Sep. The new items are the H1 PBT and the Peak commentary. Full-year guidance is expected unchanged until January.
  - **SES:** Q1 and the reaffirmed FY27 guide are public since 14 Sep. Q2 (Aug–Oct) is entirely new, and no guide change is expected.
- **`language_note`:**
  - CURY: the item missing from English coverage came from Scandinavian-language subsidiary releases, not from domestic UK sources.
  - SES: Teleborsa's Italian copy alone carried the Esprinet working-capital and debt angle and last year's release timing.
- **One day is not a result.** Two ranked names cannot say anything on their own; judge this day only pooled.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
