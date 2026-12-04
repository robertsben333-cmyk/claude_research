# Edge hunt (panel) — 2026-12-04 amc + 2026-12-07 bmo

**This is stage E-P: an Opus 5.5 searcher and a blind four-model panel.** Since 2026-10-19 this stage trades the Alpaca accounts (live, then paper); today the book is empty.
All four judges ran on their pinned models (Opus 5, Opus 5.5, Sonnet 5.5, Fable 5.1), on 1 pack, with no fallback.
One day is an anecdote, and a one-name day is less than that.

## Panel

| rank | ticker | session | selected | panel_pct | side | sd | opus5 | opus55 | sonnet55 | fable51 | k | panel_score | searcher impact_sum | E[return] | P(right) | w_equal | w_tilt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | MOMO | bmo 2026-12-07 | no | 30 | short | 2.3 | 32 S | 31 S | 26 S | 30 S | 0 | −0.46 | −0.40 | +0.29% (no band) | 0.56 | 0 | 0 |

No member puts MOMO in its own top 20%: the cut-offs are opus5 |2.10|, opus55 |1.60|, sonnet55 |1.50| and fable51 |1.98|, against raw sizes of −0.96, −0.56, −0.50 and −0.78. The four agree tightly on a mild short lean. **Nothing is selected, and the 70–79 top-up band is empty, so step 6b buys nothing.**

The expected return of +0.29% is what names at a panel_pct of 30 have earned on the panel's side. It is gross, on the scorebord window, and flat at about +0.3% below a percentile of 50. It translates the percentile and is not a forecast. Its out-of-sample record is weak: correlation +0.12 over 148 names.

## The name

**MOMO (Hello Group), Q3 2026, before the open on 2026-12-07** (company PR, https://stockhub.kr/en/newswire/prn/302930248).

- **The case for down.** Every judge's largest item is a peer that reported after Hello Group's 2026-09-03 guide. Kuaishou's Q3 live-streaming revenue fell 19.0% YoY (Q2 −13.5%), and Kuaishou warned of continued Q4 pressure (https://www.webull.com/news/15949547533103104). Guidance is the line this stock has sold off on in three of its last four prints.
- **The case against.** The evidence is proxies only, and it points both ways:
  - Huya's live streaming stabilised (https://www.plataformamedia.com/en/2026/11/17/huya-inc-reports-third-quarter-2026-unaudited-financial-results/).
  - JOYY's overseas live streaming grew in all four regions (https://finviz.com/news/424985/).
  - The stock enters at a 52-week low (−13.2% over 20 days, −43.8% from the high) and trades below net cash, with US$62m of buyback left.
  - There is no sourced consensus and no option chain.

## Searcher against panel

They agree. The searcher's −0.40 (pre-lessons −0.70, V2 grounded −0.60) and the judges' −0.50 to −0.96 all lean the same mild way.

## Stage E comparison

Stage E wrote no `edge-scores.json` for 2026-12-04; its Routine is stopped. There is no overlap and no ρ.

## Context: retail, search and volatility (not used for selection)

MOMO: retail tilt 55.1 (≥50, yes); search 1.04x on 2026-12-03 (not quiet); 20-day volatility 37.6% (below 58). Context only; the panel decides nothing on these.

## What the numbers are not, and what the day lacked

- **Window.** 18 calendar rows, of which 1 had a session. The sweep confirmed only MOMO and ruled out 17: AIV, GDEV, PVL and TOUR are established non-events, LOT is near-certain, and for the other 12 the vendor row was the only evidence.
- **Unchecked findings.** No adversary pass and no second searcher checked the findings. The key is not reproducible to better than its own size: the median gap between paired hunters was 2.40 points.
- **Baseline.** There is no option chain, and the EDGAR reaction history is empty because `SEC_USER_AGENT` is unset here. The searcher rebuilt the history from the web.
- **Tradability.** MOMO is tradable: $2.86m a day, and Alpaca lends it.
- **`p_up`** is recorded and decides nothing.

This is research, not financial advice. Earnings reactions are highly uncertain and can be driven by market positioning, guidance, macro conditions, and management commentary rather than reported results alone.
