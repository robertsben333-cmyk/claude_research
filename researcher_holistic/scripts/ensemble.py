#!/usr/bin/env python3
"""Stage H-ENS: every stage H playbook version on the same names, aggregated.

Built 2026-12-22 on the operator's request ("a copy of stage H that runs v1 to v5 and
aggregates them on their strengths and on how far they agree"). Stage H itself is not
touched: this stage reads the FROZEN playbook versions in researcher_holistic/playbook/
versions/, never current.md, never revises anything, and writes its own directory.

Subcommands (paths relative to the repo root):

  pick     --run <RUN>            the day's names from stage E-P's sweep (as stage H), and
                                  one frozen copy of every member playbook into the run
  brief    --run <RUN> --ticker T --member v1..v5
                                  the exact brief for one researcher (blind to its member id)
  collect  --run <RUN>            validate the hunts, aggregate per name, write
                                  ensemble.json and note.md
  resolve  [--offline]            price closed windows into analysis/ensemble/outcomes.json
  evaluate                        per member, per text, the ensemble, agreement buckets,
                                  the v3/v5 reproducibility check; writes the next weights
  status                          weights in force and how far the strength gate is
  selftest                        offline checks on synthetic data (smoke_test.py)

The aggregation rule (ens.v1) is fixed here and in config/pipeline.yaml
`edge_holistic_ensemble`, written before any ensemble name resolved:

1. Members are the five versions; members whose playbook TEXT is identical (hp.v3 and
   hp.v5: v5 was a revert to v3) form one GROUP and vote once, as their mean.
2. Each member's lean (p_up - 50) is read against its own text's history of |lean|
   (stage H's resolved views and this stage's, all from run days before today), as a
   percentile 0-100 with the side apart. hp.v4 leans about 1.5x wider than the others, so
   raw averaging would let it dominate.
3. ens_pct_signed = weighted mean over groups of the signed percentiles; ens_pct its size,
   side its sign. ens_p_up = 50 + weighted mean of the raw leans (for Brier only).
4. Agreement: how many of the members that ran sit on the ensemble's side with a non-zero
   lean (n_side), and whether all non-zero members agree (unanimous).
5. strong = ens_pct >= strong_pct (80) AND n_side >= min_side (4) of at least min_members
   (4) members. Recorded, never traded.
6. Weights ("strengths"): equal until EVERY group has >= min_names resolved names over
   >= min_days run days IN THIS STAGE (same names for all groups). From then on, each
   group's weight is 1 + 0.5 * clamp(-t, -1, 1), t being the paired t of that group's
   Brier minus the mean Brier of the other groups on the same names, over the run days
   before today (walk-forward). So weights move in [0.5, 1.5] and only when a group is
   measurably better or worse. Equal-weight results are recorded beside the weighted ones.
"""
import argparse
import contextlib
import hashlib
import io
import json
import math
import os
import random
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import holistic as H  # noqa: E402

ROOT = H.ROOT
AGG_VERSION = "ens.v1"
LETTERS = "abcdefghij"
Q = {}


def configure(root=None, research=None):
    root = Path(root or ROOT)
    h = root / "researcher_holistic"
    a = h / "analysis" / "ensemble"
    Q.update(root=root, research=Path(research or root / "research"), h=h,
             versions=h / "playbook" / "versions", ana=a, outcomes=a / "outcomes.json",
             eval_json=a / "evaluation.json", eval_md=a / "evaluation.md", weights=a / "weights.json",
             h_outcomes=h / "analysis" / "outcomes.json")


configure()


def cfg():
    try:
        import yaml
        return yaml.safe_load(open(ROOT / "config" / "pipeline.yaml", encoding="utf-8"))["edge_holistic_ensemble"]
    except Exception as e:  # pragma: no cover
        sys.exit(f"cannot read config/pipeline.yaml edge_holistic_ensemble: {e}")


def body_sha(path):
    """sha256 of a playbook WITHOUT its header line: two versions with the same text match."""
    txt = Path(path).read_text(encoding="utf-8")
    m = H.HEADER_RE.search(txt)
    return hashlib.sha256((txt[m.end():] if m else txt).strip().encode()).hexdigest()


def members(c=None):
    """[{member, version, letter, file, group}] in config order; group = first member with the same text."""
    c = c or cfg()
    out, seen = [], {}
    for i, v in enumerate(c["members"]):
        f = Q["versions"] / f"{v}.md"
        if not f.exists():
            sys.exit(f"member playbook {f} is missing")
        b = body_sha(f)
        g = seen.setdefault(b, v)
        out.append({"member": v.replace("hp.", ""), "version": v, "letter": LETTERS[i],
                    "file": str(f), "group": g.replace("hp.", ""), "body_sha256": b})
    return out


