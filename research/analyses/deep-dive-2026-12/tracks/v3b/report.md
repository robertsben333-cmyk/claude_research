# v3b against stage E-P: the registered first read

*Read 2026-12-24 on 23 resolved common run days (2026-11-16 to 12-21), 248 common names. This is the FIRST READ, not the decision. The decision is registered for 30 run days.*

## Answer

**v3b does not predict better so far; it predicts worse.** The primary measure is Δρ = **-0.091** (90% day-bootstrap interval -0.168 to -0.021, P(Δρ > 0) = **0.016**). At 30 days a value at or below 0.10 would mean "v3b predicts worse". A stricter test that swaps the two stages' labels on whole days gives p = 0.07 two-sided, so the evidence is less strong than 0.016 suggests.

**Neither stage ranks these names.** E-P's ρ is +0.047 (-0.053 to +0.138) and v3b's is -0.044 (-0.152 to +0.067). "Worse" means a slightly wrong ranking against no ranking.

**The clearest suspect is the `expectations` evidence, the main thing v3b added.** It carries 21% of the judges' weight, the most of any type, and pointed the wrong way.

## Registered measures

| Measure | E-P | v3b |
|---|---|---|
| **Primary: ρ on scaled move** (241 names) | +0.047 | -0.044 |
| 1. ρ on raw move; Δ -0.097 (-0.177 to -0.022), P 0.018 | +0.004 | -0.092 |
| 2. Book at 80+: names, hit rate, mean side return, mean scaled | 38, 50%, -1.89%, -0.73 | 45, 40%, -2.73%, -0.11 |
| 2. Band at 60+: the same | 90, 47%, -1.84%, -0.32 | 90, 48%, -0.59%, +0.12 |
| 3. Brier score of `p_up` (a coin scores 0.250) | 0.2486 | 0.2554 |
| 3. Spread of `p_up` across names, points | 6.22 | 5.98 |
| 4. Three-part forecast, ρ on scaled move | n/a | -0.060 (-0.185 to +0.067) |

- **Books:** every 90% interval of the mean raw side return spans zero, for both stages. Returns are gross. The registered close-to-close window is not the window E-P trades; on the traded window (gross) the 80+ books made +1.56% (E-P, -4.1 to +6.0) and -0.53% (v3b, -4.3 to +2.8).
- **`p_up`:** v3b had to be wider and no worse on Brier. It is not wider, and its Brier is worse by 0.0069 (0.003 to 0.011). It fails both halves.
- **Three-part forecast:** no better than v3b's own call (Δ -0.016) and worse than E-P's (Δ -0.107, -0.206 to -0.015).

**Leads A to F** (v3b's own judged items; P = probability, in a partly pooled regression, that a type's weight per judged point is above the average type)

| Lead, expected sign | Result | Reading |
|---|---|---|
| A. `consensus_bar` below average | P 0.00 as measured, 0.59 once extreme moves are clipped | Sign kept, but rests on a few extreme moves. No real evidence |
| B. `expectations` above average | P 0.00 as measured, 0.08 clipped; right direction in 44.5% of 247 names (41 to 48) | **Flipped. Registered consequence: drop** |
| C. `mid_quarter_statement` as main item at 60+ helps | 4 calls, 1 right, -8.3% | Too few to test |
| D. `one_off` and unlinked `peer` weak | `one_off` P 0.77 / 0.63, right in 51%; unlinked peers in only 8 names | Not confirmed; peers not testable |
| E. `counterparty` highest per point | P 0.59 / 0.62, right in 50% of 124 names | Not confirmed |
| F. Judges' disagreement on `p_up` does not hurt | ρ with side return -0.228 (-0.357 to -0.091) | **Flipped: disagreement goes with worse returns** |

## How solid is the primary

