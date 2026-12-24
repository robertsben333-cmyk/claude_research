# Audit: placing and closing stage E-P's book, paper and live

**No order on record went in on the wrong side, twice, or above the 50% cap.** But two faults could put a badly wrong order on the live account, and four others have already cost a trade or put a wrong number in a log. Read the first two before the next live session.

Read only. I read `researcher_us/scripts/alpaca_trade.py` (2,631 lines), the `execution` block of `config/pipeline.yaml`, the E-P skill, the E-PX prompt, every order and plan file (paper from 19 October, live from 12 November) and the run logs. I did not run the script or contact the broker. "Happened" means a row in the repo shows it. "Not yet" means I followed the code by hand with real rows.

| # | fault | happened? | severity |
|---|---|---|---|
| 1 | One failed account read sizes the live book on $100,000 | not yet | high |
| 2 | `verify --fix` can double a new position when a ticker comes back | not yet; the rows for it exist | high |
| 3 | On a half day nothing is bought, and a position due that day is not sold | yes, 27 November | medium |
| 4 | A price that is days old counts as live and sets the limit | yes, PXS on 30 November | medium |
| 5 | A failed position read counts as "nothing held" | not yet | medium |
| 6 | Running `open` again wipes good order records, so the exit at the open is skipped | not yet | medium |
| 7 | The execution cost in the run log uses unusable quotes | yes, 20 October | medium |
| 8 | A late E-PX run sells bmo names hours early | not yet | low |
| 9 | A dry run of `flatten` says "0 held" while shares are held | yes, 26 November | low |
| 10 | Running `plan` after `open` overwrites the plan that was traded | yes, 7 files | low |
| 11 | Entry fills are never written back | yes, PXS | low |

## 1. One failed account read sizes the live book on $100,000
`build_plan` lines 875-883. `guard()` reads the account, then `build_plan` reads it again, once, with no retry. If that second read fails it prints a warning and uses `assumed_equity_usd: 100000`. `margin_fit` (line 789) also switches off without an account, and `open` goes on to send.

**Row:** live, 16 December, FCEL short, equity $2,988, price 7.86.
- Correct order: 190 shares, 50% of equity.
- With the failed read: 6,361 shares ($50,000). Alpaca refuses that for buying power.
- The automatic retry (lines 1890-1900) then re-reads the account and sends whatever margin allows: 95% of $2,988 at $4.053 a share is **700 shares, $5,453, or 182% of equity in one short**. That fits inside the $5,977 buying power in the plan file.

The $100,000 fallback is real: `alpaca-plan-live.json` of 12 November has `equity_source: config execution.assumed_equity_usd`. No order went out that day because the live keys were missing.

## 2. `verify --fix` can double a new position when a ticker comes back
`verify_exits` lines 1245-1310. For every old entry with a recorded exit it asks whether the account holds that ticker now. If it does, and the old exit orders are finished, it calls the leg UNFILLED and sends a market order for the full holding. The side comes from the **old** entry. It never checks that the holding belongs to that entry. `cmd_close` has exactly this check (lines 2025-2031); `verify` does not.

**Rows (paper):**

| ticker | old stage E entry, exit recorded | held overnight 9 to 10 December | what `verify --fix` on `edge/` would send |
|---|---|---|---|
| FEIM | short 31, 10 September | long 110 | **BUY 110**, doubling the long |
| HOFT | long 161, 10 September | long 254 (bmo) | sell 254 at the open instead of about 13:30 |
| VRA | long 642, 14 September | long 1,233 (bmo) | sell 1,233 at the open instead of about 13:30 |

"Close AMC" runs that command on this paper account. It did no harm because its last log entry in the repo is 16 November. If it is switched on again, this is live on paper.

**Live account:** E-PX runs `verify --fix --submit` over all E-P runs every morning. None of the 44 tickers entered on the live account has come back yet. The next earnings round, from late January, is when they start to.

## 3. Half days
E-P fires at 13:06 New York. On a half day the market shuts at 13:00. Nothing in the script, the skill or the schedule handles that.
- **27 November:** HMR short (98) and BOSC long (83) were selected. Both accounts refused: "market closed at 13:32". HMR would have made +4.5%, BOSC −3.6%.
- The research files still give those two names a 13:30 entry (`strategy_entry_px` 1.46 and 4.43, which are the closing prices). So the scored return covers a trade nobody could place.
- **A bmo position due on a half day would not be sold.** E-PX leaves it to E-P, and E-P arrives after the close. The order waits for the next session. For 24 December that is Monday 28 December. Both accounts were flat going into 24 December, so nothing is stuck now.
- On a full holiday `flatten` also queues orders. On 26 November it queued the FINV cover, and E-PX was refused the next morning ("available: 0"). The E-PX log says the order was "placed outside this repo". It was our own: id `700936da` is in the 26 November `close_all_response`.

## 4. A price that is days old counts as live
`reference_prices` lines 338-342, then lines 1879-1881. When the last trade is old and the quote is wide, the old trade is used with no age limit. The limit rule excludes only the sealed baseline price, so a three-day-old trade passes as "live". The comment above that line says a four-hour-old price is too old.

