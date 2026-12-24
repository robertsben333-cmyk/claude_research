#!/usr/bin/env python3
"""Every company reporting on an explicit date and session, with no size floor.

Deliberately not `get_earnings.py`. That script resolves the *actionable window*
for the daily advice pipeline and filters at a $500m cap, which is right for
advice and wrong here. `backtest/FINDINGS.md` §27 measured news coverage as a
near-monotonic function of market cap and found 20% of a random draw had no
usable news at all -- so the small names are not noise to be filtered out, they
are the part of the distribution the hunt most needs to be tested on. A hunt that
only ever runs on names with deep coverage is measuring market cap.

A second share class is folded into its issuer before anything else happens: LEN and
LEN.B are one Lennar release, and on 2026-09-16 both were hunted, both were ranked and
the resolver had to be warned in prose. `--keep-share-classes` turns that off.

Nasdaq's calendar carries an explicit session for future dates. Rows stamped
`time-not-supplied` are kept and marked, because for a bmo run they may or may
not be in the window and that is a fact about the day rather than a bug.

    python3 researcher_us/scripts/edge_universe.py --date 2026-08-31 --session bmo
    python3 researcher_us/scripts/edge_universe.py --date 2026-09-01 --session amc -o universe.json
"""
import argparse
import json
import re
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from get_earnings import (SourceError, fetch_finnhub, fetch_fmp,  # noqa: E402
                          next_trading_day)    # NYSE calendar, holidays included

sys.path.insert(0, str(Path(__file__).resolve().parent))
from share_class import collapse            # noqa: E402

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
SESSION = {"time-pre-market": "bmo", "time-after-hours": "amc",
           "time-not-supplied": "unknown"}


def money(s):
    if not s:
        return None
    n = re.sub(r"[^0-9.]", "", str(s))
    try:
        return float(n)
    except ValueError:
        return None


