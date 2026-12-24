# Shared rules: the full text and the incidents behind them

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 2342-2489 -->
## Rules that apply to every stage

**Every prediction carries its prompt version and model (since 2026-10-01).** Each hunt
skill runs `python3 scripts/provenance.py stamp --run <RUN> --market <M>` before its
hunters, writing `<RUN>/provenance.json`: the stage's prompt version (`jp.v5`,
`eu.v7`, `us.v8`), the exact hunter-definition blob, the model its alias serves, and the
blobs of LESSONS, the shared core and the skill. Every earlier run was backfilled from
git as of its seal time (`basis: backfilled_from_git`). Versions are DERIVED, not typed:
`config/prompt-versions.json` is built by `scripts/provenance.py registry` from main's
first-parent history plus the working tree, and **the smoke test fails if a live hunter
definition is not registered — so after editing any hunter, run `registry` (it needs
`git fetch --unshallow origin`) and commit the file.** A version edited on a branch is
`pending_merge` until main carries it; re-run `registry` after the merge so its
`from_utc` is the merge time. The model is inferred from the alias timeline in
`provenance.py` (`opus` → claude-opus-5 until 2026-09-22 18:56 UTC, claude-opus-5-5 from
19:09) unless a run recorded it. The dashboard shows the version on every row, filters
on prompt and model as two separate selectors on every market, and puts versions side by side on the Versies tab. **Never pool
two versions to judge either one.**

**`scripts/publish.sh` pushes to `main`, not to your branch.** `BRANCH="${EARNINGS_DATA_BRANCH:-main}"`
is deliberate: a Routine session's job is to put the day's research on the data branch, and
every stage's closing step depends on it. It is a trap for a *development* session working
on a feature branch, which will push its work-in-progress to `main` without meaning to —
that happened on 2026-09-19 and put three of stage EU's four tasks on `main` unreviewed
(harmlessly: `main` stayed a strict ancestor of the branch and nothing outside
`researcher_europe/`, the three Europe hunters, the Europe skill and the `europe_hunt`
config block was touched, so the live stage E was unaffected). If you are building rather
than running a stage, use plain `git commit` and `git push origin <your branch>`, or set
`EARNINGS_DATA_BRANCH` first. Do not change the default; the Routines depend on it.

**Publish or it never happened.** These sessions are ephemeral containers. Work that is
not committed and pushed is destroyed when the session ends. Every stage ends with:

```bash
python3 scripts/update_index.py
scripts/publish.sh "stage <n>: <what> for <YYYY-MM-DD>"
```

Stage 2 publishes after *each dossier*, not once per batch and not once at the end. A
run really did die partway through a batch; the names already pushed survived and the
rest were lost.

**Leave a heartbeat before you spend anything.** Any stage that is about to spawn
subagents first appends a `— STARTED` section to the run log and publishes it:

```bash
python3 scripts/run_log.py --heading "Stage <n> — <name> — STARTED" --line "<the plan>"
scripts/publish.sh "stage <n>: started for <YYYY-MM-DD>"
```

One cheap commit, and it is the only thing that distinguishes *a Routine that never
fired* from *a session that fired and was killed on its first subagent*. Those have
completely different fixes. Stage 2 published nothing on four consecutive days
(08-08 through 08-12) and, with no heartbeat, the most stage 3 could conclude was
"stage 2 never ran, or ran and failed before completing its first name."

**Append to `_run-log.md`, never rewrite it.** Each stage adds its own section, and
`scripts/run_log.py` is the safe way to do it. The run log is how a later stage — and
you, tomorrow — finds out that something upstream went wrong.

**Timestamp in UTC.** Sessions guess their local offset wrong: run-log entries have
claimed 11:08 CEST for work that committed at 08:45 CEST. `scripts/run_log.py` stamps
UTC for you. `date` inside the container is reliable; what is *not* reliable is a long
session's own sense of what day it is. A session can be interrupted and resumed days
later in a fresh container, and the date it was told at startup goes stale without
anything announcing it — that happened here across 08-13 to 08-17 and produced a
confidently wrong timeline. Re-read the clock whenever the date matters, and
cross-check it against `list_triggers` before concluding a stage is late.