def edir(run):
    run = H.absrun(run)
    return run if run.name == "edge-holistic-ensemble" else run / "edge-holistic-ensemble"


def hunt_path(run, ticker, letter):
    return edir(run) / "hunts" / letter / f"{ticker}.json"


def run_dirs():
    import glob
    return sorted(Path(p).parent for p in glob.glob(str(Q["research"] / "*/*/*/edge-holistic-ensemble/pick.json")))


# ---------------------------------------------------------------- pick / brief

def cmd_pick(run, source=None, force=False, max_names=None):
    c = cfg()
    out = edir(run)
    if (out / "pick.json").exists() and not force:
        pk = H.load(out / "pick.json")
        print(f"pick.json exists (resume): {len(pk['names'])} names x {len(pk['members'])} members")
        return pk
    src = H.absrun(source) if source else H.absrun(run) / c.get("names_from", "edge-panel")
    sweep = H.load(src / "sweep.json")
    if not sweep:
        print(f"NO SWEEP at {src}/sweep.json: stage E-P's sweep is not on this checkout yet.")
        sys.exit(3)
    if isinstance(sweep, list):  # stage E-P writes the sweep as a bare list of rows
        sweep = {"names": sweep}
    ms = members(c)
    for m in ms:
        want = (c.get("member_sha256") or {}).get(m["version"])
        if want and H.sha(m["file"]) != want:
            sys.exit(f"{m['version']} has changed on disk (sha256 mismatch): refuse to run")
    uni = H.load(src / "universe.json", {}) or {}
    company = {r.get("ticker"): r.get("company") for r in uni.get("names", [])}
    rows = []
    for n in sweep.get("names", []):
        t = n.get("ticker")
        if not n.get("event_confirmed") or not t:
            continue
        b = H.load(src / "baselines" / f"{t}.json")
        if not b:
            continue
        rows.append({"ticker": t, "company": company.get(t),
                     "event_date": n.get("actual_event_date") or b.get("event_date") or sweep.get("event_date"),
                     "session": b.get("session") or sweep.get("session"),
                     "hunt_priority": n.get("hunt_priority") or 0,
                     "baseline": str((src / "baselines" / f"{t}.json").relative_to(Q["root"])),
                     "sweep": str((src / "sweep.json").relative_to(Q["root"]))})
    rows.sort(key=lambda r: (-(r["hunt_priority"] or 0), r["ticker"]))
    cap = int(max_names or c["max_names"])
    shed = [r["ticker"] for r in rows[cap:]]
    rows = rows[:cap]
    rd = H.absrun(run).parent.name if H.absrun(run).name == "edge-holistic-ensemble" else H.absrun(run).name
    out.mkdir(parents=True, exist_ok=True)
    for m in ms:
        shutil.copyfile(m["file"], out / f"playbook-{m['letter']}.md")
        (out / "hunts" / m["letter"]).mkdir(parents=True, exist_ok=True)
        for r in rows:
            (out / "work" / m["letter"] / r["ticker"]).mkdir(parents=True, exist_ok=True)
    w = current_weights()
    pk = {"run_date": rd, "generated_utc": H.now_utc().isoformat(timespec="seconds"),
          "source": str(src.relative_to(Q["root"])), "aggregation": AGG_VERSION,
          "members": [{k: m[k] for k in ("member", "version", "letter", "group", "body_sha256")} for m in ms],
          "weights": w, "cap": cap, "shed": shed,
          "research_deadline_utc": H.et_deadline_utc(rd, c["research_deadline_et"]).isoformat(),
          "names": rows}
    H.dump(out / "pick.json", pk)
    groups = sorted({m["group"] for m in ms})
    print(f"{len(rows)} names (cap {cap}, shed {len(shed)}) x {len(ms)} members = {len(rows) * len(ms)} researchers; "
          f"groups {groups}; weights {w['mode']}")
    for r in rows:
        print(f"  {r['ticker']:6} {r['session']} {r['event_date']}  prio {r['hunt_priority']}")
    return pk


def member_by(pk, member):
    m = next((x for x in pk["members"] if x["member"] == member.replace("hp.", "")), None)
    if m is None:
        sys.exit(f"unknown member {member}; members: {[x['member'] for x in pk['members']]}")
    return m


