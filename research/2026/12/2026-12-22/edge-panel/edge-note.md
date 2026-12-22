# Stage E-P — edge hunt (panel) — 2026-12-22 amc / 2026-12-23 bmo

**This is stage E-P: Opus 5.5 searchers, then a blind panel of four models. It trades the live and paper Alpaca accounts at step 6b, under the rule in `execution.panel`.**
All four judges ran: Opus 5 (`claude-opus-5`), Opus 5.5, Sonnet 5.5 and Fable 5.1, each on its pinned agent.
This is one day with two names. It is an anecdote, not evidence.

**No name was selected (none reached panel_pct 80).** KBH reads 78 short. That is in the 70–79 band, so on a day with no strong name it is the top-up candidate (`execution.panel.top_up`, up to 33% of equity); `alpaca_trade.py` sizes it at step 6b.

## Panel table

| rank | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | consensus_k | panel_score | searcher impact_sum | E[return] (80% band) | p_right | weight_equal | weight_tilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | KBH | amc 12-22 | no | 78 | short | 10.4 | 80 S* | 84 S* | 87 S* | 60 S | 3 | -1.32 | -2.20 | +2.37% [+0.52, +4.26] | 0.59 | 0 | 0 |
| 2 | SRXH | amc 12-22 | no | 58.5 | short | 18.4 | 68 S | 42 S | 84 S* | 40 S | 1 | -0.82 | -0.40 | +0.69% [-0.17, +2.16] | 0.56 | 0 | 0 |

`*` marks a judge's own top 20%. Each percentile is that judge's |size| against its own last 200 live sizes. The expected return translates the percentile and is not a separate forecast. It is gross, on the scorebord's window, on the panel's side, and it is flat at about +0.3% below percentile 50. KBH clears the old 3-of-4 consensus rule (`selected_consensus: true`) but not the live mean-percentile rule.

## The names

**KBH (78, short; not selected; top-up candidate).**
- **Evidence the judges name:**
  - KB Home gives its first FY2027 guide against a consensus that still implies about 10–13% revenue growth.
  - Lennar's Sep–Nov quarter is the same months as KBH's Q4. Its orders fell 20%, below its own guide, its FY27 deliveries were guided down 10%, and its Q1 gross margin to about 11%. Hovnanian (Q1 loss) and Toll (contract value −17%) point the same way.
  - Mortgage rates are 7.15% and the NAHB index is 24.
  - Last year the first FY guide (2025-12-18) took the stock down 8.54% on an EPS beat.
- **The case against:**
  - The stock is already −16.4% over 20 sessions and 2.8% above its 52-week low, at about 0.62x book.
  - About 13.5% of shares are short at 7.73 days to cover, and puts are bid.
  - In June a weak quarter took it up 16.65%. Opus 5 shrank hard because every negative agrees with the sealed baseline.
  - Fable 5.1 sat at 60.
- Sources are in `hunts/KBH.json`. Lennar FQ4 read-across and Census October West new-home sales are cited there with URLs.

**SRXH (58.5, short; not selected; 0.26m a day, thin).** The only judge-named negative is about $13.2M of senior Series C/D convertible preferred whose conversion price resets to a VWAP. It sits ahead of a market cap of about $12M ([8-K 2026-12-17](https://www.sec.gov/Archives/edgar/data/1471727/000149315226057225/form8-k.htm)), and the company's NAV metric does not deduct it. Offsets: reported NAV of about $2.6–3.0 a share against a $0.59 spot, and a 9.9% activist 13D. There is no bar and no option chain, and the history is untrustworthy. Alpaca will not lend it (`elsewhere`), and it is below the 70 band anyway.

## Panel against the searcher

- **KBH:** both are short. The searcher's −2.20 is its own p94 but below the 2.8 floor, so the searcher would not trade it either.
- **SRXH:** the searcher is near zero (−0.40). The panel leans short at 58, driven mostly by Sonnet 5.5 (84).

## Stage E comparison

Stage E's Routine is stopped and `<RUN>/edge/` does not exist, so there is no overlap and no Spearman ρ today.

## Not ranked

The sweep (sources in `sweep.json`) left these out:
- **ENGN, DRUG:** cadence only, no company date.
- **LMNR, AVXL, ZENA:** no pre-announcement; LMNR is listed for 2027-01-04.
- **DRVN, GSHD, SIDU, BZAI:** Q3 filings held up by restatements.
- **EPAC:** company date 2027-01-05.

Below the $200k floor: BLIN, CTXR, GWH, JOB, MFCO, RIBT. No unfinished research and no retries.

## What the numbers are not

- **`expected_return_pct`** is what names at that percentile have earned. Its out-of-sample record is weak: +0.12 correlation over 148 names. It is not a forecast to size on.
- **The weights** are research.
- **`p_up`** is recorded and decides nothing.
- **Nothing checked the findings.** There is no adversary pass.
- **The key is noisy at its own size.** Paired hunts disagreed by a median 2.4 points, and 4 of 12 had opposite signs.
- **Option anchors:** only KBH and SRXH were hunted, and only KBH has a usable chain (implied move about 6%).
- **Signs:** both hunts lean negative.
- **The universe was hand-built** because api.nasdaq.com was unreachable for the fourth run in a row.

## Context: retail, search and volatility (not used for selection)

The panel decides nothing on these.
- **KBH:** retail 52 (≥50 yes); search spike 2.19x (not quiet); 20-day vol 44 (<58).
- **SRXH:** retail 98 (yes); search n/a (failed); vol 106 (≥58 yes).

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
