# Stages E and N: the US hunt, its scoring and what it measured

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 135-300 -->
Stage N is not part of the daily advice pipeline. It is `archive/backtest/` arm A promoted to
production: the method that scored 72% direction and +0.90% per trade over 37 events
while the pipeline's own stage-2 method (arm C) scored 55% and lost money. It writes to
`archive/claude_naive/` and reads nothing from `research/`. Its Routine is
`trig_01XmfJNU2CM7q5uvdb5r4ydF` and **it was disabled on 2026-09-09 at 16:16 UTC**,
alongside stage C, by someone outside this repo — observed in `list_triggers`, reason not
recorded anywhere. It had a run due at 17:35 that day and did not take it. Check
`list_triggers` before concluding a missing `archive/claude_naive/<date>/` is a failure. See `archive/claude_naive/README.md` for what
that result does and does not establish — in short, the direction ranking is a lead and
the magnitude finding is the part worth acting on.

Stage E is a second experiment alongside it, and nothing downstream reads it either. It
asks a narrower question than stage N: not "what will this stock do" but **"is there
anything here the market has missed, and how does that rank against the other names
reporting today."** It emits one signed number per company — `impact_sum`, in points of
spot, unbounded — with no call, no threshold and no direction label, because the question being tested is whether the day's
companies can be **ranked** — and that is only answerable at every cut if nothing was
rounded into a bucket upstream. Falsifiable by `researcher_us/scripts/edge_resolve.py`, which reports
Spearman rank correlation against the realised move with a permutation p-value. Until
many days have pooled, it is not better than anything.

