# Stages 1 to 4, retired 2026-09-18

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1-29 -->
# claude_research — daily earnings pipeline

This repository runs one thing: a daily research pipeline over US companies reporting
earnings between today's close and tomorrow's open. Each stage is fired by a scheduled
Routine into a **fresh session** that knows nothing except this file and the repo
contents.

If you are a Routine session, read this whole file before doing anything.

## STOP — stages 1, 2, 3 and 4 were retired on 2026-09-18

**If your Routine prompt names `earnings-triage`, `earnings-deep-dive`,
`earnings-panel-advice` or `earnings-calibration`, do not run it.** Append one line to
that day's `_run-log.md` saying the stage is retired, publish, and end the session.
Their Routines still fire because a session cannot disable a Routine it did not create,
so this file is the only thing that stops them. Do not re-create the folders they used
to write.

The measurements are in `archive/README.md`. In one line each: stage 2's preliminary
read went 39 of 75 on direction, which is worse than shorting the same names blind;
stage 3 produced 21 Neutrals and one wrong call in 22 panels because its ±25 threshold
sits above anything a seven-way average can reach, and its hidden signed consensus was
right 6 times in 22; stage 4's headline hit rate turned out to be a restatement of
whether the option-implied move was broken.

**Stage 0 and stage E still run**, and stage E is still placing money. **Correction, 2026-10-19: stage E's Routine is stopped and stage E-P is the only stage connected to Alpaca** (see its row in the table). Everything below
about the edge hunt, the execution path and the exit modes is live. The stage 1 to 4
material below is kept because the live stages reference it, not because it runs.

