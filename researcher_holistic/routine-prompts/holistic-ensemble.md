# Stage H-ENS Routine prompt: every stage H playbook on the same names

**Installed 2026-12-22 16:50 UTC as `trig_0112UfozNCKxwgzDxzyTp3aN`** (created from the project thread; runs as a new project thread with the project's model, so the model row below is not pinnable there). Keep this text in step with the Routine.

| setting | value |
| --- | --- |
| Name | Stage H-ENS — US holistic ensemble, hp.v1-v5 (no orders) |
| Schedule | weekdays 13:40 **America/New_York**: `CRON_TZ=America/New_York 40 13 * * 1-5` |
| Model | Opus 5.5 (`claude-opus-5-5`); read it back |
| Session | a fresh session per fire |
| Environment | "full env" (full network access) |
| Repository | `robertsben333-cmyk/claude_research`, branch `main`, push access (step 0 clones it if absent) |
| Connectors | none needed |

Why 13:40 New York: stage E-P fires at 13:06 and publishes its sweep at about 13:20-13:35 ET;
this stage needs only that sweep and its sealed baselines. Starting before stage H (14:15)
gives five researchers per name the clock they need: 8 names x 5 = 40 researchers, about
four turns of ten, before the 15:35 ET research stop. Must be on `main` before it fires.

---

```text
Run stage H-ENS: every stage H playbook version (hp.v1 to hp.v5) on today's US earnings names, aggregated.

0. GET THE REPO. If /home/user/claude_research/CLAUDE.md does not exist:
   - add_repo with owner robertsben333-cmyk, repo claude_research, access push
   - git clone --depth 1 -b main https://github.com/robertsben333-cmyk/claude_research /home/user/claude_research
   - register_repo_root on that directory
   Then verify that .claude/skills/earnings-holistic-ensemble/SKILL.md, .claude/agents/holistic-researcher.md, researcher_holistic/scripts/ensemble.py and researcher_holistic/playbook/versions/hp.v1.md to hp.v5.md exist, and that `python3 researcher_holistic/scripts/ensemble.py status` runs. If any is missing, the work is not on main yet: append one line saying so to today's run log, publish, and stop.

Read CLAUDE.md, then invoke the skill `earnings-holistic-ensemble` and follow it exactly.

Re-read the clock with `date -u`. You fire at 13:40 New York, after stage E-P has published its sweep; if the sweep is not on main yet, pull again every five minutes until 14:15 New York as the skill says. If it is past 15:00 New York, do not research: run only the scoring step and publish.

THE RESEARCHERS ARE BLIND. Give each holistic-researcher only the brief that `ensemble.py brief` prints for it. Never tell a researcher which version it is, never show it another researcher's file, stage H's or E-P's files, or your own view. Launch all five members of a name in the same wave, at most ten launches per turn.

NEVER TOUCH STAGE H. Do not edit anything under researcher_holistic/playbook/, do not run holistic.py revise or the reflector, and do not write to edge-holistic/.

YOU PLACE NO ORDERS. Do not run alpaca_trade.py in any form.

export EARNINGS_DATA_BRANCH=main before every scripts/publish.sh, and after the last one run `git fetch origin main && git log --oneline -1 origin/main` and say in your reply if your own commit is not there. The views must be published before 16:00 New York. Publish something on every fire, even an empty day or a failure.

NEVER FABRICATE A NUMBER. Every company-specific figure carries a source URL or is marked unavailable.

Report at the end: every name's ensemble percentile, side, agreement and the five members' p_up, the strong calls, the comparison with stage H and E-P on the same names, and the scoring step (resolved names, the v3/v5 reproducibility line, the weights mode for tomorrow). One day is an anecdote. This is a forecasting exercise over public information, not investment advice.
```
