"""Runs the registered script researcher_us/scripts/v3b_compare.py UNCHANGED, with one substitution:
prices. Its moves cache is filled from mv_close (the ledger's close-to-close move) instead of Yahoo.
All output goes to this folder; the registered folder is not written."""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT/'researcher_us/scripts'))
import v3b_compare as V
V.OUT, V.CACHE = HERE, HERE/'moves-cache.json'
d = pd.read_csv(HERE.parents[1]/'data/panel_all.csv')
mv = {(r.run_date, r.ticker): (r.event_date, r.session, r.mv_close) for r in d.itertuples() if pd.notna(r.mv_close)}
cache, mism, nomove = {}, [], []
for day, ep, v3 in V.day_runs():
    for t in sorted(set(V.rows_of(ep)) & set(V.rows_of(v3))):
        b = V.load(v3/'baselines'/f'{t}.json') or {}
        m = mv.get((day, t))
        if m is None: nomove.append((day, t)); continue
        if (m[0], m[1]) != (b.get('event_date'), b.get('session')):
            mism.append((day, t, m[:2], b.get('event_date'), b.get('session'))); continue
        cache[f"{m[0]}|{m[1]}|{t}"] = round(m[2], 2)      # realised() rounds to 2 decimals
V.CACHE.write_text(json.dumps(cache, indent=1, sort_keys=True))
print('event/session mismatches', mism); print('common names without a stored move', nomove)
sys.argv = ['v3b_compare.py', '--offline']; V.main()