def cmd_brief(run, ticker, member):
    pk = H.load(edir(run) / "pick.json")
    r = next((x for x in pk["names"] if x["ticker"] == ticker), None)
    if r is None:
        sys.exit(f"{ticker} is not in pick.json")
    m = member_by(pk, member)
    pb = edir(run) / f"playbook-{m['letter']}.md"
    dl = datetime.fromisoformat(pk["research_deadline_utc"])
    txt = (f"Ticker {ticker} ({r.get('company') or 'company: see the baseline'}), reports "
           f"{r['event_date']} {r['session']}. Run day {pk['run_date']}.\n"
           f"Your playbook: {pb} (read it in full first).\n"
           f"Sealed baseline: {Q['root'] / r['baseline']}. Your sweep row: the '{ticker}' row of "
           f"{Q['root'] / r['sweep']} (read that row only).\n"
           f"Write your JSON to {hunt_path(run, ticker, m['letter'])}.\n"
           f"Your work directory: {edir(run) / 'work' / m['letter'] / ticker}/. Write drafts and downloads "
           "only there; never use /tmp or a shared folder. Apart from the baseline and the sweep row named "
           "above, never read another ticker's files, another researcher's files or any other stage's files "
           "in this repository.\n"
           f"Your research stops at {dl.strftime('%H:%M')} UTC today (run `date -u`); emit what you have by then.")
    print(txt)
    return txt


# ---------------------------------------------------------------- aggregation

def lean_reference(before_date):
    """{group: [|lean|, ...]} from stage H's and this stage's views on run days before before_date."""
    c = cfg()
    ms = members(c)
    v2g = {m["version"]: m["group"] for m in ms}
    ref = {m["group"]: [] for m in ms}
    for r in (H.load(Q["h_outcomes"], {"rows": {}}) or {"rows": {}})["rows"].values():
        v = r.get("playbook_version", "").replace("control:", "")
        if v in v2g and r.get("run_date", "") < before_date and r.get("p_up") is not None:
            ref[v2g[v]].append(abs(r["p_up"] - 50))
    for r in (H.load(Q["outcomes"], {"rows": {}}) or {"rows": {}})["rows"].values():
        if r.get("run_date", "") < before_date:
            for mem, p in (r.get("members") or {}).items():
                g = v2g.get("hp." + mem)
                if g and p is not None:
                    ref[g].append(abs(p - 50))
    return ref


def pct_of(x, ref):
    if x == 0 or not ref:
        return 0.0
    return 100.0 * sum(1 for v in ref if v < x) / len(ref)


def aggregate(views, ms, ref, weights, c=None):
    """views {member: p_up}; returns the ensemble row (see module docstring)."""
    c = c or cfg()
    rule = c["aggregate"]
    g_of = {m["member"]: m["group"] for m in ms}
    present = {k: v for k, v in views.items() if v is not None}
    per = {}
    for mem, p in present.items():
        lean = p - 50
        pc = pct_of(abs(lean), ref.get(g_of[mem], []))
        per[mem] = {"p_up": p, "lean": lean, "pct": round(pc, 1),
                    "pct_signed": round(pc * (1 if lean > 0 else -1 if lean < 0 else 0), 1)}
    groups = {}
    for mem, d in per.items():
        groups.setdefault(g_of[mem], []).append(d)
    gs = {g: {"pct_signed": sum(d["pct_signed"] for d in ds) / len(ds),
              "lean": sum(d["lean"] for d in ds) / len(ds), "n": len(ds)} for g, ds in groups.items()}

    def combine(wt):
        tw = sum(wt.get(g, 1.0) for g in gs)
        if not tw:
            return None, None
        s = sum(wt.get(g, 1.0) * x["pct_signed"] for g, x in gs.items()) / tw
        ln = sum(wt.get(g, 1.0) * x["lean"] for g, x in gs.items()) / tw
        return s, ln

    s_eq, l_eq = combine({})
    s_w, l_w = combine(weights.get("by_group") or {})
    out = {"members": {m: per[m]["p_up"] for m in per}, "member_pct_signed": {m: per[m]["pct_signed"] for m in per},
           "groups": {g: {k: round(v, 2) if isinstance(v, float) else v for k, v in x.items()} for g, x in gs.items()},
           "n_members": len(per), "n_groups": len(gs)}
    if s_w is None:
        return dict(out, ens_pct_signed=None, ens_pct=None, side=None, strong=False)
    side = 1 if s_w > 0 else -1 if s_w < 0 else 0
    n_up = sum(1 for d in per.values() if d["lean"] > 0)
    n_dn = sum(1 for d in per.values() if d["lean"] < 0)
    n_side = n_up if side > 0 else n_dn if side < 0 else 0
    nz = n_up + n_dn
    strong = bool(abs(s_w) >= rule["strong_pct"] and n_side >= rule["min_side"]
                  and len(per) >= rule["min_members"])
    out.update(ens_pct_signed=round(s_w, 1), ens_pct=round(abs(s_w), 1), side=side,
               ens_p_up=round(50 + l_w, 2), ens_pct_signed_equal=round(s_eq, 1),
               ens_p_up_equal=round(50 + l_eq, 2), n_up=n_up, n_down=n_dn, n_flat=len(per) - nz,
               n_side=n_side, unanimous=bool(nz >= 2 and (n_up == 0 or n_dn == 0) and nz == len(per)),
               lean_sd=round(math.sqrt(sum((d["lean"] - sum(x["lean"] for x in per.values()) / len(per)) ** 2
                                           for d in per.values()) / len(per)), 2),
               strong=strong)
    return out


