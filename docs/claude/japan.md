# Stage J

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1352-1459 -->
**Stage J is a second market, added 2026-09-18: `researcher_japan/`.** The same
hunt, the same hunter contract and — deliberately — the *same scorer*
(`researcher_us/scripts/edge_score.py`, unchanged), run over Tokyo. It exists to ask
whether the result stage E is chasing is a property of the method or a property of the
US market. **It places no orders.** There is no execution block, no broker call and
there must not be one; that is the one thing that separates it from stage E.

Korea was the original target and was rejected on measurement, not on taste. Querying
DART directly: Korean periodic filings arrive in four spikes a year of roughly 3,000
each (Nov 3,077 quarterly, Mar 2,880 annual, May 3,059, Aug 3,121) and the weeks between
carry almost nothing — 14–18 September 2026 had zero quarterly or semi-annual reports.
Korean issuers are near-universally December fiscal year-end, so they all report at once.
Korea also has no mandatory forward earnings-date notice (the 결산실적 예고 공시 is
explicitly voluntary), no liquid single-stock options, and KIND returns 403 here.
Japan's fiscal year-ends are staggered, so the flow never stops: counting 決算短信 on
TDnet, 456 on 2026-08-14 at the peak but still 79 on 09-11, 39 on 09-18 and 11 on 09-17
off-season. The quietest day sampled was half the US stage's daily universe.

**Three things about stage J that a reader will otherwise get wrong.** First, **the
missing option anchor is substituted, not merely disclosed.** Japan has no liquid
single-stock options, so until 2026-09-18 `priced_lean_pct` was `-0.05 *
run_up_20d_pct` — which is *also the free control every ranker is measured against*, so
the baseline's lean and its own benchmark were one number and `baseline_quality` was
capped at 0.40. `researcher_japan/scripts/jp_positioning.py` now supplies three
substitutes from what Tokyo does publish: JPX's daily disclosed short register (every
position at or above 0.5% of shares outstanding, so an absent name is a real zero), the
change in that register (shorts building or covering into the print), and 信用倍率, the
margin long/short ratio. Measured on the 2026-09-11 universe the lean's correlation with
the free control fell from **1.0 by construction to 0.446–0.59** and `baseline_quality`
rose from **0.40 to 0.725**. The weights are priors with no Japanese measurement behind
them, so `jp_resolve.py` ranks every component separately and reports
`lean_vs_free_control_rho` — if that climbs back to 1.0 the sources stopped resolving and
the lean is the run-up again. What is still absent: none of it says what the market
expects from *this* print, so `archive/backtest/FINDINGS.md` §33 (ρ=+0.073, p=0.45 over 104
events) is made testable, not refuted.

Second, the day is **cut at random**: microcaps go on median 20-day turnover (¥30m, the
same ~$200k/day the US run screens on), and if more than 25 survive a **date-seeded
random draw** picks them, because any other cut is a second ranking the scorer cannot
see — which is exactly what the double hunt turned out to be. Third, `history` is an
**estimated cadence**, not a record of announcement dates; TDnet keeps only ~31 days, so
prior dates are inferred by applying this quarter's notified lag backwards. It is a
scale. Reading a cadence prior as evidence is how TRT got ranked, traded and never
reported.

**The shared scorer gained two optional baseline keys on 2026-09-18, and US output is
byte-identical.** `edge_score.baseline_quality()` now reads `anchor_quality:
{magnitude, direction}` when a baseline supplies it, and `edge_score.priced_lean_pct()`
returns a baseline's own `priced_lean_pct` when it carries one. Both branches are
unreachable for a US baseline, which sets neither key. Verified by rescoring
`research/2026/09/2026-09-10/edge`: 17 rows compared, 0 changed.

