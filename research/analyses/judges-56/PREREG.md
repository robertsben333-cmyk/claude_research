# Opus 5.6 and Sonnet 5.6 as panel judges: plan, frozen before the first judge ran

Written 2026-12-21. Operator's request: run the existing test set on Opus 5.6 and Sonnet 5.6
as judges.

## Sets

| set | what | names | who judged it before |
|---|---|---|---|
| A | blind re-judge packs, Opus 5-era hunts 08-31..09-22 (US 119, EU 18, JP 3) | 140 | the four panel models, GPT-6-Astra, "sol61" |
| B | stage E-P packs 10-05..10-13 | 44 | the same six |
| C | stage E-P packs 10-26..11-06 (the Fable 5.2 trial) | 199 | the four panel models live, Fable 5.2 |

A + B is the standing test set, exactly the names of `../rejudge-codex/`. Both new models
report a training cutoff of October 2026, so they may have seen A and B's outcomes. C lies
after October apart from its first five days and is therefore the cleaner read.

## Run

One headless session per pack per model, exact ids `claude-opus-5-6` and
`claude-sonnet-5-6`, effort high, tools Read and Write only, no MCP, in an empty directory
outside the repo that holds only the pack, the judge brief and the hunter definition,
lessons and core as they stood in git when that set was first judged. No CLAUDE.md. One
pass per name; a failed or incomplete pack is re-run, a complete one never.

Leak control: one call per model per set with ticker, company, date and session only, no
evidence, asking for p_up, the size and whether it recalls the outcome.

## Readings

Windows as already frozen: A and B US entry 13:30 ET, strategy exit (`e1930` in
`../panel-mean-pct/`); C the scorebord window in the Fable 5.2 trial's `rows.json`. Gross.

1. Primary: within-day Spearman of the signed `impact_sum` on the move, US, per set, with a
   within-day permutation p.
2. Top 20% on each judge's own |impact_sum| in the set: n, mean, share right, t.
3. Paired against its predecessor (5.6 minus 5.5): difference in both, day bootstrap.
4. The panel with the predecessor swapped for the 5.6 model, and with both swapped:
   the mean of the four own-percentiles, top 20%, against the current panel.
5. Agreement with the existing judges.

A and B on one side and C on the other are never pooled into one verdict. A difference
counts only if its 95% interval excludes zero on C, or on A+B with the leak control flat.
Two models, three sets and two readings are a dozen looks: one p below 0.05 is expected.