# ---------------------------------------------------------------- collect

def cmd_collect(run):
    c = cfg()
    out = edir(run)
    pk = H.load(out / "pick.json")
    ms = pk["members"]
    late_at = H.et_deadline_utc(pk["run_date"], "16:00")
    ref = lean_reference(pk["run_date"])
    rows, hunts = [], []
    for r in pk["names"]:
        views, recs = {}, {}
        for m in ms:
            hp = hunt_path(run, r["ticker"], m["letter"])
            h = H.load(hp)
            st, probs, rec = H.check_hunt(h)
            if st == "ok":
                mt = datetime.fromtimestamp(hp.stat().st_mtime, timezone.utc)
                if mt > late_at:
                    st, probs = "late", probs + [f"written {mt.isoformat(timespec='minutes')}, after the 16:00 ET close"]
            hunts.append({"ticker": r["ticker"], "member": m["member"], "status": st, "problems": probs,
                          "p_up": float(h["p_up"]) if st == "ok" else None,
                          "action": rec["action"] if st == "ok" else None,
                          "hunt": str(hp.relative_to(Q["root"]))})
            if st == "ok":
                views[m["member"]] = float(h["p_up"])
                recs[m["member"]] = rec["action"]
        agg = aggregate(views, ms, ref, pk["weights"], c)
        rows.append(dict({"ticker": r["ticker"], "session": r["session"], "event_date": r["event_date"],
                          "member_actions": recs}, **agg))
    rows.sort(key=lambda x: -(x.get("ens_pct") or -1))
    doc = {"run_date": pk["run_date"], "generated_utc": H.now_utc().isoformat(timespec="seconds"),
           "aggregation": AGG_VERSION, "weights": pk["weights"], "members": ms,
           "window": "entry run-day close; amc out at next open, bmo out 13:00 ET report day",
           "strong": [x["ticker"] for x in rows if x.get("strong")], "names": rows, "hunts": hunts}
    H.dump(out / "ensemble.json", doc)
    mem = [m["member"] for m in ms]
    L = [f"# Stage H-ENS, {pk['run_date']}: every stage H playbook on the same names", "",
         "Experiment, no orders. Five Opus 5.5 holistic researchers per name, one per frozen playbook "
         f"({', '.join(m['version'] for m in ms)}); hp.v3 and hp.v5 have the same text and vote as one group. "
         "Each lean is read as a percentile of its own text's history; the ensemble is their weighted mean "
         f"(weights: {pk['weights']['mode']}). Strong = ensemble percentile >= {c['aggregate']['strong_pct']} "
         f"with >= {c['aggregate']['min_side']} members on its side. One day is an anecdote.", "",
         "Window: entry at today's close; amc out at the next open, bmo out at 13:00 ET on the report day.", "",
         "| ticker | session | ens pct | side | agree | " + " | ".join(mem) + " | strong |",
         "| --- | --- | --- | --- | --- | " + " | ".join("---" for _ in mem) + " | --- |"]
    for x in rows:
        sd = {1: "up", -1: "down", 0: "flat", None: "-"}[x.get("side")]
        L.append(f"| {x['ticker']} | {x['session']} | {x.get('ens_pct', '-')} | {sd} | "
                 f"{x.get('n_side', 0)}/{x['n_members']} | "
                 + " | ".join(f"{x['members'].get(m, '-'):.0f}" if m in x["members"] else "-" for m in mem)
                 + f" | {'**yes**' if x.get('strong') else ''} |")
    bad = [h for h in hunts if h["status"] != "ok" or h["problems"]]
    if bad:
        L += ["", "## Problems", ""] + [f"- {h['ticker']} ({h['member']}): {h['status']}; {'; '.join(h['problems'])}" for h in bad]
    L += ["", "This is a forecasting exercise over public information, not investment advice.", ""]
    (out / "note.md").write_text("\n".join(L), encoding="utf-8")
    ok = sum(1 for h in hunts if h["status"] == "ok")
    print(f"{ok} of {len(hunts)} hunts ok; strong: {doc['strong'] or 'none'}")
    for x in rows:
        print(f"  {x['ticker']:6} ens {x.get('ens_pct')} side {x.get('side')} agree {x.get('n_side')}/{x['n_members']} "
              f"members {x['members']}{'  STRONG' if x.get('strong') else ''}")
    return doc


