# Stage IPO

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1193-1220 -->
**Stage IPO was built on 2026-10-09: `researcher_ipo/`.** The operator asked for another
US routine on IPOs with stage E-P's approach. It hunts two events: the **debut** (window:
the FIRST TRADE, the opening cross, to that day's close; the offer-to-open pop is
recorded and ranks nothing, because nobody here gets an allocation) and the **lock-up
expiry** (window: the open to the close of the first session after Nasdaq's expiration
date). The quiet-period expiry was left out on the operator's choice. Phase 0
(`researcher_ipo/analysis/phase0-base-rates.json`, 751 priced deals 2024-09 to 2026-10,
318 SPACs out) measured both windows before any agent existed: **debuts median −0.48%
first trade to close (189, 42% up), lock-ups median +0.32% open to close (137, 55% up),
and the textbook lock-up sell-off is not in that window.** The pop (median +11.1%, t 8.2)
ranks the session at ρ +0.01 and nothing else known before the cross ranks it either, so
there is no free control to beat. **0.81 events a session**, so a within-day ρ mostly
does not exist and the stage is judged POOLED on moves net of IWM
(`ipo_resolve.py --pool`). The panel runs through `scripts/market_panel.py --market IPO`
with its OWN judges, `panel-judge-ipo-*` from `config/panel-judge-ipo.md` (told the
window is intraday, so they do not size the pop), and a **60-name** history window.
**Each judge's top 20% starts from our own estimate (operator, 2026-10-10, to be
refined)**: E-P's sizes × 0.674, the ratio of the IPO windows' median |move| (3.70%) to
stage E's (5.49%), seeded as 60 quantiles so day one reads Opus 5 1.42, Opus 5.5 0.97,
Sonnet 5.5 0.85, Fable 5.1 1.04 (`ipo_hunt.panel_seed`); debuts and lock-ups share it. IPO runs
are kept out of `score_report.py`'s percentile reference: an intraday window is not on
an earnings scale. The baseline's EDGAR block is cut at the event date, so a validation
or backfill run cannot hand a hunter a later filing. Validated end to end on 2026-08-05
with SYNTHETIC findings (`researcher_ipo/analysis/validation/`). **Its Routine is
`trig_0151AcWhPPsmpobGGeDQ1JbA`** (see the stage table; it stores no MCP connectors and
empty `sources`, like stages CA and R, so step 0 clones the repo itself); the dashboard
has no IPO tab yet. See `researcher_ipo/README.md`.

