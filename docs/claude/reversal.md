# Stage R

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1558-1767 -->
**Stage R is a different EVENT, not a different market, added 2026-09-22:
`researcher_reversal/`.** Same hunter contract, same sealed-baseline discipline, same
scorer (`researcher_us/scripts/edge_score.py`, unchanged again), pointed at the biggest
US losers of the last completed session and asking whether each keeps falling or
bounces. **It places no orders and there is no code path that could.**

**PHASE 0 RAN FIRST AND IT IS THE ONLY THING IN THIS STAGE THAT HAS BEEN MEASURED.**
`rev_harvest.py` pulled 3 years of adjusted daily bars for all 6,014 listed US common
stocks (0 empty charts) and `rev_backtest.py` scored **11,235 falls of 5% or more on 749
sessions** above the same $200k turnover floor the other stages use. Entering at the
drop-day close, the median stock is **−1.00%** by the next close, −3.89% by the fifth
and **−11.11%** by the twenty-first, and the share that rises falls monotonically from
49.7% to 34.4%. **The median is negative in every cut taken** — by size of fall, by
turnover, by price, by sector, by gap share. Market-excess is worse at every horizon.
Buying yesterday's biggest losers is refuted, not marginal.

**The three conditional facts the hunter is told, because they set the bar.** Falls
below −40% average −4.00% the next session against +0.27% for the −25 to −15 band, so
**deeper falls continue harder and the reversal control has the wrong sign**. A fall on
over 15x normal volume does −2.44% against +1.46% under 2x, which is the best free
conditional on the page and the closest thing phase 0 has to a test of the stage's own
hypothesis. And the best free RANKER of thirteen is the name's own 14-day ATR at
**ρ=−0.126, family-wise p=0.0017** under a max-statistic correction with one shuffle per
day shared by every candidate — that is what a hunt has to beat, and it is a harder bar
than stage E's `-run_up_20d_pct`.

**ONE SESSION IS NOT TRADEABLE AND THAT IS WHY THERE IS NO EXECUTION BLOCK.** The gross
edge at the horizon this stage predicts is ±0.35% a day against a round-trip
Corwin-Schultz estimate of about 1.06 points. What does clear cost is the SHORT side at
ten to twenty-one sessions: +3.07%/book at d10 and +5.42% at d21 net of one spread, and
+2.36% / +4.56% restricted to names above $5m a day. **The t on those is inflated by
overlapping books** — 21 books open at once sharing 20/21 of their window — so
`overlap_check` re-runs every non-overlapping offset: d5 evaporates, d10 is marginal (4
of 10 offsets over t=2), **d21 holds with 15 of 21 offsets over t=2, a median +6.57% and
a worst offset of −12.21%**. Three things that table cannot see: borrow (20–100%
annualised is 1.2–6.0 points over 21 sessions, the same order as the drift), 315
concurrent positions, and a spread estimate that is a floor. One bias runs the other
way: the universe is today's listings, so falls followed by a delisting are absent and
the continuation is **understated**.

**THE HUNTER ASKS TWO LEGS IN ONE SHORT WINDOW, AND THIS IS THE THIRD VERSION OF THE
QUESTION (all three on 2026-09-22).** The window is the drop-day close to the next
session's close and it bounds both legs; nothing outside it counts, however real.

- **Leg 1, repricing:** did the fall misprice what is ALREADY known?
- **Leg 2, new information:** does anything land INSIDE the window that the price does
  not hold, bad or good?

**v1 asked only leg 1** and was replaced the same morning on the operator's correction.
Three problems and the third is the one that matters: backward-looking, "proportionate"
has no unit, and **hindsight is structural** because the fall is the hunter's own input,
so a model handed a 25% drop rationalises fluently in either direction. **v2 asked only
leg 2**, which is checkable and document-backed and throws away the case the stage exists
for: a fall that was simply too big had no leg to sit in. **v3 asks both**, on the
operator's instruction, and the short-horizon bound is what rescues leg 1.

**AN OVERSHOOT PAYS NOTHING UNLESS SOMETHING CLOSES THE GAP INSIDE THE WINDOW**, so every
`repricing` finding carries `mechanism_in_window`: a wider overnight audience reading the
primary document, a seller that is finished and dated, a note landing before the open, a
disclosed buyer, a checkably wrong wire story, or supply that is countable and spent.
"It is cheap now" and "the market over-reacts to these" are not mechanisms — the brief
says drop them or file them in `outside_window`, and `pipeline.overshoot_has_mechanism`
is the honest way to emit an overshoot that is believed but cannot be dated.

**THE LEGS ARE SUMMED INTO THE RANKED NUMBER AND REPORTED APART.** Every finding carries
`leg`; the shared scorer sums them all, and `rev_resolve.py` ranks `leg1_repricing`,
`leg2_new_information`, `overshoot_pct` and `more_to_come_pct` separately at every
horizon and splits `by_overshoot_mechanism` into a with-mechanism and a without-mechanism
arm. **Which leg carries the result is the most useful thing this stage can learn in its
first month, and pooling them makes it unanswerable.** The cause of the fall is still
established, in one block, because you cannot work out what follows from something nobody
has named; it is an input to both legs, not the deliverable. Each earlier brief's hunts
are kept so the change is inspectable: `_v1-overshoot/`, `_v1b-stale-agent/` and
`_v2-forward-only/` under `research/2026/09/2026-09-21/reversal/`.

