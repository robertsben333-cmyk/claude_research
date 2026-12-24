# Stage EU

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1768-2147 -->
**Stage EU is a third market, added 2026-09-18: `researcher_europe/`.** Ten European
markets pooled into one stage, on the same scorer again
(`researcher_us/scripts/edge_score.py`). **It places no orders.** Alpaca carries none of
these venues, so execution would be a separate build against a different broker.

**SEVEN MARKETS WERE ADDED ON 2026-09-19 AND THE CAP WENT FROM 12 TO 20**, on the
operator's instruction: Stockholm, Copenhagen, Oslo, Helsinki, Milan, Madrid and Warsaw,
on the same $200k floor and the same scorer. **The obvious measurement says they add
nothing and it is measuring the wrong window.** Over the ten sessions 2026-09-21 → 10-02
they add SIX names to a pooled median of seven a day, because late September is the UK's
month. By month of forward vendor events, **October is the existing stage's thinnest at
114 for UK+DE+FR and the new seven carry 456**; November is 309 against 515; February and
March are barely touched. Sweden alone carries 259 October events. And the cadence is
better — measured median gaps of 91–98 days across the Nordics and Poland against the
UK's 217 and France's 204 — so a Nordic name recurs four times a year where a UK one
recurs twice.

**THEY ARE NOT EQUALLY INSTRUMENTED AND THAT IS THE PART TO CARRY INTO ANY POOLED
NUMBER.** `researcher_europe/scripts/eu_market.py`'s `CAPABILITY` is the measured table
and the code reads it rather than assuming. Norway is now the best-instrumented market in
this stage after the UK — a dated short-position event history, a true ticker-keyed day
archive, and the only other market whose `history` carries OBSERVED announcement dates
rather than a cadence estimate. Sweden, Denmark and Finland have registers and a day
archive, but the Nasdaq Nordic feed **has no date query at all** — its `fromDate` is
accepted and ignored — so it is paged back about twelve days and `event_occurred: false`
is reachable only inside that window: **resolve a Nordic run within about a week**. Italy
has both, behind a WAF that answers about 7 of 8. **Spain and Poland have NEITHER a short
register NOR a day archive**, so those names carry no positioning anchor — their
`priced_lean_pct` IS the free control every ranker is measured against, so they cannot
beat the benchmark with anything that uses it — and their prints can never be confirmed
or killed. Both were given the eight-try standard that rescued France and Italy and
failed it (`gpw.pl` and `espi.pap.pl` scored 0 of 8 on the sweep where emarketstorage
scored 7 of 8). A pooled ρ that does not say how much of it is `es`/`pl` is being
oversold.

**Five defects were found building it and all five are fixed; two would have failed
silently.** YAML parsed unquoted `no` as boolean False, which dropped Norway from the
configured market list without an error — the smoke test now asserts it. Nordic share
classes are `OMXSTO:INVE_A` on the vendor and `INVE-A.ST` on Yahoo, and a wrong symbol
returns an empty chart rather than an error, so the day would quietly have lost its
largest Nordic names. Norway's observed history counted "Invitation to Q4 results" as a
print — 12 of Nordic Semiconductor's 25 rows, each a week before the real event, halving
the measured reaction scale. Sweden's ODS was read as a dated history and is a per-issuer
snapshot, so the change came out equal to the level for all 342 names. And eMarket
STORAGE's `data_to` is EXCLUSIVE, so a naive single-day query returns zero rows and looks
exactly like a silent day.

**The draw is random and the calendar is seasonal, so a day can be one market.** 15 of 20
names were Swedish on 2026-10-22. That is a correlated exposure the scorer cannot see —
the same shape as the four US names the IEEPA tariff refunds ranked together on
2026-09-10. The draw is deliberately NOT stratified, because a per-market quota is a
second selection and this stage has already paid once for a cut the scorer could not see;
`selection.market_concentration` in the universe file carries it instead, and the note
must report it.

**`researcher_europe/scripts/eu_sheet.py` is new**: ODS and XLSX with the standard
library, because Sweden's and Italy's registers are spreadsheets and this container has
no `openpyxl`, no `odfpy` and no `pandas` — the same constraint that produced
`eu_pdftext.py`.

**The Routine's prompt was re-pasted from a session on 2026-09-19 at 13:25 UTC** and its
`updated_at` confirms it. It now names all ten markets, the cap of 20 and the seven
hunters including `unpriced-hunter-nordic`, and it carries the per-market resolve
deadline. It was renamed to "Stage EU — Europe researcher (10 markets)". **Unlike stage
E's, this Routine CAN be edited from a session**, so
`researcher_europe/routine-prompts/europe-hunt.md` and the Routine must move in the same
commit — that file now carries the pasted text verbatim.

