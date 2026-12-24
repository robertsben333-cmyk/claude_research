"""F. The two candidates on a separate, earlier sample: stage E names, runs 31 Aug to 13 Oct (summer
time, so clocks are right). Side = sign of impact_sum, entry = the close before the print.
Pre-market prices are gone from the ledger for these runs, so winning/losing is read at the open."""
from common import *; import gzip
L = json.load(open(R + '/dashboard/data/ledger.json'))['names']
q = [n for n in L if n['run_date'] < '2026-10-14' and not n.get('duplicate_event') and not n.get('pending') and n.get('impact_sum') and n.get('mv_open') is not None and n.get('mv_close') is not None]
print(len(q), 'names', len({n['run_date'] for n in q}), 'days')
for flo, fl in ((0, 'all'), (3, '|impact_sum| >= 3')):
  for lab, w in (('winning at the open', 1), ('losing at the open', -1)):
    for ses in ('amc', 'bmo'):
      z = [(((1 + n['mv_close'] / 100) / (1 + n['mv_open'] / 100) - 1) * 100 * np.sign(n['impact_sum']), n['run_date']) for n in q
           if n['session'] == ses and abs(n['impact_sum']) >= flo and n['mv_open'] * np.sign(n['impact_sum']) * w > 0]
      show(f'{ses} {fl} {lab}: open to close, position side', boot([x[0] for x in z], [x[1] for x in z]))
B = json.load(gzip.open(R + '/researcher_us/analysis/bars-cache.json.gz'))
def px(t, day, m):   # last 15m bar ending at or before minute m
    b = (B.get(f'{t}|15m|60d') or {}).get('bars') or []
    v = [x for x in b if x[0] == day and m - 45 <= x[1] <= m - 15]
    return v[-1][3] if v else None
Z = []
for n in q:
    if n['session'] != 'bmo': continue
    a, b = px(n['ticker'], n['reaction_date'], 660), px(n['ticker'], n['reaction_date'], 780)
    if a and b: Z.append((n, (b / a - 1) * 100))
for lab, fn in (('all', lambda n: True), ('stage E shorts', lambda n: n['impact_sum'] < 0), ('stage E longs', lambda n: n['impact_sum'] > 0)):
    z = [(x, n['run_date']) for n, x in Z if fn(n)]
    show(f'bmo {lab}: raw stock drift 11:00 to 13:00', boot([x[0] for x in z], [x[1] for x in z]))