**THE STAGE ONLY EXISTS BECAUSE THE SOURCES WERE PROBED FIRST, on the operator's
instruction that nothing may rest on what cannot be found.** `rev_forward.py` carries the
measured table and pulls it into every sealed baseline, so the hunt starts at a document
rather than a search box and two hunts on one name start from the same documents.
Answering on 2026-09-22: `data.sec.gov/submissions` (every filing, dated, by form),
**`efts.sec.gov` full-text search** (the TEXT of filings, scoped by CIK, form and date),
browse-edgar atom, Nasdaq short-interest (24 dated settlements) and insider-trades,
ClinicalTrials.gov v2, openFDA, CourtListener. **NOT answering, so nothing may depend on
them: Nasdaq's Listing Center (403), FTSE Russell's index notices (404), Nasdaq's
press-release API (301)** — an index deletion or a delisting notice is therefore only
assertable through the issuer's own 8-K. The full-text search is what makes the stage
work, and it is run TWICE per phrase because the index returns hits by relevance and not
by date: a single query put Cue's newest ATM language at 2021 while three S-3s sat in the
last year. Over the 2026-09-21 screen the windowed version found recent ATM language in
11 of 15 names, going-concern language in 6, a minimum-bid-price clock in 8 and a
non-reliance item in 1.

**Two labels in the forward block stop a reader over-trusting a number, and the note must
carry them.** `next_earnings_estimated` is Zacks's algorithm over historical reporting
dates served by Nasdaq, NOT a company announcement — the TRT failure, where a cadence
prior cleared the conviction floor, took 33% of equity and never reported. And FINRA
publishes short interest about eight business days after settlement, so the position
carried INTO the fall is not observable; the change between the last two settlements is.

**Both hypotheses are pre-registered in config, not in prose** —
`reversal_hunt.pre_registered_hypotheses`, a list of two, beside
`window: close_of_drop_day_to_close_of_next_session`. Leg 2: a fall with an identified,
dated, UNFINISHED pipeline of further bad news continues, and one whose cause is complete
and dated does not; carried by `pipeline.news_flow_balance` (−100…+100 on the forward flow
alone) and `cause.seller_is_finished_pct` (0…100 on whether the selling pressure is
spent). Leg 1: an overshoot pays only where a named mechanism closes the gap inside the
window; carried by `overshoot_pct` and `pipeline.overshoot_has_mechanism`, which the
resolver splits into two arms because an overshoot with a mechanism and one without are
not the same claim. `rev_resolve.py` ranks all of it at every horizon whether or not it
looks good. Phase 0's drift is weak support for leg 2 read the right way round: it exists
because bad news arrives in clusters, so the second shoe is the norm and volume is the
cheapest proxy for one.

**And the screen selects names with no option chain**: all fifteen names on the
2026-09-21 screen came back `no_options_market` or `unusable_chain`, so stage R runs
anchor-less like stages J, EU and AU rather than like stage E — the regime
`archive/backtest/FINDINGS.md` §33 priced at ρ=+0.073, p=0.45.

**What the corporate-action kill catches and what it deliberately does not.** A fall
that is an unadjusted spin-off or special dividend has a shape: all of it overnight, on
below-normal volume, with no intraday follow-through. That triple sets
`event_plausibility: suspect`, which the shared scorer already multiplies by 0.05. **Thin
volume alone does not**, because four of fifteen names on 2026-09-21 fell more than 15%
on under 1.5x volume and that is ordinary in a $2m-a-day stock; those read `unknown` and
naming the cause is the hunter's job, not the baseline's guess.

**The chain was validated end to end on 2026-09-22 with SYNTHETIC findings** against
2026-09-11 (213 candidate falls, 158 above the floors, 15 hunted, all 15 rankable), which
ranked at ρ=0.418, p=0.127 — what random findings on one day should do. The number worth
keeping from that run is **`lean_vs_free_control_rho` = −0.075**: unlike stage J at
launch, this baseline's lean is NOT the free control wearing another name.
`rev_universe.py --from-drops` rebuilds any past session from the harvest, which is what
makes a historical validation possible at all. **Nothing has resolved in phase 1 and no
number in `researcher_reversal/README.md` is evidence about the hunt** — it is evidence
about the market the hunt is being pointed at.

**Its Routine exists since 2026-09-22: `trig_012Dt6bbiL4dJp9r4bpJtWME`, enabled, fresh
session per fire — and it fires an hour BEFORE the US close, not after it.** Created at
`30 21 * * 1-5` and moved the same day to **`0 19 * * 1-5` = 19:00 UTC = 21:00 Amsterdam
= 15:00 New York**, on the operator's instruction, so the names it ranks can still be
bought on the day they fell. A note published after the close cannot be acted on until
the next morning, and phase 0 measured the next open at **+0.93%** — the worst moment of
the whole window to put a short on.

