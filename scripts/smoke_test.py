#!/usr/bin/env python3
"""
End-to-end plumbing check, with fabricated data and no model calls.

The pipeline's stages hand files to each other unattended, hours apart, across
separate sessions. A shape mismatch between two stages surfaces at 17:37 on a
Tuesday otherwise. This runs the whole chain against synthetic data in a temp
directory in about a second.

It checks the plumbing, not the research: agent definitions parse, path
resolution works, every stage's file shape passes its own validator, the
synthesis maths is self-consistent, and the conviction gate actually fires.

    python3 scripts/smoke_test.py

Exit 0 = the chain is intact.
"""

import contextlib
import glob
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
failures = []


def check(label, condition, detail=""):
    if condition:
        print(f"  ok    {label}")
    else:
        print(f"  FAIL  {label}" + (f" — {detail}" if detail else ""))
        failures.append(label)


def run(args, expect=0):
    p = subprocess.run([PY] + args, capture_output=True, text=True, cwd=REPO)
    ok = p.returncode == expect
    return ok, (p.stdout + p.stderr).strip()


PERSONAS = [
    "Fundamental / KPI Analyst",
    "Options & Positioning Strategist",
    "Behavioural / Sentiment Reader",
    "Outside-View Base-Rate Statistician",
    "Macro / Cross-Asset & Peer Read-through",
    "Red-Team Skeptic",
    "Insider, Communication & Alt-Data Forensics",
]


def verdicts(scores, confidence="Med"):
    out = []
    for name, s in zip(PERSONAS, scores):
        v = {
            "persona": name,
            "direction_score": s,
            "prob_up": max(1, min(99, 50 + s * 0.35)),
            "confidence": confidence,
            "expected_move_view": "±9%, roughly priced",
            "reversal_risk": 40,
            "key_drivers": ["driver a", "driver b"],
            "top_risk_to_my_call": "guidance reset",
            "key_sources": ["https://example.com/a", "https://example.com/b"],
        }
        if name == "Red-Team Skeptic":
            v["strongest_reversal_case"] = "priced-in beat into a 20% run-up"
        out.append(v)
    return out


ANCHORS = {
    "event_confirmed": True,
    "event_implied_move_pct": 9.2,
    "historical_move_mean_abs": 7.7,
    "historical_move_max_abs": 12.4,
    "historical_sample_size": 8,
}


def synth(tmp, scores, anchors=None, confidence="Med"):
    src = os.path.join(tmp, "in.json")
    with open(src, "w") as fh:
        json.dump({"ticker": "TEST", "anchors": anchors or ANCHORS,
                   "panel_verdicts": verdicts(scores, confidence)}, fh)
    p = subprocess.run([PY, "scripts/synthesize.py", src],
                       capture_output=True, text=True, cwd=REPO)
    if p.returncode != 0:
        return None, p.stderr.strip()
    return json.loads(p.stdout), ""


