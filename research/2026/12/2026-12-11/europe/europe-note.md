# Stage EU — Europe researcher — event date 2026-12-11 (Fri)

**Answer first: nothing to rank today.** One name cleared the $100k turnover floor, and its vendor date is a phantom. The hunter found that the company's own filing schedules its next results for 16 December, after the close. Nothing is ranked, the panel has nothing to judge, and nothing is above the conviction floor (2.8).

## Ranked table

| # | ticker | market | impact_sum | abs_move_pct | p_up | status |
| --- | --- | --- | --- | --- | --- | --- |
| — | ALPUL (Pullup Entertainment) | fr | — | 2.7 (ordinary session) | 50 | **not ranked: no event on this date** |

## Panel

There were no rankable names, so the panel built 0 packs (`market_panel.py packs` → 0). No judge was spawned and `edge-scores-panel.json` was not written.

## Why ALPUL is not ranked

- Pullup's own Q2 2026/27 revenue release (AMF flux, 2026-10-22) says: « Prochain événement : Résultats du premier semestre 2026/27 le 16 décembre 2026 (après bourse) ». In English: next event, H1 2026/27 results on 16 December 2026, after market close. Sources: https://fr.ftp.opendatasoft.com/datadila/INFOFI/ACT/2026/10/FCACT081956_20261022.pdf and https://fr.ftp.opendatasoft.com/datadila/INFOFI/ACT/2026/10/FCACT081955_20261022.pdf
- The AMF flux is current to 2026-12-10 10:42 UTC and holds no Pullup filing after 2026-10-22, so nothing shows the date moved. ABC Bourse also lists 16 December after the close.
- Pullup's filings are stamped around 17:45 Paris (amc). The real reaction therefore falls on 2026-12-17, outside both the bmo and the amc window for 12-11.
- **When the resolver runs, this name should get `event_occurred: false` for 2026-12-11.** The baseline is sealed, so it is not amended now.
- `language_note`: the French release carries the CEO's remark that the new *A Plague Tale* title launched below hopes. That is not relevant to this window. On the date question, the French sources added nothing the English ones did not.

## Standing facts for this day

- **Selection:** "all 1 eligible names (at or under the cap)", seed `eu-2026-12-11`.
  - 4 scheduled; 1 eligible above $100k; 3 dropped.
  - by_market: fr 1, all other markets 0.
  - The draw would have been random among the eligible names; with one eligible name there was nothing to draw.
- **market_concentration:** fr 100%, 1 market represented. This is a one-name, one-market day, so no pooled statement applies.
- **session_unresolved:** ALPUL. The vendor gave no time and the session was defaulted to bmo. The hunter found amc.
- **Calendar sources:**
  - **Unavailable:** Yahoo's quote endpoint failed on every batch in all ten markets. Bankier (pl) returned HTTP 403.
  - **Read:** UK RNS calendar (0 dated for the target date), EQS (de, 0), Inderes and the Nasdaq Nordic financial calendar (se, 3 dated for the target date, added SVOL_A; not eligible), Euronext Oslo (0).
- **Options:** null in all ten markets. Europe runs in the anchor-less regime (ρ=+0.073, p=0.45 over 104 events on the sealed corpus).
- **Short register:**
  - The AMF register resolved (as of 2026-12-08, 80 rows) but does not name Pullup. That is a truncated zero, not an anchor: **0 of 1 names have `anchor_covered: true`**.
  - The lean of +0.70 therefore comes from the run-up alone.
  - The lean's weights are priors borrowed from the US runs and measured nowhere in Europe.
- **Spain / Poland:** 0 names. **Germany:** 0 names.
- **history.basis:** ALPUL `estimated_from_cadence`. That is a scale, not a record of dates.
- **lean_vs_free_control_rho:** the most recent resolved European run on disk is 2026-10-16, where se read 0.60. No run since then carries a resolved file.
- **already_public / new_in_release:** not applicable, because there is no print in the window.
- **Conviction floor:** no name is above 2.8. Over the whole US sample, the sign was a coin flip below the floor.
- One day is not a result, and this day has no result at all.

## Execution (IBKR)

`ibkr_trade.py handoff` refused because the panel was not scored. With 0 packs there is no `edge-scores-panel.json`, and I did not write one by hand. So no `ibkr-handoff.json` exists for today and the executor server has no book to buy. The 15:35 Amsterdam sell-flat runs on the server independently of this session.

---
This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