**And that call corrected a claim this file and the prompt file both carried.** Stage
EU's Routine does NOT have empty `sources`, `outcomes` and `allowed_tools` any more: the
update response returns a populated `session_request.config` with a `git_repository`
source for this repo, a full `allowed_tools` preset, and an **`outcomes` branch of
`claude/pensive-sagan`**. So a fired session does get a checkout.

**AND THE OUTCOME BRANCH ROTATES, SO IT IS NOT A LOOSE END TO CLEAR (2026-09-22).** Read
back from every editable Routine while the bilingual-pass prompts were being re-pasted:
stage EU carries **`claude/clever-gates`** where it read `claude/pensive-sagan` three days
earlier, stage CA `claude/affectionate-mendel`, stage AU `claude/tender-brahmagupta`. It is
assigned outside this repo, per Routine, and it CHANGES — so no prompt can name it
correctly for long, and the paragraph below asking the operator to clear it in the UI is
chasing a moving value. `EARNINGS_DATA_BRANCH=main` is the whole fix and it is already in
the EU, CA and AU prompts. Read the rest of this paragraph as the mechanism, not as an
outstanding job.

**THE OUTCOME BRANCH CANNOT BE CHANGED FROM A SESSION, AND THE PROMPT NOW PINS THE
DESTINATION INSTEAD (2026-09-21).** `update_trigger` takes only `name`,
`cron_expression`, `enabled`, `model`, `prompt` and `run_once_at` — there is no field for
`sources` or `outcomes`, and `create_trigger` has none either, so
`outcomes: claude/pensive-sagan` is settable **only from the Routines UI**. Changing it
there is the operator's job and it is the one loose end left on this stage.

What was done instead is the part that actually decides where the day's research lands:
the prompt re-pasted at 06:46 UTC **exports `EARNINGS_DATA_BRANCH=main` explicitly**
before calling `publish.sh`, and then runs `git fetch origin main && git log --oneline -1
origin/main` and requires the run to say in its reply if its own commit is not there.
`publish.sh` performs a real `git push` to that branch, which is a different mechanism
from the harness's `outcomes` metadata — so pinning the variable makes the data
destination deterministic whatever the outcome field says, and the verification line
makes a wrong destination visible instead of silent. **That is belt-and-braces, not a
fix**: until somebody clears the `outcomes` branch in the UI, the two still disagree on
paper, and the first fire under this prompt is the observation that settles it.

**Its Routine exists since 2026-09-19: `trig_018WGfdq2fUm1ZqJhCGQ1wde`, cron
`30 13 * * 1-5`.** Created by a session, so `update_trigger` works on it, and
`researcher_europe/routine-prompts/europe-hunt.md` must be changed in the same commit as
any re-paste. It came back with empty `sources`, `outcomes` and `allowed_tools` exactly as
stage J's did. **The hand-fire meant to settle whether a fired session gets a checkout did
not settle it**: session `cse_01GPAvkwHzwzxuWdsscSUPUN`, 2026-09-19 08:24 UTC, spent 165k
tokens over ten minutes and **published nothing at all** — no commit, no branch, no run
directory on any remote — and its transcript cannot be read from another session. So the
prompt was rewritten at 08:39 UTC to stop depending on the answer: step 0 clones the repo
when `CLAUDE.md` is absent and distinguishes "no repo" from "branch not merged", and every
fire must now publish something, even an empty day or a failure, because a fire that
publishes nothing is indistinguishable from a Routine that never fired. It served on
`claude-sonnet-5` while the `europe_hunt` block asks for `model: opus`; the config governs
the hunters it spawns, the Routine's model governs the session that orchestrates them, and
whether that matters is unmeasured.

**It fires two hours before the European close, not after it, on the operator's
instruction.** The obvious slot is after the 17:30 CET closes so every `close(D-1)` is
final. 13:30 UTC is 15:30 Amsterdam in summer and 14:30 in winter, while the markets are
still trading. This does **not** corrupt the measurement, because `eu_resolve.py` takes the
realised move from daily bars and never from the sealed spot; it does mean the sealed spot
and `run_up_20d_pct` are intraday prices, struck at the same instant as the free control
they are measured against. Never call the sealed spot a close. The cron is UTC and the
exchanges are not, so the gap widens to three hours after the October change.