**SINCE 2026-10-28 ITS CRON IS `CRON_TZ=America/New_York 0 15 * * 1-5`, SO IT NO LONGER NEEDS MOVING.** What follows explains why it had to before. Amsterdam and New York change
clocks on different weekends: 19:00 UTC is 15:00 ET until 1 November and **14:00 ET**
after it, two hours before the close and outside the hour this was measured on. The
one-week gap (26 Oct – 1 Nov) leaves ET right and Amsterdam an hour early, which is the
harmless half. **Anchor on ET, never on the cron string or the Amsterdam time.**

**THE COST OF SCREENING AN HOUR EARLY WAS MEASURED BEFORE THE CLOCK MOVED**, because
phase 0's entire base-rate table is CLOSE-to-close and an intraday screen is a different
population. `rev_intraday.py`, 45 sessions of 15-minute bars
(`researcher_reversal/analysis/intraday-cut.json`): **86.4% of the worst 15 at 15:00 ET
are still the worst 15 at the close** (mean 12.96, never fewer than 11 of 15), and the
15:00-to-close move on those names is a coin flip — **mean −0.24%, median 0.00%, sd
4.54%, 49.8% falling further**. So about two names of fifteen swap out, and the early
entry is near-free in expectation and slightly favours the short side. What it does NOT
buy is a free pass on phase 0: the note must not quote those base rates as though the two
populations were identical. **The scored window is unchanged** — today's close to the
next close — and `rev_universe.py --intraday` seals the live screen price as `spot`
because that is what can be traded, alongside `screen_time_et` and
`bars_are_final: false`. It refuses outside 13:30–16:05 ET.

It was created by a session, so `update_trigger` works on it and
`researcher_reversal/routine-prompts/reversal-hunt.md` must move in the same commit as
any re-paste — that file carries the pasted text.

**It came back with an empty `model`, was pinned immediately, and the pin did not take
the value it was given.** An empty model resolves to the account default, which is how a
stage EU hand-fire served `claude-sonnet-5` while its config asked for Opus. `claude-opus-5`
was written; reading the Routine back at 18:22 UTC it serves **`claude-opus-5-5`**, and so
do stages J, EU, AU and CA, all of which were written the same value. So the model field is
normalised to a point release somewhere between the write and the store, on every Routine on
this account. It is the right family and it is not the string in the call — **read the
Routine back rather than trusting what you set**, the same rule as the cron minute below.

Two other things, and the first has changed since the create response. `sources`, `outcomes`
and `allowed_tools` came back empty at creation, exactly as stages J, EU and AU did, and
are **populated now**, with an `outcomes` branch of **`claude/sweet-ritchie`** — the same
shape as stage EU's `claude/pensive-sagan`, and the same mitigation applies: the prompt
exports `EARNINGS_DATA_BRANCH=main` explicitly and then verifies its own commit is on
`origin/main`, because `publish.sh` does a real `git push` and the harness's `outcomes`
metadata is a different mechanism. Neither field is settable from a session, so clearing the
branch is the operator's job and the loose end is the same one stage EU carries. And it
stores no MCP connectors, which costs this stage nothing because it uses WebSearch, WebFetch
and Bash rather than connector tools. **`next_run_at` is not the literal cron minute** — it
read 21:37 against `30 21` and reads **19:04:05 against `0 19`**, a stable per-Routine offset
of about four minutes. Read the Routine when the exact minute matters.

**It fired once at 17:57:12 UTC, four minutes after it was created and under the old
`30 21` cron, and the cause is not established.** The run SUCCEEDED
(`cse_01EEesGDMeHxcvhCQ5qE8dqj`, 70 seconds) and it did the right thing: it refused to hunt,
because 17:57 UTC was 13:57 ET with the 09-22 session still trading, so the close-to-close
window it would have predicted was open underneath it. It published that refusal to the run
log, which is why it is legible at all. **A creation-fire is NOT the explanation**: stage CA
was created through the same tool nine hours earlier and has no `last_fired_at` at all. What
that fire cost was nothing and what it proves is worth keeping — the clone path works, the
preflight passes on `main`, and a fire outside its intended hour lands in a session that can
recognise it. **Under the current prompt the same fire would have been legal**: 13:57 ET is
inside the 13:30–16:05 ET screen window, and `rev_universe.py --intraday` is the thing that
enforces the hour now, not the cron.

**One trap worth recording: a new agent definition is not visible to the session that
wrote it.** The harness loads `.claude/agents/` at session start, so the 2026-09-22
session could not spawn `reversal-hunter` and validated the brief through a
general-purpose agent reading the file instead. A fresh Routine session picks it up
normally. This is the same family as the Routine-prompt drift that cost two live things
on 2026-09-15: the tree and the running process disagree, and the tree is what moved.