# ---------------------------------------------------------------- resolve / evaluate

def cmd_resolve(offline=False, prices=None, today=None):
    oc = H.load(Q["outcomes"], {"rows": {}}) or {"rows": {}}
    if offline and prices is None:
        print("offline: nothing priced")
        return oc
    prices = prices or H.Prices()
    today = today or datetime.now(H.ET).date().isoformat()
    added = pending = 0
    for d in run_dirs():
        doc = H.load(d / "ensemble.json")
        if not doc:
            continue
        rd = doc["run_date"]
        for x in doc["names"]:
            key = f"{rd}/{x['ticker']}"
            if key in oc["rows"] or not x.get("members"):
                continue
            entry, ex, ed, xd, st = H.price_window(prices, x["ticker"], rd, x["event_date"], x["session"], today)
            if st != "closed":
                pending += 1
                continue
            mv = (ex / entry - 1) * 100
            oc["rows"][key] = {k: x.get(k) for k in (
                "ticker", "session", "event_date", "members", "member_pct_signed", "member_actions",
                "ens_pct_signed", "ens_pct", "side", "ens_p_up", "ens_pct_signed_equal", "ens_p_up_equal",
                "n_side", "n_members", "unanimous", "lean_sd", "strong")}
            oc["rows"][key].update(run_date=rd, aggregation=doc.get("aggregation"),
                                   weights_mode=(doc.get("weights") or {}).get("mode"),
                                   entry=round(entry, 4), exit=round(ex, 4), entry_day=ed, exit_day=xd,
                                   move_pct=round(mv, 3), resolved_utc=H.now_utc().isoformat(timespec="seconds"),
                                   h_stage=h_stage_view(rd, x["ticker"]))
            added += 1
    oc["updated_utc"] = H.now_utc().isoformat(timespec="seconds")
    H.dump(Q["outcomes"], oc)
    print(f"resolved {added} new name(s), {pending} still pending, {len(oc['rows'])} in outcomes")
    return oc


def h_stage_view(rd, ticker):
    """Stage H's own two arms on the same name, for the cross-stage reproducibility check."""
    run = Q["research"] / rd[:4] / rd[5:7] / rd / "edge-holistic" / "recommendations.json"
    rec = H.load(run)
    if not rec:
        return None
    out = {}
    for x in rec.get("names", []):
        if x.get("ticker") == ticker and x.get("status") == "ok":
            out[x["arm"]] = {"p_up": x.get("p_up"), "version": x.get("playbook_version")}
    return out or None


def _row(p_up, mv, **kw):
    return dict(p_up=p_up, move_pct=mv, **kw)


