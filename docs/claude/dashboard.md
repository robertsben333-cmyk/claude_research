# The dashboard

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 301-469 -->
**The dashboard is `dashboard/` at the top level, and it is the one reading surface.**
It was `edge/performance/` on the unmerged branch `claude/epic-ride-s4bcg4` until
2026-09-18; merging it was the fix for "there is no dashboard in the repo", which is
what a session concluded from the git history alone while the branch sat unmerged.
Open `dashboard/dashboard.html` off the disk — no server, no network, no CDN — and
rebuild it with `./dashboard/update.sh`. Everything on the page is recomputed
client-side from `dashboard/data/ledger.json`, so every control re-derives every
statistic under it rather than filtering a view. Its own README is the authority on
the controls and the three levels (names / trades / account), which are not the same
thing and must not be mixed.

**The US tabs read stage E-P since 2026-11-13.** Stage E stopped publishing on
2026-10-14, so the US "Verdieping" tabs had frozen there while CI kept building.
`build_ledger.py` now also prices every `edge-panel` run into `names_panel` (key =
side x `panel_pct`, floor 80, the operator's window from `scorebord-frozen.json`);
`names` stays stage E alone because the scorebord and the analyses read it as that. The
page shows one stage at a time (`?stage=E-P` default, `?stage=E`), never both in one
sample. See `dashboard/README.md`, "Two US stages".

**And it rebuilds itself in CI since 2026-09-19, because the button could not work on a
fetched page.** `.github/workflows/dashboard.yml` — the first workflow in this repo —
runs the same `./dashboard/update.sh`, commits `dashboard/` back to `main` and publishes
the page to GitHub Pages at <https://robertsben333-cmyk.github.io/claude_research/> —
**and it is LIVE since 2026-09-22 14:11 UTC**, on Source = *GitHub Actions*. The site is
the dashboard itself: the workflow copies `dashboard.html` to `_site/index.html`, so the
page is at the ROOT of that URL and `…/dashboard/dashboard.html` is a 404 there. Every tab
address works on it (`…/claude_research/#eu/deelmarkt`).

**It was off for days and the failure was silent, which is the part to remember.**
`configure-pages` is refused when it has to CREATE the site, and `continue-on-error` then
reports `conclusion: success` while `outcome` is failure — so the upload and the deploy
skipped and the run went green. The 13:49 UTC run of that day is the worked example: its
"Pages is off" branch fired while the step itself showed success. **The tell is step 9.**
If `Run echo "Pages is off…"` executes, publishing is not happening whatever the run's
colour says; if it is SKIPPED and the `deploy` job runs, the site is live. Verified at
14:11 UTC: configure-pages success, step 9 skipped, upload success, deploy success, and
the served bytes are the current build (`c44129d`).

The switch can only be flipped by a person in Settings → Pages; nothing in this repo can
do it, and `enablement: true` on the action does not substitute for it. **`index.html` at
the repository root is the other route and is currently unused**: a redirect to
`dashboard/dashboard.html` carrying `location.hash` and `location.search`, plus
`.nojekyll`, for Source = *Deploy from a branch* (`main`, `/ (root)`), which asks nothing
of `GITHUB_TOKEN`. It is deliberately NOT a copy of the dashboard — one generated page, one
place — and it is served by that route only, so it costs nothing where it sits. It
fires at 11:40 and 21:40 UTC on weekdays, on a push touching `research/` or the scripts,
and on demand. The page's own button now knows which of the two worlds it is in: a local
rebuilder on `127.0.0.1:8765` (**live**) or the workflow (**CI**), and on a fetched page
a click dispatches the run, watches it and reloads. It is read-only about the broker like
every other part of `dashboard/` — no order is ever placed, cancelled or amended from it.
Two things it needs: `ALPACA_API_KEY_ID` / `ALPACA_API_SECRET_KEY` as **repository
secrets**, without which the build passes `--offline` and the trades and equity curve
stay at the last build that had them; and a GitHub token in the browser for the button
to dispatch, without which the click opens the workflow page instead. **Its commit
touches only `dashboard/` and the three feeder files, and its `paths:` filter excludes
them, so it cannot trigger itself** — do not add `dashboard/**` to that filter.

**The dashboard opens on Stand since 2026-10-15, on the scorebord's approach
(operator's request: "what is critical and easily viewed, what is details").** Stand answers
four things in one column: what needs attention (a broker not read, an unfinished run, a
silent market), what is open now, whether each stage's CURRENT version's strong calls earn
(the scorebord's verdicts, older versions folded), and the account. It reads "strong" from
`data/scorebord.json`, inlined, so `update.sh` builds the scorebord BEFORE the dashboard;
do not swap them back. Everything below this paragraph now lives one level down, under
**Verdieping per markt**, with every `#market/tab` address unchanged. See
`dashboard/README.md`, "Two layers".

**The market is the top axis of the dashboard since 2026-09-22, and the tab row is
rebuilt under it.** A bar above the tabs picks US, Europa, Japan, Australië or Canada;
the US keeps its sixteen tabs and each other market gets the same suite minus what it
cannot have — **Handel, Capaciteit, Kosten and Weging do not exist off the US**, because
those stages have no broker. An analysis tab appears only when its data carries it (Score,
Aanloop and Drempel at ONE resolved name since 2026-10-02, with the US charts on every
market tab and ρ still withheld below five; Lessons at a frozen `pre_lessons` draft,
Taal at a `pre_local` one, which only runs sealed before 2026-09-22 carry, plus `Deelmarkt` for EU, `Ankerarm` for CA and `Soort` for AU),
and **Overzicht lists what is still shut and what opens it** — without that a short row
reads as a dashboard that does not know those analyses.

**The row is the index, and every tab has an address (2026-09-22).** The tabs sit in six
named groups (Kern · Rangschikking · Klok · Doorsnedes · Register · Bronnen; Kern was Stand until 2026-10-15) printed above
each block, and both rows are **sorted by group** because the heading is drawn when the
group changes — a non-contiguous group printed `DOORSNEDES` twice on the European row.
Every tab carries the question it answers, on hover and in full on the new **Index** tab,
which lists every tab of every market with that question and whether it is open. And every
tab has an address in the hash, `#market/tab` (`#eu/deelmarkt`, `#us/drempel`), written
with `replaceState` so Back leaves the page instead of walking the click history; an
address that points nowhere opens that market's Overzicht and rewrites itself. The market
bar and the tab row now sit **above** the filter bar: on a phone the sticky controls pushed
the top axis a whole screen below the bottom one. The gate is computed with the
conviction threshold OFF on purpose: a control may narrow a number and may never close the
tab a reader is standing on.

**The researchers that place no orders are the research level only.** `Europa`, `Japan`,
`Australië` and `Canada` are fed by
`dashboard/scripts/build_markets.py` into `dashboard/data/markets.json`, which
`build_dashboard.py` inlines beside the ledger; `update.sh` runs it with `--resolve` as a
third feeder that may fail without costing the rebuild. **There is no money level on
those tabs and there must not be one**: stages EU, J, AU and CA place no orders, so the
ledger's trades and equity curve say nothing about them, and the filter bar (lens, cap,
sector, exit horizon) belongs to the ledger and is hidden off the US. The collector does NOT own the outcome window — Europe and Australia are
`close(D−1) → close(D)`, Tokyo is close to next open — it reads the `*-resolved.json`
that `eu_resolve.py`, `jp_resolve.py`, `au_resolve.py` and `ca_resolve.py` write, and
with `--resolve`
calls the market's own resolver for a run whose window has closed and which has none. A
resolved file whose rows are all `move_pending` is fetched again, because Yahoo's
European closes lag a session and treating that file as done would freeze the day at
nothing for good.

**What those tabs show today is almost nothing, which is the point of building them
now.** Europe: four runs, 18 hunted names, 59 findings, and **the only resolved days are
the two validation runs that ran on synthetic findings** — excluded by default, behind a
switch that names them. Japan: two hunted days, three names, nothing resolved, plus two
days on which Tokyo was shut and the runs table prints the holiday instead of a zero.
Australia and Canada: no run directory in `research/` at all, since neither
validation landed there and stage CA has not fired yet, so those two show Overzicht and
Data and nothing else. Three rules are enforced in the rendering rather than left to a reader: an
unhunted name (`rankable: false`, seven UK names on 09-23) is shown with
`not_rankable_because` instead of the 0 the scorer writes and counts in no statistic; a
shut exchange is not a failed run; and **ρ is withheld below five names**, because on
three a rank correlation of 1.0 arrives one time in six and `au_resolve.py` already says
so.

**Three new questions, three near-nulls and one lead (2026-09-18).** They are tabs on
that dashboard — `Instap`, `Aanloop`, `Zoekvolume`, plus `Agenda` — not separate pages.
An earlier standalone set under `researcher_us/analysis/dashboard/` was deleted the same day: two
renderers over one dataset is the drift this repo keeps paying for. The artifact
https://claude.ai/artifact/JjEfQYMhb1UN25SCGp4SK3 is a dated snapshot of that interim
version and is not maintained.

- **The pre-print run-up says nothing** (`edge_runup.py`). The 2/5/10/20-session return
  to the 20:00 CET entry does not predict whether the hunt's sign was right: largest
  |ρ| 0.153, smallest p 0.117, hit rate flat at 49–57% across run-up terciles. And
  agreement between run-up and prediction does not pay on the book that is traded — over
  all names the 2d window looks helpful (+2.55% against −1.12%), above the floor it
  **inverts at all four windows** (10d: +0.71% agreeing against +5.75% disagreeing).
  Two subsets pointing opposite ways with overlapping intervals are noise measured twice.
- **The entry hour does not matter** (`edge_entry_clock.py`). Exit held fixed, entry
  swept 10:00–16:00 ET in half hours: best minus worst over the whole session is
  **0.40pp** on the conviction book against a per-trade sd of 15. The close is nominally
  best (+3.59% against +3.37% at 20:00 CET) and that gap is not worth acting on. There is
  no intraday drift to time either — no t above 1.6 on the unsigned drift to the close.
  What the grid cannot see is the SPREAD, which is the one real argument for entering
  later and is unmeasured; TRT quoted a 14.6% half-spread on 09-17.
- **Google search attention is the one lead** (`edge_search_volume.py`). Daily Trends
  interest, US, 90 days to the entry, one fixed query per company (registered name minus
  the legal suffix, never the ticker — "TRT" and "RH" are English words). Above the
  floor the entry-day spike ranks at **ρ=−0.504, permutation p=0.018 on 22 events**: more
  attention, worse outcome, and the high-attention names also move least (median 4.67%
  against 10.08%). It is one cell out of ten looked at — **p=0.18 after Bonferroni** — and
  the measurable half is systematically the liquid half (median turnover $22.7m against
  $1.4m for the names Google reports nothing for). The cheap way to settle it is to put
  the spike in the sealed baseline beside `run_up_20d_pct` and let it pool.
  **Read `measures()` before trusting any Trends number**: each series is normalised to
  its own maximum, so a name searched on three of ninety days reads 0…0,100 and a spike
  over a zero median comes out at 100×. Eleven such names filled the top tercile on the
  first run. A series now needs a non-zero median to be scored at all.

**`edge_runup.py`, `edge_entry_clock.py` and `edge_search_volume.py` are the CLI
versions of those three tabs.** The dashboard does not call the first two — the ledger
computes `enpx` and `runup_*d` from its own bars, so there is one price source — but it
does read `edge-search-volume.json`, and `update.sh` runs that script and the calendar
before every build. Either feeder may fail without costing the rebuild.

**`edge_calendar.py` is the forward week, with both gates applied.** Nasdaq's calendar
with the `time-not-supplied` rows and the `min_dollar_volume_usd` floor counted
separately rather than folded together, so the candidate count is honest: 80 rows to
2026-09-25, 25 with a confirmed session, 22 clearing the floor. It carries no prediction —
that comes from a hunt that has not run.

