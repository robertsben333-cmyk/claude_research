# Repository layout

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1164-1165 -->
## Where things go

<!-- old CLAUDE.md lines 2219-2341 -->
**The five stage 0–4 pipeline Routines were disabled on 2026-09-18** at the operator's
request, and the stage table's claim that they "do not currently exist" was wrong before
that: all six were enabled and firing. They are disabled now, not deleted. Stage E is
untouched and still runs.

**One folder per experiment, since 2026-09-10.** `edge/` is stage E, `archive/backtest/` is the
sealed backtest, `archive/claude_naive/` is stage N. `scripts/` holds only what the pipeline
stages share, plus four forwarding shims described below. Nothing about an experiment
lives in `docs/` any more; `docs/ROUTINES.md` is all that is left there, because it covers
every Routine rather than one stage.

```
researcher_us/                         stage E — see researcher_us/README.md
  EDGE_ANALYSIS.md  EXECUTION.md       what the runs establish; the Alpaca contract
  scripts/                             the stage's own tools
  analysis/                            everything those tools generate
  routine-prompts/                     the text pasted into the Routines, by hand
dashboard/                             the standing performance record and the one
  update.sh  scripts/  data/  LOG.md   reading surface — see dashboard/README.md
  dashboard.html                       open it from disk; rebuilt by update.sh
  scripts/build_markets.py             stage EU/J/AU/CA into data/markets.json, for
                                       the four order-less market tabs
.github/workflows/dashboard.yml        the same rebuild in CI + GitHub Pages, for the
                                       copy that is fetched rather than opened
edge -> researcher_us                  SYMLINK. The live Routine prompt names edge/
                                       paths and cannot be edited from a session.
researcher_japan/                      stage J — see researcher_japan/README.md
  scripts/                             jp_universe, jp_positioning, jp_priced_in,
                                       jp_resolve
  routine-prompts/                     the text in the stage J Routine
  LESSONS.md                           deliberately empty until a run resolves
researcher_australia/                  stage AU — see researcher_australia/README.md
  scripts/                             au_market (the Sydney date shift, the trading
                                       calendar, the three headline classifiers),
                                       au_positioning, au_priced_in, au_resolve
  SUBMARKET.md                         why Australia and not Canada, with the counts
  routine-prompts/                     the text in the stage AU Routine
  LESSONS.md                           deliberately empty until a run resolves
researcher_reversal/                   stage R — see researcher_reversal/README.md
  README.md                            phase 0's answer, with every caveat that goes
                                       with it. Read it before quoting any number
  scripts/                             rev_market (bars, Corwin-Schultz, permutation),
                                       rev_harvest + rev_backtest (phase 0),
                                       rev_universe, rev_forward (the measured source
                                       table and what is still scheduled),
                                       rev_priced_in, rev_resolve
  analysis/                            phase0-base-rates.json and the 11,235 selected
                                       rows it was computed on, checked in so the
                                       report is auditable without refetching
  routine-prompts/                     the text to paste, NOT yet installed anywhere
  LESSONS.md                           deliberately empty until a run resolves
researcher_ipo/                        stage IPO — see researcher_ipo/README.md
  scripts/                             ipo_market (calendar, deal pages, SPAC filter,
                                       the lock-up date rule), ipo_universe,
                                       ipo_priced_in, ipo_resolve, ipo_backtest (phase 0),
                                       ipo_synth (validation only)
  analysis/                            phase0-base-rates.json + rows, panel-history.json,
                                       validation/; cache/ is gitignored
  routine-prompts/                     the text to paste, NOT yet installed anywhere
  LESSONS.md                           deliberately empty until runs resolve
researcher_holistic/                   stage H — see researcher_holistic/README.md
  playbook/                            the self-revising approach: current.md, control.md
                                       (frozen), versions/, changes.jsonl, CHANGELOG.md
  scripts/holistic.py                  pick, brief, collect, resolve, evaluate, revise
  analysis/                            outcomes.json, evaluation.json/.md
  routine-prompts/                     the text for the Routine the operator creates
researcher_europe/                     stage EU — see researcher_europe/README.md
  scripts/                             eu_market (incl. CAPABILITY), eu_universe,
                                       eu_positioning, eu_priced_in, eu_archive,
                                       eu_resolve, eu_sheet, eu_pdftext
  SUBMARKET.md                         why these markets pooled, with the counts behind
                                       it; section 10 is the 2026-09-19 expansion
  routine-prompts/                     the text in the stage EU Routine
researcher_canada/                     stage CA — see researcher_canada/README.md
  SOURCES.md                           what is reachable in Canada and what is not
  scripts/                             ca_sources (incl. CAPABILITY), ca_market,
                                       ca_universe, ca_priced_in, ca_resolve,
                                       ca_measure, ca_synth_hunts, ca_smoke
  analysis/short-register/             one snapshot per run; makes the change computable
  analysis/validation-2026-08-13/      the synthetic end-to-end validation
  routine-prompts/                     the text in the stage CA Routine
  LESSONS.md                           deliberately empty until a run resolves
archive/                               retired 2026-09-18 — see archive/README.md
  backtest/                            the sealed backtest, arms A/B/C + edge-corpus
  claude_naive/                        stage N, disabled 2026-09-09
  pipeline/<YYYY>/<MM>/<date>/         stages 1-4's output, day by day
  pipeline/LEDGER.md PREDICTIONS.*     the forecast ledger and the flat prediction table
scripts/market_panel.py                the four-model panel for EU/J/AU/CA (packs, check,
                                       score, resolve, pool); procedure in
                                       config/market-panel-step.md
scripts/                               shared: run_paths, publish, run_log, get_earnings,
                                       build_predictions, update_index, validate_stage,
                                       synthesize, smoke_test, provenance — and four shims
config/pipeline.yaml                   one config for all of it
config/prompt-versions.json            every hunter prompt version, from git; see
                                       "Every prediction carries its prompt version"
.claude/{agents,skills}/               where the harness looks; cannot move

research/analyses/                     cross-cutting analyses, one folder per question,
  README.md                            indexed in its README (re-judges, portfolio
                                       simulator, judge lab, prompt trial). Not read
                                       by any stage; the daily globs skip it
research/<YYYY>/<MM>/<YYYY-MM-DD>/
  00-universe.json  00-universe.md      stage 0 — still written every day
  edge/                                 stage E's run for that day
  _run-log.md                           appended by every stage
  01-* 02-* 03-panel/ 04-* 05-*         stages 1-4, MOVED to archive/pipeline/ on
                                        2026-09-18. Do not write them again.
INDEX.md         rolling archive index (generated — never hand-edit)
```

`archive/pipeline/PREDICTIONS.csv` is the file to open when the question is "what did the
retired pipeline call, and what happened". It joins the triage scores, the dossier's
preliminary read, the panel synthesis and the realised outcome into one flat table.
`scripts/build_predictions.py` still builds it from `research/`, which now holds none of
those files, so it would write an empty table over a frozen one. Leave it alone.

Never invent a path. Always resolve with:

```bash
python3 scripts/run_paths.py --json
```