**Pooling is not a convenience, it is the only thing that makes the stage possible.**
Each market fails the stream test alone and each fails it differently: Germany's Prime
Standard quarterly statement under §63 BörsO is real (156 of 259 names quarterly, median
gap 97 days) but **synchronised** — 153 of 259 forward events land in November and one in
June, which is the Korea failure mode in milder form. France is thinner still (17 of 161
quarterly) and 94 of 161 events fall in February–March. **The UK is the staggered one**,
with every month carrying a non-trivial count, which is the December/March/June/September
year-end spread Korea and China lack entirely — but above a $1m/day floor the UK alone
runs a median of 4 names and bottoms out at 1 on Fridays. They peak in different months,
so pooled the day clears the Japan bar on a median day and **not on every day**: August,
late December, Fridays and the German June–July gap still give two- and three-name days.

**The option anchor was expected to be Europe's advantage over Tokyo and it is not
there.** No European single-stock chain proved retrievable free from this container:
Yahoo returns 21 expiries for AAPL and **zero** for SAP.DE, MC.PA, BARC.L and BNP.PA;
Eurex's daily zip downloads but carries trading parameters only, no settlement prices, no
open interest, no underlying map. The coverage fraction could not be measured because the
coverage could not be reached. **So Europe runs anchor-less exactly like Japan** — the
regime `archive/backtest/FINDINGS.md` §33 priced at ρ=+0.073, p=0.45 over 104 events.

**What Europe does have, and Tokyo does not, is a short register worth using — and
since 2026-09-19 all three markets' registers read.** The FCA publishes current
aggregated net short positions as a plain CSV *and* the full per-holder history back to
2012, so a European positioning anchor can be **backtested**, which JPX's cannot.
Coverage of the UK results cohort is 89% in the $1–5m turnover band against Japan's 9–11
of 25 names. Germany resolves through the Bundesanzeiger with a session cookie.

**France was the unsolved leg and the diagnosis that closed it was wrong.** Phase 1
tried `www.data.gouv.fr` four times, got four connection resets and wrote the host off
as unreachable. Re-tested eighteen times it answers **roughly one request in three** —
the failure is a TLS exchange that dies after 7s, indistinguishable from a block and not
one, and a tight retry loop scores 0 of 12 where a 2–4s backoff scores about 1 in 3. So
`eu_positioning.load_fr()` takes two retried hops: the dataset endpoint for the
resource's current URL (the filename carries an export timestamp and changes daily),
then the CSV off `object-api.infra.data.gouv.fr`, which has never failed here. **5.1 MB,
40,696 per-holder rows back to 2012, 74 issuers with an open position** (Ubisoft 12.56%
across 11 sellers, Valeo 10.69%, Renault 9.59%). Its publication **end** dates let the
aggregate be reconstructed as of any past date, so the French change is measured rather
than approximated and the anchor is backtestable — better instrumented than Germany's
current-only snapshot. A register that fails on the day is served from cache for up to
five days with `stale_cache_days` set. What is still true: the French financial press
(Les Echos, Investir, Boursier, Zonebourse, actusnews) is shut to both `curl` and
`WebFetch`, so France remains the thinnest leg on sources, and it carries 74 disclosed
issuers against 419 UK and 124 German.

**The Japan `curl`-beats-`WebFetch` finding does not generalise.** On this path the two
mostly agree; what differs is paywalls, not the fetcher. Each hunter definition carries
its own measured reachability table rather than inheriting Japan's.

**Europe reports before the open, which no other stage does.** 339 of 379 UK results
announcements landed before 08:00 London (89.4%), so the window is
`close(D−1) → close(D)` and **the baseline must be sealed the evening before**. Getting
this wrong is not cosmetic: Barratt Redrow moved +11.72% over the correct window and
+1.78% over the one a US-shaped stage would have used.

**The calendar is far cleaner than the US one.** Measured against four full weeks of the
RNS record via Investegate — a full mirror queryable by date back to 1999, where TDnet
keeps about 31 days — TradingView's forward rows show a **2.2% phantom rate** (88 of 90
UK rows had a same-day results RNS from the same issuer) against the US
`time-not-supplied` rate of 20 of 20. Six of the eight apparent misses were a headline
classifier, not a missing print.