**Stage J's Routine can be edited from a session, and one thing about it is still
unverified.** `trig_0192kQeqhumBKpNGzzyQrS1H` was created by a session, so
`update_trigger` works on it — its prompt was rewritten on 2026-09-18 at 17:38 UTC and
its `updated_at` moved. That is the one thing stage E's Routine cannot do, so keep
`researcher_japan/routine-prompts/japan-hunt.md` in step with it from a session rather
than by hand. **What is NOT verified**: it came back with empty `sources`, `outcomes`
and `allowed_tools`, unlike the pipeline Routines which all carry a populated repository
source and tool list. Its prompt clones the repo itself at step 0, so this may be
harmless, but that path needs `add_repo` and `register_repo_root`, and `update_trigger`
cannot set those three fields. Fire it once by hand and read the result, or recreate it
from the Routines UI, before believing a quiet morning.

**Tokyo closes more often than the cron does.** 2026-09-21, 09-22 and 09-23 are
敬老の日, a 国民の休日 and 秋分の日, so the first three scheduled fires after this was
built all land on a shut exchange. `jp_universe.py` reads the Cabinet Office's own
国民の祝日 list and writes `market_closed` into the universe file, because an empty
calendar otherwise has two causes that look identical and mean opposite things: the
exchange is shut (nothing to wait for) or the fiscal cohort's sheet is not up yet.

**The stage was run end to end with real hunters on 2026-09-18**, over the first two
Tokyo sessions that have scheduled prints: 09-24 4716 日本オラクル `impact_sum` −3.50
(above the floor), 09-25 2742 ハローズ −3.90 (above) and 3333 あさひ −2.50 (below).
`baseline_quality` read 0.725 on all three. 3333's `pre_lessons` sum (−3.0) differs from
its key (−2.5), so the lessons control is live and measurable. Three defects came out of
that run and all three are fixed: **`WebFetch` returns HTTP 403 where `curl` returns 200
on the same URL** — verified on kabutan and on TDnet's list and its 月次 PDFs, which are
the highest-value Japanese series — so `unpriced-hunter-jp` carries `Bash` and documents
the fallback; **the 20-day run-up hid the move that mattered** (4716 read −0.42% over 20
days against +4.38% over five, on a US-parent read-through), so `run_up_5d_pct` is sealed
and `jp_resolve.py` ranks it as its own free control, deliberately NOT folded into
`priced_lean_pct`; and the holiday handling above.

**Japan was not performing, and a third of that was the ruler (2026-10-01, `jp.v5`).**
Four days resolved, eight names, and on the old window one sign right in seven. **The TSE
closes at 15:30 since 2024-11-05, not 15:00**, and Japanese companies release at fixed
times that are often inside the session (13:00, 13:30, 15:00): four of the first
seventeen hunted names did. `jp_resolve.py` entered everything at the event-day close,
so those names were scored from a price that already held their reaction; it now reads
the TDnet release time and enters an in-session release at the sealed 10:05 JST spot
(same-morning seals only, else the previous close), with `entry_basis`,
`release_time_jst` and the old window in `move_close_to_close_pct`. Re-resolved: **three
of seven**, still no edge. The other cause was the hunter: told the company plan is the
bar, it filed "the 月次 show a miss against plan" four times, negative five calls in
seven, and two of those four fell. The miss was public. `unpriced-hunter-jp` now ranks
what a release ADDS (a forecast revision against 四季報/IFIS, shareholder returns, the
new year's guide, then the quarter against the company's own progress-rate history),
asks for the release time, and treats a visible miss as priced; `researcher_japan/LESSONS.md`
holds the two measured rules with their counts. **Eight names is not a result**: `jp.v5`
is compared forward against `jp.v3` on the dashboard's Versies tab, never pooled with it.

The stack was first validated end to end on 2026-09-18 against
2026-09-11 (76 scheduled, 34 eligible, 25 drawn, 24 of 25 confirmed on TDnet, one
correctly killed as `event_occurred: false`, median realised move 2.87%) using
*synthetic* findings, which ranked at ρ=0.154, p=0.47 — what random findings should do.
See `researcher_japan/README.md`.

