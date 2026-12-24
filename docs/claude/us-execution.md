# US execution: Alpaca, exit modes and the exit Routines

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 612-739 -->
**Nothing sells a position twice and nothing forgets to sell one.** Two holes were open
until 2026-09-10. `close` only ever closed legs whose exit date was exactly today, so one
missed run left a position that no later run would sell; it now treats a past exit date as
**overdue** and sends it at plain market immediately. And `open` now REFUSES to enter a new
book while any position is past its exit date with no exit submitted (`--allow-stale`
overrides and stacks a second book on the first). That refusal is what makes the
per-session exit safe to switch on: `flatten_before_entry` used to guarantee a clean slate
by selling everything, and once the flatten is off the guarantee has to come from checking.

**`exit_mode` moved to `amc_open` on 2026-09-15, on the operator's requirement that a
bmo leg is gone before the same afternoon buys the next book.** amc still exits at the
open from the "Close AMC" Routine (as an `opg` order until 2026-09-18, as a market DAY
order queued in the pre-market since); bmo now goes at **plain market on stage E's
own run at 13:05 ET** instead of into that day's closing auction. It is measurably worse
on the fitted sample and that was accepted, not missed: `researcher_us/scripts/edge_exit.py` scores
it as the `amc_open_bmo_1300` policy at ρ=0.391, 16/22 and **+6.49% per trade (t=3.42)**
against ρ=0.461, 17/22 and +7.81% (t=4.01) for `auction_split` — 1.31pp, on a paired day
bootstrap against `uniform_close` of +0.57 [−2.86, +3.18], so neither is established. Two
things that number cannot see: the +6.48% for a bmo closing auction **assumes the `cls`
order fills**, and on this book it has filled 39 of 183 and 17 of 161 before expiring; and
a bmo leg still open at 13:05 ET is still open when step 7 buys at 13:24 ET, so gross
exposure stacks — VRA and FPS were held straight through LUXE's entry on 09-15, and
`open`'s refusal does not catch it because a leg whose exit order is *working* is not past
its exit date. A market sell is verifiable inside the same session, so the budget the
entry divides is a known quantity. What it does not buy is return per unit of capital:
`capital_table` prints return per slot-day equal to return per trade for every policy,
because with one entry a day the slot is 24 hours either way.

**The second Routine's guard had to change with the mode, and only a person can paste
it — it has been pasted, and it still passes.** "Close AMC" exists to place the exit that
must go in before the open, and its original guard named `auction_split`, so from
2026-09-15 it failed and reported a correct-looking no-op every morning while no amc leg
reached its auction. It was re-pasted with `alpaca_trade.py mode --require-exit-tif opg`,
which the 2026-09-17 run confirms: two `opg` orders went in at 10:05 UTC. Since
2026-09-18 that guard asks about the PLACEMENT rather than the literal instrument, so it
exits 0 although the amc exit is now a market DAY order queued for the open. **Do not
re-paste it to name the new tif** — a session cannot edit a Routine, so a guard that
failed shut would be the same silent no-op again. `--require` also takes a
comma-separated list.

**The auction exits did not sell because this account cannot place an auction order.**
Ten exit legs have gone into an auction since `exit_mode: auction_split` shipped. **One
filled in full**: ORCL, the only mega-cap. HOFT filled 17 of 161 and expired, CODA 39 of
183, FEIM 0 of 31, RH 0 of 14, RLGT 0 of 224, VRA 0 of 642, FPS 0 of 64, LUXE 0 of 292 —
and on 2026-09-17 ALMU 0 of 167 and **LEN 0 of 28**, expired at 09:30:52 ET. Twenty-eight
shares of a $20bn homebuilder in its own opening cross is not a liquidity problem, which
is what this paragraph said for a week on the strength of the thin-name rows alone. The
cause, checked against Alpaca's docs on 2026-09-18, is the account: *"OPG and CLS orders
are only available to Elite Smart Router users"*, and this is an $11.5k paper account.
Paper compounds it — fills there are simulated against the NBBO quote stream with
"partial fills for a random size 10% of the time", which describes the 17-of-161 exactly.
Nothing rejects the order; it is accepted, it sits, it is cancelled at a cross it never
reached.