**Germany and France have day archives too, since 2026-09-19 (`eu_archive.py`), and
Phase 1 was wrong about both.** France is `info-financiere.gouv.fr`, the AMF's own
regulated-information flux: an Opendatasoft API, no key, **536,868 records back to
2012**, current to yesterday, 42–152 filings a day, queryable by date. It is the only
one of the three that carries **the issuer's own declared filing category**, which is the
one real fix for the Trustpilot failure mode — a French results release is often filed as
*Informations privilégiées / Communiqué sur comptes, résultats*, which a headline
classifier reads as nothing; over twenty sampled days 78 of 178 results rows classify by
category and 100 by headline. Germany is the EQS-News **search** — `/search-results/`,
paginated at `/page/<n>/`, 67 pages for one mid-cap — not the front page Phase 1 measured
and wrote off as same-day-only. Two German catches: EQS has **no whole-day query**, so
the German archive is assembled per issuer and `event_occurred: false` is unreachable
there by construction; and `searchword=HORNBACH Holding AG & Co. KGaA` returns **zero**
rows where `HORNBACH` returns 25, because the search ANDs over words.

**What the archives changed about the measured stream: France is 3.6× the vendor,
Germany is 0.78×.** Unfiltered, one issuer counted once a day, on the week where the
vendor's last-release field is current: UK 23.4 measured against 13.6 vendor rows a day
(1.7×), **France 10.0 against 2.8**, Germany 1.6 against 0.6 on single digits — and in
Germany's August peak week **10.8 measured against 13.8 vendor rows**. So the UK's 2.2×
undercount generalises to France and not to Germany; France's contribution to the pooled
stream is materially larger than `SUBMARKET.md` claimed, and the thin German months are
seasonality, not a bad feed. Phantom rates against the archives: UK 2 of 90, **France 1
of 17** (plus one vendor date off by a day), Germany **not measurable** — three of six
rows returned nothing from a per-issuer search, which is not a phantom.

**Yahoo's European daily closes lag, so a European run cannot be resolved the morning
after the print.** Measured 2026-09-19: `.PA` and `.DE` carried timestamps for 09-17 and
09-18 with **null closes**, on liquid names as well as thin ones, `.L` one session
behind. `eu_resolve.py` carries `last_bar_date` and `move_pending` per row and warns when
every row is pending.

**The size band contradicts the obvious prior and the universe is deliberately NOT cut to
it.** Analyst coverage runs 1–2.5 names below $1m/day, 5–7 at $1–5m, 11–13 at $5–25m and
16–19.5 above — so MDAX/SDAX, SBF 120 ex-CAC 40 and FTSE 250 sit in the *well-covered*
band and the genuinely under-read one is $1–5m, a band lower than "mid cap" would suggest.
Selecting the universe on the thesis would make the thesis unfalsifiable, so the stage
takes a turnover floor then a seeded random draw, carries `analyst_band` in every
baseline, and `eu_resolve.py` ranks the hunt **by band**. Let the measurement find the
band.

**The floor moved from $1m to $200k on 2026-09-19, on the operator's instruction, and
the cost is now carried in the data.** The reason given: $200k is what stages E and J
screen on, so all three markets are cut the same way and their resolved numbers are
comparable, and it adds names on exactly the thin days. Measured forward over ten
sessions (2026-09-21 → 10-02, live vendor calendar and live tape) it is **not
cosmetic**: the pooled day goes from a median 2.5 names to **6.5** and a mean 2.8 to
6.1, 28 names to 61 over the ten days, with France going from a median of zero a day to
one. What it costs is the anchor — in the UK the short register names **80% of the names
above $1m and 32% of the names the new floor adds** (16/20 against 8/25), which is less
bad than Phase 1's "12% below $1m" suggested because that figure pooled the $200k–$1m
band with everything under it. So every baseline now seals **`anchor_covered`** (true
only where the register names that issuer; a truncated zero and an unreadable register
are both false, kept apart by `anchor_coverage.state`), `anchor_quality.direction` pays
a truncated zero 0.15 where a disclosure earns 0.45, and `eu_resolve.py` reports
**`by_anchor_covered`** — Spearman, sign rate and count in each arm. If the half this
floor bought ranks at zero, a fortnight of pooled days says so rather than nobody ever
finding out.

**EVERY FOREIGN HUNTER NOW RUNS ONE BILINGUAL PASS (2026-09-22, the operator's
instruction), AND THE LANGUAGE CONTROL IS GONE WITH IT.** Stage EU's seven hunters and
stage CA's search English and the local language together in a single pass. Until that
day each ran English first, froze that draft as `pre_local`, and only then searched
locally, so `diagnostics.impact_sum_pre_local` and `spearman_pre_local` measured whether
searching in German and French earned rank correlation or only cost tokens — the same
control shape as `pre_lessons`, which is untouched and still runs. The reason for merging
is not only the turns the split cost: sequencing the two halves forbade them from
informing each other, which is most of what a bilingual reader is for, so the control was
being paid for out of the quality of the research it was measuring.

