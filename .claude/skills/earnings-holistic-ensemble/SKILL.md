---
name: earnings-holistic-ensemble
description: Stage H-ENS. Every frozen stage H playbook version (hp.v1 to hp.v5) researches the same US earnings names, one holistic-researcher per name and version, and ensemble.py aggregates them into one view per name - each version read on its own scale, versions with identical text voting once, weighted by their measured strength once enough of it exists, and a call marked strong only when the ensemble leans far and at least four of five versions agree. Writes to edge-holistic-ensemble/, never touches stage H's playbook, and places no orders. Use when asked to run stage H-ENS, the holistic ensemble, or all stage H versions together.
---

# Stage H-ENS: every stage H playbook on the same names

Built 2026-12-22 on the operator's request: a copy of stage H that runs playbook versions
hp.v1 to hp.v5 side by side and aggregates them on their strengths and on how far they
agree. It answers two questions stage H cannot:

1. **Do the versions differ on the same names?** Stage H ran each version on different
   days, so its per-version scores are mixed up with the days they ran on. Here every
   version sees every name.
2. **Does agreement between versions carry information?** hp.v5 is a revert to hp.v3
   (same text, new header), so those two are two independent runs of one text. How
   often they disagree is the noise floor any "the versions agree" claim has to beat.

Read `CLAUDE.md` first. This stage is a sibling of stage H
(`.claude/skills/earnings-holistic-research/SKILL.md`), not an overlay: follow the steps
below. Config: `config/pipeline.yaml` `edge_holistic_ensemble`. Script:
`researcher_holistic/scripts/ensemble.py` (its docstring holds the aggregation rule,
`ens.v1`).

## Standing rules

- Write ONLY to `<RUN>/edge-holistic-ensemble/`, plus, in step 5 only,
  `researcher_holistic/analysis/ensemble/` through `ensemble.py` (never by hand).
- **Never touch stage H.** Do not read or write `<RUN>/edge-holistic/` before step 4,
  never edit anything under `researcher_holistic/playbook/`, never run `holistic.py
  revise` or the reflector. The member playbooks are the frozen files in
  `playbook/versions/`; `pick` refuses if one has moved.
- **No orders.** No `alpaca_trade.py` call of any kind, not `mode`, not `plan`, not
  `status`.
- **The researchers are blind**: to stage E-P's hunts and panel, to stage H, to each
  other, to which version they are, and to your view. Each gets only its brief.
- `export EARNINGS_DATA_BRANCH=main` before every `scripts/publish.sh`.
- Never fabricate a number. Every company-specific figure carries a URL or is unavailable.
- Provenance `US-HE`, versions `us-holistic-ensemble.vN`, aggregation `ens.vN`: never pool
  with stage H, and never judge a member here on stage H's numbers or the reverse.

## 0. Clock, run, heartbeat

```bash
date -u
python3 scripts/run_paths.py --json
git pull --ff-only origin main || true
```

Anchor on New York time. If it is past **15:00 ET** there is no time to research: write
a run-log line, run step 5 only, publish.

```bash
python3 scripts/run_log.py --date <D> --heading "Holistic ensemble — <D> — STARTED" --line "<plan>"
EARNINGS_DATA_BRANCH=main scripts/publish.sh "holistic ensemble: started for <D>"
```

## 1. The names: stage E-P's sweep

```bash
python3 researcher_holistic/scripts/ensemble.py pick --run <RUN>
```

It takes the sweep-confirmed names by `hunt_priority` (cap `max_names`, 8), freezes one
copy of every member playbook into the run as `playbook-a.md` … `playbook-e.md` (a = hp.v1
… e = hp.v5), records the weights in force and writes `pick.json`. Never re-draw or swap a
name.