def cmd_evaluate(write=True, quiet=False, before=None):
    c = cfg()
    ms = members(c)
    oc = H.load(Q["outcomes"], {"rows": {}}) or {"rows": {}}
    rows = [r for r in oc["rows"].values() if before is None or r["run_date"] < before]
    cut = 65
    by_member = {}
    for m in ms:
        rs = [_row(r["members"][m["member"]], r["move_pct"], run_date=r["run_date"], rec_return_pct=None)
              for r in rows if m["member"] in (r.get("members") or {})]
        by_member[m["member"]] = H.score(rs, cut)
    groups = sorted({m["group"] for m in ms})
    gmem = {g: [m["member"] for m in ms if m["group"] == g] for g in groups}

    def gp(r, g):
        vs = [r["members"][x] for x in gmem[g] if x in (r.get("members") or {})]
        return sum(vs) / len(vs) if vs else None

    by_group = {g: H.score([_row(gp(r, g), r["move_pct"], run_date=r["run_date"], rec_return_pct=None)
                            for r in rows if gp(r, g) is not None], cut) for g in groups}
    # paired: each group's Brier minus the mean Brier of the other groups, same names
    paired = {}
    full = [r for r in rows if all(gp(r, g) is not None for g in groups)]
    for g in groups:
        diffs = []
        for r in full:
            b = {h: H.brier({"p_up": gp(r, h), "move_pct": r["move_pct"]}) for h in groups}
            others = [b[h] for h in groups if h != g]
            diffs.append(b[g] - sum(others) / len(others))
        paired[g] = H.mean_t(diffs)
    ens_w = H.score([_row(r["ens_p_up"], r["move_pct"], run_date=r["run_date"], rec_return_pct=None)
                     for r in rows if r.get("ens_p_up") is not None], cut)
    ens_eq = H.score([_row(r["ens_p_up_equal"], r["move_pct"], run_date=r["run_date"], rec_return_pct=None)
                      for r in rows if r.get("ens_p_up_equal") is not None], cut)

    def side_ret(rs):
        v = [r["side"] * r["move_pct"] for r in rs if r.get("side")]
        return dict(H.mean_t(v), hits=sum(1 for x in v if x > 0))

    strong = side_ret([r for r in rows if r.get("strong")])
    by_agree = {str(k): side_ret([r for r in rows if r.get("n_side") == k]) for k in range(1, 6)}
    by_pct = {f">={k}": side_ret([r for r in rows if (r.get("ens_pct") or 0) >= k]) for k in (50, 60, 70, 80, 90)}
    unan = side_ret([r for r in rows if r.get("unanimous")])
    # reproducibility: members with the same text
    repro = {}
    for g, mems in gmem.items():
        if len(mems) < 2:
            continue
        a, b = mems[0], mems[1]
        pr = [(r["members"][a], r["members"][b]) for r in rows if a in r["members"] and b in r["members"]]
        nz = [(x, y) for x, y in pr if x != 50 and y != 50]
        repro[f"{a}={b}"] = {"pairs": len(pr), "sign_agree": sum(1 for x, y in nz if (x > 50) == (y > 50)),
                             "nonzero_pairs": len(nz),
                             "mean_abs_diff": round(sum(abs(x - y) for x, y in pr) / len(pr), 2) if pr else None,
                             "meaning": "two runs of the SAME text on the same name: the noise floor for 'agreement'"}
    by_session = {s: {g: H.score([_row(gp(r, g), r["move_pct"], run_date=r["run_date"], rec_return_pct=None)
                                  for r in rows if r["session"] == s and gp(r, g) is not None], cut)
                      for g in groups} for s in ("amc", "bmo")}
    ev = {"generated_utc": H.now_utc().isoformat(timespec="seconds"), "aggregation": AGG_VERSION,
          "resolved_names": len(rows), "run_days": len({r["run_date"] for r in rows}),
          "by_member": by_member, "by_group": by_group, "paired_group_vs_others": paired,
          "ensemble_weighted": ens_w, "ensemble_equal": ens_eq, "strong": strong, "unanimous": unan,
          "by_n_side": by_agree, "by_ens_pct": by_pct, "reproducibility": repro, "by_session_group": by_session,
          "weights_next": weights_from(paired, by_group, c),
          "small_sample_warning": "Below about 30 names per group these numbers are noise; strong calls need about 20 before a hit rate says anything."}
    if write:
        H.dump(Q["eval_json"], ev)
        Q["eval_md"].write_text(eval_md(ev), encoding="utf-8")
        H.dump(Q["weights"], dict(ev["weights_next"], computed_utc=ev["generated_utc"],
                                  from_resolved_names=len(rows)))
    if not quiet:
        print(eval_md(ev))
    return ev


def weights_from(paired, by_group, c):
    g = c["weights"]
    ready = all((by_group[k].get("names", 0) >= g["min_names"] and by_group[k].get("run_days", 0) >= g["min_days"])
                for k in by_group) and bool(by_group)
    if not ready:
        return {"mode": "equal", "by_group": {k: 1.0 for k in by_group},
                "gate": f"each group needs >= {g['min_names']} resolved names over >= {g['min_days']} run days in this stage",
                "progress": {k: [by_group[k].get("names", 0), by_group[k].get("run_days", 0)] for k in by_group}}
    w = {}
    for k, d in paired.items():
        t = d.get("t") or 0.0
        w[k] = round(1 + g["step"] * max(-1.0, min(1.0, -t)), 3)
    return {"mode": "strength", "by_group": w,
            "rule": "1 + step * clamp(-t, -1, 1), t = paired t of the group's Brier minus the others' mean"}


def current_weights():
    w = H.load(Q["weights"])
    if not w:
        ms = members()
        return {"mode": "equal", "by_group": {g: 1.0 for g in sorted({m["group"] for m in ms})}}
    return {k: w[k] for k in ("mode", "by_group") if k in w}


def _f(s):
    return H._fmt(s)