**And the early Routine was taking the bmo leg too (fixed 2026-09-18).** `close` takes
every leg whose exit date is today and two runs a day call it, so "Close AMC" at 06:05
ET was selling the bmo leg as well as the amc one. Harmless under `auction_split` —
bmo wanted `cls` and a closed market refuses it — but live under `amc_open`, where the
bmo instrument is a plain DAY order that Alpaca **queues for the open**. TRT's exit
went in at 06:07 ET on 09-18 that way, so the book ran amc at the open and bmo at the
open, against a configured policy of bmo at market on stage E's 13:05 ET run, and bmo
is the session that measured worst at the open (+2.96% against +6.48% at the close and
+2.58% around 10:00 ET). `close` now defers a leg whose placement is `market` to the
run that fires inside the session, with two exemptions: an overdue leg still goes
immediately, and nothing is deferred when the clock could not be read.
`defer_to_session_run()` is the whole rule and `smoke_test.py` covers all four cases.

**The fix separates WHERE an exit is aimed from WHICH order gets it there
(2026-09-18).** `orders.auction_orders` is new and `false`: `exit_placement()` returns
`open`/`close`/`market` from the mode, and `exit_tif_for()` turns that into an instrument
the account has. `amc_open` still sends amc to the open — now as a plain market **DAY**
order submitted in the pre-market, which Alpaca accepts while the market is closed and
routes at the next open. The pasted "Close AMC" guard `mode --require-exit-tif opg`
**still exits 0**, by design: it matches on the placement family, because a session
cannot edit a Routine and a guard failing shut would mean a tidy no-op every morning
while the amc legs went unsold. Do not "correct" it to the new tif. What this costs is
the difference between the 09:30 auction print and the NBBO seconds later, widest in
exactly the thin names this book trades; what it buys is an exit that happens. **Still
unmeasured on this account: whether a queued pre-market DAY order fills at the open.**
Alpaca's docs say it does and `auction_window()` has assumed so since 09-16, but this
book has never sent one — `researcher_us/EXECUTION.md` has a one-share test, paired against an
`opg` control, that settles it in one morning.

What made the failures open positions rather than logged misses was three things in this
repo, all fixed on 2026-09-15: `send` stored the status Alpaca returns at submission —
always `pending_new` — and nothing ever re-read it; the retry asked for the same auction,
so RLGT's 13:05 ET retry was refused inside Alpaca's 09:28–19:00 `opg` window and the
position sat another day; and `upsert` merged records, so a successful retry kept the
failed attempt's `reason`. The operator has been closing these by hand — the market
orders at the broker carrying random client_order_ids, most recently ALMU and LEN at
09:47 ET on 09-17. **`close` waits `orders.fill_check_seconds` (300) and re-reads every
exit it sent, and `alpaca_trade.py verify [--fix --submit]` does it on demand**: per leg,
closed / working / UNFILLED, where UNFILLED means shares still held and every order for
the leg dead at the broker. `--fix` re-sends the residual at plain market, sized to what
Alpaca reports is held and only while every prior order is dead — and from the pre-market
that rescue now works rather than being refused, because a market DAY order is accepted
while the market is closed. See `researcher_us/EXECUTION.md`, "The auction exits mostly did not
sell, and the reason was the account".