**Stage E V2 runs beside V1 since 2026-09-23, and V1 still ranks and trades.**
RobinBaumeister's PR #9, rebuilt against its review: public 8-Ks are scored blind by a
`shadow-scorer` agent (no web tools), their moves measured at nine horizons after the
score exists, and a response factor κ fitted per line and horizon.
`edge_grounded_score.py` maps each day's findings through it into
`edge-scores-grounded.json`; `alpaca_trade.py` never reads that file. PR #9's three
hand-entered ledger rows were dropped; the ledger was filled on 2026-09-23 with 303 8-Ks
for the 197 tickers of every run on disk, 302 scored blind. At `session_close` the scorer's
sizes predict the real 8-K reaction at **pearson 0.40, κ 0.365 (CI 0.224–0.506), n 161**.
**V2 is compared FORWARD ONLY** (operator's instruction): the scorer refuses to ground a
run after its first print, and the dashboard and resolver read only `forward: true` files,
so the ranking comparison starts with the first run after 2026-09-23. **CLAUDE.md is in every
agent's context and quotes outcomes (NAVN, WLTH, DLTH), so any ticker it names is
excluded from the fit** — 39 filings. V2 has added something only where it beats
`control_vol_only`, not where it beats V1. See `researcher_us/README_V2.md`.

Ten runs exist: two on 2026-08-31 and one on each of 09-01, 09-02, 09-03, 09-04, 09-07,
09-08, 09-09 and 09-10. Six are resolved — **43 names, 249 findings, 65 hunts**; the
09-08, 09-09 and 09-10 runs are not. (This paragraph said "seven" and omitted 09-09
until 09-10; the six-resolved decomposition in `researcher_us/EDGE_ANALYSIS.md` is unaffected,
because it covers 08-31 through 09-07 and never included them.) The 09-10 run is the
first under the one-hunter-per-name contract: 17 names in the window, **17 of 17
confirmed by the sweep with zero phantom rows**, 17 hunters, 61 findings, 7 clearing the
conviction floor. Its ranking is near-orthogonal to the free control (Spearman 0.054
against `-run_up_20d_pct`), and four of its seventeen names are ranked substantially by
one regulatory event — the IEEPA tariff refunds — which is a correlated exposure the
scorer cannot see. The 08-31 pair is archived separately,
`research/2026/08/2026-08-31/edge/_run1-bmo/` and `edge/`. Run 1 (that day's `bmo`, with
`--include-unknown`) found eight of twelve calendar rows had no earnings event at all and
produced no ranking worth the name: every judged finding fell into one of two verdict
buckets and twelve names collapsed to one non-zero score and eleven zeros. The categories
the stage has since dropped are why, and its `edge-scores.json` carries
`legacy_rescore: true` — midpoints, never evidence about that day.

**The analysis has been reading six days out of thirteen, since 2026-09-09.**
`edge_decompose.py` reads `edge_score`, `edge_pct`, `confidence` and `baseline_quality`
off each ranked row, and those left the top level of `edge-scores.json` the day
`impact_sum` became the key. It has raised `KeyError: 'edge_score'` on every run since,
so **every number in `researcher_us/EDGE_ANALYSIS.md` still rests on 38 de-duplicated events**
while seven more run days sat on disk in no sample at all.
`researcher_us/scripts/edge_sample.py` reads the fields both schemas carry and loads the lot:
**106 resolved, de-duplicated events over 13 hunt days, 55 above the conviction floor.**
It sums `impact_sum` from `findings` for the pre-09-09 runs — that is the definition of
the field, not a reconstruction, and all 38 rows of the existing `edge-rows.json`
reproduce exactly. Use it for anything new; `edge_decompose.py` is still the only thing
that computes the residual/cluster decomposition, and it is still broken past 09-08.

**On that larger sample the free control stops working, and the hunt still beats doing
nothing.** `-run_up_20d_pct` ranks the first six days at ρ=0.335 and was positive on 6 of
6 days traded; over 105 events it returns **−0.42% per trade**. So the control that every
paragraph above measures the hunt against is not stable either. What survives: the hunt
above the floor pays **+3.37%** per trade against **+1.59%** for shorting every name with
no research at all.

**`w2` IS THE WEIGHTING BEING CARRIED FORWARD (2026-09-18, operator's design).** The
conviction floor stays the only gate — no factor adds a name and none removes one — and
four factors set the SIZE instead: more findings, retail tilt, price-lean agreement, less
search traffic, each −1/0/+1, weight = clamp(1 + 0.125·Σ, 0.5, 1.5), with the per-name cap
raised from 33% to **50% of equity**. A wrong factor costs size on a good name and can
never buy a name the hunt did not conviction-rank, which is where `w1` lost.

**The factors are measured on all 105 researched names, not on the 56 the floor buys
(2026-09-18).** The books are placed above the floor because that is what the gate buys;
the factors are a claim about the hunt, and the floor selects on `|impact_sum|`, which is
not what any of the four measure. On the doubled sample **all four keep their sign** and
every level falls, because the below-floor half returns −2.98% per name against +3.69%
above it: more findings +1.32% against +0.18%, retail +2.15% against −0.85%, lean agrees
+2.88% against −1.96%, less search +0.41% against −1.12%. The 49 names below the floor are
the one part of these days no factor was chosen on, and there the two register-backed
factors keep their sign (retail +1.64pp, lean +2.93pp) while the two without it invert
(`evidence` −1.86pp, `search_quiet` −2.29pp). No gap reaches two standard errors and
nothing moves on it.

**The headline mixes a risk decision and a research claim, so read them apart.** Per day
over 12 traded days: **A** normal (equal, cap 33) +4.28%, t 2.36; **B** cap 50 only
+4.94%, t 2.44; **C** w2 weighted at cap 50 +5.12%, t 2.37; **D** w2 weighted at cap 33
+4.37%, t 2.18. A→B is the cap (+0.66pp, and deployment goes 94%→100% because 33% left
cash on thin days). B→C is the weighting: **+0.18pp with the sd up from 7.01 to 7.47, so
t falls**. At the old cap the weighting is worth +0.09pp and t falls to 2.18. **The
capital decision carries the result; the weighting earns close to nothing and buys
variance.** All four factors point the right way one at a time (lean +7.27% against
+0.11%, search-quiet +5.32% against +0.37%, retail +4.68% against +2.47%). `evidence` is
in on instruction and is the one factor H7 measured as `geen effect` alone — first to drop
if w2 underperforms. **The 50% cap is the only risk control in the stage**: the 23%
single-name gap that moved the account 4.5% at a 20% cap and ~7.5% at 33% moves it ~11.5%
at 50%. Nothing is switched on; w2 is computed beside the live rule.

**`w1` IS SUPERSEDED AND KEPT (2026-09-18).** `dashboard/scripts/weighting.py`, version `w1`, frozen today:
`w_score = impact_sum * clamp(1 + 0.15 * Σ tilts, 0.5, 1.5)`, four tilts at −1/0/+1 —
price-lean agreement, search quiet, retail tilt, sector — one magnitude for all four
because four fitted weights on 56 traded names is memorisation. `edge_score.py` is
untouched and the book is still placed on the plain score. **Nothing in that spec may be
re-tuned**: a tilt that turns out wrong becomes `w2` beside `w1`, never an edited
constant, because a constant that moves with the data is not a hypothesis.

**In sample the symmetric variant LOSES, and that is the finding.** +3.09% per name
against +3.69% for the plain rule, on the very days every tilt was chosen from.
Decomposed: the names it drops were correctly dropped (+0.22%), what it keeps beats the
book (+4.27%), and the four names it promotes over the floor return −11.01%. Every tilt
on its own points the right way. The damage is entirely in promotion — the conviction
floor is the only rule here that ever cleared a family-wise correction, and a tilt chosen
on 13 days was overruling it. So `w1_filter` ships beside it: demote-only, structurally
unable to add a name the floor rejected, +4.27% on 48 names. **Both are frozen and both
run forward**; picking the better one on the sample that produced it is the same error
one level up. The `Weging` tab tracks them per day.

**There is a hypothesis register on the dashboard, and it is NOT part of the skill
(2026-09-18).** The `Hypotheses` tab is a place to test, not a step in a routine — do not
fold it into `edge-performance`. Intermediate variables are screened first against three
outcomes that are not the same question (sign right / book return / move size), and the
named hypotheses were written after reading that screen, which the tab states in its own
header. One verdict rule for all of them: the gap carries the predicted sign and clears
two standard errors of its own difference. A hypothesis comparing the same names at two
exits is **paired** and tested on the per-name difference.

The hypotheses are asked of the TRADED BOOK, not of every ranked name, and the verdict
ladder has a middle rung — `mogelijk · meer data` for a gap that is practically large
(≥ 1.5pp per name) with |t| still under 2, printed with how many names it would take to
settle. Of ten on 13 days: one sector carries the result (Consumer Cyclical 27
names, 70.4%, +5.97% against Technology 48.3%, −1.89%), the hunt pays more where it
**agrees with the sealed price lean** (ρ +0.33 on the book, p 0.017), and the conviction
floor — the anchor. **The price-lean result is the uncomfortable one**: this stage exists
to find what the market has missed, so a variable saying it earns most where it follows
the price points the other way, and it is the first thing to measure forward. What does
NOT survive includes two that were expected: bmo over amc, and the amc-early / bmo-late
exit split — the paired tests give +1.88pp (16/28, t 0.93) and +2.18pp (19/28, t 1.20),
both leaning the predicted way and neither clearing |t| = 2. And `retail_tilt` interacts
with the floor rather than adding to it: high tilt above the floor is 78.1% / +4.90%,
high tilt below it 38.1% / −3.66%, low tilt ~46% either way. **Move NOTHING on any of
this** — thirteen days, no multiplicity correction, every rule chosen after seeing these
days. Three of the four variables that clear the screen's rough bar rank move SIZE, which
is volatility and not skill.

**The dashboard's default exit is the strategy's, not a horizon (2026-09-18).** One
column cannot describe this book: amc sells into the opening print at **15:30 CET**
(`mv_open`) and bmo at **20:00 CET** (`hr_22`). `attach_strategy_exit()` resolves it
per session and carries it as if it were a horizon, so every tab reads it like the
eight fixed ones, which stay selectable. On the conviction book it pays +3.69% per name
against +3.19% at the close. **It disagrees with the live config by an hour**:
`orders.exit_mode: amc_open` sells bmo at plain market on stage E's own 13:05 ET run,
which is 19:05 CET. Over the 28 bmo names above the floor the three are monotonic —
+4.24% at 19:05, +4.36% at 20:00, +5.22% at the close — so the config is the worst of
them and the dashboard default is the middle. Pick one rather than leaving the page and
the account disagreeing.

<!-- old CLAUDE.md lines 470-611 -->
**The ordering problem is fixed; the scorer is now the problem.** `researcher_us/EDGE_ANALYSIS.md`
decomposes all six resolved runs, pooling *within* days (`researcher_us/scripts/edge_decompose.py`).
The shipped `edge_score` ranks at ρ=0.243, p=0.156 — not significant. The hunters' raw
impact sum, before the cluster-max, the √k discount, the agreement discount and the
quality multiplier, ranks at ρ=0.407, p=0.017. A paired bootstrap over days puts that
gap at +0.165 with a 95% CI of [+0.082, +0.244], so the aggregation in
`researcher_us/scripts/edge_score.py` is subtractive, not small-sample noise. Traded as a long
top-third / short bottom-third, the shipped ranking returns +2.17pp per day against
+11.45pp for its own raw inputs.

**Money placed on it would have lost to doing nothing.** `researcher_us/scripts/edge_trade.py` runs
each day's ranking as a book, entry at the close before the print and exit after the
first full session. Gross of costs the shipped ranking returns +1.09% per day (t=0.51,
95% CI [−2.72, +4.80]) against **+1.49% for shorting every name and doing no research at
all**; at a 1.5%/day cost it goes negative. The one strategy with a defensible p-value is
minus the 20-day run-up, positive on 6 of 6 days (sign test p=0.031). And the single best
trade in the sample, DLTH +23.20%, turns over $170k a day: six of the ranking's 22
positions traded under $1m a day, and screening to names above $5m of turnover drops 14
of 43 names. Nothing in the budget or the scorer notices capacity.

**Five of the 43 rows are duplicates** — ABM, UNFI, WDH, CAN and GMHS were hunted on
both 09-04 and 09-07 for the same 09-08 prints — so `edge_resolve.py --pool` double-counts
five events and the real sample is 38 events over 5 independent days. De-duplicated,
`edge_score`'s trading return goes to +0.09%/day and −0.1% cumulative: its entire positive
result came from the repeated day. The raw impact sum survives at +5.66%/day (CI
[−0.21, +9.79]) and at +6.05%/day on names above $5m turnover, but a max-statistic test
over the thirteen candidates it was chosen from puts its ranking p at 0.056 — a lead to run
forward, not a finding.

**The direction lives in the large predictions, and only in the impact sum.** The
threshold-free test — does the rank of `|impact sum|` predict whether its sign was right —
gives ρ=+0.514, permutation p=0.0015 to the next close (ρ=+0.331, p=0.046 to the open).
Above the median prediction the sign is right on 74% of events; below it, 53%. As a
threshold, `|pred| >= 3` gives 16/21 with +6.37% per trade (t=2.74, CI [+1.80, +10.72],
+4.87% after a 1.5% cost), and the best of seven thresholds still clears family-wise
correction at p=0.034. It is not one day (spread over five), not the microcaps (median
turnover $7.5m in the top bucket against $69.9m in the bottom), and not a volatility proxy
(the top bucket has the *smallest* median realised move). Run the same test on
`|edge_score|` and it returns +0.077 and −0.003: the scorer destroys the conviction signal
too. See `researcher_us/EDGE_ANALYSIS.md`, "Conviction is where the direction lives" — the
sign of the impact sum over all 38 events is a coin flip (53%), so the conviction floor is
the whole finding.

**About a third of that conviction number is the double hunt.** Every one of the 38 events
was scored while the day's two highest-`hunt_priority` names got two hunters and the rest
got one, and the key is a *sum*, so those names carry the largest conviction by
construction: 10 double-hunted names average 8.00 findings and |impact| 9.13 against 3.71
and 3.53 for the other 28. `researcher_us/scripts/edge_hunter_control.py` rebuilds every name's key
from a single hunter — the only control that keeps all 38 events, since dropping the
double-hunted names selects on a sweep score assigned before any hunting. Rebuilt, the
conviction correlation falls from +0.514 (p=0.002) to +0.361 (p=0.045) and the ranking from
+0.360 to +0.303 (p=0.099). Inflated, not manufactured — but the forward regime is one
hunter per name, so **+0.361 is the number to expect, not +0.514**, and on single-hunted
names alone the `|pred| >= 3` cut the trading rule rests on is 9/14 at +4.62% with a
bootstrap interval spanning zero. See `researcher_us/EDGE_ANALYSIS.md`, "The double hunt inflates
both headline numbers".

**Scored on the sealed backtest corpus, the hunt found no rank signal at all.**
`archive/backtest/runs/edge-corpus/` re-runs stage E over 104 resolved events on 7 days of
point-in-time captures, judged by `archive/backtest/scripts/edge_corpus_report.py`: ρ=+0.073
(p=0.45) raw, +0.109 (p=0.27) normalised, and no subgroup — clean captures, corpora holding
news, measured rather than inferred sessions — reaches significance. That is 104 events
against 38, on a corpus the hunters could not see past, and it is the single most
discouraging number in the repo. Read its caveats in `archive/backtest/FINDINGS.md` §33 before
weighing it: the option anchor is unrecoverable retrospectively so every event runs on the
historical-reaction proxy, and 30 of the captures kept sweeping past the print.

**`impact_sum` sums the HUNTER's sizes, since 2026-09-09.** The 09-09 run caught that
`edge_score.py` was re-sizing every finding to the mean of the hunter's number and the
adversary's `size_check_pct`, so the ρ=0.407 above was measured on the average and every
description of the key as "the hunters' sizes" named the wrong number. Measured both ways
on the same 43 names: the average ranks at ρ=0.407 (p=0.014), the hunter's own number at
**ρ=0.453 (p=0.006)**. They differ by a median 0.80 points per name and reorder the day on
4 of 6 days, so the key now sums the hunter and keeps the adversary's estimate beside it.
`diagnostics.edge_score_legacy` still reads the averaged value and reproduces the old key
exactly. **It is not a return forecast**: regression slope 0.72–0.76 (0.86–0.93 above the
conviction floor), pearson 0.41–0.46, median absolute error 6–7 points against a realised
standard deviation near 11, and it double-counts findings that rest on one document.

**The adversary and the double hunt are both gone (2026-09-09); the day hunts 19 names
with one hunter each.** The adversary returned two numbers and both were subtractive over
215 findings on six days. `size_check_pct`: the hunter's own size ranks at ρ=0.453 against
0.407 for the mean of the two. `priced_in_pct`: every way of letting it touch the ranking
makes it worse, monotonically in how much it removes — the haircut 0.325, dropping
findings at priced_in ≥ 90 gives 0.407, ≥ 80 gives 0.328, ≥ 70 gives 0.221, keeping only
≤ 50 gives 0.305; mean priced_in per name ranks +0.046. Once `impact_sum` became the key
neither number reached the output at all: 8 of 20 subagents changing nothing ranked. The
double hunt went for the same reason — over twelve paired names the gap between two
hunters predicted neither the error (+0.203) nor whether the sign was right (+0.028).

**Two things were knowingly given up, and both belong in every note.** Nothing now checks
a finding for being factually wrong; the adversary was the only thing that did, and on
09-09 it caught a covenant amendment misread by a year and a short-interest claim
contradicted by its own source. And nothing measures the key's reproducibility: while the
double hunt ran, twelve pairs came back with a median gap of 2.40 points and **four of the
twelve had opposite signs**, on a key whose typical size is about 5. Re-run a double-hunt
week occasionally rather than letting that number rot.
`.claude/agents/priced-in-adversary.md` and the brief scripts stay in the tree, unused, so
either pass can be re-run deliberately.

**The exit is in the wrong place for the amc names.** `edge_resolve.py` scores one
window — regular close before the print to regular close after the first full session —
and nobody chose it. `researcher_us/scripts/edge_exit.py` re-resolves all 38 de-duplicated events at
eight horizons off 5-minute pre/post bars (`researcher_us/analysis/edge-exit.json`). No *uniform* early
exit is distinguishable from holding to the close: every horizon's Δρ against the close
has a CI spanning zero, and the family-wise p over the eight is 0.115. But the two legs
of the hold cancel rather than agree. The entry-to-open gap ranks at ρ=0.315 and pays the
whole conviction book (+6.21%, t=2.99); the open-to-close session leg ranks at ρ=0.078
and pays −0.20%, for 6 points of movement sat through. And the two sessions want opposite
things: **amc** gaps at ρ=+0.273 / +8.91% and then gives back −3.00% intraday (−2.61%
day-demeaned, and the book is 6 long / 6 short so it is not drift), while **bmo** is
+0.187 at the open and +0.670 at the close. Selling into the release is the one variant
the sample rejects: only 46% of the move exists there and for bmo names its ranking is
negative. Priced per hour of the clock (`researcher_us/analysis/edge-exit-hourly.html`), the conviction book
peaks at **+6.38% per trade at 09:00 pre-market** (t=3.54) against +5.60% at the close, and
the two sessions peak in different places: amc at +8.45% at 09:00 then bleeding to +5.07%
by 16:00, bmo at zero until 07:00 and then climbing to its best value of +6.23% at the
close. The free control is on the opposite clock — shorting every name pays −0.5 to −2.0
per day before the open and +1.7 to +2.5 after it, so its edge is intraday drift and
exiting at the open removes it as a rival. The hybrid — amc at the opening print, bmo at the close — is the best of six
policies at ρ=0.461 and +7.81% (t=4.01), but it was chosen after reading the split off
these same 38 events, the bootstrap puts its gain at +1.87pp with a CI of [−1.30, +4.55],
and the best of the six beats the close in 91% of resamples. Run it forward; do not
believe it yet. Extended-hours bars carry no volume from this source, so every horizon
before the opening auction is a price that existed and not size that could have traded.

**The exit finding does not replicate on the first two forward days, and a second sample in
this repo contradicts it.** `edge_exit.py --runs <edge dir>` scores any day directly, with a
cutoff at the current clock so nothing unresolved is reported (`researcher_us/analysis/edge-exit-forward.json`).
On 09-08 plus 09-09 — 30 names, 14 above the conviction floor, neither day in the fitted
sample — every horizon available on both days is flat to negative: −1.42% per trade in the
after-hours, −0.05% at the opening print, −1.22% an hour in. On 09-09 the free control paid
+3.9% to +4.5% per day at every hour after 08:00 against −0.2% to −0.9% for the hunt's own
book, and the two largest predictions were both wrong and large (NAVN +10.0 fell 18.4%, WLTH
−10.5 rose 8.0%). And `archive/backtest/RESULTS.md` priced its 37 sealed events at both exits: all
three arms did **better at the close** (+2.16% against +0.90% per trade for arm A). Re-price
those 37 events on the hourly grid before acting on any exit rule. Execution reality, checked
against Alpaca's current docs: extended hours are limit-only, an `opg` (opening auction) order
is rejected between 09:28 and 19:00 ET so no European-afternoon Routine can place one, `cls`
(closing auction) is rejected between 15:50 and 19:00 ET, shorts need a margin account and an
easy-to-borrow name checked daily, and fractional shorts do not exist.

<!-- old CLAUDE.md lines 740-773 -->
**The performance record has its own place, and on the current sample it
contradicts the paragraphs above.** `dashboard/` holds one ledger over every run, every fill the broker reports and the equity curve, plus a dashboard built from
it; `./dashboard/update.sh` rebuilds both (`--serve` makes the page's own
refresh button work) and the `edge-performance` skill folds in what has closed since
the last build and writes the reading into `dashboard/LOG.md`. It is read-only:
it never places an order and never re-scores a run. The page recomputes every statistic
client-side under a lens (research or money), an exit horizon, a conviction threshold,
a per-side turnover floor, a session and a sector — so a threshold can be swept rather
than assumed, which is how the first slice worth acting on turned up: **raising the
threshold lifts bmo monotonically (+2.5% at ≥0 to +12.0% at ≥7) and lowers amc over the
same range (−0.7% to −2.9%)**, and the pooled curve is the average of two opposite
movements. Do not move `conviction_floor` on it yet — at ≥7 that is nine bmo names
against eleven amc. Its first build, 2026-09-17, prices 102 ranked names over 11 days
and puts the pooled ranking at **ρ = −0.145 against −0.137 for the free control**.
The split is by date, not by method: the five days `researcher_us/EDGE_ANALYSIS.md` was
written on pool at ρ ≈ +0.38 and reproduce its conviction figure, and every day from
09-08 onward is at or below zero. The account is +17.3% over eight sessions on nine
closed positions — six longs at +17.7% against three shorts at −13.9%, in a week when
shorting everything paid −1.7% a name, so that number is a market and not a result.
Six of those nine were closed by hand rather than by stage E, and HOFT and CODA sat
95 hours before someone sold them. Read the dashboard's first screen before quoting
any figure in this file: the numbers above were measured on the first six days and
the ledger is what is measuring them now.

**And the stage has not yet beaten a free control.** `-run_up_20d_pct`, one number from
the sealed baseline available before any subagent is spawned, ranks at ρ=0.335 and is
positive on 6 of 6 days when traded (+10.97pp). The hunt's raw evidence leads it by 0.080
with a CI spanning zero. Note also that `edge_resolve.py --pool` concatenates days and
understates every ranker (0.189 vs 0.243 for `edge_score`), that `confidence` and
`baseline_quality` rank at −0.090 and +0.074 and must not be read as reader guidance, and
that `spearman_vs_move_over_implied` normalises 18 of 43 names on a median historical
reaction rather than an option-implied move. Fix the scorer before spending another day
on hunts.

<!-- old CLAUDE.md lines 854-1030 -->
**The hunters moved to Opus 5.5 on 2026-09-22 and became too strict; the prompt was
loosened on 2026-10-01.** `model: opus` is an alias, and between 18:56 and 19:09 UTC on
09-22 it began serving Opus 5.5, with no change in this repo. From 09-23 the US median
|impact_sum| fell from ~1.7–3.0 to ~0.0–0.4 and findings per name from ~3.5 to ~1.1, in
every market at once, and no name cleared the 3.0 floor after 09-23. Searching did not
shrink (sources per hunt 13.9 → 16.6). Filing did: 75% of surfaced items became findings
before, 34% after, and what was rejected was mostly sourced proxy evidence ("weird is
good" in the definition collided with "a proxy is a hypothesis" in rule 5, and the new
model settled it for rule 5). A blinded re-judge of the same evidence by Opus 5
(`research/analyses/rejudge-opus5-vs-opus55/`) sized it 1.77× larger with the same sign
on 18 of 18 names and no better ranking, so the change is scale and filing, not
direction. **Every live hunter in every region now opens with one shared core,
`config/hunter-core.md`**, copied verbatim by `scripts/sync_hunter_core.py` (the smoke
test fails on drift; edit the source, never a copy). It says: search the places a print
turns on and stop when they are empty, because a non-result is a real result; file every
sourced fact, dropping only for no source, outside the window, duplicate or contradicted
by a document, each drop listed in `rejected_candidates`; and size in three steps taken
from stage EU's resolved days: `abs_move_pct` (never shrunk for uncertainty), `p_up`
(where all the uncertainty goes, 50 = non-result), and findings that add up to
(2·p_up/100 − 1)·abs_move_pct. A table maps each lesson to the one number it may move, so
no lesson is applied twice. The corpus hunter is left as it was, for the backtest. The
Opus 5-era prompts are kept in `archive/prompts-opus-5/`. **The 3.0 floor was measured
on Opus 5's scale and has not been re-derived**; read the first forward days under the
new prompt before trusting it either way.

**And the book selects on `impact_scaled`, not `impact_sum`, since 2026-10-02 (operator's
instruction).** `execution.benchmark.key: impact_scaled`, `min_conviction: 1.76`: p80 of
|impact_scaled| over the 133 Opus 5.5 reference names, frozen. `alpaca_trade.py` merges
the field in from `edge-scores-scaled.json` and refuses a name without it, so a run with
no scaled file buys nothing. On the Opus 5.5 re-judge it ranked +0.148 against +0.087 for
`impact_sum`, neither significant; nothing at this floor has been measured. `impact_sum`
stays the ranking key and the 2.8 floor stays its floor; the paragraph below saying
nothing reading the key picks up `impact_scaled` describes the files, not the book.

**The floor is 2.8 since 2026-10-02 (operator's instruction): Opus 5.5's own top 20%.**
p80 of |impact_sum| over the 135 Opus 5.5 reference names `score_report.py` uses (128
blind re-judges, 7 live hunts under the shared core, September Opus 5.5 out); 3.0 was
Opus 5's p53. Frozen, not recomputed per day. On the re-judge's 119 US names it buys 20
(13 right, +2.69% gross, t 1.32) against 17 at 3.0 (12, +3.76%, t 1.66): neither clears
t = 2. It is the first line in `config/pipeline.yaml` that `edge_score.py` reads, so every
stage that inherits the floor moved with it. **Execution was blocked from 09-28 to
10-07**: in auto mode the broad `Bash` allow rule is dropped and the classifier refused
every `alpaca_trade.py` broker call (step 0b on every run, step 7 on 10-07, when RELL went
unbought). Close AMC reached the account throughout, so it was never credentials. Fixed
2026-10-08 with three narrow allow rules in `.claude/settings.json`, one per path the
prompt and skill use (`researcher_us/scripts/`, the `scripts/` shim, `edge/scripts/`).
An auto-mode session refuses to write that file itself ("Self-Modification"), so it was
written from a session outside auto mode at the operator's instruction. A call written
any other way (`python`, an absolute path, an env-var prefix) does not match and is
classified again. `edge_universe.py` got the same three rules, because a misclassified
refusal of it stalled the 10-05 run for about 14 hours and cost the entry. The first run
after the merge settles whether the rule holds: step 0b
in the run log shows a `verify` result, not DENIED.

**Every hunter answers twice since 2026-10-01 (evening), and `impact_sum` is version 2
again (operator's instruction).** The three-step core of the same morning made the
findings ADD UP to (2·p_up/100 − 1)·abs_move_pct, so the key became a probability tier
times the option-implied move and the number of findings stopped mattering. The core's
step 3 now asks for two measurements that are never fitted to each other: (a) each
finding sized on its own, as before 09-22, whose sum is **`impact_sum`, the key** — what
the 3.0 floor was measured on and the only number stage E trades; and (b) `abs_move_pct`
and `p_up`, which `edge_score.py` turns into **`impact_scaled`** and writes to its OWN
file, `edge-scores-scaled.json`, so nothing reading the key (`alpaca_trade.py`, the
dashboard, `edge_sample.py`) can pick it up. `edge_resolve.py` ranks it as
`spearman_impact_scaled`. The filing rules of the morning's core (file every sourced
fact, four reasons to drop) are unchanged. **Every hunt stage pastes
`scripts/score_report.py`'s table at the top of its closing reply**: per name
`impact_sum`, floor, `impact_scaled`, `abs_move_pct`, `p_up`, and for the US (stage E and
E-S) the V2 grounded score, printed as `not run` rather than dropped. **Since 2026-10-01
`impact_sum` and `impact_scaled` each carry a percentile in brackets**, `+3.40 (p87)`: the
share of reference names sized by the SAME model whose |value| is lower, `n<20` until 20
exist. The reference set is the live runs to date (every stage pooled, validation runs
out) plus the blind re-judges already run (`rejudge-opus55-v2-sizing` for Opus 5.5, both
numbers; `rejudge-four-models` for Opus 5, Sonnet 5.5 and Fable 5.1, `impact_scaled`
only). **The September Opus 5.5 hunts are excluded from it, and from the dashboard by
default** (operator's instruction; the dashboard's `zonder sept. Opus 5.5` switch is ON on
load, every market, and `scripts/provenance.py september_opus55()` is the one definition
both use — every Australian name to date is one, so Australia opens empty; the dashboard's
threshold also has a *top X% per model* mode that reads this same reference through
`score_report.Percentiles`): a
live Opus 5.5 run with no `hunter_core` blob in its provenance, and every re-judge row
that judged such a hunt's evidence. It reads SIZE against that model's habit, not a rank
or a probability. Stage E-S runs
`edge_grounded_score.py` on its own directory (it only reads the shadow ledger) and still
never feeds that ledger. On the NKE runs of 2026-10-01 the two keys are equal by
construction, because those hunts were sized under the morning's rule; they diverge from
the next run. Prompt versions `us.v9`, `us-sonnet.v2`, `uk.v7` and so on: never pool
them with the versions before.

**Every US name carries three context labels since 2026-10-02, and nothing acts on them
(operator's instruction).** `researcher_us/scripts/edge_context.py` writes
`<RUN>/edge-context.json`: retail tilt ≥ 50 (the dashboard's definition, percentiles
against the ledger), a Google search spike under 1.0x, taken on the last COMPLETE
Trends day because the run's own day is still being counted and reads low, and 20-day
realised volatility ≥ 58% annualised, frozen at that value as a forward test
(`research/analyses/signal-vs-noise/`: the hit rate tracks RECENT volatility, the live
return per name does not, and the signal-against-noise explanation was refuted). It never
writes `trends-cache.json`. `score_report.py` prints them as `retail ≥50`,
`search quiet` and `vol ≥58` for every name whatever its score; stage E runs it as step 6d, AFTER the
book, so the Google queries cannot cost the entry; stage E-P runs it before its reply.
`alpaca_trade.py`, `edge_score.py` and `panel_score.py` must not read the file and the
smoke test checks it. Below the floor the labels do not make the sign usable
(`research/analyses/below-floor-factors/`).

**The hunters learn from the resolved days through one file, `researcher_us/LESSONS.md`** (since
2026-09-15). It holds the patterns that repeated across the post-mortems of 09-08 through
09-14 — a verified fact is not a predicted reaction, name the line a finding lands on,
the hunter's own caveat has to reach the number, financing is a question, a narrow proxy
loses to a broad series, verify the bar and keep findings inside the exit window,
positioning is the thing to beat — as rules with no company fixes in them. The hunter
now answers two questions (`print_vs_bar_pct` and `expected_move_pct`), each finding
carries `lands_on` and `resolves_by`, and `researcher_us/scripts/edge_postmortem.py` scores a
resolved run finding by finding so the file can grow from measurement.

**`time-not-supplied` rows are checkable, since 2026-09-17, and on that day the check
bought back nothing.** Nasdaq's `time` field is a schedule for `time-pre-market` and
`time-after-hours` and an admission of ignorance for `time-not-supplied`, and the third
case is usually the larger half of the calendar: 20 of 22 rows on 2026-09-17, leaving
**one name in the window**. `researcher_us/scripts/session_resolve.py` checks the dropped rows
against two free sources and no agent — EDGAR kills a row whose results were filed in
the ten days before the event, Nasdaq's press-release feed confirms one the company
itself announced a date for. On the twelve labelled rows of 2026-08-31 the `announced`
test kept **4 of 4 real reporters and none of the 8 phantoms**. It is precise and not
sensitive: on 2026-09-17 it confirmed none of the twenty, and **it was right about all
twenty**. TRT was recovered by hand on the cadence evidence the script had already
returned (`unresolved / fits / last item-2.02 2026-05-14, 126 days`), cleared the floor
at +5.10, was the day's only trade — **and never reported**. EDGAR on 2026-09-18: last
item-2.02 still 2026-05-14, and the 2026-09-15 filings are CERT / Form 25 / 8-A12B, an
exchange transfer. Its baseline now carries `event_occurred: false` and it is out of
every ranking and pooled sample; the trade stands in `alpaca-orders.json` because it
happened. So the measured phantom rate on `time-not-supplied` is **20 of 20** for the
09-17 window and 8 of 8 for 08-31, and withholding `--include-unknown` cost that day
nothing at all. `--announced-only` is still for a day with more confirmed names than
hunters rather than a thin one, but the reason is no longer that it would have cost a
real name — it is that one day of 20 does not establish recall. **The cadence prior is
the part that failed.** It read `fits` on TRT and on two 08-31 phantoms; it is the same
defect that made `priced_in.py`'s cadence heuristic useless as a filter, and on 09-17 a
human read it as confirmation and put 33% of equity behind it. Read it as a prior, never
as evidence a print exists. It cannot settle the **session** either: Nasdaq serves the
release body as a JavaScript shell, so a carried row reaches the sweep with
`session_unresolved: true` and the sweep settles it or drops the name.

**`event_occurred: false` is the retrospective kill, added 2026-09-18.** A sealed
baseline can be amended after its window passes to record that no release came, with the
source that establishes the absence in `event_occurred_note`. `edge_score.py` then marks
the name not rankable ahead of every other reason, because it is the only one settled by
the outcome rather than predicted before it. It does not touch the trade record. TRT on
2026-09-17 is the worked example.

**One issuer is one event, since 2026-09-16.** `researcher_us/scripts/share_class.py` folds a
second share class into its issuer in `edge_universe.py`, before a baseline is sealed,
and `edge_score.py` repeats the check on the scored rows — the folded name keeps its
hunt and its findings but leaves the ranking. On 2026-09-16 LEN and LEN.B were both
hunted and both ranked off one Lennar release, and the run log had to warn in prose
that `edge_resolve.py` would count one print as two events. Earlier runs are unchanged,
so a pooled sample that spans them still carries that pair twice.

**And the file itself is scored, since 2026-09-16.** The hunter sizes the day with the
baseline alone, freezes that draft as `pre_lessons`, reads `researcher_us/LESSONS.md`, then
revises; `edge_score.py` carries `diagnostics.impact_sum_pre_lessons` beside the key and
`edge_resolve.py` ranks both against the same realised move (`spearman_pre_lessons`).
The cost is that the file can no longer steer a search, only a size and a selection.
The gain is that guidance which costs rank correlation shows up within a few resolved
days. Nothing pools yet: until several days carry both numbers, a delta is one day's
noise. The note's
`tradable` column separates thin liquidity from Alpaca borrow (a short Alpaca will not
lend is usually borrowable at IBKR; `elsewhere`, not `no`), and it ends with a critical
read of every floor-clearer. None of this touches the key, the floor or the book rule.

Stage N and stage E overlap deliberately and must not be merged. N forecasts every name
it looks at; E scores whether the market has missed something. If E's ranking turns out
to carry no information that N's does not, that is a result worth having cheaply.

Stage C is not part of the daily advice pipeline and nothing downstream reads it. It
builds the forward corpus the backtest needs, and it is the only stage whose work cannot
be redone tomorrow — the day will have moved. See `archive/backtest/scripts/capture.py`.