def eval_md(ev):
    L = ["# Stage H-ENS evaluation", "", f"Generated {ev['generated_utc']}; aggregation {ev['aggregation']}; "
         f"{ev['resolved_names']} resolved names over {ev['run_days']} run days.", "", ev["small_sample_warning"], "",
         "## Ensemble", "", f"- weighted: {_f(ev['ensemble_weighted'])}", f"- equal: {_f(ev['ensemble_equal'])}",
         f"- strong calls: {ev['strong'].get('n', 0)}, {ev['strong'].get('hits', 0)} right, mean {ev['strong'].get('mean')}% "
         f"(t {ev['strong'].get('t')}, p {ev['strong'].get('p')})",
         f"- unanimous: {ev['unanimous'].get('n', 0)}, {ev['unanimous'].get('hits', 0)} right, mean {ev['unanimous'].get('mean')}%", "",
         "## By agreement (members on the ensemble's side)", ""]
    for k, v in ev["by_n_side"].items():
        if v.get("n"):
            L.append(f"- {k} of 5: {v['n']} names, {v['hits']} right, mean {v.get('mean')}% (t {v.get('t')})")
    L += ["", "## By ensemble percentile", ""]
    for k, v in ev["by_ens_pct"].items():
        if v.get("n"):
            L.append(f"- {k}: {v['n']} names, {v['hits']} right, mean {v.get('mean')}% (t {v.get('t')})")
    L += ["", "## Per member", ""] + [f"- **{k}**: {_f(v)}" for k, v in ev["by_member"].items()]
    L += ["", "## Per text group, and against the other groups on the same names", ""]
    for k, v in ev["by_group"].items():
        p = ev["paired_group_vs_others"][k]
        L.append(f"- **{k}**: {_f(v)}; Brier minus the others' mean {p.get('mean')} (t {p.get('t')}, n {p.get('n', 0)})")
    L += ["", "## Reproducibility (same text twice)", ""]
    for k, v in ev["reproducibility"].items():
        L.append(f"- {k}: {v['pairs']} pairs, sign agrees {v['sign_agree']}/{v['nonzero_pairs']}, mean |diff| {v['mean_abs_diff']}")
    w = ev["weights_next"]
    L += ["", "## Weights for the next run", "", f"mode **{w['mode']}**: {w['by_group']}. {w.get('gate') or w.get('rule')}", ""]
    return "\n".join(L)


def cmd_status():
    w = current_weights()
    ev = cmd_evaluate(write=False, quiet=True)
    print(f"aggregation {AGG_VERSION}; members {[m['version'] for m in members()]}; weights in force {w}")
    print(f"next weights: {ev['weights_next']}")


# ---------------------------------------------------------------- selftest

