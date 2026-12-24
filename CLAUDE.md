# claude_research

Daily research runs over companies about to report earnings, plus a few related events
(IPOs, big losers). Each stage is fired by a scheduled Routine into a fresh session that
knows only this repository. The output is a forecasting exercise over public information,
not investment advice.

This file holds what every session needs. Everything about one stage lives in its skill and
in the document named in the table below. Read those for your own stage and skip the rest.

## Start here

1. Find your stage in the table. If your prompt names a retired skill, append one line to
   the day's `_run-log.md` saying the stage is retired, publish, and stop. Those skills are
   `earnings-triage`, `earnings-deep-dive`, `earnings-panel-advice` and
   `earnings-calibration`; see `docs/claude/retired-stages.md`.
2. Read the documents in the "Read first" column.
3. Invoke the skill your prompt names and follow it. Later stages read the files earlier
   stages wrote, in the shapes the skills specify, so a different workflow breaks them.

| Stage | Skill | Orders | Read first (`docs/claude/`) |
| --- | --- | --- | --- |
| 0 universe | `earnings-universe` | no | none |
| E US hunt | `earnings-edge-hunt` | Routine stopped | `us-edge.md`, `us-execution.md` |
| E-P US panel | `earnings-edge-panel` | **live and paper** | `us-panel.md`, `us-execution.md` |
| E-PX amc exit | none, prompt only | **live and paper, sells** | `us-execution.md` |
| X "Close AMC" | none, prompt only | **sells** | `us-execution.md` |
| E-PF, E-P v3b, E-PI | `earnings-edge-panel-fable`, `-v3b`, `-intraday` | no | `us-panel.md` |
| D deep research | `earnings-deep-research` | no | `us-panel.md` |
| M morning exit review | `earnings-morning-exit` | no | none |
| H, H-ENS holistic | `earnings-holistic-research`, `-ensemble` | no | `researcher_holistic/README.md` |
| IPO | `researcher-ipo-hunt` | no | `ipo.md` |
| R reversal | `researcher-reversal-hunt` | no | `reversal.md` |
| EU Europe | `researcher-europe-hunt` | **via the operator's server** | `europe.md`, `markets-shared.md` |
| J Japan | `researcher-japan-hunt` | no | `japan.md`, `markets-shared.md` |
| AU Australia | `researcher-australia-hunt` | no | `australia.md`, `markets-shared.md` |
| CA Canada | `researcher-canada-hunt` | no | `canada.md`, `markets-shared.md` |
| P performance | `edge-performance` | no | `dashboard.md`, `us-edge.md` |

Also in `docs/claude/`: `stage-register.md` (Routine ids, crons, build history and versions
per stage), `repo-layout.md` (what is in which folder) and `rules-background.md` (the
incidents behind the rules below). Look something up there when you need it.

When sources disagree, the order is: `config/pipeline.yaml`, then the skill, then these
documents. In the documents a later date wins. The authority on schedules is
`list_triggers`, with one exception: stage E's Routine and "Close AMC" live on another
account and are never listed here, so their absence means nothing.

## Orders

Only a stage marked in the "Orders" column may cause a trade, and only through the calls its
skill or prompt names. Every other stage runs no broker script in any form, status calls
included. Switches, limits and accounts are in `config/pipeline.yaml` (`execution`,
`edge_panel`, `execution_eu`); only the operator changes them.

## Rules for every stage

**Every number has a source.** Company-specific figures carry a source URL or are marked
`unavailable`/`null`. That covers prices, implied moves, consensus, short interest, insider
trades and past reactions. A missing anchor correctly lowers confidence; an invented one
corrupts everything after it.

**Blind means blind.** Give a judge the packs file and its output path, nothing else. A
persona in the retired panel got only the Phase-0 anchors. Their disagreement is the signal,
so never show one the hunts, another's output or your own view.

**An unfinished search is not research.** A searcher refused by a budget, usage or rate
limit writes `search_complete: false`, and the name is not rankable until it is redone.

**Leave a heartbeat before spending anything.** It separates a Routine that never fired from
a session that died on its first subagent:

```bash
python3 scripts/run_log.py --heading "Stage <n> — <name> — STARTED" --line "<the plan>"
scripts/publish.sh "stage <n>: started for <YYYY-MM-DD>"
```

**Publish, or it never happened.** The container is destroyed at the end of the session.
Publish partial work as you go, and end every stage, an empty or failed one included, with:

```bash
python3 scripts/update_index.py
scripts/publish.sh "stage <n>: <what> for <YYYY-MM-DD>"
```

`publish.sh` pushes to `main` by design. If you are developing rather than running a stage,
use `git commit` and `git push origin <your branch>` instead.

**Append to `_run-log.md` with `scripts/run_log.py`, never rewrite it.** It is how later
stages learn that something upstream went wrong. Report missing files, refused tools and
unreachable sources there, plainly.

**Read the clock.** Use `date -u` whenever the time or date matters; a session's own sense of
time drifts, and some prompts quote old UTC times. Log in UTC.

**Resume, do not restart.** Check whether the output exists before doing expensive work.

**Stay within the caps** in `config/pipeline.yaml`. If a stage would exceed them, shed work
in the order given by its `degrade_order` and log what you shed. A smaller run that finishes
beats a full one that is cut off.

**Never pool two prompt versions, models or stages to judge one of them.** Every run is
stamped by `scripts/provenance.py`. One day is an anecdote.

## Changing the repository

- Run `python3 scripts/smoke_test.py` before pushing a change to a skill, agent or script.
- Hunters, searchers and judges are generated. Edit the source in `config/`, run
  `python3 scripts/sync_hunter_core.py`, then `python3 scripts/provenance.py registry` (it
  needs `git fetch --unshallow origin`) and commit `config/prompt-versions.json`. Re-run
  `registry` after the merge.
- Keep the `edge` symlink and the shims `scripts/edge_score.py`, `edge_universe.py`,
  `priced_in.py` and `alpaca_trade.py`: live Routine prompts name those paths.
- `update_trigger` refuses a Routine a person created. For those, change the prompt text in
  the repo and ask the operator to paste it.
- Resolve paths with `python3 scripts/run_paths.py --json` rather than inventing them.
- History, measurements and decisions go in the stage's document or README, not here. This
  file is loaded into most subagents, so it names no ticker and quotes no result: a hunter
  who has read an outcome cannot forecast it. The smoke test caps it at 200 lines.

## Network

`WebSearch` works. `WebFetch`, `curl` and `requests` may be blocked for some domains. When a
fetch is blocked, use `WebSearch` snippets, cite the URL, mark the datum `snippet_only` and
log the domain. Do not disable TLS verification or route around the proxy. If
`scripts/get_earnings.py` exits 2 with `network_blocked`, the environment is the problem: say
so in the run log.

SEC wants a contact address, read from `SEC_USER_AGENT` by
`researcher_us/scripts/sec_contact.py`. Without it `www.sec.gov` answers 403. No script holds
an address.

If Nasdaq's calendar does not answer, `edge_universe.py` tries Finnhub (`FINNHUB_API_KEY`) and
then FMP (`FMP_API_KEY`). Say in the note which source was used.

## Conventions

- Money in USD unless the stage's market says otherwise, moves in percent, dates
  `YYYY-MM-DD`, timestamps UTC.
- `session` is `"amc"` or `"bmo"`, lowercase.
- `direction_score` runs −100 to +100, `prob_up` and `reversal_risk` 0 to 100; reversal risk
  stays separate from direction.
- Every deliverable ends with the disclaimer in `config/pipeline.yaml`.