If it exits 3, stage E-P's sweep is not on main yet (it normally lands 13:20-13:35 ET).
Pull again every five minutes until 14:15 ET. If it is still absent, run stage E's skill
steps 0 to 2 (`.claude/skills/earnings-edge-hunt/SKILL.md`: `edge_universe.py`,
`priced_in.py`, one `edge-sweep` agent) into `<RUN>/edge-holistic-ensemble/source/` and
call `pick --run <RUN> --source <RUN>/edge-holistic-ensemble/source`. Say so in the run
log. An empty sweep is an empty day: log it, run step 5, publish.

```bash
python3 scripts/provenance.py stamp --run <RUN>/edge-holistic-ensemble --market US-HE --orchestrator-model "<model>"
EARNINGS_DATA_BRANCH=main scripts/publish.sh "holistic ensemble: names for <D>"
```

## 2. The researchers

One `holistic-researcher` per (name, member). For each:

```bash
python3 researcher_holistic/scripts/ensemble.py brief --run <RUN> --ticker <T> --member v1|v2|v3|v4|v5
```

and pass that text as the whole prompt, nothing else.

- **Launch all five members of a name in the same wave**, so no version gets more clock
  on a name than another. Order names amc first, then bmo, then by priority.
- At most **10 launches per orchestrator turn** (two whole names) and about 10 in flight;
  the search budget is shared per turn. End your turn and launch the next names when a
  notification wakes you.
- **If `holistic-researcher` is "not found"**, launch `general-purpose` with
  `.claude/agents/holistic-researcher.md`'s body pasted above the brief and `model: opus`.
  Record it in the run log.
- A hand-back reporting a refused search, or `search_complete: false`, is unfinished.
  Relaunch it once in a later turn if it can still finish before 15:35 ET; relaunch only
  that member, never the whole name.
- Stage H fires at 14:15 ET with its own 2 researchers per name. If researchers start
  coming back with rate-limit errors, launch fewer per turn rather than more.
- Publish after each wave lands.

## 3. Collect and aggregate, before the close

At 15:45 ET at the latest, whatever has returned:

```bash
python3 researcher_holistic/scripts/ensemble.py collect --run <RUN>
python3 scripts/update_index.py
EARNINGS_DATA_BRANCH=main scripts/publish.sh "holistic ensemble: views for <D>"
```

`collect` validates each hunt as stage H does (unfinished, contaminated, invalid or late
files are not scored), aggregates per name and writes `ensemble.json` and `note.md`. This
publish must land before 16:00 ET: a view written after the entry is not a forecast.

## 4. Compare, after the publish

Only now read `<RUN>/edge-holistic/recommendations.json` and
`<RUN>/edge-panel/edge-scores-panel.json` if they exist, and append to `note.md` one table:
per name, the ensemble (pct, side, agreement), stage H's evolving and control `p_up`, and
E-P's `panel_pct_signed` and `selected`. Add one line per name where the ensemble and E-P
disagree in sign, and say whether stage H's two arms matched this stage's hp.v5 and hp.v1
members (same texts, independent runs). Publish.

## 5. Score the past

```bash
python3 researcher_holistic/scripts/ensemble.py resolve
python3 researcher_holistic/scripts/ensemble.py evaluate
```

`evaluate` writes `analysis/ensemble/evaluation.{json,md}` and `weights.json`, the
weights the NEXT run uses. Weights stay equal until every text group has 30 resolved names
over 5 run days here; from then on they move in [0.5, 1.5] by the paired t of each group
against the others. Never edit `weights.json` by hand.

```bash
python3 scripts/run_log.py --date <D> --heading "Holistic ensemble — scoring" --line "<resolved n, weights mode, strong calls so far>"
EARNINGS_DATA_BRANCH=main scripts/publish.sh "holistic ensemble: scoring for <D>"
git fetch origin main && git log --oneline -1 origin/main
```

## The closing reply

The `note.md` table (every name: ensemble pct, side, agreement, the five members' p_up,
strong), the comparison with stage H and E-P, then the scoring step: resolved names, the
v3/v5 reproducibility line, the strong calls so far, and the weights mode for tomorrow.
Say when a sample is too small. This is a forecasting exercise over public information,
not investment advice.