**What that costs, stated rather than buried.** Nothing measures the local half any more,
and a freeze reconstructed after the fact is not a freeze, so it cannot be recovered from
a run later. The one thing that softens it: **no European or Canadian day had resolved
while the control ran**, so `spearman_pre_local` never produced a number against a real
outcome — what was given up is a future measurement, not a result. What replaces it is
`language_note`, prose and not a number: one line per thing the local sources carried that
the English ones did not, or 'nothing the English sources did not already carry'. Nothing
ranks it. `edge_score.py` and `eu_resolve.py` still read `pre_local` where a run carries
it, so the runs sealed before the merge keep their diagnostics and the dashboard's `Taal`
tab still shows them, labelled as history; a run sealed after it reports 0 names there,
which is the honest report of a retired control and not a hunter that forgot to freeze.
**The UK case was degenerate and the asymmetry survives the merge**: its local half varies
*source locality* (RNS, Investegate, the domestic trade press), not language, so a UK
`language_note` saying the domestic sources added nothing is an honest result. Stage J and
stage AU never had the freeze and are unchanged.

**The shared scorer gained 42 lines and moved nothing.** Verified by rescoring all five
live US runs (09-14 through 09-18) with the pre-stage-EU scorer and the current one: every
ranked row identical, rank, `impact_sum`, `conviction` and `priced_lean_pct` alike.

Nothing has resolved in Europe. The stack was validated end to end on 2026-09-18 against
2026-09-16 (22 vendor rows, 4 eligible above $1m, 4 of 4 confirmed by a real results RNS
out of the 40 EPICs filing that day, short register 4 of 4, UK
`lean_vs_free_control_rho` 0.40) using **synthetic findings**, which ranked at ρ=−0.80,
p=0.33 on four names — noise by construction. Spread is entirely unmeasured, and it is
the cost that would matter most in the band this stage targets.

**A German and a French name went through with real research on 2026-09-19, for the
2026-09-23 session** (`research/2026/09/2026-09-23/europe/`): KWS SAAT `impact_sum`
−2.10 and Quadient +0.90, neither above the conviction floor. Quadient at $0.51m/day
of turnover is a name the old $1m floor would have excluded, so the French leg exists
because the floor moved. Both were confirmed against the **issuer's own calendar** —
KWS's Finanzkalender (23 September 07:00 CEST) and Quadient's (23 September, after
close) — and both hunts held their emitted number inside the sum of their findings.
What the run establishes and what it does not: the chain runs end to end for DE and FR
(universe → share-class fold → `anchor_covered` baseline with all three registers
reading → hunt with a real `pre_local` freeze → `edge_score.py` → `eu_resolve.py` →
note), and **it is not a ranking** — the session could not spawn subagents, so the seven
UK names were left unhunted, a shed recorded in the run log, and two names cannot be
ranked against each other. **`pre_lessons` in both hunts is not a measurement**: one
context ran both hunts and had read `LESSONS.md` first, so the freeze is equal to the
emitted set by construction. `impact_sum_pre_local` is a real freeze and a two-name
delta is still noise — and that run is now the ONLY European one that will ever carry it,
because the freeze was retired on 2026-09-22.

**Four more defects came out of the 2026-09-23 run and all four are fixed (2026-09-22).
Every one of them returned a plausible answer instead of an error.** That is the class
this repo keeps paying for, and three of the four would have corrupted a measurement
rather than stopping it.

- **Italy could kill a name that DID report.** eMarket STORAGE is Borsa Italiana's
  appointed storage mechanism but it is **not universal across Italian issuers**:
  PHILOGEN is absent from its `azienda` dropdown, and `eu_archive.day('it', d)` on three
  dates it is known to have filed (2025-09-23, 2026-03-27, 2026-08-17) returned 33, 99
  and 24 rows with no Philogen row on any. The archive read cleanly every time, and
  Italy joins on a company name, so `confirm()` fell through to "the source was read and
  this issuer is not in it" and returned **False** — the TRT mistake inverted. It now
  returns `None` for Italy, `CAPABILITY["it"]` carries `universal: False`, and
  `false_reachable()` requires it. **`universal` defaults to True**, so a market nobody
  has measured is not silently exempted from kills. Two exchange-side substitutes
  answered first try and are named in the return note:
  `borsaitaliana.it/azioni/documenti/calendariobilancidividendi/CDA_today.pdf` and the
  per-ISIN news list.