**Row:** PXS long, 30 November. The last trade was **75.8 hours old** at 4.87, so the limit was 4.91. The baseline sealed that same afternoon said 4.965, and the stock closed at 5.03. Neither account filled (112 shares live, 797 paper). A 16.7% position was missed; the score gives it +10.4%.

BOSC on 27 November had a price 45.6 hours old (limit 4.41, sealed price 4.43); the half day blocked it anyway. In all, 20 limit orders were sent on prices older than ten minutes. The two PXS orders are the only ones known not to have filled. The missed gain is luck; the wrong limit is not.

## 5. A failed position read counts as "nothing held"
Four places drop the error. `order_live` makes the opposite choice on purpose: unknown counts as live.

| place | after a failed read |
|---|---|
| `held_qty` (1180) | `verify` reports the leg as closed, "ok" |
| `cmd_close` (2021-2033) | the exit at the open is not sent, reason "no open position" |
| `flatten` (1608-1616) | prints "closed" with nothing left, though it never saw that |
| `build_plan` (960) | holdings count as $0, so the budget is the full equity |

**Input:** live, 26 November, with $1,176 of FINV still held. The correct budget was $2,270. With a failed read it is $3,446, and the two books together could reach 134% of equity.

## 6. Running `open` again wipes good order records
A second `open` reuses the same order id. Alpaca refuses it, `send` returns `submitted: False`, and `upsert` (line 1043) replaces the good row, including its order id. `cmd_close` line 1963 then skips the entry because it was "not submitted". The amc name is not sold at the open and waits for the 13:30 flatten. A timeout while sending has the same effect if Alpaca did accept the order.

**Input:** a second `open` on paper on 30 November after the first book was in.
- About $3,975 of budget is left and NIO, the one strong name, is already full.
- `panel_book` (line 609) then sees no strong name and switches to the "no strong name" rule: $1,325 each for CPRT, RBRK and PXS.
- All three are refused as duplicates and all three rows are overwritten. RBRK, due at the open, is never sent by E-PX.

`open` was run twice on 17 November. It did no harm because JMIA was full and FEAM had been refused the first time.

## 7. The execution cost in the run log uses unusable quotes
`cmd_status` lines 2167-2211 compares each fill with the middle of the stored quote, however wide the quote is. The sizing code rejects quotes wider than 2% (line 110); this report does not.

**Row:** WFRD, 20 October. Quote 74.95 to 78.91, last trade 78.84, fill 78.91. The log reports a cost of **+2.57%** and a book average of +1.27%. Against the last trade the cost was +0.09%.

Over 38 live entries with a known fill the average is +0.36%. On the 19 with a quote within 2% it is +0.10%. The error goes both ways: FEIM shows −6.5% and OXM +6.5% on the same day. The printed advice to change the entry method rests on this number.

## 8 to 11. Smaller faults
- **8. Late E-PX run.** bmo legs are held back only while the market is closed (line 1497). After 09:30 the same command sells them at once, and the prompt says a late start "still works". E-PX's first run fired at 10:29 New York on 13 November, with no bmo legs due. The same delay on 10 December would have sold DLTH, VRA and HOFT about three hours early.
- **9. `flatten` dry run.** It stops before reading positions (line 1591) and prints "0 position(s) held". On 26 November it said so on both accounts while FINV was short 484 and 3,360 shares. The E-P log of that day reports it too.
- **10. Overwritten plans.** `plan` writes to the file `open` uses. Seven final plan files do not match what was traded: live 17 and 19 November and 9 December; paper 17, 19 and 23 November and 3 December. The live plan of 9 December shows no positions; five orders were sent. The plan of 19 November shows BSP; nothing was sent. Use the order files, not the plans.
- **11. Entry fills.** Only exits are read back. PXS still says `submitted: true, pending_new` and nothing in the file shows that it never filled.

## What I checked and found sound
- **Selection:** outside 28 October, every traded name had four judges, was rankable, and matched its panel side and score. The exceptions, HRTG and CYH, are the known withdrawal.
- **Caps and shorts:** no order above 50% at the planned price. Names Alpaca will not lend were dropped before the split.
- **Exits:** from 12 November every amc exit went in before the open, except 13 November (positions already gone) and 27 November (cover already queued).
- **Partial fills:** exits use what the account holds, not the planned number (FEAM: 548 ordered, 537 filled, 537 closed).
- **One account failing:** each account has its own command and file. On 12 November live was refused and paper traded.
- **Kill switch:** `config/LIVE_KILL` blocks live buys and leaves sells alone. It is read from the session's own copy, so a file committed after that session last synced with `main` is not seen that day.

**Know this, although it is documented:** `execution.live.enabled: false` or `execution.enabled: false` also blocks every sell. To stop buying and still get out, use `LIVE_KILL`.

## Limits
Items 1, 5 and 6 need a broker error or a second run, and I cannot say how often those occur. I did not test how Alpaca treats two opposite orders in one ticker (item 2). Fills come from `../tracks/execution/fills.csv`, copied by hand from the run logs. The New York clock error in the ledger is covered in `../tracks/execution/report.md` and not repeated here.
