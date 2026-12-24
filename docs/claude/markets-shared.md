# What the non-US stages share

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1298-1323 -->
**Stages EU, J, AU and CA run the same four-model panel since 2026-10-08 (operator's
instruction), on their OWN hunts; the US stages are untouched.** After `edge_score.py`
each skill runs step 4p from `config/market-panel-step.md`: `scripts/market_panel.py
packs` strips the hunters' sizes into blind packs that name each name's own hunter
definition and lessons file, four judges size them in one wave, and `market_panel.py
score` combines them through `panel_score.py` with the frozen `edge_panel` rules (3 of 4
in their own top 20%; the market panels kept this selection when stage E-P moved to the
mean percentile on 2026-10-14, and report the same per-judge percentiles), writing `<RUN>/edge-scores-panel.json` beside the key and a
`panel` block into `provenance.json`. Four things differ from stage E-P and each is
deliberate. **The hunters are not swapped for a searcher**, so each stage's `impact_sum`,
prompt version and resolved series carry on unbroken; the four-model re-judge the rules
were measured on judged ordinary hunter evidence, including 77 non-US names. **The judges
are a second set, `panel-judge-intl-*`, generated from `config/panel-judge-intl.md`**,
because the E-P judges may open only the US hunter definition; the E-P judges are
byte-identical. **Each market keeps its own history**
(`researcher_<market>/analysis/panel-history.json`), seeded once with a frozen copy of the
E-P history so every member has a scale on day one; nothing writes the E-P history.
`panel_score.score()` gained `history` and `stage` keywords for this, and an E-P day
rescores identically. **`expected_edge_pct` is null off the US**, because the +6.7% prior
is a mostly-American development number. What the re-judge said, and nobody should
forget: the judges ranked Europe BETTER than the live hunt (ρ +0.33/+0.34 on 48 names)
and Japan + Australia WORSE for every arm (−0.25 to −0.31 on 29); Canada had nothing
resolved. `market_panel.py resolve` writes `panel-resolved.json` after the market's own
resolver, `pool` pools it; judge it only pooled. The Routines were NOT re-pasted: each
prompt only invokes its skill, so the step reaches them through `main`.

<!-- old CLAUDE.md lines 1341-1351 -->
**Every non-US stage screens at $100k a day since 2026-10-01 (operator's instruction).**
Stages J (¥15m, was ¥30m), EU, CA and AU dropped their median 20-day turnover floor from
$200k to $100k, in `config/pipeline.yaml` AND in each `*_universe.py` default, because the
scripts read the argparse default and not the config. Stage E (`min_dollar_volume_usd`) and
stage R stay at $200k, so **the US and non-US universes are no longer cut on one number**:
a cross-market comparison must re-cut both sides at $200k to be like for like, and every
universe file already records its own `min_turnover_usd` / `min_turnover_jpy`. Every name
the move adds sits below the band where a short register resolves, so `by_anchor_covered`
is the first split to read on any pooled non-US number. Paragraphs below that say "$200k"
for those four stages describe the floor they were built and validated on.