Δρ is negative in all 8 checks: first 20 run days (-0.068), v3b on E-P's scale (-0.095), missing expected moves filled in (-0.083), three largest moves dropped (-0.090), traded window (-0.113), turnover of $5m or more (-0.142), amc (-0.026, P 0.28), bmo (-0.181). Dropping any one day leaves it between -0.113 and -0.064. All four judges are negative (Opus 5 -0.130, Fable -0.106, Opus 5.5 -0.072, Sonnet -0.028). By day, v3b ranked better on 6, worse on 11 and level on 2. Only 19 days carry a ranking, because 4 have fewer than three names, so the bootstrap is somewhat optimistic.

**The outcome at 30 days is largely fixed.** If the two stages were truly equal from now on, the rule would still say "worse" in about 75% of simulations, "no difference" in 25% and "better" in none.

## What goes wrong (not registered, chosen after seeing the data)

- **Expectations items lean against the recent price move** (ρ -0.65 with the 20-day run-up), and these stocks tended to keep going (run-up ρ +0.16). Alone they rank at **-0.169** (-0.223 to -0.107), negative in the early, middle and late days; given the run-up still -0.097 (-0.160 to -0.027). v3b's whole call leans against the run-up (-0.16); E-P's hardly does (-0.02).
- **Without them, v3b's judged sum goes from -0.043 to +0.084** (-0.009 to +0.159). Removing any of the other 17 types leaves it below zero. This is one pick out of 18, so test it forward.
- **Possible regime effect.** The review found this evidence helpful on 29 Oct to 12 Nov. The run-up was weakly positive then too (+0.055, -0.079 to +0.176).
- **Agreement as a filter is only a lead.** E-P calls at 60+ that v3b also scored 60+ on the same side made +2.83% on the traded window (51 names, median +2.60%, +1.03% without the three largest). The rest made -3.64% (39 names). Of 12 versions tried, those with a different v3b cut-off do not hold, and on the close-to-close window the medians reverse (-2.88% against -0.37%).
- **Disagreement (lead F):** v3b calls where the judges' `p_up` agreed most were right 65% of the time (74 names, +2.5%); those that differed most 45% (93 names, -3.0%). In E-P the same split shows 56% and 54%, so it is not a general rule yet.

## Deviations and limits

1. Prices come from the ledger's stored `mv_close`, not a fresh Yahoo fetch. The registered script ran unchanged, with only its price cache filled (`run_registered.py`). Event dates and sessions match on every priced name.
2. Read at 23 resolved days, not exactly 20. The first 20 are shown above.
3. Both stages ran on 24 days. 12-22 (KBH, SRXH) has no price yet; ANTA (12-07) has none either. XYF was hunted on 11-25 and 11-26 for one print and counts on both days, as the script does. One-stage names are left out: 34 E-P only, 33 v3b only.
4. Seven names of 12-01 have no v3b expected move (CRDO, HQY, MDB, MRVL, NTAP, OKTA, TCOM), so the primary uses 241 names.
5. The leads were to run on all v3b names; the v3b-only names have no stored price and are missing. The review's `hier2.py` is not in the repo, so the model is rebuilt from its description. The clipped fit is an addition.
6. Stage and searcher prompt versions did not change in either stage over the period (`provenance.json`).
7. The ledger's hourly columns and `mv_open` are an hour off after 2 November (see the exits and execution tracks). That does not reach this read: `mv_close` uses daily closes, and the traded window uses `dashboard/data/scorebord-frozen.json`, which has the correct New York clock (one name missing, MOG.A).
8. About 120 statistics were computed, one of them primary. All returns are before costs.

## What to do

- Keep both stages unchanged until 30 resolved days, then run the registered decision.
- Do not move E-P to v3b's prompts, and do not copy its expectations instruction into E-P.
- If there is a v3b.v2, remove the instruction to let expectations "set how much a beat or a miss is worth", and register that as one change.
- Log "v3b also 60+ on the same side" beside E-P's calls. Do not trade on it.

Files: `run_registered.py` (writes `v3b-compare.json`), `analyse.py` (`results.json`), `followup.py` (`followup.json`), `runup.py` (`runup.json`). Run them in that order; each takes under a minute.