**The per-session exit is three modes in `alpaca_trade.py`; it shipped on the dullest one
until 2026-09-11** (see "`exit_mode` moved off `uniform`" below for what runs now).
`orders.exit_mode` picks which instrument closes a position, per session. Per trade
over the 38 de-duplicated events, on the conviction book: **`uniform`** +4.49% (t=2.52),
the flatten selling everything at market when the next run starts, about 10:00 ET;
**`bmo_close`** +6.27% (t=3.34), amc at market on the run and bmo into today's closing
auction; **`auction_split`** +7.81% (t=4.01), amc into the opening auction and bmo into the
close. The two sessions want opposite things — amc pays +8.91% in the opening auction,
+6.08% at 10:00 ET and +5.23% at the close, bmo pays +2.96%, +2.58% and +6.48% — because an
amc print has had a whole overnight to be processed while a bmo print has had two thin hours
of pre-market and keeps repricing.

**`bmo_close` was reachable from the existing Routine alone; `auction_split` needed the
second one, which now exists.** Alpaca *rejects* rather than queues an `opg` order between
09:28 and 19:00 ET, so nothing firing in the European afternoon can sell an amc position
into its own opening auction — that is what "Close AMC" (created 2026-09-10, cron `0 10
* * 1-5`) is for. `bmo_close` bought +1.77pp of the +3.32pp on offer for one config line
(`flatten_before_entry: false`); `auction_split` buys the other +1.54pp on top of that
Routine, which **only a person could create** — `create_trigger` is refused to agent
sessions here, confirmed on 2026-09-10. The prompt is written out in
`researcher_us/routine-prompts/edge-execute.md`. `auction_split` ran from 2026-09-11 until the
2026-09-15 move to `amc_open` — see below; what this paragraph says about the second
Routine still holds, because `amc_open` keeps the same `opg` leg. **Recycling the amc cash buys
no extra return**: with one auction entry a day the capital slot is 24 hours either way,
which is why `capital_table` in `edge_exit.py` prints return per slot-day equal to return
per trade and flags the hours-held version as a denominator artefact. What it buys is
settled cash before the auction that funds the next book, and fewer hours of exposure. See
`researcher_us/EXECUTION.md`, "The exit the two sessions actually want".

<!-- old CLAUDE.md lines 774-853 -->
**Stage E can place its book at Alpaca, and it is switched off.**
`researcher_us/scripts/alpaca_trade.py` takes the one rule that survived a family-wise correction —
`|impact_sum| >= conviction_floor`, side from the sign, plus a $200k turnover floor
and a shortability check — and places it as an immediate market order on the entry
date, flattening at market at the start of the next run. Nothing is sent unless `execution.enabled` is
`true` in `config/pipeline.yaml` **and** `--submit` is given **and** credentials are in
the environment **and** the endpoint is paper; it is committed as `false`.