def fetch(d):
    """Nasdaq's raw calendar rows for one date.

    Since 2026-11-10 api.nasdaq.com answers a urllib request with HTTP 403 whatever
    headers it carries, while `requests` with get_earnings' browser headers gets 200
    on the same URL (checked 2026-11-11). So `requests` goes first and urllib is only
    the fallback for a container without it.
    """
    u = f"https://api.nasdaq.com/api/calendar/earnings?date={d}"
    try:
        import requests
        from get_earnings import _UA
        r = requests.get(u, headers=_UA, timeout=30)
        r.raise_for_status()
        return ((r.json() or {}).get("data") or {}).get("rows") or []
    except ImportError:
        pass
    r = urllib.request.urlopen(urllib.request.Request(
        u, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=30)
    return ((json.loads(r.read()).get("data") or {}).get("rows") or [])


FALLBACKS = (("finnhub", fetch_finnhub), ("fmp", fetch_fmp))
TIME = {v: k for k, v in SESSION.items()}


def eps_text(v):
    """A number as Nasdaq writes it, "$1.20" or "($0.12)": every reader expects its text."""
    if v is None or isinstance(v, str):
        return v
    return f"(${-v:.2f})" if v < 0 else f"${v:.2f}"


def fetch_any(d):
    """(rows, source) for one date: Nasdaq, or a keyed provider when Nasdaq fails.

    On 2026-12-22 and 12-23 api.nasdaq.com did not answer for a whole run and there was
    nothing behind it. An empty Nasdaq answer is an answer, a day without reporters, and
    is NOT replaced. The fallbacks carry no market cap and Finnhub no company name, so
    share classes may stay unfolded; the rows are otherwise in Nasdaq's shape.
    """
    try:
        return fetch(d), "nasdaq"
    except Exception as exc:                       # any failure: timeout, 403, bad JSON
        first = exc
    tried = [f"nasdaq: {type(first).__name__}"]
    for name, fn in FALLBACKS:
        try:
            got = fn(date.fromisoformat(d))
        except SourceError as exc:
            tried.append(f"{name}: {exc.reason}")
            continue
        except Exception as exc:
            tried.append(f"{name}: {type(exc).__name__}")
            continue
        if not got:                                # cannot tell "none" from "no coverage"
            tried.append(f"{name}: no rows")
            continue
        return [{"symbol": r["symbol"], "name": r["name"], "time": TIME[r["session"]],
                 "marketCap": r["market_cap_usd"], "epsForecast": eps_text(r["eps_estimate"]),
                 "noOfEsts": r["analyst_count"]} for r in got if r["symbol"]], name
    sys.exit(f"no calendar for {d}. " + "; ".join(tried))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", help="event date YYYY-MM-DD")
    ap.add_argument("--session", default="bmo", choices=["bmo", "amc", "all"])
    ap.add_argument("--window", action="store_true",
                    help="the pipeline's actual window: today's amc plus the next "
                         "trading day's bmo, merged. What a daily routine wants.")
    ap.add_argument("--include-unknown", action="store_true",
                    help="also take rows Nasdaq left as time-not-supplied")
    ap.add_argument("--min-market-cap", type=float, default=0.0)
    ap.add_argument("--keep-share-classes", action="store_true",
                    help="do not fold a second share class into its issuer. Off by "
                         "default: LEN and LEN.B are one release and one event, and "
                         "hunting both spends a hunter to get a correlated row")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()

    if a.window:
        today = date.fromisoformat(a.date) if a.date else date.today()
        # Skipping only the weekend resolved the Friday before Labor Day 2026
        # (09-04) to Monday 09-07, a closed market: 19 calendar rows, zero in
        # the window. `get_earnings.py` already knows the NYSE calendar.
        nxt = next_trading_day(today)
        plan = [(today.isoformat(), "amc"), (nxt.isoformat(), "bmo")]
    elif a.date:
        plan = [(a.date, a.session)]
    else:
        sys.exit("give --date or --window")

    rows, out, sources = [], [], {}
    for d, want in plan:
        day_rows, src = fetch_any(d)
        sources[d] = src
        if src != "nasdaq":
            print(f"NOTE: Nasdaq did not answer for {d}; calendar from {src}", file=sys.stderr)
        rows.extend(day_rows)
        for r in day_rows:
            sess = SESSION.get(r.get("time"), "unknown")
            cap = money(r.get("marketCap"))
            if want != "all" and sess != want:
                if not (sess == "unknown" and a.include_unknown):
                    continue
            if cap is not None and cap < a.min_market_cap:
                continue
            out.append({
                "ticker": r.get("symbol"),
                "company": (r.get("name") or "").strip(),
                "event_date": d,
                "session": sess,
                "session_source": f"{src} calendar" if sess != "unknown" else "unresolved",
                "market_cap_usd": cap,
                "eps_forecast": r.get("epsForecast") or None,
                "n_estimates": r.get("noOfEsts") or None,
                "last_year_eps": r.get("lastYearEPS") or None,
            })
    out.sort(key=lambda x: -(x["market_cap_usd"] or 0))

    # One issuer is one event. The second share class is folded out here, before a
    # baseline is sealed or a hunter is spawned, so nothing downstream has to know.
    folded = []
    if not a.keep_share_classes:
        out, folded = collapse(out)

    doc = {
        "event_date": a.date or plan[0][0],
        "window": [{"date": d, "session": s} for d, s in plan] if a.window else None,
        "session_filter": "window" if a.window else a.session,
        "resolved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": ("api.nasdaq.com/api/calendar/earnings"
                   if set(sources.values()) <= {"nasdaq"} else "see calendar_sources"),
        "calendar_sources": sources,
        "rows_on_calendar": len(rows),
        "count": len(out),
        "unknown_session_included": a.include_unknown,
        "share_classes_folded": folded,
        "share_classes_folded_count": len(folded),
        "unknown_session_count": sum(1 for x in out if x["session"] == "unknown"),
        "note": "no market-cap floor by default. Small names are the part of the "
                "distribution the hunt most needs testing on, not noise to filter.",
        "names": out,
    }
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")

    label = " + ".join(f"{d} {s}" for d, s in plan)
    print(f"{label}: {len(out)} of {len(rows)} calendar rows"
          f" ({doc['unknown_session_count']} unresolved session)")
    for x in folded:
        print(f"  folded {x['ticker']:8s}into {x['share_class_of']} "
              f"— {x['company'][:40]}")
    for x in out:
        cap = f"${x['market_cap_usd']/1e9:.2f}bn" if x["market_cap_usd"] else "cap n/a"
        print(f"  {x['ticker']:8s}{x['event_date']} {x['session']:9s}{cap:>12s}  "
              f"est={x['eps_forecast'] or '-':>8s} nEst={x['n_estimates'] or '-'}  "
              f"{x['company'][:36]}")
    print(",".join(x["ticker"] for x in out))
    if a.out:
        print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
