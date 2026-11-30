# Edge hunt (panel v3b): 2026-11-30 amc + 2026-12-01 bmo

**This is stage E-P v3b: Opus 5.5 searchers and four blind judges on the v3b prompts, no orders.** All four judges ran on their pinned models (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1). One day is an anecdote; v3b is judged only by `v3b_compare.py` after 20 run days.

10 names in the window, 10 confirmed by the sweep, 10 hunted by `unpriced-searcher-v3b` (agent form, no fallback), all `search_complete: true`, all 10 carry `expectations`, `next_guide` and `evidence_type`.

## Panel (own history, `panel-history-v3b.json`)

| # | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | pct on E-P scale | mean p_clears_real_bar | guide (mode) | searcher impact_sum | E[return] (80% band) | p_right |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CTRN | bmo | **yes** | 90 | long | 4 | 90L* | 96L* | 91L* | 84L* | 89 | 55 | raise | +1.70 | +4.11% [+2.02, +6.06] | 0.686 |
| 2 | CANG | amc | **yes** | 88 | short | 8 | 96S* | 96S* | 84S* | 77S | 87 | 32 | no_guide | -2.00 | +3.83% [+1.72, +5.80] | 0.67 |
| 3 | CPRT | bmo | **yes** | 86 | short | 8 | 81S* | 92S* | 75S | 95S* | 83 | 34 | no_guide | -2.80 | +3.43% [+1.33, +5.43] | 0.649 |
| 4 | NIO | bmo | **yes** | 85 | short | 3 | 90S* | 83S* | 86S* | 80S* | 84 | 34 | cut | -0.80 | +3.31% [+1.21, +5.32] | 0.643 |
| 5 | PXS | amc | **yes** | 81 | long | 6 | 73L | 88L* | 84L* | 77L | 79 | 61 | no_guide | +3.40 | +2.70% [+0.70, +4.65] | 0.608 |
| 6 | VSTS | bmo |  | 65 | long | 11 | 62L | 83L* | 60L | 54L | 62 | 51 | initiate | +1.20 | +1.17% [+0.04, +2.76] | 0.56 |
| 7 | AMBR | bmo |  | 55 | short | 58 | 86S* | 88S* | 45L | 92S* | 55 | 36 | no_guide | -2.50 | +0.38% [-0.28, +1.88] | 0.56 |
| 8 | RBRK | amc |  | 54 | short | 40 | 88S* | 64S | 14L | 77S | 52 | 42 | raise | -1.10 | +0.36% [-0.32, +1.76] | 0.56 |
| 9 | NNE | amc |  | 52 | long | 20 | 56L | 20L | 74L | 58L | 48 | 43 | maintain | +2.70 | +0.33% [-0.36, +1.63] | 0.56 |
| 10 | MOB | amc |  | 33 | short | 12 | 19S | 32S | 52S | 29S | 31 | 45 | no_guide | -0.30 | +0.29% [-0.55, +0.86] | 0.56 |

The expected return is stage E-P's calibration curve (fitted 2026-10-14 on 148 resolved E-P names), NOT one fitted on v3b; it is gross, on the scorebord window, flat at about +0.3% below a percentile of 50, and is the translation of the percentile, not a separate forecast (out of sample it correlated +0.12 with the realised return). `p_up` decides nothing. The per-judge percentiles and the full panel table are also printed in the closing reply of the run.

## Selected names (panel_pct >= 80, all four judges)

- **CTRN** (long, 90): opus5: Management's own Q3-to-date statement of about a 25% two-year stack (i0) against a 37% de-rating driven by a block sale, a CFO exit and a shelf rather than by any cut number (i8), into 14-16% short that has not covered at 4-6 days (i7); Burlington's and Cato's soft October (i2, i3) is the real risk and is sized against it. / fable51: Management's own Q3-to-date 25% two-year stack is the primary document; the stock has since been de-rated 40% on supply and peer fear with no company number cut, 16% of the float is short with 6 days to cover, and the guide has been raised at every 2026 update; Burlington's and Cato's October reads and the sold August beat keep p_up below 60.
- **CANG** (short, 88): opus5: Flat hashrate times a flat realised BTC price puts revenue 20-60% below the listed consensus (i1), against $10m of cash and a Q4 in which cash cost exceeds the BTC price (i3, i6); the Q3 BTC fair-value gain is a one-off below operating income and is sized at a fraction of the same dollars (i0). / fable51: Flat hashrate times a flat realised BTC price puts revenue 20-60% under a disputed consensus, the name sold its last print 23%, and Q4 mining is cash-negative at $65k; the BTC fair-value gain is a one-off headline and sized as one.
- **CPRT** (short, 86): opus5: A stock +24% in six weeks and +8.7pts on XLI (i8) going into a print whose own cost bridge lands $0.37-0.38 against a $0.39-0.40 bar (i0), on a name that is 0 of 7 on reactions (i9); the revenue beat is mechanically ACV (i11) and does not clear the bar the rally raised. / fable51: A stock up 24% off its low and 8.7 points ahead of XLI over 20 days, into a quarter whose own Q4 run-rate bridges to $0.37-0.38 against a $0.39 bar that is still being cut, with IAA taking share, 0 of 7 prints up and put skew paid; the ACV revenue beat is mechanical and the market has not paid for revenue beats here.
- **NIO** (short, 85): opus5: The guide is the line this name trades on and the first formal Q4 range most likely sits below the ~120k the street's FY revenue implies after October's 34,246 (i0), meeting a bar raised by a 17.5% five-day bounce on no company news with calls bid (i5); Firefly's November and Li Auto's aggressive Q4 guide (i1, i2) are the offsets. / fable51: The first formal Q4 guide is the line this stock trades on, October's 34k and CPCA's November market make the 120k the street's FY revenue implies unlikely, and the stock has bounced 17.5% in five days with calls bid into it; Li's and XPeng's aggressive Q4 ranges and the Firefly November record keep the cut from being certain.
- **PXS** (long, 81): opus5: The company's own 31-Aug fixture table has 87% of Q3 days at $22,250 against Q2's realised $21,075, which builds to about $0.30-0.34 against a $0.24 street (i0) on a name down 30% in 20 sessions at 0.5x book (i1); the same staleness paid +16% last quarter, and the weak Q4 fixture update (i2) is the offset. / fable51: The company's own 31 August fixture update (87% of Q3 days at $22,250) reproduces an EPS near $0.30-0.34 against a $0.24 street that has not moved, the same staleness that paid +16% last quarter, into a stock down 30% in 20 sessions against its peer's -14% at 0.5x book; the Q4 fixture update showing no MR boom participation is the offset.

## Comparison with stage E-P (same day, `edge-panel/edge-scores-panel.json`)

Both ranked 10 names (the same 10). Selected v3b: CANG, CPRT, CTRN, NIO, PXS. Selected E-P: AMBR, NIO. Overlap: NIO. Spearman ρ between the two `panel_pct_signed` columns: **+0.818** (n=10).

- AMBR: v3b 55 short; E-P 81 short selected
- CANG: v3b 88 short selected; E-P 74 short
- CPRT: v3b 86 short selected; E-P 78 short
- CTRN: v3b 90 long selected; E-P 68 long
- PXS: v3b 81 long selected; E-P 76 long
- VSTS: v3b 65 long; E-P 44 short

## What the numbers are not

The weights and expected returns are research; this stage places no orders and `alpaca_trade.py` was not called. Nothing checks a finding for being factually wrong (no adversary). V2 grounded was written before the first print. Context labels (retail, search, vol) decide nothing.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