**It rides in stage E's own Routine, not a separate one.** Two steps in the same
session: step 0b sells yesterday's book at market before the sweep launches, step 7
buys today's **at market, immediately** after the note is published. The sell goes
first so that a session killed mid-hunt leaves the account in cash rather than holding a
book nobody is managing. That trades away the measured exit — the next close ranked
ρ=+0.514, p=0.0015 against ρ=+0.331, p=0.046 to the next open, and selling half an hour
into the session is nearer the open. The immediate entry, by contrast, costs almost
nothing measured: on the same 18 traded events the closing auction gave 15/18 and
+5.86% a trade against 14/18 and +5.82% at 14:00 ET, four hundredths of a point
(`researcher_us/scripts/edge_entry_timing.py`). What that cannot see is the spread, so the fills go
in the run log and `orders.entry: market_on_close` puts it back in the auction. The
only deadline left is that the US session is open; `open` refuses rather than sending
an order into a closed market.
`researcher_us/scripts/alpaca_trade.py close` still does the market-on-close exit if
`orders.flatten_before_entry` is turned off and the fallback exit Routine in
`researcher_us/routine-prompts/edge-execute.md` is added. Sizing is **equal weight, whole
budget**:
the gross budget split N ways, **33% of equity per name since 2026-09-17** (20%
before, raised on the operator's instruction), a capped name's leftover redistributed
over the rest. Nothing reads the score — the key ranks and does not size. Under three
names the account is deliberately under-invested, and at 100% gross the whole account
rides three to nine prints overnight with no stop. The cap is the only risk control in
the stage, so what the raise costs is concentration and nothing else changed to offset
it: the 23% gap that moved the account 4.5% at 20% moves it about 7.5% at 33%. See
`researcher_us/EXECUTION.md` for what it refuses to do and what it does not know.

The code is on the main line as of 2026-09-10. The 2026-09-10 stage E run found steps 0b
and 7 were no-ops: `researcher_us/scripts/alpaca_trade.py`, `researcher_us/EXECUTION.md` and the `execution`
block did not exist in the tree it cloned, because they were still sitting on
`claude/alpaca-auto-orders-integration-y397gh`. That branch was merged in response, so
the script, the docs and the config block are now here.

**That failure repeated twice on 2026-09-15 and cost two live things, so check the
branches before blaming an agent definition.** Both were merged on 2026-09-16 and both
had been sitting unmerged for a day while the Routines ran against a tree without them:
`claude/optimistic-hypatia-5qvags` held `researcher_us/LESSONS.md` and the hunter contract that
returns `print_vs_bar_pct`, which the pasted Routine prompt already asked for — so the
09-16 run's "agent-definition drift" was a missing merge. `claude/alpaca-sell-orders-filling-mwumuw`
held the `verify` subcommand, `mode --require-exit-tif` and the `amc_open` exit mode, so
the "Close AMC" Routine failed its own guard on 09-16 with an argparse error, submitted
nothing, and left VRA and FPS two days overdue. The tell is the same both times: the
Routine prompt names something the tree does not have. A session cannot edit a Routine,
so the tree is what moves — merge first, and only then suspect the definition.

**Both of those are done, and the stage now trades unattended.** The prompt was
re-pasted from `researcher_us/routine-prompts/edge-hunt.md` on 2026-09-10 at 13:20 UTC — the
Routine's `updated_at` confirms it and the 14:04 run received both steps — and
`execution.enabled` was turned on later the same day, by the operator, for the paper
account. From 2026-09-11 the scheduled fire flattens the previous book at step 0b and
places a new one at step 7 with nobody watching. Setting `execution.enabled` back to
`false` is the only thing that stops it; the prompt alone will not, and a session
cannot edit the Routine because `update_trigger` refuses any Routine an agent did not
create.

The first book went in by hand on 2026-09-10 at 17:59 UTC: 4 names of 17 (HOFT long,
FEIM/ORCL short, RH long), all filled, gross $7,813 on $10,000 of equity. Three of the
seven above-floor names could not be traded at all — AENT and RENT on the $200k
turnover floor, REF because Alpaca will not lend it — and those were the two strongest
convictions of the day, so the traded book is the middle of the conviction range rather
than the top of it. That run also found two defects, both fixed the same day: sizing
divided by the sealed baseline spot (four hours stale, so a 20.0% cap produced a 20.3%
position) and nothing recorded the quote at submission, which made `orders.entry`'s own
decision criterion uncomputable. See `researcher_us/EXECUTION.md`, "The price the budget is
divided by".

Run 2's own failures are written into the skill and the agent definitions rather than
left in the run log: a same-directory collision between the two runs that would have
pooled twelve stale zeros into run 2's ranking, a cadence heuristic in `priced_in.py`
that flagged four company-confirmed reporters as non-events, an adversary agent with no
`Write` tool, and two entries of `budget.edge_degrade_order` that each contradicted a
hard rule stated elsewhere. All four are fixed.

<!-- old CLAUDE.md lines 1031-1139 -->
**`edge/` was renamed to `researcher_us/` on 2026-09-18, and `edge` is now a symlink to
it.** The stage is "the US researcher" rather than "the edge hunt"; a second market is
intended to sit beside it as its own top-level directory. Three names did NOT change,
because the live Routine prompt hard-verifies them and **a session cannot edit that
prompt**: the skill is still `.claude/skills/earnings-edge-hunt/`, the four shims are
still `scripts/edge_score.py`, `scripts/edge_universe.py`, `scripts/priced_in.py` and
`scripts/alpaca_trade.py`, and the per-day output directory is still
`research/<YYYY>/<MM>/<DATE>/edge/`. Two constants are also deliberately untouched:
`CLIENT_PREFIX = "edge"` in `alpaca_trade.py`, which is the prefix of every
`client_order_id` this repo has ever sent to Alpaca and therefore identifies live
orders at the broker, and the `edge-scores.json` / `edge-note.md` filenames that ten
resolved runs already carry. The symlink is what keeps the prompt's `edge/…` references
resolving; **do not delete it until the prompt has been re-pasted** from
`researcher_us/routine-prompts/edge-hunt.md` with the new paths, and the Routine's
`updated_at` confirms the paste. This is the same failure that cost two live things on
2026-09-15 — the Routine prompt naming something the tree does not have — so the rename
was made non-breaking rather than complete.

**The scripts moved to `researcher_us/scripts/` on 2026-09-10, and four shims stayed behind.**
`scripts/edge_score.py`, `scripts/edge_universe.py`, `scripts/priced_in.py` and
`scripts/alpaca_trade.py` are three-line forwarders. They exist because the live Routine
prompt names those paths, *verifies two of them exist before doing anything else*, and
cannot be edited from a session — so removing them would have stopped the next unattended
run at step 0, before step 0b sold the previous day's book. Delete them once
`researcher_us/routine-prompts/edge-hunt.md` has been re-pasted with the `edge/` prefix. Import the
modules from `researcher_us/scripts`, never from the shims: they forward a command line and expose
nothing.

**A Routine prompt guards on an exit status, not on a config key it reads by eye.**
`python3 researcher_us/scripts/alpaca_trade.py mode --require <mode>` prints the effective
execution settings and exits non-zero unless execution is enabled and that mode is
configured. The second exit Routine's prompt used to say "if `orders.exit_mode` is not
`auction_split`, do nothing", which fails in both directions: a key that has been renamed
away reads as a guard that can never pass, and reports a tidy no-op every morning while
the mode never takes effect; a key that is absent reads as a guard clearly meant to be
satisfied, and puts `cls` orders in at 06:00 ET that the 14:04 flatten then cancels. And
a non-uniform `exit_mode` while `flatten_before_entry` is `true` is now **refused** rather
than documented in three places and enforced in none.

**Stage E moved from 14:04 to 17:04 UTC on 2026-09-10 at 18:28, from outside this repo,
and it eats the entry margin.** `trig_01CvGQJWoKeNLXWCxiffM3ED` now reads
`4 17 * * 1-5` — 19:04 Amsterdam, **13:04 New York** — where every line written about this
stage says 16:04 Amsterdam / 10:04 ET. Its last run under the old cron fired at 14:06 on
09-10. Two consequences, opposite in size:

- **The exit costs nothing.** The `uniform` flatten was measured at ~10:00 ET (+4.49% per
  trade on the conviction book); at 13:00 ET the same grid gives +4.44%. Five hundredths
  of a point. `researcher_us/analysis/edge-exit-hourly.html`, hour 21.
- **The entry margin is gone.** Step 7 buys at market and `open` refuses to send into a
  closed market, so the run must finish before 16:00 ET. From 13:04 that is 2h56m. The
  2026-09-09 run took **2h53m end to end**. Three minutes. A day with more names, a
  retried subagent or a slow sweep misses the entry outright, and the note will still
  publish, so the failure is quiet. Either move the Routine back or make step 7 tolerate
  a closed market by queueing the next open; do not leave it at 17:04 and hope.

The prompt pasted in that Routine still tells the session it fires at "14:04 UTC, which is
16:04 Amsterdam and 10:04 New York". It also tells it to re-read the clock with `date -u`,
which is the only reason that is survivable. Fix it on the next paste.

It is enabled and it is the only pipeline Routine still running. It does **not** appear in `list_triggers` from this account, because it lives on another one — see the scoping note under the stage table before reading that absence as a fault. Its prompt cannot be
edited by a session —
`update_trigger` refuses any Routine an agent did not create — so the text lives in
`researcher_us/routine-prompts/edge-hunt.md` and was pasted in by hand on 2026-09-09 at 13:55 UTC;
keep that file in step with the Routine, because nothing else will. Since 2026-09-09 the prompt no longer restates the output contract: the
ranking key is whatever the skill and `edge-scores.json`'s own `ranking_key` field say,
because the old prompt named a key that a measurement then demoted.

**A second Routine now exists: "Close AMC", `trig_01MPuhVvtDgvUYzZXkKpHpKD`, created
2026-09-10 at 18:26 UTC and enabled.** It is the second exit Routine from
`researcher_us/routine-prompts/edge-execute.md`, and three things about it are worth knowing before
`exit_mode` is ever moved off `uniform`:

- **Its cron is `0 10 * * 1-5`, not the `0 12 * * 1-5` that file recommends.** 10:00 UTC
  is 06:00 ET in summer and 05:00 ET in winter, so it does clear both rejection windows
  (`opg` from 09:28, `cls` from 15:50) and nothing breaks. But its own prompt text says
  "You fire at 08:00 New York", which is wrong by two hours, and the reasoning it gives
  for its timing therefore lands by accident. Either move it to `0 12 * * 1-5` or fix the
  sentence; do not leave a Routine whose prompt misdescribes when it runs.
- **Its guard is the old hand-read one.** The pasted text says "if `orders.exit_mode` is
  not `auction_split`, do nothing". That is correct against today's config and today's
  outcome is a correct no-op. Replace it with
  `alpaca_trade.py mode --require auction_split` on the next paste.
- **It names two paths that no longer hold what they used to.** `scripts/alpaca_trade.py`
  is one of the four shims and works unchanged. The old `docs/routine-prompts/edge-hunt.md`
  is gone; `docs/routine-prompts/README.md` was left in its place pointing at
  `researcher_us/routine-prompts/`, because this Routine fires at 10:00 UTC — before any session
  can be asked about it.

**`exit_mode` moved off `uniform` on 2026-09-11, on the operator's explicit instruction,
replication risk knowingly accepted.** `config/pipeline.yaml` shipped
`exit_mode: auction_split` and `flatten_before_entry: false` from that day until
2026-09-15, when the same operator moved it again, to `amc_open`. Read this paragraph as
the history of the first move and the `amc_open` section above for what runs now; the
flatten has stayed off throughout. The requirement stated was
"amc is always run and closed by market open" — the two caveats above (unreplicated on
09-08/09-09, and `archive/backtest/RESULTS.md`'s 37 sealed events favoring the close for all three
arms) were read and set aside, not missed. Practically: the "Close AMC" Routine is no
longer a no-op, `mode --require auction_split` exited 0 until the 09-15 move
(`mode --require-exit-tif opg` is the guard that survives both), and stage E's own run must stop
flattening the book at the start of each session — `open`'s refusal to enter a new book
over an unsold, past-exit-date position is now the only thing keeping the account from
stacking books, so do not reintroduce `flatten_before_entry: true` without also reverting
`exit_mode`. The first book run under this config: 2026-09-11, closing 2026-09-10's amc
legs (FEIM, ORCL, RH) into that morning's opening auction; HOFT (bmo) deferred to stage
E's own closing-auction leg since `cls` is not accepted at 08:00 ET. If a future session
finds `exit_mode: uniform` again, that is a reversion someone made deliberately — check the
run log and this file's history before assuming it is stale, the same way the table above
must be checked against `list_triggers` rather than trusted by itself.

