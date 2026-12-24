# Stage AU

Moved word for word out of `CLAUDE.md` on 2026-12-24. "This file", "above" and "below"
refer to that old file. Dated paragraphs are history: a later date wins, and `config/pipeline.yaml`
and the skill win over both.

<!-- old CLAUDE.md lines 1460-1557 -->
**Stage AU is a fourth market, added 2026-09-22: `researcher_australia/`.** The same
hunt, the same hunter contract and the same scorer
(`researcher_us/scripts/edge_score.py`, unchanged: a US run rescores identically because
nothing was touched), run over the ASX. **It places no orders.** Alpaca does not carry
the ASX and execution would be a separate build against a different broker.

**IT WAS CHOSEN FOR ITS ANCHOR, NOT ITS CALENDAR, AND CANADA HAS THE BETTER CALENDAR.**
Annualised by cadence above the $200k floor on the same vendor instrument stage EU uses:
Canada 6.89 events a trading day (median gap 93 days, 62% quarterly), the UK leg 5.01,
**Australia 3.08** (median gap 187 days, 0.5% quarterly). Canada was declined on
reachability, which is the axis this repo keeps paying for: `sedarplus.ca` answered **0
of 4** and `ciro.ca` **0 of 7**, both behind bot protection, so Canada today is Spain and
Poland from stage EU — no positioning anchor and no way to reach `event_occurred: false`.
EDGAR does not rescue it for the band this stage targets: only 166 of 456 eligible
Canadian names match an EDGAR ticker, and that 36% is an **upper bound** because bare
tickers collide with US issuers; by band it is 31% at $0.2–1m and 26% at $1–5m against
59% above $25m.

**ASIC'S REGISTER IS A DIFFERENT CLASS OF OBJECT FROM EVERY OTHER ONE IN THIS REPO.** The
FCA, JPX, the Bundesanzeiger and the AMF all publish positions at or above a 0.5%
disclosure threshold. ASIC publishes the **aggregate for every product**: on the
2026-09-16 file, 755 products, minimum 0.000000%, median 0.309%, maximum 17.30%, and
**430 of 755 rows below 0.5%**. So the level is real at every size, there are no
truncated zeros and no `anchor_covered` arm, and the change moves when the position moves
rather than when a holder crosses a line. Its index carries **4,113 dated files back to
2010-06-16**, which makes it the only positioning anchor here that can be BACKTESTED over
a long history — and that test needs no stage at all. What it costs is the lag: ASIC
publishes about four business days in arrears, carried as `positioning.lag_sessions` and
never to be treated as zero.

**AND THE LEAN THIS BUILD SHIPS WITH IS WORSE THAN TOKYO'S, WHICH IS STATED RATHER THAN
FIXED.** On the 2026-08-27 validation run `lean_vs_free_control_rho` read **0.80 over 20
names** against stage J's healthy 0.446–0.59: the lean is `short_squeeze` +
`short_building` + `runup`, and the run-up term dominates whenever short interest is
small, which on an untruncated register is most names. So Australia's lean is more
entangled with its own benchmark than Tokyo's. The weights are Tokyo's priors with no
Australian measurement behind them and they were deliberately NOT re-tuned — a constant
that moves with the data is not a hypothesis, which is why `w1` is frozen. `au_resolve.py`
ranks every component separately so measurement can replace them. This is the first thing
a resolved Australian run should settle.

**Three more things a reader will otherwise get wrong.** First, **the vendor's date is
one day early for 85% of Australian rows** — Sydney is UTC+10 or +11 and the vendor
stamps the UTC instant, so BHP's 08:31 Appendix 4E on 18 August reads as 17 August.
`au_market.sydney_event_date()` converts the instant rather than adding a constant, so it
survives the 2026-10-04 daylight-saving change, and every row carries `event_date_basis`.
Getting it wrong does not throw; it seals on the wrong evening and hunts a name whose
print was yesterday. Second, **Australia reports before the open harder than Europe
does** — 67 of 74 measured results announcements (91%) landed before the 10:00 Sydney
open against the UK's 89.4% — so the window is `close(D−1) → close(D)`, the baseline is
sealed the evening before, and **the Routine's cron is Sunday to Thursday**, because the
fire that seals for Monday has to happen on Sunday. Third, **half the ASX lodges a
cash-flow report and not a profit result**: an Appendix 4C or 5B quarterly activities
report under Listing Rule 4.7B is a real, market-moving event (IperionX's eleven observed
ones carry a median absolute reaction of 4.66%) with a completely different bar, so
`history.filer_type` carries which, and `au_resolve.py` reports `by_filer_type` so a
pooled number cannot hide the mix.

**What is BETTER here than in Tokyo: the reaction history is observed.** The ASX
per-issuer announcement archive is queryable by year and goes back years, so prior prints
carry real dates and real timestamps and may be cited as facts — where stage J applies
this quarter's lag backwards and labels every row `estimated`. Three classifier defects
came out of building it and all three are fixed, each having scored a non-event as a
reaction: a "Results Release Date" notice (Myer, −3.53%), two "Details" notices of
presentation arrangements (TUA), and an S&P index rebalance (−4.88%). That is the Oslo
defect stage EU already measured, where "Invitation to Q4 results" counted as a print for
12 of Nordic Semiconductor's 25 rows.

**ONE ENGLISH HUNTING PASS, AND NO `pre_local` FREEZE (operator's instruction).**
Australia hunts in one language because there is only one: there is no Australian-language
press the wires do not read, and the regulated disclosure channel is one English feed
everybody reads. When this was written, stages EU and CA froze an English draft and then
ran a local-language pass; **since 2026-09-22 they do not — they run one bilingual pass
each** — so Australia is no longer the exception, and the difference that remains is that
they have a second language to search and this stage does not. They carry a prose
`language_note`; Australia carries neither that nor `pre_local`, because a field that
would be structurally empty on every Australian name is worse than absent — somebody
would eventually pool it. `australia_hunt.language_pass` is `false` and `smoke_test.py`
asserts neither field comes back. The `pre_lessons` control still runs and
`researcher_australia/LESSONS.md` is deliberately empty until a run resolves.

**What no new market fixes: the option anchor.** Measured 2026-09-22 on the repo's own
authenticated Yahoo path, AAPL returns 22 expiries, TSM 19 and ITUB 8, while `BHP.AX`,
`CBA.AX`, `SHOP.TO`, `0700.HK`, `7203.T`, `NESN.SW` and `RELIANCE.NS` all return **zero**.
So stage AU runs anchor-less exactly like stages J and EU — the regime
`archive/backtest/FINDINGS.md` §33 priced at ρ=+0.073, p=0.45 over 104 events. There are
now three unresolved anchor-less stages and zero resolved days outside the US, and that
belongs in any argument for a fifth market.

Nothing has resolved in Australia. The stack was validated end to end on 2026-09-22
against 2026-08-27 (67 scheduled, 37 eligible, 20 drawn at the cap, 19 of 20 confirmed
against the ASX record and one correctly left `announced_unclassified`) using *synthetic*
findings, which ranked at ρ=0.215, p=0.36 — what random findings should do. On that same
day the free control `-run_up_20d_pct` ranked at **ρ=−0.508, p=0.025**, which is the
opposite sign to the US sample; one day is not a result and it is recorded because it is
the kind of thing that gets remembered wrongly. See `researcher_australia/README.md` and
`researcher_australia/SUBMARKET.md`.

