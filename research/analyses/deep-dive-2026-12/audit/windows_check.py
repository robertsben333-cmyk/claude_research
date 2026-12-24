"""Reproduces the numbers in windows-and-leakage.md from files in this repo. Reads only; no network."""
import json, os, random, statistics as st, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
J = lambda p: json.load(open(f'{R}/{p}'))
L, F, S = J('dashboard/data/ledger.json'), J('dashboard/data/scorebord-frozen.json'), J('dashboard/data/scorebord.json')
P = L['names_panel']; key = lambda n: f"{n['run_date']}|{n['ticker']}"
def boot(rows, seed=1, k=4000):
    d = {}
    for day, x in rows: d.setdefault(day, []).append(x)
    ks = list(d); r = random.Random(seed)
    b = sorted(st.fmean([x for q in (r.choice(ks) for _ in ks) for x in d[q]]) for _ in range(k))
    return f'[{b[int(.025*k)]:+.2f}, {b[int(.975*k)]:+.2f}]'
print('1. clock')
for lab, lo, hi in (('summer', '2026-10-14', '2026-10-31'), ('winter', '2026-11-01', '2026-12-31')):
    N = [n for n in P if lo <= n['run_date'] <= hi and key(n) in F and F[key(n)].get('entry') and n['ticker'] != 'CYPH']
    for c in ('1330', '1430'):
        v = [abs(n['enpx'][c] / F[key(n)]['entry'] - 1) < 2e-4 for n in N if (n.get('enpx') or {}).get(c)]
        print(f'   {lab}: ledger column {c} equals true 13:30 entry on {sum(v)} of {len(v)}')
    v = [abs(n['mv_ext_early']) for n in P if n['session'] == 'amc' and lo <= n['run_date'] <= hi and n.get('mv_ext_early') is not None]
    print(f'   {lab}: amc median |mv_ext_early| {st.median(v):.2f} (n {len(v)})')
W = [(n, n['panel_side'] * (F[key(n)]['exit'] / n['entry_close'] - 1) * 100) for n in P if n['session'] == 'amc' and n['run_date'] >= '2026-11-01' and key(n) in F and n['mv_open'] is not None]
for lo in (0, 60, 80):
    w = [(n, t) for n, t in W if n['panel_pct'] >= lo]; d = [(n['run_date'], n['ret_open'] - t) for n, t in w]
    print(f"   winter amc pct>={lo}: n {len(w)}, days {len({x[0] for x in d})}, ret_open ledger {st.fmean(n['ret_open'] for n,_ in w):+.2f} true {st.fmean(t for _,t in w):+.2f}, diff {st.fmean(x[1] for x in d):+.2f} {boot(d)}, over 1 pt off: {sum(abs(x[1])>1 for x in d)}")
print('2. calls counted at a price from before they existed, or on a shut market')
C = [c for c in S['week'] if c['stage'] == 'US · E-P panel' and c['state'] == 'opgelost' and c['strong'] and c['ret'] is not None]
bad = {'2026-10-21', '2026-11-27'}
for v in ('us-panel.v2', 'us-panel.v3'):
    for lab, x in (('as shown', [c for c in C if c['version'] == v]), ('without', [c for c in C if c['version'] == v and c['run_date'] not in bad])):
        r = sorted((c['ret'] for c in x), key=abs)
        print(f"   {v} {lab}: n {len(x)}, days {len({c['run_date'] for c in x})}, mean {st.fmean(r):+.2f} {boot([(c['run_date'], c['ret']) for c in x])}, median {st.median(r):+.2f}, without 3 largest {st.fmean(r[:-3]):+.2f}")
print('3. normal lag between 13:30 and the score: does it flatter the return?  see note; computed on names with a later price')
from datetime import datetime
from zoneinfo import ZoneInfo
rows = []; gen = {}
for n in P:
    if key(n) not in F or n['ticker'] in ('SUPN', 'CYPH'): continue
    if n['run'] not in gen: gen[n['run']] = datetime.fromisoformat(J(n['run'] + '/edge-scores-panel.json')['generated_utc']).astimezone(ZoneInfo('America/New_York'))
    g = gen[n['run']]; m = g.hour * 60 + g.minute
    if g.date().isoformat() != n['entry_date'] or m <= 810: continue
    sh = 60 if n['run_date'] >= '2026-11-01' else 0
    marks = {int(k[:2]) * 60 + int(k[2:]) - sh: v for k, v in (n.get('enpx') or {}).items() if v}
    grid = [x for x in [int(k[:2]) * 60 + int(k[2:]) - sh for k in (n.get('enpx') or {})] if x >= m]
    if not grid or min(grid) not in marks: continue
    f = F[key(n)]; a = n['panel_side'] * (f['exit'] / f['entry'] - 1) * 100; b = n['panel_side'] * (f['exit'] / marks[min(grid)] - 1) * 100
    rows.append((n['run_date'], n['panel_pct'], a - b))
for lo in (0, 80):
    v = [(d, x) for d, p, x in rows if p >= lo]; print(f'   pct>={lo}: n {len(v)}, days {len({d for d,_ in v})}, 13:30 minus first half-hour mark after scoring {st.fmean(x for _,x in v):+.2f} {boot(v)}')