def main():
    print("Definitions")
    try:
        import yaml
    except ImportError:
        sys.exit("PyYAML is required: pip install pyyaml")

    for path in sorted(glob.glob(os.path.join(REPO, ".claude/agents/*.md")) +
                       glob.glob(os.path.join(REPO, ".claude/skills/*/SKILL.md"))):
        rel = os.path.relpath(path, REPO)
        text = open(path, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            check(rel, False, "no frontmatter")
            continue
        try:
            fm = yaml.safe_load(m.group(1))
        except yaml.YAMLError as exc:
            check(rel, False, str(exc).splitlines()[0])
            continue
        expected = (os.path.basename(os.path.dirname(path)) if path.endswith("SKILL.md")
                    else os.path.basename(path)[:-3])
        check(rel, bool(fm.get("name") == expected and fm.get("description")),
              f"name/description mismatch (name={fm.get('name')!r})")

    # The project file is loaded into most subagents. It grew to 2,488 lines and quoted
    # outcomes that hunters then cited; the detail lives in docs/claude/ since 2026-12-24.
    proj = open(os.path.join(REPO, "CLAUDE.md"), encoding="utf-8").read()
    n_lines = len(proj.splitlines())
    check("CLAUDE.md stays under 200 lines", n_lines < 200, f"{n_lines} lines")
    docs = os.path.join(REPO, "docs", "claude")
    named = {n for n in re.findall(r"`(?:docs/claude/)?([a-z-]+\.md)`", proj)}
    gone = sorted(n for n in named if not os.path.exists(os.path.join(docs, n)))
    check("every document CLAUDE.md names exists in docs/claude/", bool(named) and not gone, str(gone))
    seeing = [os.path.basename(p) for p in
              glob.glob(os.path.join(REPO, ".claude/agents/panel-judge-*.md"))
              + glob.glob(os.path.join(REPO, ".claude/agents/unpriced-searcher*.md"))
              if "\nomitClaudeMd: true\n" not in open(p, encoding="utf-8").read().split("\n---\n", 1)[0] + "\n"]
    check("judges and searchers start without the project file", not seeing, str(seeing))

    check("config/pipeline.yaml parses",
          bool(yaml.safe_load(open(os.path.join(REPO, "config/pipeline.yaml")))))

    print("\nPath resolution")
    ok, out = run(["scripts/run_paths.py", "2026-08-10", "--json", "--no-create"])
    check("run_paths.py --json", ok, out)
    if ok:
        pp = json.loads(out)
        check("run_dir uses research/<Y>/<M>/<date>",
              pp["run_dir"].endswith("research/2026/08/2026-08-10"), pp["run_dir"])

    print("\nCalendar logic")
    sys.path.insert(0, os.path.join(REPO, "scripts"))
    from get_earnings import next_trading_day, is_trading_day  # noqa: E402
    from datetime import date  # noqa: E402
    check("Friday rolls to Monday",
          next_trading_day(date(2026, 8, 7)) == date(2026, 8, 10))
    check("Christmas is not a trading day", not is_trading_day(date(2026, 12, 25)))
    check("Thanksgiving is not a trading day", not is_trading_day(date(2026, 11, 26)))
    check("day before a holiday rolls past it",
          next_trading_day(date(2026, 12, 24)) == date(2026, 12, 28))

    with tempfile.TemporaryDirectory() as tmp:
        print("\nSynthesis maths")

        s, err = synth(tmp, [62, 55, 70, 48, 58, 40, 66], confidence="High")
        check("aligned bullish panel -> Lean Up", s and s["call"] == "Lean Up",
              err or (s and s["call"]))
        if s:
            check("signed move is a fraction of expected move",
                  0 < s["signed_estimated_move"] < 0.85 * s["unsigned_expected_move"],
                  f"{s['signed_estimated_move']} vs {s['unsigned_expected_move']}")
            check("Up call carries a positive signed move", s["signed_estimated_move"] > 0)
            check("band is right-skewed around the expected move",
                  s["move_band_low_high"][1] - s["unsigned_expected_move"]
                  > s["unsigned_expected_move"] - s["move_band_low_high"][0])

        s, _ = synth(tmp, [-70, -62, -58, -66, -68, -64, -60], confidence="High")
        check("aligned bearish panel -> Strong Down", s and s["call"] == "Strong Down",
              s and s["call"])
        check("Down call carries a negative signed move",
              s and s["signed_estimated_move"] < 0)

        s, _ = synth(tmp, [90, -85, 75, -70, 60, -80, 40])
        check("split panel -> gate fires", s and s["conviction_gate_applied"] is True)
        check("gated call is Neutral / No Edge", s and s["call"] == "Neutral / No Edge")
        check("gated call has no signed move", s and s["signed_estimated_move"] is None)
        check("split panel is labelled split", s and s["panel_alignment"] == "split")

        s, _ = synth(tmp, [55, 50, 60, 45, 52, 48, 58],
                     anchors={"event_confirmed": False})
        check("unconfirmed timing -> gate fires", s and s["conviction_gate_applied"])

        s, _ = synth(tmp, [55, 50, 60, 45, 52, 48, 58],
                     anchors={"event_confirmed": True})
        check("no move anchor -> gate fires", s and s["conviction_gate_applied"])

        hi, _ = synth(tmp, [45, 42, 48, 40, 44, 41, 46], confidence="High")
        lo, _ = synth(tmp, [45, 42, 48, 40, 44, 41, 46], confidence="Low")
        check("Low confidence shrinks the signed move versus High",
              hi and lo and abs(lo["signed_estimated_move"]) < abs(hi["signed_estimated_move"]),
              f"low={lo and lo['signed_estimated_move']} high={hi and hi['signed_estimated_move']}")
        check("a weak-but-coherent lean survives as a call",
              lo and lo["call"] == "Lean Up", lo and lo["call"])

        print("\nStage file contracts")

        shortlist = {
            "schema_version": 1, "run_date": "2026-08-10",
            "window_covered": "after close 10 Aug through before open 11 Aug",
            "triage_mode": "scouted", "shortlist": [{
                "ticker": "TEST", "company": "Test Corp", "session": "amc",
                "event_date": "2026-08-10", "change_expectation": 78,
                "ai_edge": 64, "priority_score": 71.7,
                "selection_rationale": "binary guidance event with rich public data",
            }],
        }
        p1 = os.path.join(tmp, "01-shortlist.json")
        json.dump(shortlist, open(p1, "w"))
        ok, out = run(["scripts/validate_stage.py", "shortlist", p1])
        check("valid shortlist passes", ok, out)

        shortlist["shortlist"][0]["ai_edge"] = 140
        json.dump(shortlist, open(p1, "w"))
        ok, out = run(["scripts/validate_stage.py", "shortlist", p1], expect=1)
        check("out-of-range ai_edge is rejected", ok, out)

        good, _ = synth(tmp, [62, 55, 70, 48, 58, 40, 66], confidence="High")
        panel = {"ticker": "TEST", "company": "Test Corp",
                 "panel_verdicts": verdicts([62, 55, 70, 48, 58, 40, 66], "High"),
                 "synthesis": good}
        p3 = os.path.join(tmp, "TEST.json")
        json.dump(panel, open(p3, "w"))
        ok, out = run(["scripts/validate_stage.py", "panel", p3])
        check("synthesize.py output passes the panel validator", ok, out)

        panel["synthesis"] = dict(good, signed_estimated_move=-4.0)
        json.dump(panel, open(p3, "w"))
        ok, out = run(["scripts/validate_stage.py", "panel", p3], expect=1)
        check("Up call with a negative move is rejected", ok, out)

        panel["synthesis"] = dict(good, signed_estimated_move=good["unsigned_expected_move"])
        json.dump(panel, open(p3, "w"))
        ok, out = run(["scripts/validate_stage.py", "panel", p3], expect=1)
        check("claiming the full expected move is rejected", ok, out)

        panel["synthesis"] = good
        panel["panel_verdicts"] = panel["panel_verdicts"][:6]
        json.dump(panel, open(p3, "w"))
        ok, out = run(["scripts/validate_stage.py", "panel", p3], expect=1)
        check("a missing panel seat is flagged", ok, out)

        advice = {"schema_version": 1, "run_date": "2026-08-10", "ranked_names": [
            {"ticker": "TEST", "panelled": True, "call": "Lean Up",
             "signed_estimated_move": 4.2, "certainty_tier": "Med"}]}
        p4 = os.path.join(tmp, "04-advice.json")
        json.dump(advice, open(p4, "w"))
        ok, out = run(["scripts/validate_stage.py", "advice", p4])
        check("valid advice passes", ok, out)

        # A day where stage 2 died has nothing to rank, but must still publish a
        # deliverable rather than fabricate rows to satisfy the validator.
        blocked = {"schema_version": 1, "run_date": "2026-08-10", "status": "blocked",
                   "status_reason": "stage 2 published no dossiers",
                   "ranked_names": []}
        p4b = os.path.join(tmp, "04-advice-blocked.json")
        json.dump(blocked, open(p4b, "w"))
        ok, out = run(["scripts/validate_stage.py", "advice", p4b])
        check("a blocked day can publish an empty advice note", ok, out)

        json.dump({k: v for k, v in blocked.items() if k != "status_reason"},
                  open(p4b, "w"))
        ok, out = run(["scripts/validate_stage.py", "advice", p4b], expect=1)
        check("a blocked day without a reason is rejected", ok, out)

        json.dump({"schema_version": 1, "run_date": "2026-08-10", "ranked_names": []},
                  open(p4b, "w"))
        ok, out = run(["scripts/validate_stage.py", "advice", p4b], expect=1)
        check("an empty advice note still needs a status", ok, out)

    print("\nRun-log heartbeat")
    with tempfile.TemporaryDirectory() as tmp:
        log = os.path.join(tmp, "_run-log.md")
        sys.path.insert(0, os.path.join(REPO, "scripts"))
        from run_log import append_section

        append_section(log, "2026-08-10", "Stage 2 — batch 1 — STARTED",
                       ["Tickers: AAA, BBB"])
        first = open(log, encoding="utf-8").read()
        check("heartbeat creates the log with its date header",
              first.startswith("# Run log — 2026-08-10"), first[:60])
        check("heartbeat records the plan", "Tickers: AAA, BBB" in first, first)

        append_section(log, "2026-08-10", "Stage 2 — batch 1 — FINISHED",
                       ["Researched: AAA"])
        second = open(log, encoding="utf-8").read()
        check("appending never drops the earlier section",
              "STARTED" in second and "FINISHED" in second, second)
        check("only one date header after two appends",
              second.count("# Run log —") == 1, second)

    print("\nConsolidated predictions table")
    with tempfile.TemporaryDirectory() as tmp:
        # A synthetic run day whose files are spread across four stages, which is
        # exactly the join build_predictions.py has to get right.
        day_dir = os.path.join(tmp, "2026", "08", "2026-08-10")
        os.makedirs(os.path.join(day_dir, "02-dossiers"))
        os.makedirs(os.path.join(day_dir, "03-panel"))
        good, _ = synth(tmp, [62, 55, 70, 48, 58, 40, 66], confidence="High")

        json.dump({"run_date": "2026-08-10", "shortlist": [
            {"ticker": "TEST", "session": "amc", "change_expectation": 78, "ai_edge": 64}]},
            open(os.path.join(day_dir, "01-shortlist.json"), "w"))
        json.dump({"ticker": "TEST", "company": "Test Corp", "session": "amc",
                   "event_date": "2026-08-10", "preliminary_direction_score": 25,
                   "evidence_completeness": 82, "event_implied_move_pct": 9.2},
                  open(os.path.join(day_dir, "02-dossiers", "TEST.json"), "w"))
        json.dump({"ticker": "TEST", "synthesis": good},
                  open(os.path.join(day_dir, "03-panel", "TEST.json"), "w"))
        json.dump({"run_date": "2026-08-10", "ranked_names": [
            {"ticker": "TEST", "panelled": True, "call": "Lean Up"}]},
            open(os.path.join(day_dir, "04-advice.json"), "w"))
        json.dump({"run_date": "2026-08-10", "names": [
            {"ticker": "TEST", "actual_move": 6.8, "direction_hit": True,
             "magnitude_error": 2.6, "band_hit": True}]},
            open(os.path.join(day_dir, "05-outcome.json"), "w"))

        sys.path.insert(0, os.path.join(REPO, "scripts"))
        import build_predictions  # noqa: E402
        build_predictions.RESEARCH = tmp
        pred = build_predictions.collect()

        check("one row per prediction", len(pred) == 1, f"got {len(pred)}")
        if pred:
            r = pred[0]
            check("pulls the call from the advice file", r["call"] == "Lean Up", r["call"])
            check("pulls triage scores from the shortlist",
                  r["change_expectation"] == 78 and r["ai_edge"] == 64)
            check("pulls the preliminary read from the dossier",
                  r["preliminary_direction_score"] == 25)
            check("pulls synthesis numbers from the panel file",
                  r["disparity"] == good["disparity"]
                  and r["signed_estimated_move"] == good["signed_estimated_move"])
            check("pulls the realised move from the outcome file",
                  r["actual_move"] == 6.8 and r["direction_hit"] is True)
            check("flattens the move band into two columns",
                  r["band_low"] == good["move_band_low_high"][0]
                  and r["band_high"] == good["move_band_low_high"][1])
        s = build_predictions.summarise(pred)
        check("summary counts a scored panelled call",
              s["predictions_scored"] == 1 and s["panelled_direction_hit_rate"] == 1.0, str(s))

        # An unscored day must read as pending, not as a miss.
        os.remove(os.path.join(day_dir, "05-outcome.json"))
        pend = build_predictions.collect()
        check("unscored prediction reads as pending",
              pend[0]["outcome_status"] == "pending" and pend[0]["direction_hit"] is None)
        check("pending rows are excluded from the hit rate",
              build_predictions.summarise(pend)["panelled_direction_hit_rate"] is None)

    print("\nPublishing under a moving remote")
    # Reproduces the failure that lost a whole stage-2 batch: the remote branch
    # moves while a stage is running, and the stage still has to land its work.
    with tempfile.TemporaryDirectory() as tmp:
        def git(cwd, *args, check=True):
            return subprocess.run(["git", "-C", cwd, *args],
                                  capture_output=True, text=True, check=check)

        bare = os.path.join(tmp, "origin.git")
        stage = os.path.join(tmp, "stage")     # the Routine session
        other = os.path.join(tmp, "other")     # someone else pushing meanwhile
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", bare], check=True)

        subprocess.run(["git", "clone", "-q", bare, stage], check=True)
        os.makedirs(os.path.join(stage, "scripts"))
        os.makedirs(os.path.join(stage, "research"))
        for f in ("INDEX.md", "LEDGER.md"):
            open(os.path.join(stage, f), "w").write("seed\n")
        subprocess.run(["cp", os.path.join(REPO, "scripts", "publish.sh"),
                        os.path.join(stage, "scripts")], check=True)
        git(stage, "config", "user.email", "t@example.com")
        git(stage, "config", "user.name", "T")
        git(stage, "add", "-A")
        git(stage, "commit", "-qm", "seed")
        git(stage, "push", "-q", "origin", "main")

        # Someone else pushes to main, touching a tracked file the stage also writes.
        subprocess.run(["git", "clone", "-q", bare, other], check=True)
        git(other, "config", "user.email", "o@example.com")
        git(other, "config", "user.name", "O")
        open(os.path.join(other, "INDEX.md"), "w").write("rebuilt by someone else\n")
        open(os.path.join(other, "OTHER.md"), "w").write("their work\n")
        git(other, "add", "-A")
        git(other, "commit", "-qm", "concurrent change")
        git(other, "push", "-q", "origin", "main")

        # The stage finishes: it wrote research output and regenerated INDEX.md.
        os.makedirs(os.path.join(stage, "research", "2026", "08", "2026-08-10"))
        open(os.path.join(stage, "research", "2026", "08", "2026-08-10",
                          "02-dossiers.md"), "w").write("expensive research\n")
        open(os.path.join(stage, "INDEX.md"), "w").write("rebuilt by the stage\n")

        p = subprocess.run(["bash", os.path.join(stage, "scripts", "publish.sh"),
                            "stage 2 batch 1: dossiers"],
                           capture_output=True, text=True)
        check("publish.sh succeeds when the remote moved mid-run",
              p.returncode == 0, (p.stdout + p.stderr).strip()[-300:])

        files = git(stage, "ls-tree", "-r", "--name-only", "origin/main").stdout.split()
        check("the stage's research reached the remote",
              "research/2026/08/2026-08-10/02-dossiers.md" in files, str(files))
        check("the concurrent change was not clobbered",
              "OTHER.md" in files, str(files))

    print("\nOrder placement (researcher_us/scripts/alpaca_trade.py, no network, no orders)")
    # The real module lives in researcher_us/scripts; scripts/alpaca_trade.py is a forwarding
    # shim for the Routine prompt's frozen path and is not importable as the module.
    sys.path.insert(0, os.path.join(REPO, "researcher_us", "scripts"))
    import alpaca_trade as at                                     # noqa: E402

    cfg = yaml.safe_load(open(os.path.join(REPO, "config/pipeline.yaml"), encoding="utf-8"))
    ex = at.execution_config(cfg)
    # This asserted `enabled is False` until 2026-09-10, when the operator turned
    # the switch on deliberately for the paper account and the check started failing
    # on every run. A permanently red check is worse than no check: it trains the
    # next session to skip the output. What the switch must still be is an explicit
    # bool -- a None or a stray string would sail through `if ex["enabled"]` in
    # guard() -- and the three gates that actually stop an accident are tested
    # separately below and still hold: --submit is required, a disabled config
    # blocks --submit, and a live endpoint needs its own flag.
    check("the execution switch is an explicit bool",
          isinstance(ex.get("enabled"), bool),
          f"enabled={ex.get('enabled')!r} — guard() treats anything truthy as on")
    if ex.get("enabled"):
        print("        note: execution is ON. Orders go out on `--submit`; the "
              "endpoint gate still requires paper unless overridden.")
    # Since 2026-10-02 the book may select on a key other than impact_sum
    # (impact_scaled); only impact_sum inherits stage E's floor, any other key must
    # carry its own, and execution_config() refuses a null floor on another key.
    _bk = ex["benchmark"].get("key", "impact_sum")
    check("the conviction floor is stage E's on impact_sum, explicit on any other key",
          ex["benchmark"]["min_conviction"]
          == float(cfg["edge_hunt"]["conviction_floor"]) if _bk == "impact_sum"
          else (cfg["execution"]["benchmark"].get("min_conviction") is not None),
          f"key={_bk} floor={ex['benchmark']['min_conviction']}")

    # -- the live account (added 2026-11-12, operator's instruction): --account live
    # reads only the ALPACA_LIVE_* keys, keeps its own order and plan files, refuses a
    # paper endpoint and refuses without its own switch. No network: guard() returns
    # before api.account() on every case tested here.
    _env = {k: os.environ.pop(k) for k in list(os.environ)
            if k.startswith("ALPACA_")}
    try:
        os.environ.update({"ALPACA_API_KEY_ID": "paperkey", "ALPACA_API_SECRET_KEY": "p"})
        _live = at.Alpaca(account="live")
        check("live account: paper keys are never read for live",
              not _live.usable and _live.base == at.LIVE and not _live.is_paper)
        check("live account: refused without its keys",
              "ALPACA_LIVE_API_KEY_ID" in (at.guard(_live, {"enabled": True,
                                                             "live": {"enabled": True}},
                                                    True, True) or ""))
        os.environ.update({"ALPACA_LIVE_API_KEY_ID": "lk", "ALPACA_LIVE_API_SECRET_KEY": "ls"})
        _live = at.Alpaca(account="live")
        check("live account: refused when execution.live.enabled is off",
              "execution.live.enabled" in (at.guard(_live, {"enabled": True,
                                                             "live": {"enabled": False}},
                                                    True, True) or ""))
        check("live account: refused without --live-account-i-understand",
              "live-account-i-understand" in (at.guard(_live, {"enabled": True,
                                                                "live": {"enabled": True}},
                                                       True, False) or ""))
        _lp = at.Alpaca(account="live", base=at.PAPER)
        check("live account: a paper endpoint is refused under --account live",
              "paper endpoint" in (at.guard(_lp, {"enabled": True,
                                                   "live": {"enabled": True}},
                                            True, True) or ""))
        check("live account: the config switch is an explicit bool",
              isinstance((ex.get("live") or {}).get("enabled"), bool))
        _prev = at.ACCOUNT
        at.ACCOUNT = "live"
        _lo, _lpl = at.orders_path("x").name, at.plan_path("x").name
        at.ACCOUNT = "paper"
        _po, _ppl = at.orders_path("x").name, at.plan_path("x").name
        at.ACCOUNT = _prev
        check("live account: its own order and plan files, paper's unchanged",
              (_lo, _lpl, _po, _ppl) == ("alpaca-orders-live.json", "alpaca-plan-live.json",
                                         "alpaca-orders.json", "alpaca-plan.json"))
    finally:
        for k in [k for k in os.environ if k.startswith("ALPACA_")]:
            del os.environ[k]
        os.environ.update(_env)

    # -- marketable limit entries (2026-11-12)
    check("limit entry: a buy is 1% above, rounded down to the cent",
          at.limit_price(10.0, "buy", 1.0) == 10.1 and at.limit_price(12.345, "buy", 1.0) == 12.46)
    check("limit entry: a short is 1% below, rounded up to the cent",
          at.limit_price(10.0, "sell", 1.0) == 9.9)
    check("limit entry: sub-dollar prices keep four decimals",
          at.limit_price(0.5, "buy", 1.0) == 0.505)
    _lb = at.order_body("X", 3, "buy", ex, moc=False, limit=10.1)
    check("limit entry: a DAY limit order inside the session",
          _lb["type"] == "limit" and _lb["limit_price"] == "10.1"
          and _lb["time_in_force"] == "day" and _lb["extended_hours"] is False)
    check("limit entry: no limit keeps the market body",
          at.order_body("X", 3, "buy", ex, moc=False)["type"] == "market")

    # -- stage E-P's top-up (added 2026-11-11, operator's instruction): with exactly
    # one strong name the rest of the budget goes to the 70-79 names, at most 25% each;
    # with two strong names the book is unchanged and the candidates are rejected.
    _pc = {**ex["panel"], "top_up": {"enabled": True, "min_panel_pct": 70,
                                     "max_position_pct_of_equity": 25}}
    _sz = {**ex["sizing"], "gross_exposure_pct_of_equity": 100,
           "max_position_pct_of_equity": 50, "max_position_pct_of_adv": None,
           "min_position_usd": 1}
    def _c(t, pct, fill=False):
        return {"ticker": t, "conviction": pct, "spot": 10.0, "ref_price": 10.0,
                "dollar_volume_usd": 1e9, "side": "buy",
                **({"top_up": True} if fill else {})}
    _k, _u, _i = at.panel_book([_c("S", 85), _c("F1", 75, True), _c("F2", 72, True)],
                               10000.0, _sz, _pc, 10000.0, {})
    _w = {r["ticker"]: r["pct_of_equity"] for r in _k}
    check("top-up: one strong name keeps 50%, the 70-79 names fill the rest at 25% each",
          _w == {"S": 50.0, "F1": 25.0, "F2": 25.0} and _i["applied"], f"{_w}")
    _k, _u, _i = at.panel_book([_c("S", 85), _c("F1", 75, True)],
                               10000.0, _sz, _pc, 10000.0, {})
    _w = {r["ticker"]: r["pct_of_equity"] for r in _k}
    check("top-up: one fill name is capped at 25%, never as heavy as the strong one",
          _w == {"S": 50.0, "F1": 25.0}, f"{_w}")
    _k, _u, _i = at.panel_book([_c("S", 85), _c("T", 90), _c("F1", 75, True)],
                               10000.0, _sz, _pc, 10000.0, {})
    _w = {r["ticker"]: r["pct_of_equity"] for r in _k}
    check("top-up: two strong names stay 50 / 50 and the candidate is rejected",
          _w == {"S": 50.0, "T": 50.0} and not _i["applied"]
          and [r["ticker"] for r in _u] == ["F1"], f"{_w}")
    _pc33 = {**_pc, "top_up": {**_pc["top_up"], "max_position_pct_of_equity_no_strong": 33}}
    _k, _u, _i = at.panel_book([_c("F1", 75, True)], 10000.0, _sz, _pc33, 10000.0, {})
    _w = {r["ticker"]: r["pct_of_equity"] for r in _k}
    check("top-up: no strong name, one 70-79 name takes 33% (2026-11-19)",
          _w == {"F1": 33.0} and _i["applied"] and _i.get("mode") == "no_strong", f"{_w}")
    _k, _u, _i = at.panel_book([_c("F1", 75, True), _c("F2", 72, True), _c("F3", 71, True),
                                _c("F4", 70, True)], 10000.0, _sz, _pc33, 10000.0, {})
    _w = {r["ticker"]: r["pct_of_equity"] for r in _k}
    check("top-up: no strong name, four 70-79 names split equally under the 33% cap",
          _w == {"F1": 25.0, "F2": 25.0, "F3": 25.0, "F4": 25.0}, f"{_w}")
    _sel, _rej = at.select_panel(
        {"ranking": [{"ticker": "A", "panel_pct": 85, "side": 1},
                     {"ticker": "B", "panel_pct": 75, "side": -1},
                     {"ticker": "C", "panel_pct": 65, "side": 1}]},
        {t: {"tape": {"spot": 10, "avg_volume_20d": 1e6}, "session": "amc",
             "event_date": "2026-11-11"} for t in "ABC"},
        {"min_dollar_volume_usd": 0}, _pc)
    check("top-up: select_panel marks 70-79 as candidates and drops below 70",
          [(c["ticker"], bool(c.get("top_up"))) for c in _sel] == [("A", False), ("B", True)]
          and [r["ticker"] for r in _rej] == ["C"])
    _sel, _ = at.select_panel(
        {"ranking": [{"ticker": "B", "panel_pct": 75, "side": 1}]},
        {"B": {"tape": {"spot": 10, "avg_volume_20d": 1e6}, "session": "amc"}},
        {"min_dollar_volume_usd": 0}, _pc, min_pct=80)
    check("top-up: off under --min-pct", _sel == [])
    check("top-up is configured as the operator chose (70, 25% a name)",
          (ex["panel"].get("top_up") or {}).get("enabled") is True
          and ex["panel"]["top_up"].get("min_panel_pct") == 70
          and ex["panel"]["top_up"].get("max_position_pct_of_equity") == 25
          and ex["panel"]["top_up"].get("max_position_pct_of_equity_no_strong") == 33)

    # -- the price the budget is divided by (added 2026-09-10)
    #
    # Sizing used to divide by the sealed baseline spot, which is captured when the
    # run starts: on the first live run that was 14:08 UTC against orders at 17:59,
    # so a 20.0%-of-equity cap produced a 20.3% position. It now divides by a live
    # Alpaca price. These checks cover the branch that got it wrong first time --
    # a stale trade next to a 29%-wide quote, where the mid is not a price.
    check("a two-sided quote gives a mid and a spread",
          (at.quote_snapshot({"bp": 10.0, "ap": 10.1}) or {}).get("mid") == 10.05)
    check("a one-sided or crossed quote is not a price",
          at.quote_snapshot({"bp": 0, "ap": 10.1}) is None
          and at.quote_snapshot({"bp": 11.0, "ap": 10.0}) is None
          and at.quote_snapshot(None) is None)
    check("a nanosecond timestamp parses",
          at._age_seconds("2026-09-10T18:00:00.123456789Z") is not None
          and at._age_seconds("not-a-date") is None)

    now = __import__("datetime").datetime.now(
        __import__("datetime").timezone.utc).isoformat().replace("+00:00", "Z")

    class _FakeApi:
        usable = True
        def __init__(self, trades, quotes):
            self._t, self._q = trades, quotes
        def latest_trades(self, syms):
            return {k: v for k, v in self._t.items() if k in syms}, None
        def latest_quotes(self, syms):
            return {k: v for k, v in self._q.items() if k in syms}, None

    refs, _ = at.reference_prices(_FakeApi(
        trades={"FRESH": {"p": 100.0, "t": now},
                "STALE": {"p": 63.96, "t": "2026-01-01T00:00:00Z"},
                "OLDTIGHT": {"p": 20.0, "t": "2026-01-01T00:00:00Z"}},
        quotes={"FRESH": {"bp": 99.0, "ap": 99.1},
                "STALE": {"bp": 54.24, "ap": 72.79},      # 29% wide, the FEIM case
                "OLDTIGHT": {"bp": 21.0, "ap": 21.02},
                "QUOTEONLY": {"bp": 5.0, "ap": 5.01}}),
        ["FRESH", "STALE", "OLDTIGHT", "QUOTEONLY", "NOTHING"])
    check("a fresh trade wins over the quote",
          refs["FRESH"]["price"] == 100.0, str(refs.get("FRESH")))
    check("a stale trade beats a 29%-wide mid",
          refs["STALE"]["price"] == 63.96 and "stale" in refs["STALE"]["source"],
          str(refs.get("STALE")))
    check("a tight mid beats a stale trade",
          refs["OLDTIGHT"]["price"] == 21.01, str(refs.get("OLDTIGHT")))
    check("a quote with no trade is still usable",
          refs["QUOTEONLY"]["price"] == 5.005, str(refs.get("QUOTEONLY")))
    check("a name with neither is absent, so the caller falls back and says so",
          "NOTHING" not in refs, str(list(refs)))
    # Note Alpaca(key="") is NOT credential-less: the constructor reads the
    # environment when an argument is falsy, so this stubs `usable` directly.
    class _NoCreds:
        usable = False
    _none, _why = at.reference_prices(_NoCreds(), ["X"])
    check("no credentials means no live prices and no guessing",
          _none == {} and _why == "no credentials", f"{_none} {_why!r}")
    check("no tickers is not an error",
          at.reference_prices(_FakeApi({}, {}), [])[0] == {})

    _sized, _ = at.size([{"ticker": "X", "spot": 100.0, "ref_price": 110.0,
                          "ref_price_source": "alpaca last trade",
                          "dollar_volume_usd": 10**9}], 10_000.0,
                        {"gross_exposure_pct_of_equity": 100,
                         "max_position_pct_of_equity": 20})
    check("sizing divides by the live price, not the sealed spot",
          _sized[0]["qty"] == 18 and _sized[0]["price_used_usd"] == 110.0,
          str(_sized[0]["qty"]))
    _fb, _ = at.size([{"ticker": "X", "spot": 100.0, "dollar_volume_usd": 10**9}],
                     10_000.0, {"gross_exposure_pct_of_equity": 100,
                                "max_position_pct_of_equity": 20})
    check("with no live price it falls back to the spot and records that",
          _fb[0]["qty"] == 20 and _fb[0]["price_source"] == "sealed baseline spot",
          str(_fb[0]["price_source"]))

    scores = {"ranking_key": "impact_sum", "ranking": [
        {"ticker": "BIGL", "rankable": True, _bk: 9.0},     # long, liquid
        {"ticker": "BIGS", "rankable": True, _bk: -6.0},    # short, liquid
        {"ticker": "TINY", "rankable": True, _bk: 12.0},    # illiquid
        {"ticker": "WEAK", "rankable": True,                         # under the floor
         _bk: ex["benchmark"]["min_conviction"] - 0.1},
        {"ticker": "NOEV", "rankable": False, _bk: 8.0,
         "not_rankable_because": "event unconfirmed"}]}
    base = {t: {"ticker": t, "event_date": "2026-09-09", "session": s,
                "as_of_utc": "2026-09-09T14:00:00+00:00",
                "tape": {"spot": 50.0, "avg_volume_20d": v}}
            for t, s, v in [("BIGL", "amc", 1_000_000), ("BIGS", "bmo", 1_000_000),
                            ("TINY", "amc", 1_000), ("WEAK", "amc", 1_000_000),
                            ("NOEV", "amc", 1_000_000)]}
    taken, rejected = at.select(scores, base, ex["benchmark"])
    reasons = {r["ticker"]: r["reason"] for r in rejected}
    check("the benchmark takes only the liquid names above the floor",
          [c["ticker"] for c in taken] == ["BIGL", "BIGS"],
          str([c["ticker"] for c in taken]))
    check("a name under the conviction floor is refused",
          "conviction floor" in reasons.get("WEAK", ""), str(reasons))
    check("an untradeably thin name is refused on capacity",
          "turnover" in reasons.get("TINY", ""), str(reasons))
    check("an unconfirmed event is refused", "not rankable" in reasons.get("NOEV", ""),
          str(reasons))
    check("the sign sets the side",
          [c["side"] for c in taken] == ["buy", "sell"], str(taken))

    eq_cap = 100_000 * float(ex["sizing"]["max_position_pct_of_equity"]) / 100
    gross_budget = 100_000 * float(ex["sizing"]["gross_exposure_pct_of_equity"]) / 100
    sized, _ = at.size(taken, 100_000.0, ex["sizing"])
    check("no position exceeds max_position_pct_of_equity",
          all(s["notional_usd"] <= eq_cap + 1e-6 for s in sized),
          str([s["notional_usd"] for s in sized]))
    check("no position exceeds max_position_pct_of_adv",
          all(s["cap_capacity_usd"] is None
              or s["notional_usd"] <= s["cap_capacity_usd"] + 1e-6
              for s in sized),
          str([(s["notional_usd"], s["cap_capacity_usd"]) for s in sized]))
    check("the book never exceeds the gross budget",
          sum(s["notional_usd"] for s in sized) <= gross_budget + 1e-6)
    check("share counts are whole", all(float(s["qty"]).is_integer() for s in sized))

    # Equal weight, and the leftover of a capped name redistributed rather than lost.
    wide = [{"ticker": t, "key": "impact_sum", "value": v, "conviction": abs(v),
             "side": "buy" if v > 0 else "sell", "spot": 10.0,
             "dollar_volume_usd": dv, "event_date": "2026-09-09", "session": "amc"}
            for t, v, dv in [("A", 9.0, 1e9), ("B", -8.0, 1e9), ("C", 7.0, 1e9),
                             ("D", 6.0, 1e9), ("E", 5.0, 1e9), ("F", 4.0, 1e9)]]
    six, _ = at.size(wide, 100_000.0, ex["sizing"])
    notionals = [s["notional_usd"] for s in six]
    check("six equal weights, no cap binding",
          max(notionals) - min(notionals) <= 10.0 and
          abs(sum(notionals) - gross_budget) < 100, str(notionals))
    check("the biggest score gets no more money than the smallest",
          abs(six[0]["notional_usd"] - six[-1]["notional_usd"]) <= 10.0,
          f"{six[0]['ticker']} {six[0]['notional_usd']} vs "
          f"{six[-1]['ticker']} {six[-1]['notional_usd']}")

    thin = [dict(w) for w in wide]
    thin[0]["dollar_volume_usd"] = 300_000            # 1% of ADV = $3,000
    redis, _ = at.size(thin, 100_000.0, ex["sizing"])
    capped = [s for s in redis if s["ticker"] == "A"][0]
    others = [s["notional_usd"] for s in redis if s["ticker"] != "A"]
    check("a capacity-capped name is cut to its cap",
          capped["notional_usd"] <= 3000 + 1e-6 and
          capped["binding_cap"] == "capacity", str(capped["notional_usd"]))
    check("its leftover is redistributed, not lost",
          abs(sum(others) + capped["notional_usd"] - gross_budget) < 100 and
          max(others) - min(others) <= 10.0, str(others))

    # How few names it takes to under-deploy moves with the cap: five at 20%, three at
    # 33%. Two names is under-deployed at any cap the config can sanely carry, so the
    # check reads the shipped numbers rather than restating one of them.
    few, _ = at.size(wide[:2], 100_000.0, ex["sizing"])
    check("a book smaller than the cap allows under-deploys on purpose",
          all(abs(s["notional_usd"] - eq_cap) < 10.0 for s in few)
          and sum(s["notional_usd"] for s in few) < gross_budget - 1.0,
          str([s["notional_usd"] for s in few]))
    check("the per-name cap is the binding one there",
          all(s["binding_cap"] == "per-name %" for s in few),
          str([s["binding_cap"] for s in few]))

    # The flatten and the exit mode are one setting in two keys: a non-uniform mode
    # with the flatten on sells every auction leg at market before its auction, and
    # exit_mode() refuses that pairing outright. Assert the pairing, not either value
    # -- both have been changed by the operator once and will be again.
    check("the flatten and the exit mode agree",
          (ex["orders"].get("flatten_before_entry") is True)
          == (at.exit_mode(ex) == "uniform"),
          f"flatten={ex['orders'].get('flatten_before_entry')} "
          f"exit_mode={at.exit_mode(ex)}")

    # The two trading steps live in two hand-maintained files and drift silently.
    skill = open(os.path.join(REPO, ".claude/skills/earnings-edge-hunt/SKILL.md"),
                 encoding="utf-8").read()
    rprompt = open(os.path.join(REPO, "researcher_us/routine-prompts/edge-hunt.md"),
                   encoding="utf-8").read()
    for label, text in (("the skill", skill), ("the stage E Routine prompt", rprompt)):
        # Either shape is a sell before the hunt, and which one is right depends on
        # orders.exit_mode: the flatten is wrong whenever a position wants an auction.
        check(f"{label} sells before the hunt",
              "flatten --submit" in text or "close --scan" in text)
        check(f"{label} checks that the sells filled", "verify --scan" in text)
        check(f"{label} buys with --no-flatten", "--no-flatten" in text)
        check(f"{label} gates both steps on execution.enabled",
              text.count("execution.enabled") >= 2 or text.count("enabled` is true") >= 2
              or text.count("execution.enabled` is `true") >= 1)
    check("a flatten without --submit closes nothing",
          at.flatten(at.Alpaca(key="", secret=""), False,
                     "dry run")["submitted"] is False)

    days = at.trading_days_offline("2026-09-09")
    check("an amc print enters on the event date and exits the next session",
          at.window(days, "2026-09-09", "amc") == ("2026-09-09", "2026-09-10"),
          str(at.window(days, "2026-09-09", "amc")))
    check("a bmo print enters the session before and exits on the event date",
          at.window(days, "2026-09-09", "bmo") == ("2026-09-08", "2026-09-09"),
          str(at.window(days, "2026-09-09", "bmo")))
    check("a Monday bmo print enters on the Friday",
          at.window(at.trading_days_offline("2026-09-14"), "2026-09-14", "bmo")
          == ("2026-09-11", "2026-09-14"),
          str(at.window(at.trading_days_offline("2026-09-14"), "2026-09-14", "bmo")))

    moc_body = at.order_body("BIGL", 10, "buy", ex, moc=True)
    mkt_body = at.order_body("BIGL", 10, "buy", ex, moc=False)
    check("market-on-close is type market, tif cls",
          (moc_body["type"], moc_body["time_in_force"]) == ("market", "cls"),
          str(moc_body))
    check("a plain market entry is type market, tif day",
          (mkt_body["type"], mkt_body["time_in_force"]) == ("market", "day"),
          str(mkt_body))
    check("the shipped entry is an immediate market order",
          ex["orders"].get("entry") == "market", str(ex["orders"].get("entry")))
    check("nothing is sent to extended hours",
          moc_body["extended_hours"] is False and mkt_body["extended_hours"] is False)
    check("the exit inverts the entry side",
          at.order_body("BIGL", 10, "sell" if mkt_body["side"] == "buy" else "buy",
                        ex)["side"] == "sell")
    blocked = at.guard(at.Alpaca(key="", secret=""), ex, submit=False, live_ok=False)
    check("a run without --submit is blocked before any order", bool(blocked), str(blocked))
    check("a disabled config blocks --submit",
          bool(at.guard(at.Alpaca(key="k", secret="s"), {**ex, "enabled": False},
                        submit=True, live_ok=False)))
    check("a live endpoint is blocked without the explicit flag",
          "paper" in (at.guard(at.Alpaca(base="https://api.alpaca.markets",
                                         key="k", secret="s"),
                               {**ex, "enabled": True}, submit=True, live_ok=False) or ""))

    # Per-session exits. Off in the shipped config, so the first check is that it is
    # off: turning it on also needs flatten_before_entry off and a second run a day,
    # and the two would silently cancel each other out.
    # A non-uniform mode is REFUSED while the flatten is on, so every probe below
    # sets both together -- which is also the only combination that is coherent.
    def _mode(m, flatten=False):
        return {**ex, "orders": {**ex["orders"], "exit_mode": m,
                                 "flatten_before_entry": flatten}}

    check("the shipped config names a known exit mode",
          at.exit_mode(ex) in at.EXIT_MODES, at.exit_mode(ex))
    # WHERE the exit is aimed is the mode's decision; WHICH INSTRUMENT gets it there
    # is orders.auction_orders. They were the same thing until 2026-09-18, when ten
    # auction legs had produced one full fill and the account turned out not to be on
    # the Elite Smart Router that `opg`/`cls` require. So the placement checks below
    # are the ones that must hold in every configuration; the instrument checks are
    # conditional on auction orders being available.
    def _auc(m, on):
        d = _mode(m)
        return {**d, "orders": {**d["orders"], "auction_orders": on}}

    check("uniform aims both sessions at the same exit",
          at.exit_placement("amc", _mode("uniform"))
          == at.exit_placement("bmo", _mode("uniform")) == "close")
    # bmo_close is the one reachable from stage E's single Routine: the amc leg is
    # the plain market sell the flatten already did, the bmo leg goes to the close.
    check("bmo_close sells amc at market and aims bmo at the close",
          (at.exit_placement("amc", _mode("bmo_close")) == "market"
           and at.exit_placement("bmo", _mode("bmo_close")) == "close"),
          f'amc={at.exit_placement("amc", _mode("bmo_close"))} '
          f'bmo={at.exit_placement("bmo", _mode("bmo_close"))}')
    check("auction_split aims amc at the open and bmo at the close",
          (at.exit_placement("amc", _mode("auction_split")) == "open"
           and at.exit_placement("bmo", _mode("auction_split")) == "close"))
    # amc_open is auction_split with the bmo leg brought forward to the run itself,
    # so the position is certainly gone before the same afternoon buys the next book.
    check("amc_open aims amc at the open and sells bmo at market",
          (at.exit_placement("amc", _mode("amc_open")) == "open"
           and at.exit_placement("bmo", _mode("amc_open")) == "market"),
          f'amc={at.exit_placement("amc", _mode("amc_open"))} '
          f'bmo={at.exit_placement("bmo", _mode("amc_open"))}')
    check("an unknown session falls back to the closing exit",
          at.exit_placement(None, _mode("auction_split")) == "close")

    check("with auction orders ON the opening modes use opg and the closing cls",
          all(at.exit_tif_for("amc", _auc(m, True)) == "opg"
              for m in ("auction_split", "amc_open"))
          and at.exit_tif_for("bmo", _auc("auction_split", True)) == "cls")
    # The instrument that replaced them. A plain DAY order submitted in the
    # pre-market is accepted while the market is closed and routed at the next open,
    # so the amc leg still leaves at the open -- it just leaves.
    check("with auction orders OFF every exit is a plain day order",
          all(at.exit_tif_for(sess, _auc(m, False)) == "day"
              for m in at.EXIT_MODES for sess in ("amc", "bmo")),
          str({m: {s: at.exit_tif_for(s, _auc(m, False)) for s in ("amc", "bmo")}
               for m in at.EXIT_MODES}))
    check("the shipped config has auction orders off",
          at.auction_orders(ex) is False, str(at.auction_orders(ex)))
    # The second exit Routine exists to place the exit that must go in BEFORE the
    # open, whichever instrument does it. Its pasted guard says `--require-exit-tif
    # opg`, a session cannot edit a Routine, and the guard failing shut would mean a
    # correct-looking no-op every morning while the amc legs went unsold -- the exact
    # failure it was written to replace. So it matches on placement.
    # WHICH RUN SELLS A LEG. `close` takes every leg due today and two runs a day
    # call it. On 2026-09-18 the 06:05 ET Routine sent TRT's bmo exit as a market DAY
    # order, which Alpaca queues for the OPEN, although `amc_open` puts bmo at market
    # on stage E's 13:05 ET run -- and bmo measured worst at the open of the three.
    check("a market-placement leg is left to the run inside the session",
          at.defer_to_session_run("market", overdue=False, session_open=False))
    check("an open-placement leg is exactly what the pre-market run is for",
          not at.defer_to_session_run("open", overdue=False, session_open=False))
    check("an overdue leg is never deferred",
          not at.defer_to_session_run("market", overdue=True, session_open=False))
    check("nothing is deferred while the session is open",
          not at.defer_to_session_run("market", overdue=False, session_open=True))
    check("an unreadable clock never becomes a reason a leg goes unsold",
          not at.defer_to_session_run("market", overdue=False, session_open=None))

    # THE STAGE E-P PRE-MARKET AMC EXIT (2026-11-10). A 09:00 ET Routine runs
    # `close --scan 'research/*/*/*/edge-panel' --today-only --submit`. E-P's own
    # flatten records no exit leg, so every older edge-panel leg reads overdue; with
    # --today-only none of them may act, a reused ticker held on the other side must
    # not be added to, the amc leg due today goes as a DAY order queued for the open,
    # and the bmo leg due today is left for the session run.
    import argparse as _ap
    with tempfile.TemporaryDirectory() as _tmp:
        _old, _new = Path(_tmp) / "old" / "edge-panel", Path(_tmp) / "new" / "edge-panel"
        for _d in (_old, _new):
            _d.mkdir(parents=True)
        def _leg(run, sym, side, sess, xd):
            return {"symbol": sym, "side": side, "session": sess, "exit_date": xd,
                    "qty": 10, "submitted": True,
                    "client_order_id": f"edge-{run}-{sym}-panel-entry"}
        (_old / "alpaca-orders.json").write_text(json.dumps({"entries": [
            _leg("old", "CAVA", "buy", "amc", "2026-11-05")], "exits": [], "log": []}))
        (_new / "alpaca-orders.json").write_text(json.dumps({"entries": [
            _leg("new", "CAVA", "sell", "amc", "2026-11-10"),
            _leg("new", "QBTS", "sell", "bmo", "2026-11-10"),
            _leg("new", "HSAI", "buy", "amc", "2026-11-10")], "exits": [], "log": []}))
        _old_bytes = (_old / "alpaca-orders.json").read_text()

        class _PreMarket:
            usable = True
            sent = []
            held = {"CAVA": "-10", "QBTS": "-10", "HSAI": "-5"}
            def clock(self):
                return {"timestamp": "2026-11-10T09:00:00-05:00", "is_open": False}, None
            def position(self, sym):
                q = self.held.get(sym)
                return ({"symbol": sym, "qty": q} if q else None), "no position"
            def submit(self, body):
                self.sent.append(body)
                return {"id": f"o{len(self.sent)}", "status": "accepted"}, None
        _api = _PreMarket()
        _g = at.guard
        at.guard = lambda *a, **k: None
        try:
            _buf = io.StringIO()
            with contextlib.redirect_stdout(_buf):
                at.cmd_close(_ap.Namespace(
                    run=None, scan=[str(Path(_tmp) / "*" / "edge-panel")],
                    submit=True, live_account_i_understand=False, all=False,
                    now=False, today_only=True, verify_after=-1), _api, ex)
        finally:
            at.guard = _g
        _sent = [(b["symbol"], b["side"], b["time_in_force"]) for b in _api.sent]
        check("pre-market E-P exit: only today's amc leg is sent, as a day order "
              "covering the short", _sent == [("CAVA", "buy", "day")], str(_sent))
        check("pre-market E-P exit: an older overdue leg leaves its file untouched",
              (_old / "alpaca-orders.json").read_text() == _old_bytes)
        _ex = {x["symbol"]: x for x in json.loads(
            (_new / "alpaca-orders.json").read_text())["exits"]}
        check("pre-market E-P exit: the bmo leg is left to the session run",
              "market is closed" in (_ex.get("QBTS", {}).get("reason") or ""),
              str(_ex.get("QBTS")))
        check("pre-market E-P exit: a position held on the other side is left alone",
              "left alone" in (_ex.get("HSAI", {}).get("reason") or ""),
              str(_ex.get("HSAI")))

    # FAILED READS AND REUSED TICKERS (2026-12-24). An unreadable account used to size a
    # live book on the $100,000 dry-run equity, and `verify --fix` re-sent an old leg's
    # exit against whatever the account held under that ticker by then.
    class _Unreadable:
        usable, which, base, is_paper = True, "live", at.LIVE, False
        def account(self):
            return None, "TimeoutError: timed out"
    _rs, at.READ_RETRY_SECONDS = at.READ_RETRY_SECONDS, 0
    _lr, at.load_run = at.load_run, lambda run: ({"ranking": []}, {})
    try:
        at.build_plan("x/edge", _Unreadable(), ex, book="edge")
        check("an unreadable account refuses the book, never $100,000", False, "sized")
    except SystemExit as e:
        check("an unreadable account refuses the book, never $100,000",
              "could not be read" in str(e), str(e)[:80])
    finally:
        at.load_run = _lr
    _tries = []
    check("a read that fails once is retried",
          at.read_or_refuse(lambda: (_tries.append(1), (([] if len(_tries) > 1 else None),
                                                        "HTTP 500"))[1],
                            "x", lambda v: isinstance(v, list)) == []
          and len(_tries) == 2)
    at.READ_RETRY_SECONDS = _rs

    def _verify(held, exit_filled, newer=None, side="buy", pos_err="HTTP 404: none"):
        """One old leg of 10 shares whose exit is dead, one account state."""
        with tempfile.TemporaryDirectory() as tmp:
            repo, at_repo = Path(tmp), at.REPO
            def put(day, entry, exits):
                d = repo / "research" / day[:4] / day[5:7] / day / "edge-panel"
                d.mkdir(parents=True)
                (d / "alpaca-orders.json").write_text(json.dumps(
                    {"entries": [entry], "exits": exits, "log": []}))
                return str(d)
            leg = {"symbol": "FCEL", "session": "amc", "submitted": True, "qty": 10}
            old = put("2026-10-20", {**leg, "side": side, "client_order_id": "old",
                                     "entry_date": "2026-10-20", "exit_date": "2026-10-21"},
                      [{"closes": "old", "submitted": True, "client_order_id": "old-x",
                        "symbol": "FCEL", "time_in_force": "day"}])
            if newer:
                put("2027-01-20", {**leg, "side": newer, "client_order_id": "new",
                                   "entry_date": "2027-01-20", "exit_date": "2027-01-21"}, [])

            class _Api:
                usable, sent = True, []
                def clock(self):
                    return {"timestamp": "2027-01-21T10:00:00-05:00", "is_open": True}, None
                def position(self, sym):
                    return ({"symbol": sym, "qty": str(held)}, None) if held else (None, pos_err)
                def call(self, method, path, body=None):
                    x = path.endswith("old-x")
                    return {"status": "expired" if x else "filled", "qty": "10",
                            "filled_qty": str(exit_filled if x else 10)}, None
                def submit(self, body):
                    self.sent.append((body["side"], int(body["qty"])))
                    return {"id": "o", "status": "accepted"}, None
            api = _Api()
            api.sent = []
            at.REPO = repo
            try:
                rows = at.verify_exits(api, [old], ex, True, None, quiet=True)
            finally:
                at.REPO = at_repo
            return rows[0]["verdict"], api.sent

    check("verify --fix still rescues a leg's own unsold shares",
          _verify(7, 3) == ("unfilled", [("sell", 7)]), str(_verify(7, 3)))
    check("verify --fix sends no more than this leg has left",
          _verify(50, 3) == ("unfilled", [("sell", 7)]), str(_verify(50, 3)))
    check("verify --fix never adds to a position on the other side",
          _verify(-10, 0) == ("other", []), str(_verify(-10, 0)))
    check("verify --fix never sells a newer long of a ticker that came back",
          _verify(10, 0, newer="buy") == ("other", []), str(_verify(10, 0, newer="buy")))
    check("verify --fix leaves a position alone once the leg's exits filled it",
          _verify(10, 10) == ("other", []), str(_verify(10, 10)))
    check("verify calls an unreadable position unknown, not closed",
          _verify(0, 0, pos_err="HTTP 500: x") == ("unknown", [])
          and _verify(0, 10) == ("closed", []))

    # The New York clock, winter and summer: 09:30 is 14:30 UTC in December.
    import edge_exit as _ee                                       # noqa: E402
    from datetime import datetime as _dt, timezone as _tz
    check("the exit grid reads New York time in winter and in summer",
          [_dt(2026, m, 9, h, 30, tzinfo=_tz.utc).astimezone(_ee.ET).strftime("%H:%M")
           for m, h in ((9, 13), (12, 14))] == ["09:30", "09:30"])
    check("no US price script carries a fixed UTC offset for New York",
          not any("timedelta(hours=-4)" in open(os.path.join(REPO, *f), encoding="utf-8").read()
                  for f in (("researcher_us", "scripts", "edge_exit.py"),
                            ("researcher_us", "scripts", "alpaca_trade.py"),
                            ("dashboard", "scripts", "build_ledger.py"))))

    check("both opening modes are reachable by the opg guard, auction orders or not",
          all(at.exit_placement("amc", _auc(m, on)) == "open"
              for m in ("auction_split", "amc_open") for on in (True, False)))
    check("exit_by_session: true still means auction_split",
          at.exit_mode({**ex, "orders": {**{k: v for k, v in ex["orders"].items()
                                            if k != "exit_mode"},
                                         "flatten_before_entry": False,
                                         "exit_by_session": True}})
          == "auction_split")
    # The contradiction that was documented in three places and enforced in none:
    # the flatten sells the amc names at market hours before the auction the mode
    # exists to reach, so the configured exit could never happen and nothing said so.
    for _m in ("bmo_close", "auction_split", "amc_open"):
        try:
            at.exit_mode(_mode(_m, flatten=True))
            check(f"{_m} with the flatten still on is refused", False,
                  "it was accepted")
        except SystemExit as e:
            check(f"{_m} with the flatten still on is refused",
                  "flatten_before_entry" in str(e), str(e)[:60])
    try:
        at.exit_mode(_mode("whatever"))
        check("an unknown exit_mode is refused", False, "it was accepted")
    except SystemExit as e:
        check("an unknown exit_mode is refused", "exit_mode" in str(e), str(e)[:80])
    check("an explicit tif overrides the moc flag",
          at.order_body("X", 1, "sell", ex, moc=True, tif="opg")["time_in_force"]
          == "opg")
    check("an opg order is still a plain market order",
          at.order_body("X", 1, "sell", ex, tif="opg")["type"] == "market")

    # The safety property: a new book is never entered on top of an unsold one. With
    # flatten_before_entry on, the flatten guarantees it. With the per-session exit
    # that flatten is off, so the guarantee has to come from this check instead.
    import json as _json
    import tempfile as _tf
    from pathlib import Path as _Path
    _tmp = _Path(_tf.mkdtemp())
    _run = _tmp / "research" / "2026" / "09" / "2026-09-08" / "edge"
    _run.mkdir(parents=True)
    (_run / "alpaca-orders.json").write_text(_json.dumps({
        "entries": [
            {"symbol": "AAA", "side": "buy", "qty": 10, "exit_date": "2026-09-09",
             "submitted": True, "client_order_id": "edge-2026-09-08-AAA-entry"},
            {"symbol": "BBB", "side": "sell", "qty": 20, "exit_date": "2026-09-09",
             "submitted": True, "client_order_id": "edge-2026-09-08-BBB-entry"},
            {"symbol": "CCC", "side": "buy", "qty": 5, "exit_date": "2026-09-10",
             "submitted": True, "client_order_id": "edge-2026-09-08-CCC-entry"},
            {"symbol": "DDD", "side": "buy", "qty": 5, "exit_date": "2026-09-09",
             "submitted": False, "client_order_id": "edge-2026-09-08-DDD-entry"},
        ],
        "exits": [{"closes": "edge-2026-09-08-BBB-entry", "submitted": True}],
        "log": []}))
    _repo = at.REPO
    at.REPO = _tmp
    try:
        _late = [g["symbol"] for g in at.overdue_legs("2026-09-10")]
        check("an unsold position past its exit date is flagged overdue",
              _late == ["AAA"], f"flagged {_late}")
        check("a position whose exit was already sent is not flagged",
              "BBB" not in _late)
        check("a position due today is not flagged overdue",
              "CCC" not in _late)
        check("an entry that never filled is not flagged as an open position",
              "DDD" not in _late)
        check("nothing is overdue on its own exit date",
              at.overdue_legs("2026-09-09") == [])
        # `flatten` closes positions without writing a per-leg exit, so the ledger on
        # its own calls a flattened position unsold forever. Only what the account
        # actually holds counts.
        check("a flattened position is not flagged once the account no longer holds it",
              at.overdue_legs("2026-09-10", held=set()) == [])
        check("it is still flagged while the account does hold it",
              [g["symbol"] for g in at.overdue_legs("2026-09-10", held={"AAA"})]
              == ["AAA"])
    finally:
        at.REPO = _repo

    print("\nOne issuer, one event (researcher_us/scripts/share_class.py, edge_score.py)")
    sys.path.insert(0, os.path.join(REPO, "researcher_us", "scripts"))
    import share_class as sc                                       # noqa: E402
    check("a dotted class suffix resolves to its issuer",
          sc.base_of("LEN.B") == "LEN" and sc.base_of("GEF-B") == "GEF")
    check("an ordinary ticker is not a share class",
          sc.base_of("LEN") is None and sc.base_of("ALMU") is None)
    day = [{"ticker": "LEN", "event_date": "2026-09-16"},
           {"ticker": "LEN.B", "event_date": "2026-09-16"},
           {"ticker": "BRK.B", "event_date": "2026-09-16"},
           {"ticker": "ALMU", "event_date": "2026-09-16"}]
    kept, folded = sc.collapse(day)
    check("the second class is folded into its issuer",
          [x["ticker"] for x in folded] == ["LEN.B"]
          and folded[0]["share_class_of"] == "LEN")
    check("a class with no issuer in the day is kept",
          "BRK.B" in [x["ticker"] for x in kept])
    check("a class reporting on another date is not folded",
          sc.collapse([{"ticker": "X", "event_date": "d1"},
                       {"ticker": "X.A", "event_date": "d2"}])[1] == [])

    print("\nTen European markets (researcher_europe/scripts/*, config europe_hunt)")
    sys.path.insert(0, os.path.join(REPO, "researcher_europe", "scripts"))
    import eu_market as em                                         # noqa: E402
    import eu_sheet as esheet                                      # noqa: E402
    import eu_archive as earch                                     # noqa: E402
    import eu_priced_in as epi                                     # noqa: E402
    import eu_pdftext as epdf                                      # noqa: E402
    import eu_resolve as eres                                      # noqa: E402
    import inspect                                                 # noqa: E402

    # THE YAML BOOLEAN TRAP. Unquoted `no` in a YAML list is the boolean False, so
    # `markets: [uk, de, fr, se, dk, no, fi, it, es, pl]` silently drops Norway -- the
    # best-instrumented of the seven markets added on 2026-09-19. It fails as a wrong
    # RESULT, not as an error, which is exactly the class of bug this file exists for.
    import yaml                                                    # noqa: E402
    cfg = yaml.safe_load(open(os.path.join(REPO, "config", "pipeline.yaml"),
                              encoding="utf-8"))
    mk = cfg["europe_hunt"]["markets"]
    check("every configured European market is a string, not a YAML boolean",
          all(isinstance(x, str) for x in mk), repr(mk))
    check("Norway survives the YAML load", "no" in mk, repr(mk))
    check("every configured market is known to eu_market",
          all(x in em.MARKETS for x in mk),
          repr([x for x in mk if x not in em.MARKETS]))
    check("every market has a hunter agent definition",
          all(os.path.exists(os.path.join(REPO, ".claude", "agents",
                                          em.MARKETS[x]["hunter"] + ".md"))
              for x in mk),
          repr(sorted({em.MARKETS[x]["hunter"] for x in mk})))

    # The Nordic share-class translation. Yahoo answers an empty chart for the wrong
    # symbol rather than erroring, so a broken rule here drops the day's largest Nordic
    # names -- the ones with two share classes -- as "no tape".
    check("a Nordic share class is hyphenated for Yahoo",
          em.yahoo_symbol("se", "OMXSTO:INVE_A") == "INVE-A.ST"
          and em.yahoo_symbol("fi", "OMXHEX:NDA_FI") == "NDA-FI.HE")
    check("a non-Nordic ticker is left alone",
          em.yahoo_symbol("de", "XETR:SAP") == "SAP.DE"
          and em.yahoo_symbol("fr", "EURONEXT:MC") == "MC.PA")

    # `event_occurred: false` is reachable in some markets and not others, and treating
    # an unreachable archive as an empty one is the TRT mistake in mirror image.
    check("event_occurred: false is unreachable where no archive exists",
          not em.false_reachable("es") and not em.false_reachable("pl")
          and not em.false_reachable("de"))
    check("event_occurred: false is reachable where a UNIVERSAL day archive exists",
          all(em.false_reachable(m) for m in ("uk", "no", "se")))
    # FRANCE WENT THE WAY OF ITALY on 2026-09-28: the AMF flux carries the regulated
    # filing, which for ABC arbitrage landed two days after the results release, so
    # the resolver killed a name that reported and moved +11%. It confirms; it never
    # kills.
    check("France cannot kill on absence: the AMF flux lags the press release",
          em.capability("fr", "universal") is False and not em.false_reachable("fr"))
    _fr_day = [earch._row("fr", "Autre Societe SA", None, "2026-09-22T05:00:00+00:00",
                          "Resultats", None, True, "headline", "u")]
    check("absence from the French flux resolves null, never False",
          earch.confirm("fr", "2026-09-22", "ABC arbitrage SA", archive=_fr_day)[0]
          is None)
    # And the Nordic spelling that killed H&M: the feed writes the name in a different
    # order, so a prefix match missed it and the day read as silent.
    _se_day = [earch._row("se", "Hennes & Mauritz AB, H & M", None,
                          "2026-09-24T06:00:00+00:00", "Nine-month report", "Interim report",
                          True, "issuer_category", "u")]
    check("an issuer named in another word order is still the same issuer",
          earch.confirm("se", "2026-09-24", "H&M Hennes & Mauritz AB",
                        archive=_se_day)[0] is True)
    # 2026-09-28: size and certainty are separate answers, and the hunter's timestamped
    # session check overrides a defaulted baseline session in the resolver.
    check("every European hunter emits abs_move_pct and p_up, also in pre_lessons",
          all(open(os.path.join(REPO, ".claude", "agents", em.MARKETS[x]["hunter"] + ".md"),
                   encoding="utf-8").read().count('"abs_move_pct"') >= 2
              and '"p_up"' in open(os.path.join(REPO, ".claude", "agents",
                                                em.MARKETS[x]["hunter"] + ".md"),
                                   encoding="utf-8").read() for x in mk))
    check("a session check opening with a verdict and a URL is read",
          eres.hunter_session({"session_check": "amc, NOT the baseline's bmo: "
                                                "https://x/y 18:00 CEST"}) == "amc")
    check("a session check without a URL, or not opening with one, is not",
          eres.hunter_session({"session_check": "amc probably"}) is None
          and eres.hunter_session({"session_check": "baseline, not checked; bmo "
                                                    "https://x"}) is None)
    _sc = eres.size_certainty_block([
        {"realised_move_pct": 6.0, "abs_move_pct": 5.0, "p_up": 80,
         "expected_move_pct": 3.0, "impact_sum": 3.0, "history_median_abs_move_pct": 2.0},
        {"realised_move_pct": -2.0, "abs_move_pct": 3.0, "p_up": 40,
         "expected_move_pct": -1.0, "impact_sum": -1.0, "history_median_abs_move_pct": 4.0},
        {"realised_move_pct": 9.0, "abs_move_pct": 8.0, "p_up": 70,
         "expected_move_pct": 3.0, "impact_sum": 2.0, "history_median_abs_move_pct": 3.0}])
    check("size_and_certainty scores magnitude and a Brier for p_up",
          _sc["abs_move_pct"]["n"] == 3 and _sc["p_up"]["brier"] < 0.25,
          repr(_sc["p_up"]))
    check("two different companies sharing one word do not match",
          not earch.same_issuer("NORDIC SEMICONDUCTOR ASA", "NORDIC BANK ASA"))
    # ITALY IS THE EXCEPTION AND IT WAS MEASURED, not assumed. This assertion used to
    # include "it", on the belief that a day archive implies a kill is reachable. On
    # 2026-09-22 PHILOGEN was found absent from eMarket STORAGE's issuer dropdown and
    # from day queries on three dates it is known to have filed, while the archive read
    # fine each time -- so eMarket STORAGE is not universal across Italian issuers and
    # "carries the day and not this issuer" is not evidence of silence there. A day
    # archive is necessary for a kill and not sufficient; `universal` is the rest.
    check("Italy cannot kill on absence: its day archive is not universal",
          em.capability("it", "archive") == "day"
          and em.capability("it", "universal") is False
          and not em.false_reachable("it"))
    check("every other market is universal unless measured otherwise",
          all(em.capability(m, "universal") for m in
              ("uk", "de", "se", "dk", "no", "fi", "es", "pl")))
    check("a market with no archive returns None, not an empty day",
          earch.day("es", "2026-09-17") is None
          and earch.day("pl", "2026-09-17") is None)

    # --- the four defects the 2026-09-23 run surfaced, fixed 2026-09-22 --------------

    # 1. The PDF extractor used to read only `(literal)` strings, so an issuer's
    #    headline figures -- set in a bold SUBSET font and emitted as `<hex>` -- came
    #    back blank inside fluent prose. A blank where a number belongs is worse than a
    #    failure, because nothing downstream can tell them apart.
    import zlib as _zlib
    _digits = "229,681"
    _cmap = ("/CIDInit /ProcSet findresource begin 12 dict begin begincmap\n"
             f"{len(_digits)} beginbfchar\n"
             + "".join(f"<{i+1:04X}> <{ord(c):04X}>\n"
                       for i, c in enumerate(_digits))
             + "endbfchar\nendcmap end end")
    _codes = "".join(f"{i+1:04X}" for i in range(len(_digits)))
    _body = ("1 0 obj << /Font << /F1 2 0 R >> >> endobj\n"
             "2 0 obj << /ToUnicode 3 0 R >> endobj\n")
    _content = f"BT /F1 12 Tf (Net Profit of ) Tj <{_codes}> Tj ( thousand) Tj ET"

    def _stream(txt):
        return b"stream\n" + _zlib.compress(txt.encode("latin-1")) + b"\nendstream\n"

    _pdf = (b"%PDF-1.4\n" + _body.encode() + b"3 0 obj "
            + _stream(_cmap) + b"endobj\n" + _stream(_content) + b"%%EOF\n")
    _txt = epdf.squeeze(epdf.extract(_pdf))
    check("a hex-encoded subset-font number survives PDF extraction",
          _digits in _txt and "Net Profit of" in _txt)
    check("an ordinary literal-string PDF still extracts unchanged",
          "Ordinary 1,234 text" in epdf.squeeze(epdf.extract(
              b"%PDF-1.4\n" + _stream("BT (Ordinary 1,234 text) Tj ET") + b"%%EOF")))
    check("per-font CMaps are resolved rather than merged",
          b"F1" in epdf._font_cmaps(_pdf))

    # 2. The AMF flux answers a `where=` on a field that does not exist with HTTP 200,
    #    `results: []` and `total_count: null`. An empty list is the one answer that can
    #    support `event_occurred: false`, so a vendor field rename would have made
    #    France start killing names that did report.
    check("fr_day checks total_count before believing an empty day",
          "total_count" in inspect.getsource(earch.fr_day))

    # 3. An ESTIMATED reaction history is a measurably biased scale, not merely a
    #    thinner one, so it must not earn an observed history's magnitude score.
    check("an estimated history is worth less than an observed one",
          "scale_is_lower_bound" in inspect.getsource(epi)
          and "0.35" in inspect.getsource(epi))
    check("eu_resolve splits the ranking by history basis",
          "by_history_basis" in inspect.getsource(eres))

    # 4. The 20- and 5-day run-ups share a blind spot: a move OLDER than twenty
    #    sessions reads flat in both. Sealed as its own control, never in the lean.
    check("a 60-day control is sealed beside the other two",
          "run_up_60d_pct" in inspect.getsource(epi))
    check("the 60-day control is ranked separately",
          "spearman_free_control_neg_runup_60d" in inspect.getsource(eres))
    check("the 60-day run-up is NOT folded into the lean",
          "run_up_60d_pct" not in inspect.getsource(epi.lean_components))

    # Holiday arithmetic, the part most likely to be wrong and least likely to raise.
    check("Midsummer Eve is the Friday between 19 and 25 June",
          em.midsummer_eve(2026).isoformat() == "2026-06-19"
          and em.midsummer_eve(2027).isoformat() == "2027-06-25")
    check("the Nordic and southern exchange calendars are populated",
          all(len(em.exchange_holidays(m, 2026)) >= 9
              for m in ("se", "dk", "no", "fi", "pl", "it", "es")))

    # A results announcement and an announcement ABOUT one are different events. 12 of
    # Nordic Semiconductor's 25 matched history rows were invitations before this.
    for head, want in (("NOD: Results for the first quarter 2026", True),
                       ("Interim report January-June 2026", True),
                       ("NOD: Invitation to first quarter results for 2026", False),
                       ("Notice of Interim Results", False),
                       ("Fortum's financial calendar in 2027", False)):
        got = bool(epi.RESULTS_RE.search(head)) and not bool(epi.NOTICE_RE.search(head))
        check(f"history keeps/drops correctly: {head[:44]}", got == want)

    # The local-language classifier. `bokslutskommunike` has no English cognate, so an
    # English-only classifier misses every Nordic Q4.
    for head, want in (("Delårsrapport kvartal 1, maj - juli 2026", True),
                       ("Bokslutskommuniké 2026", True),
                       ("Osavuosikatsaus tammi-kesäkuu 2026", True),
                       ("Risultati consolidati al 30 giugno 2026", True),
                       ("Raport kwartalny za III kwartał 2026", True),
                       ("Mandatory notification of trade", False)):
        check(f"archive classifier: {head[:44]}",
              earch.looks_like_results(head) == want)

    # The two spreadsheet registers are parsed with the standard library, because this
    # container has no openpyxl and no odfpy.
    import zipfile                                                 # noqa: E402
    import io as _io                                               # noqa: E402
    buf = _io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        # The SpreadsheetML namespace is not decoration: eu_sheet matches on the
        # namespaced local name, because that is what a real .xlsx carries.
        ns = ('xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"')
        z.writestr("xl/sharedStrings.xml",
                   f'<sst {ns}><si><t>Issuer</t></si><si><t>ACME SPA</t></si></sst>')
        z.writestr("xl/worksheets/sheet1.xml",
                   f'<worksheet {ns}><sheetData>'
                   '<row><c r="A1" t="s"><v>0</v></c></row>'
                   '<row><c r="A2" t="s"><v>1</v></c><c r="C2"><v>1.25</v></c></row>'
                   '</sheetData></worksheet>')
    rows = esheet.read(buf.getvalue())
    check("xlsx shared strings resolve and sparse cells keep their column",
          rows[0][0] == "Issuer" and rows[1][0] == "ACME SPA"
          and len(rows[1]) == 3 and rows[1][1] == "" and rows[1][2] == "1.25",
          repr(rows))
    buf = _io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("mimetype", "application/vnd.oasis.opendocument.spreadsheet")
        # Real ODS puts cell text in <text:p>, namespaced, and eu_sheet matches the
        # namespaced local name. A bare <p> is not what the format produces.
        z.writestr("content.xml",
                   '<o xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0"'
                   '   xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0">'
                   '<table:table>'
                   '<table:table-row>'
                   '<table:table-cell><text:p>A</text:p></table:table-cell>'
                   '<table:table-cell table:number-columns-repeated="3"/>'
                   '<table:table-cell><text:p>B</text:p></table:table-cell>'
                   '</table:table-row></table:table></o>')
    rows = esheet.read(buf.getvalue())
    check("an ods repeated-cell run expands to the right column count",
          rows and rows[0][0] == "A" and rows[0][4] == "B" and len(rows[0]) == 5,
          repr(rows))

    # ---------------------------------------------------------------- stage AU
    print("\nStage AU — Australia")
    sys.path.insert(0, os.path.join(REPO, "researcher_australia", "scripts"))
    import au_market as am                                          # noqa: E402
    import au_priced_in as api                                      # noqa: E402
    import au_positioning as apos                                   # noqa: E402

    # THE ONE-DAY SHIFT. The vendor stamps the UTC instant and Sydney is ten or eleven
    # hours ahead, so 85% of Australian rows sit one Sydney day later than the vendor
    # says. This is the defect most likely to produce a plausible wrong answer: it does
    # not throw, it hunts a name whose print was yesterday.
    import datetime as _dt                                          # noqa: E402
    midnight = int(_dt.datetime(2026, 8, 17, 0, 0, tzinfo=am.UTC).timestamp())
    d, _ = am.sydney_event_date(midnight, "bmo")
    check("a bare UTC midnight on a bmo row moves to the next Sydney day",
          d.isoformat() == "2026-08-18", d)
    d, _ = am.sydney_event_date(midnight, "amc")
    check("a bare UTC midnight on an amc row keeps its date",
          d.isoformat() == "2026-08-17", d)
    # BHP lodged its Appendix 4E at 08:31 on 18 August Sydney time.
    bhp = int(_dt.datetime(2026, 8, 17, 22, 31, tzinfo=am.UTC).timestamp())
    d, basis = am.sydney_event_date(bhp, "bmo")
    check("a real pre-open instant converts to the Sydney date, not vendor + 1",
          d.isoformat() == "2026-08-18" and "Sydney" in basis, f"{d} {basis}")
    # And it survives the daylight-saving change on 2026-10-04, which a constant +1
    # would not: 22:31 UTC is 09:31 AEDT the next day, still pre-open.
    dst = int(_dt.datetime(2026, 10, 15, 22, 31, tzinfo=am.UTC).timestamp())
    d, _ = am.sydney_event_date(dst, "bmo")
    check("the shift survives the AEDT changeover", d.isoformat() == "2026-10-16", d)
    check("a missing vendor date returns None rather than today",
          am.sydney_event_date(None, "bmo")[0] is None)

    # The window. A bmo print is close(D-1) -> close(D); an amc print is the US shape.
    w = am.window_for("bmo", _dt.date(2026, 9, 23), [_dt.date(2026, 9, 22),
                                                     _dt.date(2026, 9, 23),
                                                     _dt.date(2026, 9, 24)])
    check("a bmo window ends on the event date, not after it",
          w["from_close"] == "2026-09-22" and w["to_close"] == "2026-09-23", w)
    w = am.window_for("amc", _dt.date(2026, 9, 23), [_dt.date(2026, 9, 22),
                                                     _dt.date(2026, 9, 23),
                                                     _dt.date(2026, 9, 24)])
    check("an amc window starts on the event date",
          w["from_close"] == "2026-09-23" and w["to_close"] == "2026-09-24", w)

    # THE HOLIDAY CALENDAR. `trading_days()` only knows the PAST -- the tape can say a
    # session happened, never that a future one will -- and this stage always seals for
    # a date beyond the tape. Without a holiday rule the fallback read "weekday means
    # open", so an ASX holiday Monday would have come back as a quiet session, which is
    # the two-causes-look-identical failure that jp_universe.market_closed exists for.
    # The Routine fires on Sundays, so a holiday Monday is not a corner case.
    check("Easter is computed correctly",
          [am.easter(y).isoformat() for y in (2026, 2027, 2028)]
          == ["2026-04-05", "2027-03-28", "2028-04-16"])
    h2026, h2027, h2028 = (am.exchange_holidays(y) for y in (2026, 2027, 2028))
    check("Good Friday and Easter Monday are ASX holidays",
          h2027.get(_dt.date(2027, 3, 26)) == "Good Friday"
          and h2027.get(_dt.date(2027, 3, 29)) == "Easter Monday")
    # Christmas 2027 is a Saturday and Boxing Day a Sunday; both want the Monday. The
    # dict-literal version silently overwrote Christmas and the year came back with two
    # Boxing Days -- right dates, wrong names.
    check("a Christmas/Boxing collision keeps both names and both days",
          h2027.get(_dt.date(2027, 12, 27)) == "Christmas Day"
          and h2027.get(_dt.date(2027, 12, 28)) == "Boxing Day")
    check("Boxing Day 2026 moves to the Monday",
          h2026.get(_dt.date(2026, 12, 28)) == "Boxing Day")
    # ANZAC Day is not substituted when it falls on a weekend, unlike the others.
    check("ANZAC Day is dropped on a weekend and kept on a weekday",
          _dt.date(2026, 4, 25) not in h2026
          and h2028.get(_dt.date(2028, 4, 25)) == "ANZAC Day")
    check("market_open_on names which instrument answered",
          am.market_open_on(_dt.date(2027, 12, 27), [])[1].startswith("ASX holiday")
          and am.market_open_on(_dt.date(2027, 9, 26), [])[1] == "weekend"
          and am.market_open_on(_dt.date(2027, 9, 23), [])[0] is None)

    # THREE CLASSES, NOT ONE. A 4D/4E is a profit result; a 4C/5B is a cash-flow report
    # with a completely different bar; a notice of a results date is neither. Each of
    # the False rows below was a real false positive in the 2026-09-22 build: Myer's
    # "FY24 Results Release Date" scored as a -3.53% reaction, TUA's two "Details"
    # notices as -2.09% and +0.32%, and an S&P index rebalance as -4.88%.
    for head, want in (
            ("BHP Appendix 4E and 2026 Annual Report", "results"),
            ("Appendix 4D and Interim Financial Report", "results"),
            ("2026 Full Year Results Presentation", "results"),
            ("June 2026 Quarterly Report", "quarterly_report"),
            ("Appendix 4C Quarterly Cashflow Report", "quarterly_report"),
            ("Quarterly Activities Report", "quarterly_report"),
            ("FY24 Results Release Date", None),
            ("HY25 Results Presentation Details", None),
            ("Details for FY24 Full Year Results Investor Presentation", None),
            ("S&amp;P DJI Announces September 2026 Quarterly Rebalance", None),
            ("Notice of Annual General Meeting", None),
            ("BHP Group Limited Appendix 4G", None),
            ("Change of Director's Interest Notice", None)):
        check(f"AU classifier: {head[:46]}", api.classify(head) == want,
              f"got {api.classify(head)!r}, want {want!r}")

    # ABSENCE IS A MEASURED ZERO ONLY WHEN THE FILE WAS READ. ASIC's register is not
    # truncated at 0.5%, so an absent product really has no reported position -- but an
    # unreadable file is missing data, and confusing the two invents a zero.
    reg = {"BHP": {"short_pct": 1.5, "short_shares": 100, "product": "BHP"}}
    prev = {"BHP": {"short_pct": 1.0, "short_shares": 90, "product": "BHP"}}
    hit = apos.for_code("BHP", reg, prev, "20260916", "20260909", 4)
    check("a listed product carries its level, change and lag",
          hit["short_pct"] == 1.5 and hit["short_change_pct_pts"] == 0.5
          and hit["in_register"] and hit["lag_sessions"] == 4, hit)
    absent = apos.for_code("ZZZ", reg, prev, "20260916", "20260909", 4)
    check("an absent product is a measured zero when the register was read",
          absent["short_pct"] == 0.0 and absent["covered"] and not absent["in_register"])
    broken = apos.for_code("BHP", {}, {}, None, None, None)
    check("an unreadable register is None, never a zero",
          broken["short_pct"] is None and not broken["covered"]
          and "missing data" in broken["basis"], broken)

    # THE US HUNTER FILES WHAT IT FINDS (2026-10-01). After the move to a stricter model
    # the hunts filed 34% of what they surfaced and the day stopped being rankable. The
    # definition now names the four reasons a candidate may be dropped and makes every
    # drop visible in `rejected_candidates`; LESSONS.md says its rules resize, not veto.
    # An edit that quietly restores the old filing rule fails here.
    us_agent = open(os.path.join(REPO, ".claude", "agents", "unpriced-hunter.md"),
                    encoding="utf-8").read()
    us_lessons = open(os.path.join(REPO, "researcher_us", "LESSONS.md"),
                      encoding="utf-8").read()
    check("the US hunter reports every dropped candidate with one of four reasons",
          '"rejected_candidates"' in us_agent and all(
              r in us_agent for r in ("no_source", "outside_window", "duplicate",
                                       "contradicted_by_document")))
    check("the US hunter keeps the pre_lessons control",
          '"pre_lessons"' in us_agent and "lessons_applied" in us_agent)
    check("LESSONS.md says its rules resize and do not veto",
          "These rules resize; they do not veto" in us_lessons)
    # ONE CORE, EVERY REGION (2026-10-01). config/hunter-core.md is copied verbatim into
    # each live hunter by scripts/sync_hunter_core.py; a hand edit to one copy, or a new
    # hunter nobody synced, fails here instead of drifting silently.
    sync = subprocess.run([sys.executable, os.path.join(REPO, "scripts", "sync_hunter_core.py"),
                           "--check"], capture_output=True, text=True)
    check("every live hunter carries the current hunter core", sync.returncode == 0,
          sync.stdout.strip())

    # PROVENANCE (2026-10-01). Every prediction is labelled with the hunter prompt version
    # and model that made it, and a version is a registered blob of the definition. A
    # definition edited without rebuilding config/prompt-versions.json would stamp runs
    # `unregistered-…` and split the dashboard's version groups, so it fails here.
    prov = subprocess.run([sys.executable, os.path.join(REPO, "scripts", "provenance.py"),
                           "check"], capture_output=True, text=True)
    check("every live hunter definition is a registered prompt version",
          prov.returncode == 0, prov.stdout.strip())
    for sk in ("earnings-edge-hunt", "earnings-deep-research", "researcher-japan-hunt", "researcher-europe-hunt",
               "researcher-australia-hunt", "researcher-canada-hunt",
               "researcher-reversal-hunt", "researcher-ipo-hunt"):
        txt = open(os.path.join(REPO, ".claude", "skills", sk, "SKILL.md"),
                   encoding="utf-8").read()
        check(f"{sk} stamps provenance before its hunters",
              "scripts/provenance.py stamp" in txt)
    jp_res = open(os.path.join(REPO, "researcher_japan", "scripts", "jp_resolve.py"),
                  encoding="utf-8").read()
    check("jp_resolve enters an in-session release before the release",
          'TSE_CLOSE = "15:30"' in jp_res and "sealed_spot_before_release" in jp_res)

    # STAGE E-S (2026-10-01): the Sonnet copy of stage E differs in the hunter model only,
    # and must never reach the broker or write into stage E's directory.
    es_agent = open(os.path.join(REPO, ".claude", "agents", "unpriced-hunter-sonnet.md"),
                    encoding="utf-8").read()
    es_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-edge-hunt-sonnet",
                                 "SKILL.md"), encoding="utf-8").read()
    check("stage E-S hunter runs on sonnet", "\nmodel: sonnet\n" in es_agent.split("---", 2)[1] + "\n")
    check("stage E-S hunter body is stage E's", es_agent.split("-->", 1)[1].strip()
          == us_agent.split("---", 2)[2].strip())
    check("stage E-S writes to edge-sonnet and places no orders",
          "<RUN>/edge-sonnet/" in es_skill and "No `alpaca_trade.py` call of any kind" in es_skill)
    check("stage E-S config carries places_orders: false",
          (cfg.get("edge_hunt_sonnet") or {}).get("places_orders") is False)

    # STAGE E-P (2026-10-01): the Opus 5.5 searcher and a blind four-model panel. The
    # searcher is stage E's hunter plus the searcher addendum; each judge is pinned to a
    # full model id, reads and writes only, and the stage never reaches the broker.
    ep_agent = open(os.path.join(REPO, ".claude", "agents", "unpriced-searcher.md"), encoding="utf-8").read()
    ep_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-edge-panel", "SKILL.md"), encoding="utf-8").read()
    check("stage E-P searcher is stage E's hunter plus the addendum",
          "## You are the searcher for a panel" in ep_agent
          and us_agent.split("<!-- HUNTER-CORE END -->", 1)[1].strip() in ep_agent)
    check("stage E-P searcher is pinned to Opus 5.5", "\nmodel: claude-opus-5-5\n" in ep_agent.split("---", 2)[1] + "\n")
    for m, mid in (("opus5", "claude-opus-5"), ("opus55", "claude-opus-5-5"),
                   ("sonnet55", "claude-sonnet-5-5"), ("fable51", "claude-fable-5-1")):
        j = open(os.path.join(REPO, ".claude", "agents", f"panel-judge-{m}.md"), encoding="utf-8").read()
        fm = j.split("---", 2)[1]
        check(f"panel judge {m} is pinned to {mid} with Read and Write only",
              f"\nmodel: {mid}\n" in fm + "\n" and "\ntools: Read, Write\n" in fm + "\n")
    check("stage E-P writes to edge-panel, sells at 3s and buys at 6b on its own run",
          "<RUN>/edge-panel/" in ep_skill
          and "flatten --run <RUN>/edge-panel --submit" in ep_skill
          and "open --run <RUN>/edge-panel --submit --no-flatten" in ep_skill)
    epc = cfg.get("edge_panel") or {}
    # Since 2026-10-19 (operator's instruction) stage E-P is the stage that trades.
    check("stage E-P config carries places_orders: true and an equal live weight",
          epc.get("places_orders") is True and epc.get("live_weight") == "equal")
    # the aggregator on a synthetic day. Since 2026-10-14 the US selection is the MEAN of
    # the four judges' own percentiles in the top 20%; the 3-of-4 verdict is still
    # written. A name all four size large is selected by both; three large and one
    # small on the other side is a 3-of-4 consensus but not a top-20% mean; a lone judge
    # and a zero are selected by neither; and a dry run leaves the history alone
    import tempfile as _tf
    sys.path.insert(0, os.path.join(REPO, "researcher_us", "scripts"))
    import panel_score
    hist_before = open(panel_score.HISTORY).read()
    with _tf.TemporaryDirectory() as td:
        rd = os.path.join(td, "edge-panel"); os.makedirs(os.path.join(rd, "panel"))
        os.makedirs(os.path.join(rd, "baselines"))
        for t in ("AAA", "DDD", "BBB", "CCC"):
            json.dump({"ticker": t, "expected_move_pct": 6.0, "history": {"median_abs_move_pct": 7.0},
                       "tape": {"realised_vol_20d_annualised_pct": 60.0}},
                      open(os.path.join(rd, "baselines", t + ".json"), "w"))
        big = {"opus5": 9.0, "opus55": 9.0, "sonnet55": 9.0, "fable51": 9.0}
        split = {"opus5": 6.0, "opus55": 4.0, "sonnet55": 3.0, "fable51": -0.2}
        for m in panel_score.MEMBERS:
            json.dump([{"id": "us/2026-10-02/AAA", "impact_sum": big[m], "p_up": 80},
                       {"id": "us/2026-10-02/DDD", "impact_sum": split[m], "p_up": 70},
                       {"id": "us/2026-10-02/BBB", "impact_sum": 6.0 if m == "opus5" else 0.1, "p_up": 55},
                       {"id": "us/2026-10-02/CCC", "impact_sum": 0.0, "p_up": 50}],
                      open(os.path.join(rd, "panel", m + ".json"), "w"))
        out, added = panel_score.score(rd, epc, dry_run=True)
        R = {r["ticker"]: r for r in out["ranking"]}
        sel = {t: r["selected"] for t, r in R.items()}
        check("stage E-P selects on the mean of the judges' own percentiles",
              epc.get("selection") == "mean_pct" and out.get("selection_rule") == "mean_pct"
              and out.get("ranking_key") == "panel_pct")
        check("panel selects four large judges and not a lone judge or a zero",
              sel.get("AAA") is True and sel.get("BBB") is False and sel.get("CCC") is False, str(sel))
        check("a 3-of-4 consensus with a small dissent is recorded but not selected by the mean",
              R["DDD"]["selected_consensus"] is True and R["DDD"]["selected_mean_pct"] is False
              and R["DDD"]["selected"] is False, str({k: R["DDD"][k] for k in ("panel_pct", "consensus_k")}))
        check("stage E-P prices every name with the frozen calibration, and says it is gross",
              epc.get("expected_return") == "calibrated" and out.get("expected_return")
              and all(r.get("expected_return_pct") is not None and r.get("p_right") is not None
                      for r in R.values() if r["panel_pct"])
              and R["CCC"]["expected_return_pct"] is None)
        check("every member carries a 0-100 percentile with its side apart, and the old z is still written",
              all(0 <= x["pct"] <= 100 and x["side"] in (-1, 0, 1) and "z" in x
                  for r in R.values() for x in r["members"].values())
              and all(0 <= r["panel_pct"] <= 100 and abs(r["panel_pct_signed"]) == r["panel_pct"] for r in R.values())
              and R["AAA"]["panel_pct"] >= 80 and R["CCC"]["panel_pct"] == 0)
    check("a dry panel run leaves the history untouched",
          added == 0 and open(panel_score.HISTORY).read() == hist_before)

    # Stage E-P hunts up to 30 names since 2026-10-21; stage E and the intraday snapshots
    # stay at 19. Above judge_pack_max the packs split into parts and panel_score.py
    # merges <member>-pN.json into the same verdicts one file would have given.
    import panel_packs, provenance as _prov
    check("stage E-P caps at 20 searchers, stage E and E-PI at 19, provenance records it",
          int(epc.get("hunted_names", 0)) == 20
          and int((cfg.get("edge_hunt") or {}).get("hunted_names", 0)) == 19
          and int((cfg.get("edge_panel_intraday") or {}).get("hunted_names", 0)) == 19
          and _prov.hunted_names_cap("US-P") == 20 and _prov.hunted_names_cap("US") == 19
          and _prov.hunted_names_cap("US-PI") == 19)
    lim = int(epc.get("judge_pack_max", 19))
    check("panel packs split above judge_pack_max into balanced parts, and not at or below it",
          len(panel_packs.parts(list(range(lim)), lim)) == 1
          and [len(x) for x in panel_packs.parts(list(range(30)), 19)] == [15, 15]
          and sum(panel_packs.parts(list(range(23)), lim), []) == list(range(23)))
    with _tf.TemporaryDirectory() as td:
        rd = os.path.join(td, "edge-panel"); os.makedirs(os.path.join(rd, "panel"))
        os.makedirs(os.path.join(rd, "baselines"))
        for t in ("AAA", "DDD", "BBB", "CCC"):
            json.dump({"ticker": t, "expected_move_pct": 6.0, "history": {"median_abs_move_pct": 7.0},
                       "tape": {"realised_vol_20d_annualised_pct": 60.0}},
                      open(os.path.join(rd, "baselines", t + ".json"), "w"))
        for m in panel_score.MEMBERS:
            rows = [{"id": "us/2026-10-02/AAA", "impact_sum": big[m], "p_up": 80},
                    {"id": "us/2026-10-02/DDD", "impact_sum": split[m], "p_up": 70},
                    {"id": "us/2026-10-02/BBB", "impact_sum": 6.0 if m == "opus5" else 0.1, "p_up": 55},
                    {"id": "us/2026-10-02/CCC", "impact_sum": 0.0, "p_up": 50}]
            json.dump(rows[:2], open(os.path.join(rd, "panel", m + "-p1.json"), "w"))
            json.dump(rows[2:], open(os.path.join(rd, "panel", m + "-p2.json"), "w"))
        out2, _ = panel_score.score(rd, epc, dry_run=True)
        R2 = {r["ticker"]: (r["panel_pct"], r["selected"]) for r in out2["ranking"]}
        check("panel_score merges a split day's part files into the one-file verdicts",
              R2 == {t: (r["panel_pct"], r["selected"]) for t, r in R.items()}, str(R2))

    # STAGE E-PF (2026-10-14): stage E-P with the searcher on Fable 5.1. The searcher is
    # stage E-P's byte for byte below the frontmatter; the panel is scored dry against
    # stage E-P's history; no orders.
    pf_agent = open(os.path.join(REPO, ".claude", "agents", "unpriced-searcher-fable.md"), encoding="utf-8").read()
    pf_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-edge-panel-fable", "SKILL.md"),
                    encoding="utf-8").read()
    pfc = cfg.get("edge_panel_fable") or {}
    check("stage E-PF searcher is stage E-P's searcher on Fable 5.1",
          "\nmodel: claude-fable-5-1\n" in pf_agent.split("---", 2)[1] + "\n"
          and pf_agent.split("-->", 1)[1].strip() == ep_agent.split("-->", 1)[1].strip())
    check("stage E-PF places no orders, stamps US-PF and scores the panel dry",
          pfc.get("places_orders") is False and pfc.get("writes_panel_history") is False
          and "<RUN>/edge-panel-fable/" in pf_skill and "No `alpaca_trade.py` call of any kind" in pf_skill
          and "--market US-PF" in pf_skill and "--dry-run --stage E-PF" in pf_skill)

    # STAGE E-P v3b (2026-11-14): stage E-P's searcher plus a second addendum, judges from
    # their own source on the same four models, its own panel history, no orders. The
    # packs carry the v3b fields only when a hunt has them, so E-P's packs are unchanged.
    v3_agent = open(os.path.join(REPO, ".claude", "agents", "unpriced-searcher-v3b.md"), encoding="utf-8").read()
    v3_add = open(os.path.join(REPO, "config", "searcher-addendum-v3b.md"), encoding="utf-8").read().strip()
    v3_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-edge-panel-v3b", "SKILL.md"),
                    encoding="utf-8").read()
    v3c = cfg.get("edge_panel_v3b") or {}
    v3_body = v3_agent.split("-->", 1)[1]
    check("stage E-P v3b searcher is stage E-P's searcher plus the v3b addendum, on Opus 5.5",
          "\nmodel: claude-opus-5-5\n" in v3_agent.split("---", 2)[1] + "\n"
          and v3_add in v3_body
          and v3_body.replace("\n\n" + v3_add, "", 1).strip() == ep_agent.split("-->", 1)[1].strip())
    v3_judges_ok = all(
        os.path.exists(os.path.join(REPO, ".claude", "agents", f"panel-judge-v3b-{m}.md"))
        and f"\nmodel: {mid}\n" in open(os.path.join(REPO, ".claude", "agents", f"panel-judge-v3b-{m}.md"),
                                       encoding="utf-8").read()
        for m, mid in (("opus5", "claude-opus-5"), ("opus55", "claude-opus-5-5"),
                       ("sonnet55", "claude-sonnet-5-5"), ("fable51", "claude-fable-5-1")))
    check("stage E-P v3b judges exist on the four pinned models and config names them",
          v3_judges_ok and (v3c.get("judges") or {}).get("opus5") == "panel-judge-v3b-opus5")
    check("stage E-P v3b places no orders, stamps US-PV3B and keeps its own panel history",
          v3c.get("places_orders") is False
          and v3c.get("panel_history") == "researcher_us/analysis/panel-history-v3b.json"
          and "<RUN>/edge-panel-v3b/" in v3_skill and "No `alpaca_trade.py` call of any kind" in v3_skill
          and "--market US-PV3B" in v3_skill
          and "--history researcher_us/analysis/panel-history-v3b.json" in v3_skill
          and os.path.exists(os.path.join(REPO, "researcher_us", "analysis", "panel-history-v3b.json")))
    check("panel_packs passes the v3b fields only when a hunt carries them",
          panel_packs.extra({"evidence_type": "peer", "link": "none stated", "x": 1},
                            panel_packs.V3B_ITEM_KEYS) == {"evidence_type": "peer", "link": "none stated"}
          and panel_packs.extra({"finding": "f"}, panel_packs.V3B_ITEM_KEYS) == {}
          and panel_packs.extra({"expectations": {"real_bar": "a raise"}}, panel_packs.V3B_CONTEXT_KEYS)
          == {"expectations": {"real_bar": "a raise"}})

    # STAGE E-PI (2026-10-14): stage E-P re-run at fixed New York times, one snapshot
    # directory per run. The first snapshot freezes the day's names, later ones reuse
    # them; a 16:00 snapshot hunts bmo only; an amc hunt written after 16:00 ET on its
    # event date is guarded out; the panel never writes stage E-P's history; no orders.
    pi_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-edge-panel-intraday", "SKILL.md"),
                    encoding="utf-8").read()
    pic = cfg.get("edge_panel_intraday") or {}
    check("stage E-PI places no orders, stamps US-PI and scores the panel dry",
          pic.get("places_orders") is False and pic.get("writes_panel_history") is False
          and "No `alpaca_trade.py` call of any kind" in pi_skill and "--market US-PI" in pi_skill
          and "--dry-run --stage E-PI" in pi_skill and "intraday.py guard" in pi_skill)
    import intraday as _ipi
    from datetime import datetime as _dt, timezone as _tz
    _slots = {t: _ipi.slot_for(_dt.fromisoformat(t), pic)["slot"] for t in
              ("2026-10-14T14:02:00+00:00", "2026-10-14T15:31:00+00:00", "2026-10-14T20:04:00+00:00",
               "2026-11-03T15:00:00+00:00")}
    check("stage E-PI labels its snapshots in New York time across the clock change",
          list(_slots.values()) == ["1000", "1200", "1600", "1000"], str(_slots))
    with _tf.TemporaryDirectory() as td:
        day = os.path.join(td, "2026-10-14")
        s1, s4, s5 = (os.path.join(day, f"edge-intraday-{x}") for x in ("1000", "1400", "1600"))
        os.makedirs(s1)
        uni = {"names": [{"ticker": "AMCX", "session": "amc", "event_date": "2026-10-14"},
                         {"ticker": "BMOX", "session": "bmo", "event_date": "2026-10-15"}]}
        json.dump(uni, open(os.path.join(s1, "universe.json"), "w"))
        json.dump({"names": [{"ticker": "AMCX", "event_confirmed": True},
                             {"ticker": "BMOX", "event_confirmed": True}]},
                  open(os.path.join(s1, "sweep.json"), "w"))
        fr = _ipi.freeze(s1, pic)
        again = _ipi.freeze(s1, pic)
        sd4, sd5 = _ipi.seed(s4, pic), _ipi.seed(s5, pic)
        check("the first snapshot freezes the names once and later snapshots reuse them",
              fr["frozen"] and not again["frozen"] and sd4["hunt"] == ["AMCX", "BMOX"], str(sd4))
        check("a 16:00 snapshot hunts bmo names only",
              sd5["hunt"] == ["BMOX"] and "AMCX" in sd5["excluded"], str(sd5))
        os.makedirs(os.path.join(s5, "x"), exist_ok=True)
        check("a snapshot that excludes amc names never freezes the day's set",
              not _ipi.freeze(s5, pic)["frozen"])
        for d in ("baselines", "hunts"):
            os.makedirs(os.path.join(s4, d))
        for t, sess, ev in (("AMCX", "amc", "2026-10-14"), ("BMOX", "bmo", "2026-10-15")):
            json.dump({"ticker": t, "session": sess, "event_date": ev}, open(os.path.join(s4, "baselines", t + ".json"), "w"))
            json.dump({"ticker": t, "findings": []}, open(os.path.join(s4, "hunts", t + ".json"), "w"))
        late = _dt(2026, 10, 14, 20, 10, tzinfo=_tz.utc).timestamp()     # 16:10 ET
        os.utime(os.path.join(s4, "hunts", "AMCX.json"), (late, late))
        os.utime(os.path.join(s4, "hunts", "BMOX.json"), (late, late))
        g = _ipi.guard(s4, pic)
        check("the guard moves an amc hunt written after the release, and leaves bmo alone",
              list(g["moved"]) == ["AMCX"] and not os.path.exists(os.path.join(s4, "hunts", "AMCX.json"))
              and not os.path.exists(os.path.join(s4, "baselines", "AMCX.json"))
              and os.path.exists(os.path.join(s4, "hunts", "BMOX.json")), str(g))
        for s_, pct in ((s1, 9.0), (s4, 2.0)):
            json.dump({"members_present": list(panel_score.MEMBERS), "ranking": [
                {"ticker": "BMOX", "panel_pct": 85.0 if pct > 5 else 40.0, "side": 1 if pct > 5 else -1,
                 "selected": pct > 5, "members": {}}]}, open(os.path.join(s_, "edge-scores-panel.json"), "w"))
        tl = _ipi.timeline(day)
        b = next(r for r in tl["names"] if r["ticker"] == "BMOX")
        check("the timeline lays out each name's call per snapshot and counts side flips",
              tl["slots"] == ["1000", "1400"] and b["side_flips"] == 1 and b["times_selected"] == 1
              and os.path.exists(os.path.join(day, "edge-intraday", "timeline.md")), str(b))

    # THE PANEL ON THE NON-US STAGES (2026-10-08): EU, J, AU and CA run stage E-P's
    # judging method on their own hunts. Separate judges (each pack names its market's
    # hunter), one history per market, E-P's rules read from edge_panel, never E-P's
    # history written, and the hunters' own key untouched.
    sys.path.insert(0, os.path.join(REPO, "scripts"))
    import market_panel
    for m, mid in (("opus5", "claude-opus-5"), ("opus55", "claude-opus-5-5"),
                   ("sonnet55", "claude-sonnet-5-5"), ("fable51", "claude-fable-5-1")):
        j = open(os.path.join(REPO, ".claude", "agents", f"panel-judge-intl-{m}.md"), encoding="utf-8").read()
        fm = j.split("---", 2)[1]
        check(f"non-US panel judge {m} is pinned to {mid} with Read and Write only",
              f"\nmodel: {mid}\n" in fm + "\n" and "\ntools: Read, Write\n" in fm + "\n"
              and "hunter_definition" in j)
    mpc = cfg.get("market_panel") or {}
    check("market_panel reads its rules from edge_panel and places no orders",
          mpc.get("rules_from") == "edge_panel" and mpc.get("places_orders") is False
          and set(mpc.get("stages") or []) == set(market_panel.MARKETS))
    check("the market panels keep the 3-of-4 selection; only the US moved to the mean percentile",
          all(market_panel.cfg(c).get("selection") == "consensus" for c in market_panel.MARKETS)
          and market_panel.cfg("IPO").get("reference_fallback") == "seed"
          and market_panel.cfg("EU").get("reference_fallback") == "us_live")
    check("the expected-return calibration is US-only and carries its out-of-sample check",
          all(market_panel.cfg(c).get("expected_return") == "none" for c in market_panel.MARKETS)
          and os.path.exists(os.path.join(REPO, "researcher_us", "analysis", "panel-calibration.json"))
          and (json.load(open(os.path.join(REPO, "researcher_us", "analysis", "panel-calibration.json")))
               .get("cross_validation") or {}).get("scheme") == "leave one panel day out")
    for code, skill in (("EU", "researcher-europe-hunt"), ("JP", "researcher-japan-hunt"),
                        ("AU", "researcher-australia-hunt"), ("CA", "researcher-canada-hunt")):
        sk = open(os.path.join(REPO, ".claude", "skills", skill, "SKILL.md"), encoding="utf-8").read()
        check(f"{skill} runs the four-model panel after scoring",
              f"market_panel.py score --market {code}" in sk
              and sk.index("**4p.") > sk.index("**4. Score.**") and "panel-judge-intl-" in sk)
        check(f"{code} has its own seeded panel history, apart from stage E-P's",
              os.path.exists(os.path.join(REPO, market_panel.MARKETS[code]["history"]))
              and market_panel.MARKETS[code]["history"] != os.path.relpath(panel_score.HISTORY, REPO))
    with _tf.TemporaryDirectory() as td:
        rd = os.path.join(td, "2026-10-08", "europe")
        for sub in ("baselines", "hunts"):
            os.makedirs(os.path.join(rd, sub))
        for t, sm in (("AAA", "uk"), ("BBB", "se"), ("CCC", "de")):
            json.dump({"ticker": t, "submarket": sm, "tape": {"spot": 1.0}},
                      open(os.path.join(rd, "baselines", t + ".json"), "w"))
            json.dump({"ticker": t, "bar": "b", "abs_move_pct": 6.0, "p_up": 70,
                       "findings": [{"finding": "fact sized at +2.0 points", "expected_impact_pct": 2.0,
                                     "source": "https://x"}]},
                      open(os.path.join(rd, "hunts", t + ".json"), "w"))
        json.dump({"ranking": [{"ticker": t, "rankable": t != "CCC"} for t in ("AAA", "BBB", "CCC")]},
                  open(os.path.join(rd, "edge-scores.json"), "w"))
        packs = market_panel.build_packs("EU", rd)
        txt = json.dumps(packs)
        check("non-US packs: rankable names only, each with its market's hunter, no sizes",
              [p["id"] for p in packs] == ["eu/2026-10-08/AAA", "eu/2026-10-08/BBB"]
              and packs[0]["hunter_definition"].endswith("unpriced-hunter-uk.md")
              and packs[1]["hunter_definition"].endswith("unpriced-hunter-nordic.md")
              and "expected_impact_pct" not in txt and '"p_up"' not in txt and "+2.0" not in txt, txt[:300])

    # STAGE D (2026-10-07): three names a day drawn at random, one deep researcher each.
    # The researcher is stage E's hunter plus the deep addendum, so its impact_sum sits on
    # stage E's scale; the draw is seeded and reproducible; the stage never reaches the broker.
    d_agent = open(os.path.join(REPO, ".claude", "agents", "deep-question-researcher.md"), encoding="utf-8").read()
    d_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-deep-research", "SKILL.md"), encoding="utf-8").read()
    d_fm = d_agent.split("---", 2)[1] + "\n"
    check("stage D researcher is stage E's hunter plus the deep addendum",
          "## You are the deep researcher (stage D)" in d_agent
          and us_agent.split("<!-- HUNTER-CORE END -->", 1)[1].strip() in d_agent)
    check("stage D researcher is pinned to Opus 5.5 and keeps the freezes",
          "\nmodel: claude-opus-5-5\n" in d_fm and '"questions_frozen"' in d_agent
          and '"pre_research"' in d_agent and '"pre_lessons"' in d_agent
          and '"investment_decision"' in d_agent and '"priced_shown"' in d_agent
          and '"approaches_tried"' in d_agent)
    check("stage D writes to edge-deep, stamps US-D and places no orders",
          "<RUN>/edge-deep/" in d_skill and "--market US-D" in d_skill
          and "No `alpaca_trade.py` call of any kind" in d_skill)
    check("stage D researchers each keep their own work directory",
          "<RUN>/edge-deep/work/<TICKER>/" in d_agent
          and "<RUN>/edge-deep/work/<TICKER>/" in d_skill)
    dc = cfg.get("edge_deep") or {}
    check("stage D config carries places_orders: false and three names a day",
          dc.get("places_orders") is False and dc.get("names_per_day") == 3)
    import deep_pick, deep_compare
    sweep = {"names": [{"ticker": t, "event_confirmed": t != "ZZZ", "hunt_priority": p}
                       for t, p in (("AAA", 90), ("BBB", 80), ("CCC", 70), ("DDD", 60),
                                    ("EEE", 50), ("ZZZ", 99))]}
    bases = {"AAA": {"session": "amc"}, "BBB": {"session": "bmo"}, "CCC": {"session": "bmo"},
             "DDD": {"session": "bmo", "event_plausibility": "suspect"}, "EEE": {"session": "amc"}}
    pool, _ = deep_pick.pool_from(sweep, bases, 19, False)
    seed = deep_pick.seed_for("2026-10-07")
    picks = deep_pick.draw(pool, 3, seed)
    check("stage D draws from confirmed, plausible names only, reproducibly",
          sorted(n["ticker"] for n in pool) == ["AAA", "BBB", "CCC", "EEE"]
          and picks == deep_pick.draw(pool, 3, seed) and len(picks) == 3, str(picks))
    pool_late, _ = deep_pick.pool_from(sweep, bases, 19, True)
    check("stage D --no-amc drops tonight's amc names",
          sorted(n["ticker"] for n in pool_late) == ["BBB", "CCC"])
    rows = [{"day": "d", "ticker": t, "deep": dv, "stage_e": ev, "move_pct": mv}
            for t, dv, ev, mv in (("A", 2.0, 1.0, 5.0), ("B", -1.0, 1.0, -3.0),
                                  ("C", 1.0, -1.0, -2.0), ("D", 0.0, 1.0, 1.0))]
    st_deep = deep_compare.arm_stats(rows, "deep")
    mc = deep_compare.mcnemar(rows, "deep", "stage_e")
    check("deep_compare counts signs and pairs on the same names",
          st_deep["n_signed"] == 3 and st_deep["sign_hits"] == 2
          and mc["n_both_signed"] == 3 and mc["deep_right_stage_e_wrong"] == 1
          and mc["stage_e_right_deep_wrong"] == 1, str((st_deep, mc)))
    qs = deep_compare.question_stats([{"names": [{"ticker": "A", "questions": [
        {"was_the_line": True, "answered_right": True},
        {"was_the_line": False, "answered_right": False},
        {"was_the_line": None, "answered_right": None}]}]}])
    check("deep_compare scores filled question verdicts only",
          qs["questions_scored"] == 2 and qs["line_questions_answered_right"] == 1
          and qs["names_where_a_frozen_question_was_the_line"] == 1, str(qs))

    # STAGE H (2026-11-05): the self-revising holistic researcher. What may move is the
    # playbook; what may not is the window, the metrics, the gates and the frozen control.
    import hashlib as _hl
    import importlib.util as _ilu
    hc = cfg.get("edge_holistic") or {}
    h_agent = open(os.path.join(REPO, ".claude", "agents", "holistic-researcher.md"), encoding="utf-8").read()
    h_refl = open(os.path.join(REPO, ".claude", "agents", "holistic-reflector.md"), encoding="utf-8").read()
    h_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-holistic-research", "SKILL.md"), encoding="utf-8").read()
    ctl = os.path.join(REPO, "researcher_holistic", "playbook", "control.md")
    check("stage H config places no orders and pins the frozen control's hash",
          hc.get("places_orders") is False and hc.get("output_dir") == "edge-holistic"
          and _hl.sha256(open(ctl, "rb").read()).hexdigest() == (hc.get("playbook") or {}).get("control_sha256"))
    check("stage H control is the first playbook, unchanged",
          open(ctl, "rb").read() == open(os.path.join(REPO, "researcher_holistic", "playbook", "versions", "hp.v1.md"), "rb").read())
    check("stage H researcher and reflector are pinned to Opus 5.5, the researcher keeps the fixed rules",
          "\nmodel: claude-opus-5-5\n" in h_agent.split("---", 2)[1] + "\n"
          and "\nmodel: claude-opus-5-5\n" in h_refl.split("---", 2)[1] + "\n"
          and "No point decomposition" in h_agent and "Never fabricate a number" in h_agent
          and '"search_complete"' in h_agent and "13:00 New York" in h_agent
          and "HUNTER-CORE" not in h_agent)
    check("stage H reflector cannot edit the playbook itself and may not name tickers",
          "never edits the playbook itself" in h_refl and "Never write a company name or ticker" in h_refl
          and "Edit" not in h_refl.split("---", 2)[1])
    check("stage H skill: own directory, no broker, US-H provenance, revise only through holistic.py",
          "<RUN>/edge-holistic/" in h_skill and "No `alpaca_trade.py` call of any kind" in h_skill
          and "--market US-H" in h_skill and "holistic.py revise" in h_skill
          and "Never edit `researcher_holistic/playbook/*.md`" in h_skill)
    _spec = _ilu.spec_from_file_location("holistic", os.path.join(REPO, "researcher_holistic", "scripts", "holistic.py"))
    _hol = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_hol)
    for _label, _ok, _detail in _hol.selftest():
        check("stage H " + _label, _ok, str(_detail)[:300])

    # STAGE H-ENS (2026-12-22): every frozen stage H playbook on the same names. It may
    # read the versions and must never write stage H's playbook or place an order.
    he = cfg.get("edge_holistic_ensemble") or {}
    he_skill = open(os.path.join(REPO, ".claude", "skills", "earnings-holistic-ensemble", "SKILL.md"), encoding="utf-8").read()
    check("stage H-ENS config places no orders and pins every member version's hash",
          he.get("places_orders") is False and he.get("output_dir") == "edge-holistic-ensemble"
          and all(_hl.sha256(open(os.path.join(REPO, "researcher_holistic", "playbook", "versions", v + ".md"), "rb").read()).hexdigest()
                  == (he.get("member_sha256") or {}).get(v) for v in he.get("members") or ["missing"]))
    check("stage H-ENS skill: own directory, no broker, US-HE provenance, never touches stage H's playbook",
          "<RUN>/edge-holistic-ensemble/" in he_skill and "No `alpaca_trade.py` call of any kind" in he_skill
          and "--market US-HE" in he_skill and "never edit anything under" in he_skill)
    _spec = _ilu.spec_from_file_location("ensemble", os.path.join(REPO, "researcher_holistic", "scripts", "ensemble.py"))
    _ens = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_ens)
    for _label, _ok, _detail in _ens.selftest():
        check("stage H-ENS " + _label, _ok, str(_detail)[:300])

    # The stage places no orders, and the skill and hunter must not acquire one.
    au_skill = open(os.path.join(REPO, ".claude", "skills",
                              "researcher-australia-hunt", "SKILL.md"),
                 encoding="utf-8").read()
    au_agent = open(os.path.join(REPO, ".claude", "agents",
                              "unpriced-hunter-au.md"),
                 encoding="utf-8").read()
    check("stage AU's skill places no orders",
          "alpaca_trade.py" not in au_skill.replace(
              "There is no `alpaca_trade.py` step", ""))
    # ONE ENGLISH PASS. A later edit that reintroduces pre_local would emit a
    # structurally zero delta that somebody would pool with the German and French ones.
    check("the AU hunter has no pre_local freeze and no language_note",
          '"pre_local"' not in au_agent and '"language_note"' not in au_agent)

    # ONE BILINGUAL PASS EVERYWHERE, since 2026-09-22. No foreign hunter emits a
    # `pre_local` freeze any more; the ones that have a second language carry a prose
    # `language_note` instead, and all of them keep the pre_lessons control. A later
    # edit that puts the freeze back into ONE market's contract would produce a delta
    # nothing else is measuring, so the assertion covers every hunter at once.
    bilingual = ["uk", "fr", "de", "it", "es", "pl", "nordic", "ca"]
    for code in bilingual + ["au", "jp"]:
        agent_txt = open(os.path.join(REPO, ".claude", "agents",
                                      "unpriced-hunter-%s.md" % code),
                         encoding="utf-8").read()
        check("the %s hunter emits no pre_local freeze" % code.upper(),
              '"pre_local"' not in agent_txt
              and '"local_pass_note"' not in agent_txt)
        check("the %s hunter still carries the pre_lessons control" % code.upper(),
              '"pre_lessons"' in agent_txt and "lessons_applied" in agent_txt)
        if code in bilingual:
            check("the %s hunter carries language_note in its place" % code.upper(),
                  '"language_note"' in agent_txt)
    check("config records the bilingual single pass for EU and CA",
          cfg["europe_hunt"]["language_pass"] == "single_bilingual"
          and cfg["canada_hunt"]["french_pass"] == "single_bilingual")
    check("the AU hunter still carries the pre_lessons control",
          '"pre_lessons"' in au_agent and "lessons_applied" in au_agent)
    check("config says language_pass is off for Australia",
          cfg["australia_hunt"]["language_pass"] is False)
    check("config gives Australia the same turnover floor as the other non-US stages",
          cfg["australia_hunt"]["min_turnover_usd"] == 100000
          == cfg["europe_hunt"]["min_turnover_usd"]
          == cfg["canada_hunt"]["min_turnover_usd"])
    check("stage AU has no execution block",
          "execution" not in cfg["australia_hunt"])
    check("researcher_australia/LESSONS.md carries no rules yet",
          "Add the first rule when" in
          open(os.path.join(REPO, "researcher_australia", "LESSONS.md"),
               encoding="utf-8").read())

    print("\nStage R — reversal")
    sys.path.insert(0, os.path.join(REPO, "researcher_reversal", "scripts"))
    import rev_market as rm                                          # noqa: E402
    import rev_priced_in as rpi                                      # noqa: E402

    # The spread estimator decides whether this stage can exist, so it is checked on
    # bars whose answer is known rather than on whatever the tape happens to serve.
    flat = [{"date": f"2026-01-{d:02d}", "open": 10.0, "high": 10.0, "low": 10.0,
             "close": 10.0, "raw_close": 10.0, "volume": 1e5} for d in range(1, 8)]
    check("Corwin-Schultz is zero on a zero-range series",
          rm.corwin_schultz(flat) == 0.0, rm.corwin_schultz(flat))
    wide = [{"date": f"2026-01-{d:02d}", "open": 10.0, "high": 10.5, "low": 9.5,
             "close": 10.0, "raw_close": 10.0, "volume": 1e5} for d in range(1, 8)]
    hs = rm.half_spread_pct(wide)
    check("Corwin-Schultz returns a positive half-spread on a wide series",
          hs is not None and hs > 0, hs)

    # THE STAGE'S OWN KILL. A fall that is an unadjusted corporate action has a shape:
    # all of it overnight, on below-normal volume, with no intraday follow-through.
    # Thin volume ALONE must not trip it -- four of fifteen names on the 2026-09-21
    # screen fell over 15% on under 1.5x volume, which is ordinary in a $2m stock.
    def _bars(gap, intra, spike, n=60):
        b = [{"date": f"2026-0{1 + d // 28}-{1 + d % 28:02d}", "open": 10.0, "high": 10.2,
              "low": 9.8, "close": 10.0, "raw_close": 10.0, "volume": 1e5}
             for d in range(n - 1)]
        o = 10.0 * (1 + gap / 100)
        c = o * (1 + intra / 100)
        b.append({"date": "2026-03-02", "open": o, "high": max(o, c), "low": min(o, c),
                  "close": c, "raw_close": c, "volume": 1e5 * spike})
        return b
    sus = rpi.build("XXXX", "2026-03-02", with_options=False,
                    bars=_bars(-20.0, 0.0, 0.6))
    check("an all-overnight fall on thin volume is suspect",
          sus["event_plausibility"]["verdict"] == "suspect",
          sus["event_plausibility"]["verdict"])
    thin = rpi.build("XXXX", "2026-03-02", with_options=False,
                     bars=_bars(-4.0, -14.0, 1.2))
    check("a thin-volume INTRADAY fall is unknown, not suspect",
          thin["event_plausibility"]["verdict"] == "unknown",
          thin["event_plausibility"]["verdict"])
    loud = rpi.build("XXXX", "2026-03-02", with_options=False,
                     bars=_bars(-15.0, -5.0, 8.0))
    check("a fall on heavy volume fits",
          loud["event_plausibility"]["verdict"] == "fits_cadence",
          loud["event_plausibility"]["verdict"])

    # The four keys researcher_us/scripts/edge_score.py reads off a baseline. If any of
    # them stops being emitted, the shared scorer silently falls back to a US branch
    # that is unreachable here and the whole stage scores on defaults.
    for k in ("history", "anchor_quality", "priced_lean_pct", "event_plausibility"):
        check(f"the reversal baseline supplies `{k}` for the shared scorer", k in loud)
    check("anchor_quality carries both terms",
          set(loud["anchor_quality"]) == {"magnitude", "direction"},
          loud["anchor_quality"])

    # The permutation test was rewritten to shuffle ranks rather than values. It must
    # still return an uncorrelated pair as noise and a correlated one as signal.
    import random as _rnd
    _r = _rnd.Random(4)
    null = [[(_r.random(), _r.random()) for _ in range(12)] for _ in range(40)]
    rho_n, p_n = rm.permutation_p(null, reps=400)
    check("permutation_p calls noise noise", p_n is not None and p_n > 0.05,
          (rho_n, p_n))
    sig = [[(x, x + _r.random() * 0.5) for x in
            [_r.random() for _ in range(12)]] for _ in range(40)]
    rho_s, p_s = rm.permutation_p(sig, reps=400)
    check("permutation_p calls signal signal", p_s is not None and p_s < 0.01,
          (rho_s, p_s))

    # The forward block is what the stage's question rests on, so its contract is
    # checked offline: the phrases it searches for, and the two labels that stop a
    # reader trusting a number more than it deserves.
    import rev_forward as rf                                        # noqa: E402
    probe_keys = {k for k, _, _ in rf.PROBES}
    for k in ("shelf_or_atm", "going_concern", "covenant", "listing_deficiency",
              "restatement"):
        check(f"the forward probe set covers `{k}`", k in probe_keys)
    check("every forward probe says why it matters",
          all(w and len(w) > 20 for _, _, w in rf.PROBES))
    check("the SEC user-agent carries a contact, as the SEC asks",
          "@" in rf.SEC_UA["User-Agent"])
    check("Nasdaq is called with a browser user-agent, which is what it answers",
          "Mozilla" in rf.NDQ_UA["User-Agent"])

    # The stage places no orders, and neither the skill nor the hunter may acquire one.
    rev_skill = open(os.path.join(REPO, ".claude", "skills",
                                  "researcher-reversal-hunt", "SKILL.md"),
                     encoding="utf-8").read()
    rev_agent = open(os.path.join(REPO, ".claude", "agents", "reversal-hunter.md"),
                     encoding="utf-8").read()
    check("stage R's skill places no orders",
          "alpaca_trade.py" not in rev_skill.replace(
              "There is no `alpaca_trade.py` step", ""))
    check("stage R has no execution block",
          "execution" not in cfg["reversal_hunt"]
          and cfg["reversal_hunt"]["place_orders"] is False)
    check("stage R hunts every selected name, so the cap equals the screen's K",
          cfg["reversal_hunt"]["hunters_per_name"] == 1)
    check("stage R uses the same turnover floor as the other stages",
          cfg["reversal_hunt"]["min_dollar_volume_usd"] == 200000)
    check("both hypotheses are pre-registered in config, not in prose",
          cfg["reversal_hunt"]["pre_registered_hypotheses"] == [
              "unfinished_pipeline_continues_finished_cause_does_not",
              "overshoot_pays_only_with_a_mechanism_in_window"])
    check("the window is pinned in config",
          cfg["reversal_hunt"]["window"]
          == "close_of_drop_day_to_close_of_next_session")
    check("the reversal hunter keeps the pre_lessons control",
          '"pre_lessons"' in rev_agent and "lessons_applied" in rev_agent)
    # THE TWO LEGS. v1 asked only about the overshoot, v2 only about what comes next,
    # and v3 asks both inside one short window. The assertions are phrased so that
    # dropping either leg fails, because each earlier version passed the other's test.
    check("the reversal hunter asks BOTH legs",
          "Leg 1 — repricing" in rev_agent and "Leg 2 — new information" in rev_agent
          and "overshoot_pct" in rev_agent and "more_to_come_pct" in rev_agent)
    check("both legs are bounded to the same short window",
          "very short term" in rev_agent
          and "Anything dated after the next close is real" in rev_agent)
    # The rule that makes leg 1 answerable at all. Without it "the market over-reacted"
    # is an opinion and this stage is back to v1.
    check("an overshoot needs a mechanism inside the window",
          "mechanism_in_window" in rev_agent
          and "is an opinion and it is unfalsifiable inside a day" in rev_agent)
    check("every finding declares which leg it belongs to",
          '"leg": "repricing | new_information"' in rev_agent)
    check("the reversal hunter must name a cause with evidence",
          '"cause"' in rev_agent and "seller_is_finished_pct" in rev_agent)
    check("the reversal hunter carries the MEASURED source table",
          "efts.sec.gov" in rev_agent and "clinicaltrials.gov" in rev_agent
          and "do NOT answer from here" in rev_agent)
    check("the reversal hunter is told the earnings date is a cadence prior",
          "cadence prior" in rev_agent and "TRT" in rev_agent)
    check("every finding must carry a date inside the window",
          "A finding with no date is not a finding" in rev_agent)
    # THE CONTAMINATION CHANNEL. Stage E's hunters run before the print, so the outcome
    # does not exist; here the predicted session may already be trading and its price
    # arrives unbidden in search snippets. A hunt that peeked looks like research and
    # scores like hindsight, so the prohibition is checked rather than assumed.
    check("the reversal hunter is forbidden from reading the outcome",
          "The outcome is reachable, and you must not look at it" in rev_agent
          and "worse than no hunt" in rev_agent)
    check("the reversal hunter is told the base rate it argues against",
          "11,235" in rev_agent and "-1.00%" in rev_agent.replace("\u2212", "-"))
    check("researcher_reversal/LESSONS.md carries no rules yet",
          "Deliberately empty" in
          open(os.path.join(REPO, "researcher_reversal", "LESSONS.md"),
               encoding="utf-8").read())

    # STAGE IPO (2026-10-09): US debuts and lock-up expiries, intraday window, the four-
    # model panel on its own judges. Research only; nothing reaches the broker.
    print("\nStage IPO — debuts and lock-ups")
    sys.path.insert(0, os.path.join(REPO, "researcher_ipo", "scripts"))
    import ipo_market  # noqa: E402
    from datetime import date as _d  # noqa: E402
    ic = cfg.get("ipo_hunt") or {}
    check("stage IPO places no orders and has no execution block",
          ic.get("place_orders") is False and "execution" not in ic)
    check("stage IPO keeps one hunter per name and the $200k lock-up floor",
          ic.get("hunters_per_name") == 1 and ic.get("min_turnover_usd") == 200000)
    for name in os.listdir(os.path.join(REPO, "researcher_ipo", "scripts")):
        if name.endswith(".py"):
            src = open(os.path.join(REPO, "researcher_ipo", "scripts", name), encoding="utf-8").read()
            check(f"researcher_ipo/scripts/{name} never touches the broker",
                  "alpaca" not in src.lower())
    check("a SPAC unit is not an IPO for this stage",
          ipo_market.is_spac({"companyName": "Pine Tree Acquisition Corp.",
                              "proposedTickerSymbol": "PAXGU", "proposedSharePrice": "10.00"})
          and ipo_market.is_spac({"companyName": "Some Holdings", "proposedTickerSymbol": "SOMEU",
                                  "proposedSharePrice": "10.00"})
          and not ipo_market.is_spac({"companyName": "Accelevation Holdings Corp.",
                                      "proposedTickerSymbol": "ACCV", "proposedSharePrice": "18.00"}))
    check("the lock-up session is the first one strictly after the last restricted day",
          ipo_market.lockup_event_day(_d(2027, 3, 29)) == _d(2027, 3, 30)
          and ipo_market.lockup_event_day(_d(2026, 8, 7)) == _d(2026, 8, 10))
    check("lock-up terms prefer Nasdaq's date, then its day count, then an assumed 180",
          ipo_market.lockup_terms({"LockupPeriodExpirationDate": "03/29/2027",
                                   "LockupPeriodNumberofDays": "180"}, _d(2026, 9, 30))
          == (_d(2027, 3, 29), 180, "nasdaq_overview_date")
          and ipo_market.lockup_terms({}, _d(2026, 1, 2))[2] == "assumed_180")
    ipo_agent = open(os.path.join(REPO, ".claude", "agents", "unpriced-hunter-ipo.md"), encoding="utf-8").read()
    check("the IPO hunter scores the debut from the first trade, never the offer",
          "first trade" in ipo_agent and "pop" in ipo_agent and "event_confirmed" in ipo_agent)
    check("the IPO hunter keeps the pre_lessons control and reads its own LESSONS",
          "pre_lessons" in ipo_agent and "researcher_ipo/LESSONS.md" in ipo_agent)
    check("the IPO hunter carries the measured phase 0 table, not a placeholder",
          "PHASE0-PLACEHOLDER" not in ipo_agent and "189 debuts" in ipo_agent)
    check("the IPO hunter is forbidden from reading the outcome",
          "do not use it in any number" in ipo_agent)
    for m, mid in (("opus5", "claude-opus-5"), ("opus55", "claude-opus-5-5"),
                   ("sonnet55", "claude-sonnet-5-5"), ("fable51", "claude-fable-5-1")):
        j = open(os.path.join(REPO, ".claude", "agents", f"panel-judge-ipo-{m}.md"), encoding="utf-8").read()
        fm = j.split("---", 2)[1]
        check(f"IPO panel judge {m} is pinned to {mid}, Read and Write only, told the window",
              f"\nmodel: {mid}\n" in fm + "\n" and "\ntools: Read, Write\n" in fm + "\n"
              and "FIRST TRADE" in j)
    check("stage IPO's panel uses the IPO judges and a shorter history window than E-P's",
          market_panel.judges_for("IPO")["opus5"][0] == "panel-judge-ipo-opus5"
          and market_panel.judges_for("CA")["opus5"][0] == "panel-judge-intl-opus5"
          and market_panel.cfg("IPO")["history_window"] < market_panel.cfg("CA")["history_window"])
    ipo_skill = open(os.path.join(REPO, ".claude", "skills", "researcher-ipo-hunt", "SKILL.md"),
                     encoding="utf-8").read()
    check("researcher-ipo-hunt scores, then runs the panel with the IPO judges",
          "market_panel.py score --market IPO" in ipo_skill
          and ipo_skill.index("**4p.") > ipo_skill.index("**4. Score.**")
          and "panel-judge-ipo-opus5" in ipo_skill and "panel-judge-intl-opus5" not in ipo_skill)
    with _tf.TemporaryDirectory() as td:
        rd = os.path.join(td, "2026-08-05", "ipo")
        for sub in ("baselines", "hunts"):
            os.makedirs(os.path.join(rd, sub))
        for t, ev in (("AAA", "debut"), ("BBB", "lockup")):
            json.dump({"ticker": t, "event_type": ev, "session": ev, "event_date": "2026-08-05"},
                      open(os.path.join(rd, "baselines", t + ".json"), "w"))
            json.dump({"ticker": t, "bar": "b", "abs_move_pct": 5.0, "p_up": 60,
                       "findings": [{"finding": "book covered, sized at +1.5 points",
                                     "expected_impact_pct": 1.5, "source": "https://x"}]},
                      open(os.path.join(rd, "hunts", t + ".json"), "w"))
        json.dump({"ranking": [{"ticker": t, "rankable": True} for t in ("AAA", "BBB")]},
                  open(os.path.join(rd, "edge-scores.json"), "w"))
        packs = market_panel.build_packs("IPO", rd)
        txt = json.dumps(packs)
        check("IPO packs: the IPO hunter's definition, no sizes",
              [p["id"] for p in packs] == ["ipo/2026-08-05/AAA", "ipo/2026-08-05/BBB"]
              and packs[0]["hunter_definition"].endswith("unpriced-hunter-ipo.md")
              and "expected_impact_pct" not in txt and '"p_up"' not in txt and "+1.5" not in txt, txt[:300])
    import ipo_priced_in  # noqa: E402
    check("the IPO baseline cuts EDGAR at the event date",
          "cut_at" in open(ipo_priced_in.__file__, encoding="utf-8").read())
    check("researcher_ipo/LESSONS.md carries no rules yet",
          "Deliberately empty" in open(os.path.join(REPO, "researcher_ipo", "LESSONS.md"),
                                       encoding="utf-8").read())

    print("\nStage E V2 (grounded, beside V1)")
    sys.path.insert(0, os.path.join(REPO, "researcher_us", "scripts"))
    import edge_shadow_engine as sh  # noqa: E402
    import edge_grounded_score as gs  # noqa: E402

    # SEC's contact address comes from the environment, never from the repo. A
    # privacy hook that refuses a script holding the account's own address stopped
    # stage E-P v3b before its sweep on 2026-11-16 (sec_contact.py).
    import sec_contact as sc  # noqa: E402
    _saved = os.environ.pop(sc.ENV, None)
    try:
        check("without SEC_USER_AGENT the SEC client name carries no address",
              sc.user_agent() == sc.GENERIC and not sc.has_contact())
        os.environ[sc.ENV] = "smoke-test contact@example.invalid"
        check("SEC_USER_AGENT, when set, is the User-Agent sent",
              sc.user_agent() == "smoke-test contact@example.invalid" and sc.has_contact())
    finally:
        os.environ.pop(sc.ENV, None)
        if _saved is not None:
            os.environ[sc.ENV] = _saved
    _addr = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
    for _rel in ("researcher_us/scripts/priced_in.py",
                 "researcher_us/scripts/session_resolve.py",
                 "researcher_us/scripts/edge_shadow_engine.py",
                 "researcher_us/scripts/sec_contact.py",
                 "archive/backtest/scripts/common.py"):
        check(f"{_rel} holds no contact address",
              not _addr.search(open(os.path.join(REPO, _rel), encoding="utf-8").read()))

    k = sh.kappa_fit([(1.0, 0.5), (2.0, 1.0), (-3.0, -1.5)])
    check("kappa is the through-origin slope", k["kappa"] == 0.5 and k["se"] == 0.0, str(k))
    check("an empty fit is None, not zero", sh.kappa_fit([]) is None)

    def _item(i, line, score, excess, t0="2026-08-10T20:30:00Z", sigma=2.0,
              end="2026-08-11"):
        return {"id": f"ZQ{i}-0000000000-26-{i:06d}", "ticker": f"ZQ{i}", "cik": f"C{i}",
                "t0_utc": t0, "llm_impact_score": score,
                "line_item": line, "sigma_daily_pct": sigma, "status": "measured",
                "moves": {tf: {"excess_pct": excess, "status": "ok", "end_date": end}
                          for tf in sh.TIMEFRAMES}}
    items = ([_item(i, "reported_quarter", 2.0, 2.0) for i in range(30)] +
             [_item(100 + i, "financing", 1.0, 0.2) for i in range(5)] +
             [_item(200, "guidance", 1.0, 50.0, t0="2026-09-20T13:00:00Z")])
    m, n = sh.fit_matrix(items, as_of="2026-09-01T00:00:00+00:00")
    check("fit_matrix drops items at or after as_of", n == 35 and "guidance" not in m, str(n))
    late = [_item(300, "financing", 1.0, 9.0, t0="2026-08-31T20:30:00Z", end="2026-09-01")]
    m2, _ = sh.fit_matrix(items + late, as_of="2026-09-01T12:00:00+00:00")
    check("an observation whose close lands after the seal is not used",
          m2["_pooled"]["session_close"]["n"] == 35 and m2["_pooled"]["5m"]["n"] == 36,
          str((m2["_pooled"]["session_close"]["n"], m2["_pooled"]["5m"]["n"])))
    base_n = len(sh.observations(items, "session_close"))
    dup = dict(items[0], id="ZQ0B-0000000000-26-000000", ticker="ZQ0B")
    check("one accession under two tickers counts once",
          len(sh.observations(items + [dup], "session_close")) == base_n)
    twin = dict(items[1], id="ZQ1-0000000000-26-999999", llm_impact_score=1.0)
    obs = sh.observations(items + [twin], "session_close")
    check("two filings of one issuer sharing a move are one observation, scores summed",
          len(obs) == base_n and any(o[0] == 3.0 for o in obs))
    leak = dict(items[2], id="NAVN-0000000000-26-000001", ticker="NAVN", cik="CN")
    based = dict(items[3], id="ZQ3-0000000000-26-000002", cik="CB",
                 score_basis="the project instructions mention this name")
    check("a name CLAUDE.md quotes, or a score that admits seeing it, is excluded",
          len(sh.observations(items + [leak, based], "session_close")) == base_n)
    check("per-line kappa is excess/sigma per score point",
          m["reported_quarter"]["session_close"]["kappa"] == 0.5)
    kp, src = gs.pick_kappa(m, "financing", "session_close", 30)
    check("a line under min_n takes the POOLED kappa, not the raw score",
          src == "pooled" and kp == m["_pooled"]["session_close"]["kappa"], f"{src} {kp}")
    kp, src = gs.pick_kappa(m, "financing", "session_close", 50)
    check("a pooled kappa under min_n is uncalibrated", kp is None and src == "uncalibrated")

    with tempfile.TemporaryDirectory() as tmp:
        run_dir = os.path.join(tmp, "edge")
        os.makedirs(os.path.join(run_dir, "baselines"))
        base = {"ticker": "AAA", "as_of_utc": "2026-09-01T17:00:00+00:00",
                "event_date": "2026-09-02", "session": "amc",
                "tape": {"realised_vol_20d_annualised_pct": round(2.0 * 252 ** .5, 4)}}
        json.dump(base, open(os.path.join(run_dir, "baselines", "AAA.json"), "w"))
        json.dump({"ticker": "NOV", "as_of_utc": "2026-09-01T17:05:00+00:00",
                   "event_date": "2026-09-02", "session": "bmo", "tape": {}},
                  open(os.path.join(run_dir, "baselines", "NOV.json"), "w"))
        json.dump({"ranking": [
            {"ticker": "AAA", "rank": 1, "rankable": True, "impact_sum": 5.0,
             "diagnostics": {"impact_sum_pre_lessons": 3.0},
             "findings": [{"expected_impact_pct": 4.0, "lands_on": "reported_quarter"},
                          {"expected_impact_pct": 1.0, "lands_on": "positioning"}]},
            {"ticker": "NOV", "rank": 2, "rankable": True, "impact_sum": -1.0,
             "findings": [{"expected_impact_pct": -1.0, "lands_on": "guidance"}]}]},
            open(os.path.join(run_dir, "edge-scores.json"), "w"))
        led = os.path.join(tmp, "ledger.json")
        json.dump({"items": items}, open(led, "w"))
        v1_before = open(os.path.join(run_dir, "edge-scores.json")).read()
        from datetime import datetime as _dt, timezone as _tz
        before = _dt(2026, 9, 1, 18, 0, tzinfo=_tz.utc)
        out = gs.ground_run(run_dir, led, min_n=30, now=before)
        rows = {r["ticker"]: r for r in out["ranking"]}
        pooled_k = sh.fit_matrix(items, "2026-09-01T17:00:00+00:00")[0]["_pooled"]["session_close"]["kappa"]
        want = round(4.0 * 0.5 * 2.0 + 1.0 * pooled_k * 2.0, 3)
        check("grounded = S * kappa * sigma, one scale for every finding",
              out["status"] == "calibrated" and rows["AAA"]["impact_sum_grounded"] == want,
              f"{rows['AAA']['impact_sum_grounded']} vs {want}")
        check("the matrix is rebuilt as of the run's seal, not today",
              out["matrix_as_of"] == "2026-09-01T17:00:00+00:00"
              and out["ledger_observations_used"] == 35)
        check("a name with no sigma is not grounded and says why",
              rows["NOV"]["impact_sum_grounded"] is None
              and "sigma" in rows["NOV"].get("not_grounded_because", ""))
        check("every row carries all three scores: pre-lessons, post-lessons, V2",
              rows["AAA"]["impact_sum_pre_lessons"] == 3.0
              and rows["AAA"]["impact_sum_v1"] == 5.0
              and rows["AAA"]["impact_sum_grounded"] is not None)
        tbl = gs.three_score_table(out)
        check("the three-score table prints one line per name",
              "pre-lessons" in tbl and "post-lessons" in tbl and "AAA" in tbl and "NOV" in tbl)
        check("the vol-only control is V1 times sigma",
              rows["AAA"]["control_vol_only"] == round(5.0 * 2.0, 3))
        check("a forward file says so and names the first print",
              out["forward"] is True and out["first_print_utc"] == "2026-09-02T13:30:00+00:00",
              str(out.get("first_print_utc")))
        try:
            gs.ground_run(run_dir, led, min_n=30, now=_dt(2026, 9, 2, 14, 0, tzinfo=_tz.utc))
            refused = False
        except gs.Retroactive:
            refused = True
        check("V2 refuses to ground a run once its first print has passed", refused)
        check("V2 never rewrites edge-scores.json",
              open(os.path.join(run_dir, "edge-scores.json")).read() == v1_before)
        out = gs.ground_run(run_dir, led, min_n=100, now=before)
        check("an uncalibrated day emits no grounded numbers at all",
              out["status"] == "uncalibrated"
              and all(r["impact_sum_grounded"] is None for r in out["ranking"]))

    # Horizons, on synthetic bars: an amc 8-K on Mon 2026-08-10.
    days = ["2026-08-07", "2026-08-10", "2026-08-11", "2026-08-12", "2026-08-13",
            "2026-08-14"]

    def _daily(closes):
        from datetime import date as _d
        return [{"ts": 0, "date": _d.fromisoformat(d), "open": c * 0.99, "close": c}
                for d, c in zip(days, closes)]
    stock = _daily([100, 100, 110, 121, 121, 121])
    spy = _daily([100, 100, 101, 101, 101, 101])
    mv, err = sh.moves_for("2026-08-10T20:30:00Z", stock, spy, [], [], beta=1.0)
    check("an amc filing's session_close is close(D) -> close(D+1)",
          mv["session_close"]["raw_pct"] == 10.0 and mv["session_close"]["end_date"] == "2026-08-11",
          str(mv.get("session_close")))
    check("next_close is a different end point from session_close",
          mv["next_close"]["end_date"] == "2026-08-12" and mv["next_close"]["raw_pct"] == 21.0)
    check("excess strips beta x SPY", mv["session_close"]["excess_pct"] == 9.0)
    check("1d is its own intraday horizon, not next_close under another name",
          mv["1d"]["status"] == "intraday_window_passed")
    check("a horizon past the data is pending, not zero", mv["1m"]["status"] == "pending")
    mv, _ = sh.moves_for("2026-08-10T12:00:00Z", stock, [], [], [], beta=1.0)
    check("a bmo filing's session_close is close(D-1) -> close(D)",
          mv["session_close"]["end_date"] == "2026-08-10")
    check("no benchmark leaves excess empty and says so",
          mv["session_close"]["excess_pct"] is None
          and mv["session_close"]["status"] == "no_benchmark")

    with tempfile.TemporaryDirectory() as tmp:
        old_dir = sh.SHADOW_DIR
        sh.SHADOW_DIR = __import__("pathlib").Path(tmp)
        os.makedirs(os.path.join(tmp, "inputs"))
        os.makedirs(os.path.join(tmp, "scores"))
        body = json.dumps({"id": "X-1", "text": "8-K"}, indent=1, sort_keys=True)
        open(os.path.join(tmp, "inputs", "X-1.json"), "w").write(body + "\n")
        led = os.path.join(tmp, "ledger.json")
        json.dump({"items": [{"id": "X-1", "ticker": "X", "t0_utc": "2026-08-10T20:30:00Z",
                              "input_sha256": sh.sha(body), "status": "collected"}]},
                  open(led, "w"))
        json.dump({"id": "X-1", "input_sha256": "0" * 64, "expected_impact_pct": 1.0},
                  open(os.path.join(tmp, "scores", "X-1.json"), "w"))
        ok, refused = sh.ingest(led, os.path.join(tmp, "scores"))
        check("a score for a different input is refused", ok == 0 and refused)
        saved = (sh.daily, sh.intraday)
        sh.daily, sh.intraday = (lambda t: stock), (lambda t: [])
        sh.measure(led)
        sh.daily, sh.intraday = saved
        check("measure never touches an unscored item",
              "moves" not in json.load(open(led))["items"][0])
        json.dump({"id": "X-1", "input_sha256": sh.sha(body), "expected_impact_pct": 1.5,
                   "lands_on": "financing"}, open(os.path.join(tmp, "scores", "X-1.json"), "w"))
        ok, refused = sh.ingest(led, os.path.join(tmp, "scores"))
        check("a score for the collected input is ingested",
              ok == 1 and json.load(open(led))["items"][0]["status"] == "scored")
        sh.SHADOW_DIR = old_dir

    trade_src = open(os.path.join(REPO, "researcher_us", "scripts", "alpaca_trade.py"),
                     encoding="utf-8").read()
    check("alpaca_trade.py does not read V2", "grounded" not in trade_src)
    # edge_context.py's labels are context for the reader only (operator, 2026-10-02):
    # nothing that ranks, selects or trades may read them.
    for name in ("alpaca_trade.py", "edge_score.py", "panel_score.py"):
        src = open(os.path.join(REPO, "researcher_us", "scripts", name),
                   encoding="utf-8").read()
        check(f"{name} does not read the context labels", "edge-context" not in src
              and "edge_context" not in src)
    scorer = open(os.path.join(REPO, ".claude", "agents", "shadow-scorer.md"),
                  encoding="utf-8").read()
    check("the shadow scorer has no web tools",
          re.search(r"^tools:\s*Read, Write\s*$", scorer, re.M) is not None)
    ledger0 = json.load(open(os.path.join(REPO, "researcher_us", "analysis",
                                          "shadow-ledger.json")))
    check("every ledger observation carries a score and a collected input hash",
          all(it.get("input_sha256") and (it["status"] == "collected"
              or it.get("llm_impact_score") is not None) for it in ledger0["items"]))

    # STAGE M (2026-10-18): the morning-after exit review. Pure functions only; no
    # network. It must never reach a broker, and a limit on the wrong side of the
    # pre-market price is a market order, so it is refused rather than scored as a limit.
    print("\nStage M — morning exit review")
    sys.path.insert(0, os.path.join(REPO, "researcher_us", "scripts"))
    import morning as MX
    from datetime import date as _date
    mcfg = MX.cfg()
    check("stage M reads E-P names at panel_pct >= 60 and places no orders",
          mcfg.get("min_panel_pct") == 60 and mcfg.get("source_dir") == "edge-panel"
          and mcfg.get("places_orders") is False)
    msrc = open(os.path.join(REPO, "researcher_us", "scripts", "morning.py"),
                encoding="utf-8").read()
    check("morning.py has no broker path", "alpaca" not in msrc.lower())
    check("stage M's source run is the previous TRADING day",
          MX.prev_trading_day(_date(2026, 10, 19)) == _date(2026, 10, 16)
          and MX.prev_trading_day(_date(2026, 11, 27)) == _date(2026, 11, 25))
    check("the control is the scorebord's exit (amc open, bmo 13:00 ET)",
          MX.static_rule("amc", mcfg) == "exit_open"
          and MX.static_rule("bmo", mcfg) == "exit_1300")
    px = {"open": 10.0, "close": 9.0, "high": 10.6, "low": 9.5}
    check("a long's sell limit through the open fills at the open",
          MX.limit_exit(1, 9.8, px) == (10.0, "filled_at_open"))
    check("a long's sell limit traded through intraday fills at the limit",
          MX.limit_exit(1, 10.5, px) == (10.5, "filled_intraday"))
    check("a limit only touched is not a fill; it goes at the close",
          MX.limit_exit(1, 10.6, px) == (9.0, "unfilled_out_at_close"))
    check("a short's cover limit traded through intraday fills at the limit",
          MX.limit_exit(-1, 9.6, px) == (9.6, "filled_intraday"))
    pk = {"side": 1}
    good = {"release": {"found": True, "source_url": "https://x"},
            "expected": {"open_pct_vs_prev_close": 1.0, "open_to_close_pct": 0.5},
            "recommendation": {"action": "exit_limit", "limit_price": 11.0}}
    bad = dict(good, recommendation={"action": "sell"})
    check("an action outside the three is refused", MX.check_review(bad, pk, {"last": 10}) != [])
    check("a review without the three opening forecasts is refused (2026-10-20)",
          any("p_open_lags" in x for x in MX.check_review(good, pk, {"last": 10.5})))
    good = dict(good, expected=dict(good["expected"], px_1000_pct_vs_prev_close=1.2,
                                    p_open_lags=10, p_fade_by_1000=60))
    check("a review without the frozen release read is refused (2026-10-20)",
          any("release_read" in x for x in MX.check_review(good, pk, {"last": 10.5})))
    good = dict(good, release_read={"expected_move_pct": 2.0, "p_up": 65})
    snap_src = msrc[msrc.index("def snapshot"):msrc.index("def static_rule")]
    check("the brief names the tape file and does not carry the tape",
          '"tape_path"' in snap_src and '"pick": p, "tape"' not in snap_src)
    check("a well-formed limit review passes", MX.check_review(good, pk, {"last": 10.5}) == [])
    check("a limit on the wrong side of the pre-market price is refused",
          len(MX.check_review(good, pk, {"last": 11.5})) == 1)
    check("exit_1000 is an action and scored at the 10:00 price",
          "exit_1000" in MX.ACTIONS and MX.check_review(
              dict(good, recommendation={"action": "exit_1000"}), pk, {"last": 10}) == [])
    ol = MX.open_lag_outcome({"prev_close": 15.89, "premarket_ref_at_compile": 15.0,
                              "p_open_lags": 60, "p_fade_by_1000": 40,
                              "open_lag_prior": {"p_open_lags": 40, "p_fade_by_1000": 50}},
                             {"open": 15.6, "px_1000": 14.7})
    check("an open holding under half the pre-market move is a lag; 10:00 beyond it is no fade",
          ol["realised_open_lags"] is True and ol["realised_fade_by_1000"] is False
          and ol["brier_p_open_lags"] == 0.16 and ol["brier_p_open_lags_prior"] == 0.36)
    check("a pre-market gap under 2% is not scored for the open lag",
          MX.open_lag_outcome({"prev_close": 100, "premarket_ref_at_compile": 101},
                              {"open": 100, "px_1000": 100})["realised_open_lags"] is None)
    mag = open(os.path.join(REPO, ".claude", "agents", "morning-reaction-analyst.md"),
               encoding="utf-8").read()
    check("the morning analyst is not shown the open-lag base rate (it is the control)",
          "open_lag_prior" not in mag and '"open_lag_prior"' not in
          msrc[msrc.index("def price_snapshot"):msrc.index("def market_snapshot")])
    check("the morning analyst has web and file tools only",
          re.search(r"^tools:\s*WebSearch, WebFetch, Read, Write\s*$", mag, re.M) is not None)

    print("\nStage EU orders at IBKR (researcher_europe/scripts/ibkr_*.py, no network, no orders)")
    sys.path.insert(0, os.path.join(REPO, "researcher_europe", "scripts"))
    import base64 as _b64, hashlib as _hl, hmac as _hm, secrets as _sec
    from urllib.parse import unquote_plus as _uq
    from datetime import datetime as _dt, timezone as _tz
    import ibkr_client as ic                                     # noqa: E402
    import ibkr_trade as it                                      # noqa: E402
    from cryptography.hazmat.primitives import serialization as _ser, hashes as _h
    from cryptography.hazmat.primitives.asymmetric import rsa as _rsa, dh as _dh, padding as _pad
    def _pk(k):
        return k.private_bytes(_ser.Encoding.PEM, _ser.PrivateFormat.PKCS8, _ser.NoEncryption())
    enc, sig = (_rsa.generate_private_key(public_exponent=65537, key_size=2048) for _ in range(2))
    import warnings as _w
    _w.filterwarnings("ignore", message=".*Diffie-Hellman.*")
    dhp = _dh.generate_parameters(generator=2, key_size=512)
    dh_pem = dhp.parameter_bytes(_ser.Encoding.PEM, _ser.ParameterFormat.PKCS3)
    secret = _sec.token_bytes(32)
    ats = _b64.b64encode(enc.public_key().encrypt(secret, _pad.PKCS1v15())).decode()
    env = {"IBKR_OAUTH_CONSUMER_KEY": "TESTCONSK", "IBKR_OAUTH_ACCESS_TOKEN": "tok123",
           "IBKR_OAUTH_ACCESS_TOKEN_SECRET": ats,
           "IBKR_OAUTH_ENCRYPTION_KEY": _pk(enc).decode().replace("\n", "\\n"),   # escaped newlines
           "IBKR_OAUTH_SIGNATURE_KEY": _b64.b64encode(_pk(sig)).decode(),          # base64 of the PEM
           "IBKR_OAUTH_DH_PARAM": dh_pem.decode()}
    oa = ic.OAuth1a.from_env(env)
    check("the access-token secret decrypts to the prepend", oa.prepend == secret.hex())
    url = ic.OAUTH_BASE + "/oauth/live_session_token"
    hdr, a_rand = oa.lst_request(url)
    hp = dict(re.findall(r'(\w+)="([^"]*)"', hdr["Authorization"]))
    sig_b = _b64.b64decode(_uq(hp.pop("oauth_signature")))
    realm = hp.pop("realm")
    bs = secret.hex() + "POST&" + ic.quote_plus(url) + "&" + ic.quote("&".join(f"{k}={v}" for k, v in sorted(hp.items())))
    try:
        sig.public_key().verify(sig_b, bs.encode(), _pad.PKCS1v15(), _h.SHA256()); rsa_ok = True
    except Exception:
        rsa_ok = False
    check("the live-session-token request is RSA-SHA256 signed over the prepended base string",
          rsa_ok and realm == "limited_poa" and hp["oauth_signature_method"] == "RSA-SHA256")
    pn = dhp.parameter_numbers()
    b_rand = _sec.randbits(256)
    K = pow(int(hp["diffie_hellman_challenge"], 16), b_rand, pn.p)
    kb = K.to_bytes((K.bit_length() + 7) // 8, "big")
    kb = (b"\x00" + kb) if K.bit_length() % 8 == 0 else kb
    srv_lst = _b64.b64encode(_hm.new(kb, secret, _hl.sha1).digest()).decode()
    resp = {"diffie_hellman_response": format(pow(2, b_rand, pn.p), "x"),
            "live_session_token_signature": _hm.new(_b64.b64decode(srv_lst), b"TESTCONSK", _hl.sha1).hexdigest(),
            "live_session_token_expiration": 1}
    check("both sides of the Diffie-Hellman exchange reach the same live session token",
          oa.accept_lst(resp, a_rand) == srv_lst)
    bad = dict(resp, live_session_token_signature="00")
    try:
        ic.OAuth1a.from_env(env).accept_lst(bad, a_rand); refused = False
    except ic.IbkrError:
        refused = True
    check("a token that does not validate is refused", refused)
    check("K with its top bit set gets a leading zero byte",
          ic.to_byte_array(0x80) == b"\x00\x80" and ic.to_byte_array(0x7f) == b"\x7f")
    h2 = oa.sign("GET", ic.OAUTH_BASE + "/portfolio/U1/summary", {"x": "1"})
    p2 = dict(re.findall(r'(\w+)="([^"]*)"', h2["Authorization"]))
    s2 = _uq(p2.pop("oauth_signature")); p2.pop("realm"); p2["x"] = "1"
    bs2 = "GET&" + ic.quote_plus(ic.OAUTH_BASE + "/portfolio/U1/summary") + "&" + ic.quote("&".join(f"{k}={v}" for k, v in sorted(p2.items())))
    check("every later request is HMAC-SHA256 signed with the token, query included",
          s2 == _b64.b64encode(_hm.new(_b64.b64decode(srv_lst), bs2.encode(), _hl.sha256).digest()).decode())
    try:
        ic.OAuth1a.from_env({}); missing = False
    except ic.IbkrError:
        missing = True
    check("no credentials, no client", missing)

    ex = it.eu_config()
    # Asserted "committed switched off, on paper" until the operator turned EU live on
    # 2026-11-12; the guard checks below now force the values they test instead.
    check("execution_eu switch is an explicit bool and the environment paper or live",
          isinstance(ex["enabled"], bool) and ex["environment"] in ("paper", "live"))
    ex = dict(ex, enabled=False, environment="paper")
    check("execution_eu markets include Norway as the string 'no', not YAML false",
          "no" in ex["selection"]["markets"] and False not in ex["selection"]["markets"])
    def _bl(t, sub, spot, ccy="EUR", dv=5e6):
        return {"ticker": t, "submarket": sub, "company": t, "event_date": "2026-11-10", "session": "bmo",
                "tv_symbol": f"X:{t}", "sealed_utc": "2026-11-09T14:40:00+00:00",
                "tape": {"spot": spot, "currency": ccy, "median_turnover_usd_20d": dv}}
    bls = {"A": _bl("A", "de", 50.0), "B": _bl("B", "uk", 2500.0, "GBp"), "C": _bl("C", "se", 100.0, "SEK"),
           "D": _bl("D", "fr", 20.0), "E": _bl("E", "it", 10.0, dv=50e3), "F": _bl("F", "es", 5.0)}
    def _row(t, pct, side, n=4):
        return {"ticker": t, "panel_pct": pct, "side": side, "n_members": n}
    panel = {"members_missing": [], "ranking": [_row("A", 95, 1), _row("B", 90, -1), _row("C", 75, 1),
                                               _row("D", 65, 1), _row("E", 99, 1), _row("F", 85, -1, 3)]}
    taken, rej = it.select(panel, bls, ex)
    rr = {r["ticker"]: r["reason"] for r in rej}
    check("EU entry takes panel_pct >= 70 with four judges, side from the panel",
          [c["ticker"] for c in taken] == ["A", "B", "C"] and taken[1]["side"] == "SELL")
    check("EU entry refuses below 70, a thin name and a three-judge panel",
          "entry floor" in rr["D"] and "turnover" in rr["E"] and "incomplete" in rr["F"])
    check("a London spot quoted in pence is traded in pounds", taken[1]["spot_local"] == 25.0 and taken[1]["currency"] == "GBP")
    fx = {"USD": 1.0, "EUR": 1.10, "GBP": 1.30, "SEK": 0.10}
    sized, dropped, meta = it.size(taken, 100000.0, 0.0, "EUR", fx, ex)
    lim = ex["limits"]
    check("the hard gross limit binds over the percentage budget",
          meta["budget_base"] == float(lim["max_gross_base"]) and
          sum(r["notional_base"] for r in sized) <= lim["max_gross_base"] + 1e-6)
    check("no EU name above max_name_base", all(r["notional_base"] <= lim["max_name_base"] + 1e-6 for r in sized))
    check("weights follow panel_pct - 60 when nothing is capped",
          (lambda s: abs(s["A"]["target_base"] / s["C"]["target_base"] - 35 / 15) < 0.01)
          ({r["ticker"]: r for r in it.size(taken, 6000.0, 0.0, "EUR", fx, ex)[0]}))
    s_held, _, m_held = it.size(taken, 100000.0, 4000.0, "EUR", fx, ex)
    check("anything still held comes off the budget", m_held["budget_base"] == lim["max_gross_base"] - 4000.0)
    over = [dict(sized[0], notional_base=lim["max_name_base"] + 1)] + sized[1:]
    ok_rows, refused_rows = it.within_limits(over, 0.0, ex)
    check("the final check refuses an order above max_name_base whatever the plan said",
          len(refused_rows) == 1 and "max_name_base" in refused_rows[0]["reason"])
    check("the final check counts what is still held against max_gross_base",
          len(it.within_limits(sized, float(lim["max_gross_base"]), ex)[0]) == 0)
    check("entry is allowed 5 minutes before the Xetra close (only a shut market is skipped)",
          it.session_state("de", _dt(2026, 11, 10, 16, 25, tzinfo=_tz.utc)) == "open")
    check("entry is refused after the Xetra close",
          it.session_state("de", _dt(2026, 11, 10, 16, 31, tzinfo=_tz.utc)) != "open")
    check("Xetra is open at 15:20 UTC on a Tuesday", it.session_state("de", _dt(2026, 11, 10, 15, 20, tzinfo=_tz.utc)) == "open")
    check("Oslo still takes entries at 16:20 CET", it.session_state("no", _dt(2026, 11, 10, 15, 20, tzinfo=_tz.utc)) == "open")
    check("Oslo is shut at 16:30 CET", it.session_state("no", _dt(2026, 11, 10, 15, 30, tzinfo=_tz.utc)) != "open")
    check("no entry on Christmas", it.session_state("uk", _dt(2026, 12, 25, 12, 0, tzinfo=_tz.utc)) != "open")
    check("paper is DU, live is U", it.account_prefix_ok("DU123", "paper") and not it.account_prefix_ok("DU123", "live")
          and it.account_prefix_ok("U123", "live") and not it.account_prefix_ok("U123", "paper"))
    _saved = {k: os.environ.pop(k, None) for k in ("IBKR_ENVIRONMENT", "IBKR_ACCOUNT_ID")}
    check("no --submit is a dry run", it.guard(dict(ex, enabled=True), False) == "dry run (no --submit)")
    check("disabled refuses", "enabled is false" in it.guard(ex, True))
    os.environ["IBKR_ENVIRONMENT"] = "live"
    check("config and IBKR_ENVIRONMENT must agree", "must say the same" in it.guard(dict(ex, enabled=True), True))
    os.environ["IBKR_ENVIRONMENT"] = "paper"
    check("no account id refuses", "IBKR_ACCOUNT_ID" in it.guard(dict(ex, enabled=True), True))
    # The log branch of this public repository carried the live account number until
    # 2026-12-24.
    check("an account number is masked in records and prints",
          it.masked("U1234567") == "U***" and it.masked("DU1234567") == "DU***")
    sys.path.insert(0, os.path.join(REPO, "researcher_europe", "executor"))
    import eu_executor as _exe                                    # noqa: E402
    check("the server log scrubs an account number and keeps contract ids",
          _exe.scrub("account U1234567 (live) account='DU7654321' conId=48880615")
          == "account U*** (live) account='DU***' conId=48880615")
    for k, v in _saved.items():
        os.environ.pop(k, None)
        if v is not None:
            os.environ[k] = v
    check("a buy limit rounds up to the tick, a sell limit down",
          it.round_to(10.003, 0.01, True) == 10.01 and it.round_to(10.007, 0.01, False) == 10.0)
    o = it.build_order("DU1", 5, "BUY", 10, 100.0, 1.0, 1.0, ex, 0.05, "eu-x")
    check("an EU entry is a collared DAY limit", o["orderType"] == "LMT" and o["tif"] == "DAY" and o["price"] == 101.0)
    o2 = it.build_order("DU1", 5, "SELL", 10, 25.0, 0.01, 1.0, ex, 0.5, "eu-y")
    check("a London limit goes out in pence when IBKR quotes pence", o2["price"] == 2475.0)
    skill = open(os.path.join(REPO, ".claude/skills/researcher-europe-hunt/SKILL.md"), encoding="utf-8").read()
    check("execution_eu trades through the executor's gateway (auth tws), IBKR's OAuth being institutional-only",
          ex.get("auth") == "tws" and (ex.get("tws") or {}).get("port", {}).get("paper") == 4002)
    check("the EU skill hands the book over at step 6b and places no order from the cloud",
          "ibkr_trade.py handoff --run <RUN>" in skill
          and "flatten --run <RUN> --submit`" in skill            # only as the oauth fallback note
          and "\npython3 researcher_europe/scripts/ibkr_trade.py flatten" not in skill
          and "\npython3 researcher_europe/scripts/ibkr_trade.py open" not in skill
          and skill.index("ibkr_trade.py handoff --run <RUN>") > skill.index("scripts/eu_universe.py --date <EVENT-DATE>"))
    # the cloud's handoff, on a synthetic run
    import tempfile as _tf, types as _types
    from pathlib import Path as _P
    _run = _P(_tf.mkdtemp()) / "research" / "2026" / "11" / "2026-11-10" / "europe"
    (_run / "baselines").mkdir(parents=True)
    for _t, _b in bls.items():
        (_run / "baselines" / f"{_t}.json").write_text(json.dumps(_b))
    (_run / "edge-scores-panel.json").write_text(json.dumps(panel))
    (_run / "universe.json").write_text(json.dumps({"fx": fx}))
    import contextlib as _cl, io as _io
    with _cl.redirect_stdout(_io.StringIO()):
        rc = it.main(["handoff", "--run", str(_run)])
    _h = json.loads((_run / "ibkr-handoff.json").read_text())
    check("handoff writes today's date and the names at or above the rule, no broker call",
          rc == 0 and _h["date_utc"] == _dt.now(_tz.utc).date().isoformat()
          and [n["ticker"] for n in _h["names"]] == ["A", "B", "C"])
    # the executor's choice of runs
    sys.path.insert(0, os.path.join(REPO, "researcher_europe", "executor"))
    import eu_executor as ee                                     # noqa: E402
    _root = _run.parents[4]
    (_root / "research" / "2026" / "11" / "2026-11-09" / "europe").mkdir(parents=True)
    check("the executor sells against the newest run for a session on or before today",
          ee.run_to_flatten(_root, "2026-11-09").parent.name == "2026-11-09"
          and ee.run_to_flatten(_root, "2026-11-10").parent.name == "2026-11-10")
    check("the executor buys only on a handoff written today",
          ee.todays_handoff(_root, _h["date_utc"]) == _run and ee.todays_handoff(_root, "2000-01-01") is None)
    # the TWS backend against a fake ib_async
    _fake = _types.ModuleType("ib_async")
    class _C:
        def __init__(self, **k):
            self.__dict__.update(dict(conId=0, symbol="", exchange="", primaryExchange="", currency="", secType="STK"))
            self.__dict__.update(k)
    class _O:
        def __init__(self, action, qty, *a, **k):
            self.action, self.totalQuantity, self.lmtPrice = action, qty, (a[0] if a else None)
            self.orderId, self.permId = 0, 0
            self.__dict__.update(k)
    _fake.Contract, _fake.LimitOrder, _fake.MarketOrder = _C, _O, _O
    sys.modules["ib_async"] = _fake
    NS = _types.SimpleNamespace
    class _FakeIB:
        def __init__(self):
            self.placed, self.cancelled_all = [], False
            self.details = {101: NS(contract=_C(conId=101, symbol="SAP", primaryExchange="IBIS", exchange="SMART", currency="EUR"),
                                    longName="SAP SE", minTick=0.01)}
        def isConnected(self): return True
        def sleep(self, s): pass
        def managedAccounts(self): return ["DU999"]
        def accountSummary(self, a):
            return [NS(tag="NetLiquidation", value="10000", currency="EUR"),
                    NS(tag="GrossPositionValue", value="2500", currency="EUR")]
        def portfolio(self, a): return [NS(contract=_C(conId=101), marketPrice=200.0)]
        def positions(self, a): return [NS(contract=self.details[101].contract, position=10.0)]
        def reqAllOpenOrders(self): return []
        def trades(self): return [NS(order=NS(orderId=o.orderId, permId=0, action=o.action, account="DU999", orderRef=o.orderRef),
                                     contract=NS(symbol="SAP"),
                                     orderStatus=NS(status="Submitted", filled=0, remaining=o.totalQuantity, avgFillPrice=0.0))
                                  for o in self.placed]
        def reqGlobalCancel(self): self.cancelled_all = True
        def reqContractDetails(self, c):
            return [self.details[101]] if getattr(c, "symbol", "") == "SAP" or getattr(c, "conId", 0) == 101 else []
        def reqMktData(self, c, g, snap, reg): return NS(bid=199.0, ask=201.0, last=float("nan"), close=198.0)
        def placeOrder(self, c, o):
            o.orderId = 7 + len(self.placed); self.placed.append(o)
            return NS(order=o, orderStatus=NS(status="PreSubmitted"), log=[])
    import ibkr_tws as itw                                       # noqa: E402
    _ib = _FakeIB()
    api = itw.TwsApi(environment="paper", account="DU999", ib=_ib)
    check("TWS: paper goes to port 4002, live to 4001",
          api.port == int(os.environ.get("IBKR_TWS_PORT") or 4002) and itw.TwsApi(environment="live", ib=_ib).port == int(os.environ.get("IBKR_TWS_PORT") or 4001))
    eq_ = it.equity_of(api, "DU999")
    check("TWS: equity and gross come back in the REST client's shape", eq_ == (10000.0, "EUR", 2500.0))
    pos = api.positions("DU999")
    check("TWS: positions carry conid, size and price", pos[0]["conid"] == 101 and pos[0]["position"] == 10.0 and pos[0]["mktPrice"] == 200.0)
    c_ = it.resolve_contract(api, {"ticker": "SAP", "submarket": "de", "tv_symbol": "XETR:SAP"}, ex)
    check("TWS: an Xetra name resolves through its primary exchange", c_["conid"] == 101 and c_["currency"] == "EUR")
    check("TWS: the tick comes from the contract's minTick", it.tick_increment(api, 101, True) == 0.01)
    # 2026-11-13: MEGP sell at 101.376p refused by the LSE (Error 110). The ladder is the
    # contract's market rule per price band, not minTick.
    _ib.details[201] = NS(contract=_C(conId=201, symbol="MEGP", primaryExchange="LSE", exchange="SMART", currency="GBP"),
                          longName="ME Group International", minTick=0.001,
                          marketRuleIds="7,77", validExchanges="SMART,LSE")
    _ib.rules = {7: [NS(lowEdge=0.0, increment=0.001)],
                 77: [NS(lowEdge=0.0, increment=0.01), NS(lowEdge=10.0, increment=0.05),
                      NS(lowEdge=50.0, increment=0.2), NS(lowEdge=500.0, increment=0.5)]}
    _ib.reqMarketRule = lambda rid: _ib.rules.get(rid, [])
    _rcd = _ib.reqContractDetails
    _ib.reqContractDetails = lambda c: ([_ib.details[c.conId]] if getattr(c, "conId", 0) in _ib.details and c.conId != 101 else _rcd(c))
    check("TWS: the tick is the primary exchange's market-rule band at the limit price",
          it.tick_increment(api, 201, False, 101.376) == 0.2 and it.tick_increment(api, 201, False, 20.0) == 0.05
          and it.tick_increment(api, 201, False, None) == 0.001)
    _inc = (lambda lim: it.tick_increment(api, 201, False, lim))
    _om = it.build_order("DU999", 201, "SELL", 855, 1.024, 0.01, 1.0, ex, _inc, "eu-megp")
    check("TWS: the MEGP replay sells at 101.2p on the 0.2p band, not 101.376p", abs(_om["price"] - 101.2) < 1e-9)
    _ob = it.build_order("DU999", 201, "BUY", 10, 1.024, 0.01, 1.0, ex, _inc, "eu-megpb")
    check("TWS: a buy rounds up onto the band", abs(_ob["price"] - 103.6) < 1e-9)
    _ib.details[202] = NS(contract=_C(conId=202, symbol="XYZ", primaryExchange="LSE", exchange="SMART", currency="GBP"),
                          longName="x", minTick=0.001, marketRuleIds="7,77", validExchanges="SMART,AQXE")
    check("TWS: with no primary rule picked out, the coarsest venue band is used",
          it.tick_increment(api, 202, False, 101.0) == 0.2)
    class _RefuseOnce:
        def __init__(self): self.prices = []
        def place(self, acct, o):
            self.prices.append(o["price"])
            if len(self.prices) == 1:
                raise ic.IbkrError("Error 110, reqId 15: The price does not conform to the minimum price variation for this contract.")
            return {"order_id": "9", "status": "Submitted", "prompts": []}
    _r1 = _RefuseOnce()
    _rr = it.place_order(_r1, "DU999", {"orderType": "LMT", "side": "SELL", "price": 101.376, "cOID": "eu-r"})
    check("a tick refusal is retried once, outward on a coarse grid",
          _r1.prices == [101.376, 101.0] and _rr["retried_tick"]["first_price"] == 101.376)
    class _RefuseAlways(_RefuseOnce):
        def place(self, acct, o):
            self.prices.append(o["price"])
            raise ic.IbkrError("Error 201: Order rejected - reason: margin")
    _r2 = _RefuseAlways()
    try:
        it.place_order(_r2, "DU999", {"orderType": "LMT", "side": "SELL", "price": 101.376, "cOID": "eu-r"})
        _raised = False
    except ic.IbkrError:
        _raised = True
    check("any other refusal is not retried", _raised and _r2.prices == [101.376])
    q_ = api.snapshot([101])[101]
    check("TWS: a delayed snapshot gives bid and ask, NaN last falls back to the close",
          q_["bid"] == 199.0 and q_["ask"] == 201.0 and q_["last"] == 198.0)
    res = api.place("DU999", it.build_order("DU999", 101, "BUY", 5, 200.0, 1.0, 1.0, ex, 0.01, "eu-test"))
    check("TWS: a collared limit is placed on the account with its client id as orderRef",
          res["order_id"] == "7" and _ib.placed[0].lmtPrice == 202.0 and _ib.placed[0].account == "DU999"
          and _ib.placed[0].orderRef == "eu-test")
    check("TWS: placed orders are visible to the fill check", api.live_orders()[0]["orderId"] == "7")
    api.cancel_all()
    check("TWS: flatten cancels every working order with one global cancel", _ib.cancelled_all)
    sys.modules.pop("ib_async", None)
    settings = open(os.path.join(REPO, ".claude/settings.json"), encoding="utf-8").read()
    if "researcher_europe/scripts/ibkr_trade.py" in settings:
        print("  ok    the IBKR script has its own allow rule")
    else:
        print("  WARN  .claude/settings.json has no allow rule for researcher_europe/scripts/ibkr_trade.py;")
        print("        in auto mode the classifier may refuse the broker calls (stage E lost 10 days to this)")

    print("\nData fetch")
    ok, out = run(["scripts/get_earnings.py", "--probe"])
    if ok:
        print("  ok    at least one earnings source is reachable")
    else:
        print("  WARN  no earnings source reachable from this environment")
        print("        The pipeline will fall back to WebSearch and produce weaker")
        print("        dossiers. Point the Routines at an environment with full")
        print("        network access. See docs/ROUTINES.md.")
        for line in out.splitlines():
            print(f"        {line}")

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s)")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("All plumbing checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
