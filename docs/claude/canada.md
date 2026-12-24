# Stage CA

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 2148-2218 -->
**`researcher_australia/SUBMARKET.md` §1 says Canada "was declined on reachability" and
that premise is superseded, which is recorded in that file rather than left to disagree.**
Both Canadian hosts really are shut and were re-tested 0 of 8 each; what was wrong was
treating them as the only route. That is also one of the four kill conditions stage AU
wrote down for itself, and it fired — the two stages are complements now, not
alternatives, and nothing in Australia's own counts changed.

**Stage CA is a fourth market, added 2026-09-22: `researcher_canada/`.** The same
hunt, the same hunter contract and the same scorer
(`researcher_us/scripts/edge_score.py`, unchanged), run over Toronto — TSX, TSX Venture,
CSE and NEO. **It places no orders.** Alpaca carries no Canadian venue and there is no
execution block.

**IT EXISTS FOR ONE MEASUREMENT AND NOT FOR THE CALENDAR.** Canada is the only market in
this repo where the OPTION-ANCHORED and ANCHOR-LESS regimes run inside ONE DAY'S NAMES:
the Montréal Exchange lists options on 360 underlyings (96% of names above $25m a day,
43% at $1–5m, 10% below $1m) while the CIRO short register covers 87–88% of EVERY band.
`archive/backtest/FINDINGS.md` §33 priced the anchor-less regime at ρ=+0.073, p=0.45 over
104 events and could NOT separate the anchor from the market it was measured in.
`ca_resolve.py`'s `by_anchor_covered` holds the market fixed and separates them.

**BOTH OFFICIAL SURFACES ARE SHUT AND THE STAGE DOES NOT USE THEM.** `sedarplus.ca` is a
Radware 403, `ciro.ca` a Cloudflare interstitial, `sedi.ca` the same 403, all 0 of 8 on
the France retry protocol. Everything reaches the stage through TMX Group's own
UNAUTHENTICATED GraphQL endpoint (`app-money.tmx.com/graphql`: the SEDAR+ filing index
with a PDF per filing, a consolidated newswire archive with timestamps, the short
register, Wall Street Horizon's calendar with a CONFIRMED/UNCONFIRMED flag, the tape)
plus `m-x.ca` for the chain, fetched SERIALLY. That is a SINGLE VENDOR STACK: Europe's
ten markets fail independently, Canada fails all at once, and no second source for the
register exists anywhere.

**Five measured things the stage is built around**, all in `researcher_canada/SOURCES.md`:
the register covers 87–88% of every band but has **no history and no date argument**, so
the level is sealed and the change accumulates from
`researcher_canada/analysis/short-register/<date>.json`; the chain's bid and ask are
**zeroes outside 09:30–16:00 ET**, so the implied move is REFUSED rather than priced off
a stale `last` (a straddle off `last` gave a median 12.5% "implied move"), which is why
the Routine must fire at **18:30 UTC = 14:30 Toronto**; the two calendars **disagree on
172 of 277 forward dates**, so every name is graded confirmed / agreed / wsh_only /
vendor_only / disputed and a disputed date is not hunted unless the issuer itself
announced it; **about a third of the eligible universe reports by SEDAR+ filing with no
press release at all** (38 of 39 vendor rows with no same-day release had one), so
`filing_only` issuers are screened out of the draw; and **there is no consensus EPS
anywhere in this data**, so the hunter sources the bar itself and caps its sizes when it
cannot. The phantom rate against the two archives is **1 in 140**, against the US
`time-not-supplied` 20 of 20, so there is no sweep agent.

**Validated end to end on 2026-08-13 with SYNTHETIC findings**
(`researcher_canada/analysis/validation-2026-08-13/`): 40 scheduled above the $200k
floor, 19 sealed and hunted, the shared scorer ranked 19 of 19 unchanged, the resolver
confirmed **19 of 19 releases by their real wire headline** off TMX's own tape, and the
random findings ranked at **ρ=−0.146, p=0.55** — what random findings should do, and the
null a real Canadian number has to beat. `lean_vs_free_control_rho` came out at **0.125**,
not 1.0, so the lean is a real rival to the free control and Canada does not have the
defect that makes Spain and Poland unable to beat their own benchmark. **Nothing has
resolved in Canada and no real hunter has run.** The option arm is untested by a live
run — that day sealed with Toronto shut, so all 19 names landed on the register arm; the
two-sided path is covered by `ca_smoke.py` against a fabricated chain, which proves the
arithmetic and not the feed.

**Its Routine exists since 2026-09-22: `trig_01Qv4Yyo6K8K3nNyGbiESeAv`, cron
`30 18 * * 1-5`, enabled, pinned to Opus (it reads `claude-opus-5-5`).** Created from a session, so
`update_trigger` works on it and `researcher_canada/routine-prompts/canada-hunt.md` must
change in the same commit as any re-paste. **It stores no MCP connectors and its
`sources`, `outcomes` and `allowed_tools` all came back empty**, exactly as stage J's and
stage EU's did, so whether a fired session can reach the repository at all is unverified;
only the Routines UI can fix those fields. The first fire lands 2026-09-22T18:35 UTC
against `main`, which does not yet carry `researcher_canada/` — step 0 is written to
report that rather than improvise, so that fire is a probe of the clone path and not a
stage run.