def selftest():
    res = []
    saved, hsaved = dict(Q), dict(H.P)
    tmp = Path(tempfile.mkdtemp(prefix="stageHE-"))
    sink = io.StringIO()
    ctx = contextlib.redirect_stdout(sink)
    ctx.__enter__()
    try:
        (tmp / "researcher_holistic" / "playbook" / "versions").mkdir(parents=True)
        (tmp / "researcher_holistic" / "analysis").mkdir(parents=True)
        for v in cfg()["members"]:
            shutil.copyfile(saved["versions"] / f"{v}.md", tmp / "researcher_holistic" / "playbook" / "versions" / f"{v}.md")
        configure(tmp)
        H.configure(tmp)
        ms = members()
        res.append(("hp.v3 and hp.v5 share one text group, the other versions each their own",
                    len({m["group"] for m in ms}) == 4
                    and next(m for m in ms if m["member"] == "v5")["group"] == "v3", [m["group"] for m in ms]))
        ref = {"v1": [2, 4, 6, 8, 10], "v2": [2, 4, 6, 8, 10], "v3": [2, 4, 6, 8, 10], "v4": [4, 8, 12, 16, 20]}
        a = aggregate({"v1": 58, "v2": 58, "v3": 58, "v4": 58, "v5": 58}, ms, ref, {"by_group": {}})
        res.append(("the same raw lean reads larger on a narrow text than on hp.v4's wide one",
                    a["member_pct_signed"]["v1"] > a["member_pct_signed"]["v4"] and a["n_side"] == 5 and a["unanimous"],
                    a["member_pct_signed"]))
        b = aggregate({"v1": 40, "v2": 62, "v3": 60, "v4": 55, "v5": 61}, ms, ref, {"by_group": {}})
        res.append(("v3 and v5 vote once: four groups, side up, 4 of 5 members agree",
                    b["n_groups"] == 4 and b["side"] == 1 and b["n_side"] == 4 and not b["unanimous"], b))
        st = aggregate({"v1": 70, "v2": 70, "v3": 70, "v4": 75, "v5": 70}, ms, ref, {"by_group": {}})
        res.append(("a unanimous lean past every reference is strong", st["strong"] and st["ens_pct"] == 100.0, st["ens_pct"]))
        three = aggregate({"v1": 70, "v2": 70, "v3": 70}, ms, ref, {"by_group": {}})
        res.append(("three members are too few for a strong call", not three["strong"], three["n_members"]))
        # end to end on a synthetic run
        days = ["2026-08-03", "2026-08-04", "2026-08-05"]
        tick = ["AAA", "BBB"]
        rnd = random.Random(3)
        fixture = {}
        for t in tick:
            fixture[t] = {"daily": {d: [50 + i, 51 + i] for i, d in enumerate(days)},
                          "m5": {d: {str(13 * 60 - 5): 52 + i} for i, d in enumerate(days)}}
        d = days[0]
        run = tmp / "research" / d[:4] / d[5:7] / d
        ep = run / "edge-panel"
        (ep / "baselines").mkdir(parents=True)
        for i, t in enumerate(tick):
            H.dump(ep / "baselines" / f"{t}.json", {"ticker": t, "event_date": d if i == 0 else days[1],
                                                     "session": "amc" if i == 0 else "bmo"})
        H.dump(ep / "sweep.json", {"names": [{"ticker": t, "event_confirmed": True, "hunt_priority": 9 - i}
                                             for i, t in enumerate(tick)]})
        pk = cmd_pick(run)
        res.append(("pick freezes one playbook per member and keeps the sweep order",
                    len(pk["members"]) == 5 and [r["ticker"] for r in pk["names"]] == tick
                    and all((edir(run) / f"playbook-{m['letter']}.md").exists() for m in pk["members"]), ""))
        br = cmd_brief(run, "AAA", "v4")
        res.append(("a brief names the member's frozen copy, never its version", "playbook-d.md" in br and "hp.v4" not in br, ""))
        for r in pk["names"]:
            for m in pk["members"]:
                hp = hunt_path(run, r["ticker"], m["letter"])
                H.dump(hp, {"ticker": r["ticker"], "p_up": rnd.choice([40, 45, 55, 60]), "search_complete": True,
                            "recommendation": {"action": "none"}})
                ts = H.et_deadline_utc(d, "15:30").timestamp()
                os.utime(hp, (ts, ts))
        doc = cmd_collect(run)
        res.append(("collect aggregates every name from five ok hunts",
                    all(x["n_members"] == 5 for x in doc["names"]) and len(doc["hunts"]) == 10, ""))
        oc = cmd_resolve(prices=H.Prices(fixture), today="2026-08-10")
        r0 = oc["rows"].get(f"{d}/AAA")
        res.append(("resolve prices on stage H's window (amc: close to next open)",
                    bool(r0 and abs(r0["move_pct"] - ((51 / 51) - 1) * 100) < 1e-6), (r0 or {}).get("move_pct")))
        ev = cmd_evaluate(quiet=True)
        res.append(("evaluate runs, weights stay equal below the gate",
                    ev["weights_next"]["mode"] == "equal" and "v3=v5" in ev["reproducibility"], ev["weights_next"]))
        c = cfg()
        fake = {g: {"names": 99, "run_days": 99} for g in ("v1", "v2", "v3", "v4")}
        w = weights_from({"v1": {"t": -3}, "v2": {"t": 0.4}, "v3": {"t": 2}, "v4": {"t": None}}, fake, c)
        res.append(("strength weights move in [0.5, 1.5] and only with t",
                    w["mode"] == "strength" and w["by_group"] == {"v1": 1.5, "v2": 0.8, "v3": 0.5, "v4": 1.0}, w))
    except Exception:
        import traceback
        res.append(("selftest ran without an exception", False, traceback.format_exc()[-800:]))
    finally:
        ctx.__exit__(None, None, None)
        Q.clear()
        Q.update(saved)
        H.P.clear()
        H.P.update(hsaved)
        shutil.rmtree(tmp, ignore_errors=True)
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("pick")
    s.add_argument("--run", required=True)
    s.add_argument("--source")
    s.add_argument("--force", action="store_true")
    s.add_argument("--max-names", type=int)
    s = sub.add_parser("brief")
    s.add_argument("--run", required=True)
    s.add_argument("--ticker", required=True)
    s.add_argument("--member", required=True)
    s = sub.add_parser("collect")
    s.add_argument("--run", required=True)
    s = sub.add_parser("resolve")
    s.add_argument("--offline", action="store_true")
    sub.add_parser("evaluate")
    sub.add_parser("status")
    sub.add_parser("selftest")
    a = ap.parse_args()
    if a.cmd == "pick":
        cmd_pick(a.run, a.source, a.force, a.max_names)
    elif a.cmd == "brief":
        cmd_brief(a.run, a.ticker, a.member)
    elif a.cmd == "collect":
        cmd_collect(a.run)
    elif a.cmd == "resolve":
        cmd_resolve(a.offline)
    elif a.cmd == "evaluate":
        cmd_evaluate()
    elif a.cmd == "status":
        cmd_status()
    elif a.cmd == "selftest":
        res = selftest()
        for label, ok, detail in res:
            print(f"{'PASS' if ok else 'FAIL'}  {label}" + ("" if ok else f"  [{detail}]"))
        sys.exit(0 if all(ok for _, ok, _ in res) else 1)


if __name__ == "__main__":
    main()
