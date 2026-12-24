# Execution: what a panel trade really costs

**Costs are not what stands between us and a profit.** On the live account the 15 scored books (16 November to 21 December, $36.6k traded) earned 0.10% less per dollar than the score said, 95% interval −0.58% to +0.31%. Taking the bad end, a round trip costs at most about 0.6%. The tradable names at `panel_pct` 80 or higher returned +2.9% each before costs (86 names, 30 days, interval +0.1 to +5.7). The problem is noise: one name's return has a standard deviation of 14 points, so at a 0.5% cost it takes about 118 book days at the current average to reach t = 2. We have 32.

Three things need attention: a clock error in the ledger, the paper account, and shorts Alpaca will not lend.

## 1. The ledger's intraday clock has been an hour early since 2 November
`edge_exit.py` line 52 (and `build_ledger.py` line 50) fixes New York at UTC−4. The US left summer time on 1 November.
- The true 13:30 entry matches the column labelled 14:30 in 492 of 493 names. The true 13:00 bmo exit matches `hr_22`, not `hr_21`, in 212 of 213.
- `mv_open` for amc names is an 08:30 pre-market price wherever one exists. It is off by 1.4 points on average, more than 1 point in 38% of 280 names, and up to 9.9 points.
- **Safe:** `mv_strategy`, `ret_strategy` and `mv_close`. **Not safe from 2 November:** `mv_open`, `ret_open`, `hr_*`, `enpx`, `m15`/`m30`/`m60`, `midday`, `pre_open`. The bmo `mv_open` runs through the same code; I could not measure its error.
- `corrected_mv_open_amc.csv` has the right opening move for the amc names.

## 2. Cost by leg

| leg | live | paper |
|---|---|---|
| entry fill against the last trade seen | −0.04% [−0.16, +0.06], 39 orders, 15 days | +0.13% [+0.08, +0.17], 98 orders, 33 days |
| entry fill (median 13:49) against the 13:30 price in the score | +0.11% [−0.14, +0.35] | +0.13% [−0.05, +0.31] |
| amc exit at the open against the score's open | median 0.00%, mean +0.57% [−0.14, +1.66], 27 legs, 13 days | median +1.17%, mean +1.01% [−0.72, +3.29], 29 legs |
| bmo exit (13:21 to 13:51) against the 13:00 price | −0.11% [−1.32, +0.75], 11 legs | −0.07% [−0.54, +0.33], 31 legs |
| whole book against the score | −0.10% [−0.58, +0.31], 15 days | −0.70% [−1.94, +0.50], 17 days since 11-11 |

Plus means worse for us in the leg rows; minus means worse in the last row. Whole book is weighted by dollars.

- **Turnover** (paper entries against the last trade): +0.07% above $25m a day, +0.15% at $3-25m, +0.23% below $3m (20 names).
- **Side**: against 13:30, shorts cost +0.26% [+0.01, +0.52] and longs +0.03% [−0.20, +0.28]. Not clearly different.
- **Thin names at the open**: the four live exits under $1m a day cost 4.0 points on average (CSBR 11, TLYS 4.7), the 23 others −0.02. Four legs is a warning, not an estimate.
- The queued pre-market order works live: 11 of 27 legs filled within 0.1% of the opening price. That was an open question in `EXECUTION.md`.
- The quotes stored with orders cannot measure spread: 40 of 101 are more than 2.5% wide while the fill sat next to the last trade.

## 3. The paper account does not simulate the open
Same leg, same order type, same morning: the paper exit differed from the live one by a median 3.6 points, and by more than 2 points in 20 of 27 legs (OMER 12.77 against 14.59 live; CSBR 5.13 against 5.70). The direction is random (−0.7 [−3.3, +1.1]). Around the score, a paper book scatters 3.2 points and a live book 0.8.

## 4. Names we could not trade
On days with a book, 55 shorts scored 80 or higher and **19 (35%) could not be placed**: 16 not lendable at Alpaca, 3 under the turnover floor of that time. No long was refused.
- The 16 returned +2.8% on average [−12.9, +13.3], median +7.0; the 36 shorts we did trade +3.0%, median +2.7. The difference is not measurable.
- Under $200k a day they are dangerous: AMBR −75%, ICCM −36%. The 11 at or above $200k returned +11.2% [+3.6, +17.0], 9 right, over 9 days. I chose that split after seeing AMBR, although $200k was our old floor. It is a lead.
- Borrow fees are not in any file. As arithmetic, 100% a year is about 0.3% for one night, so availability matters more than price.
- The scorebord counts these names. Read its short results as partly untradable.

## 5. Missed books and exits
- **21 October**: the judges hit a session limit and finished after the close. Eight selected names went unbought; they averaged −9.0%, so it helped by luck.
- **27 November**: the exchange closed at 13:00 and stage E-P fires at 13:06, so nothing was bought (BOSC −3.6%, HMR +4.5%). A bmo position due that day would also stay unsold until the next session. The same happens on every half day, 24 December included.
- **PXS, 30 November**: the only entry that never filled under the 1% limit used since 12 November. It would have made +10.4%.
- **Before the open-exit Routine** (20 October to 10 November) 22 amc legs, 9 days, were sold about 13:45 instead of at the open. Mean +2.1 points better [−2.5, +8.1], median −0.4: no evidence for waiting. Since then no open exit has been missed.

## 6. Equity
| | paper | live |
|---|---|---|
| start to 23 December | $11,201 (19 Oct) to $23,465, +109% | $2,700 (13 Nov) to $3,260, +21% |
| books, winning | 34, 18 | 16, 8 |
| worst fall from a peak | −15% | −18% |
| average book day, sd, t | +2.5%, 8.5, 1.75 | +1.6%, 9.4, 0.68 |
| without the three best days | +34% | −18% |
| December | −6% | −8% |

Most of the paper gain (+77%) came between 29 October and 12 November. The live record is three good days.

## Method and limits
Entry fills were copied by hand from the run logs into `fills.csv` (the order files never re-read them). Open exits are broker fills. bmo exits are the broker's mark seconds before the sale; equity changes agree with them to 0.03 points a book. The entry fills of 30 November (NIO, CPRT, RBRK) and of DLTH were never logged, so those legs count only in the whole-book row. The 28 October book (two withdrawn names) and 22 December are unscored. About 40 cuts were looked at and none was used to pick a rule, except the $200k split flagged above. Live orders are tiny: these costs hold for a few thousand dollars, not for 1% of daily turnover.

Run `build.py`, `analyse.py`, `clock_bug.py`; output is in `results.txt` and `clock_bug.txt`.