**A missing day is not always a failed stage.** If a whole day is absent from
`research/`, check `list_triggers` before reading anything in this repo: on 08-14 and
08-17 the Routines did not fire at all, and a Routine that never fires leaves no
heartbeat, no log, and no directory to find. See `docs/ROUTINES.md`, "The fourth fault".

**Resume, do not restart.** Routines get re-run and sessions get retried. Before doing
expensive work, check whether the output already exists and skip it.

**Never fabricate a number.** Every company-specific figure carries a source URL, or is
marked `unavailable`/`null`. This applies to prices, implied moves, consensus estimates,
short interest, insider transactions, and historical reactions. A missing anchor
correctly lowers confidence downstream; an invented one corrupts everything after it.

**Validate before publishing:**

```bash
python3 scripts/validate_stage.py shortlist|panel|advice <path>
```

If you change a skill, an agent definition, or `scripts/synthesize.py`, run
`python3 scripts/smoke_test.py` before pushing. It checks the whole chain against
synthetic data with no model calls.

**Respect the budget.** `config/pipeline.yaml` sets subagent caps per stage. When a
stage would exceed its cap, shed scope using `budget.degrade_order` and record what you
shed. Half a pipeline that finishes beats a full one that gets cut off.

## Independence of the persona panel

The seven personas in stage 3 must never see each other's verdicts, nor the stage 2
dossier, nor your own view. They receive only the Phase-0 anchors: ticker, company,
window, session, spot, implied move, historical realised moves.

Their disagreement is the entire signal. `scripts/synthesize.py` reads the spread of
their scores as `disparity` and lowers certainty when they diverge — so a panel that has
been allowed to converge produces a confident number that means nothing. The persona
agent definitions deliberately have no file-reading tools; do not work around that.

## Network

`WebSearch` works. `WebFetch` may be blocked for financial domains depending on the
environment's egress policy, and `curl`/`requests` from Bash may be blocked too.

When a fetch is blocked: fall back to `WebSearch` snippets, cite the source URL, mark the
datum `snippet_only`, and record the unreachable domain in the run log. Do not disable
TLS verification and do not try to route around the proxy.

**SEC's contact address comes from `SEC_USER_AGENT`, since 2026-11-16.** SEC wants an
address in the User-Agent, and an address is personal data, so no script holds one:
`researcher_us/scripts/sec_contact.py` reads the variable from the environment and never
prints it. Without it `data.sec.gov` and the EDGAR company lookup still answer, so tickers
map to CIKs and 8-K history reads, while `www.sec.gov` answers 403: a foreign issuer's 6-K
history in `priced_in.py`, the filing reads in `session_resolve.py` and the V2 shadow
`collect` then say so in what they write instead of reporting an empty record. Set it in
every environment a US Routine runs in, stage E-P's on the other account included. Until
that day three scripts carried a personal address, and a privacy hook that refuses to run
such a script stopped stage E-P v3b before its sweep on its first fire.

If `scripts/get_earnings.py` exits 2 with `status_reason: network_blocked`, the
environment is the problem — the Routines should be pointed at an environment with full
network access. Flag it in the run log rather than quietly degrading every day.

## Conventions

- Money in USD. Moves in percent. Dates ISO `YYYY-MM-DD`. Timestamps UTC with the zone.
- `session` is `"amc"` or `"bmo"`, lowercase, everywhere.
- `direction_score` −100…+100 · `prob_up` 0…100 · `reversal_risk` 0…100, always separate
  from direction.
- Calls are exactly: `Strong Up`, `Lean Up`, `Neutral / No Edge`, `Lean Down`,
  `Strong Down`.
- Every deliverable ends with the disclaimer in `config/pipeline.yaml`.

## This is research, not advice

The output is a forecasting exercise over public information. It is not investment
advice and must not be presented as such. Keep the disclaimer on every deliverable and
keep certainty claims honest — the calibration ledger in `LEDGER.md` exists to check
exactly that.