- **No PDF number could be read where the issuer used a subset font.**
  `eu_pdftext.py` read only `(literal)` strings, so headline euro figures emitted as
  `<hex>` came back blank inside fluent prose — *"Net Profit for the period of ___
  thousand"* — and reported success. It now resolves **each font's** ToUnicode CMap via
  `/Font << /F1 N 0 R >>` and tracks the active font through `Tf`. Merging every CMap
  into one table is the obvious shortcut and it is **wrong**: subset fonts renumber from
  1, so codes collide and text corrupts silently — a real AMF filing rendered
  "Relations" as "ReelatilWoWns". Per-font, the same filing reads as quotable French.
  Literal strings are mapped too when the active font covers them, which is what fixed
  it.
- **France could start killing names on a vendor field rename.** The AMF flux answers a
  `where=` on a field that does not exist with **HTTP 200, `results: []` and
  `total_count: null`** — verified. An empty list is the one answer that can support
  `event_occurred: false`. `fr_day()` now returns `None` unless `total_count` is an
  integer. The field names are not guessable: **`uin_dat_amf`** is the timestamp and
  **`identificationsociete_iso_cd_isi`** the ISIN.
- **An estimated reaction history was paid like an observed one.** It is not thinner
  evidence, it is **biased** evidence: on the nine names of 2026-09-23 the six
  `observed_rns` histories ran 2.61–10.50% median absolute move against **1.82–2.09%**
  for the three `estimated_from_cadence` ones, because a cadence date mostly lands on an
  ordinary session and samples ordinary-session volatility. On KWS **one of eight**
  estimated dates was a real print day, and two hunters in two markets reported it
  independently. `anchor_quality.magnitude` is now **0.35** rather than 0.5 for an
  estimated basis, `history.scale_is_lower_bound` says so to the hunter, and
  `eu_resolve.py` reports **`by_history_basis`**. **No correction factor was fitted** —
  nine names is not a hypothesis, the same rule that froze `w1`.

**And the free control has a blind spot that the 5-day fix cannot cover, so a third
window is sealed.** `run_up_20d_pct` and `run_up_5d_pct` both read flat on a move that
is **older** than twenty sessions: W7L went into its 2026-09-23 print at +0.24% and
−0.67% having risen **21.5% off its 20 July low**. Stage J sealed `run_up_5d_pct` for the
mirror case — a move *newer* than twenty days — so a shorter window cannot catch this one
and did not. **`run_up_60d_pct` is sealed beside them since 2026-09-22 and ranked as its
own control** (`spearman_free_control_neg_runup_60d`), and it is **deliberately NOT
folded into `priced_lean_pct`**, for the reason the 5-day one is not: the run-up is the
benchmark every ranker is measured against, and a lean built out of it cannot beat it.
It is not redundant — on a fresh seal W7L reads +7.95% at 60 days, and BOKU reads +7.86%
at 20 days against **−17.67%** at 60.

Nothing above touches the ranking key. `impact_sum` is the sum of the hunters' sizes and
`baseline_quality` reaches `diagnostics` only — verified by rescoring the 2026-09-23
European run (9 of 9 rows identical) and the 2026-09-10 US run (17 of 17).

**Three defects came out of that run and all three are fixed.** `eu_resolve.py` would
have **killed names that had not reported yet** — resolving a forward run read the day
archives for a date that has not happened, found nothing from the issuer and wrote
`event_occurred: false`, the mirror image of the TRT mistake; it now refuses to confirm
a future date. `eu_positioning.load()` re-fetched every register on every invocation,
which with France's intermittent host meant **twelve minutes before a single baseline
was sealed**; today's file is now read from the cache unless `--refresh` is passed. And
**no PDF could be read in this container at all** — no `pdftotext`, `pdfminer` and
`pypdf` both dead on a broken `cryptography` module, `WebFetch` returning "garbled
binary data" — which matters because the AMF flux links every French filing as a PDF;
`researcher_europe/scripts/eu_pdftext.py` reads them with the standard library, and it
is what turned Quadient's 5%-threshold declaration from a search snippet into a
quotable primary document.
See `researcher_europe/README.md` and `researcher_europe/SUBMARKET.md`.

