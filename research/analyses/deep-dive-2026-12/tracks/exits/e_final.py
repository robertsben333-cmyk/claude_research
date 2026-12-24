"""E. The frozen candidates, with the pre-market decision price completed: the 09:25 bar, else the
09:00 grid price, else 08:00 (last known pre-market price). Same code the verifier should run on
December rows. `python3 e_final.py` = discovery."""
from common import *
rows = load(); leg = lambda r, a, b: ((1 + r['p'][b] / 100) / (1 + r['p'][a] / 100) - 1) * 100
pre = lambda r: next((x for x in (r['pm25'], r['p']['09:00'], r['p']['08:00']) if x is not None), None)
A = [r for r in rows if r['ses'] == 'amc' and r['p']['open'] is not None and r['p']['13:00'] is not None]
print('amc names', len(A), 'with a pre-market price', sum(pre(r) is not None for r in A))
def hold(r): return pre(r) is not None and pre(r) * r['side'] > 0
for v in ('v2', 'v3', 'both'):
  for sl in (0, 60, 80):
    q = [r for r in A if r['pct'] >= sl and (v == 'both' or r['v'] == v)]
    for t in ('13:00', 'close'):
      show(f'E1 amc {v} >={sl} hold winners to {t} [{sum(map(hold, q))}]', boot([(r['p'][t] - r['p']['open']) * r['side'] if hold(r) else 0 for r in q], [r['day'] for r in q]))
      show(f'     held names only', boot([(r['p'][t] - r['p']['open']) * r['side'] for r in q if hold(r)], [r['day'] for r in q if hold(r)]))
      show(f'     losers if held instead', boot([(r['p'][t] - r['p']['open']) * r['side'] for r in q if pre(r) is not None and not hold(r)], [r['day'] for r in q if pre(r) is not None and not hold(r)]))
b = {}
for r in A:
    if r['pct'] >= 60: b.setdefault(r['day'], []).append(((r['p']['13:00'] if hold(r) else r['p']['open']) - r['p']['open']) * r['side'])
x = [np.mean(z) for z in b.values()]; show('E1 >=60 day-book difference (one obs a day)', boot(x, list(b)))
print()
B = [r for r in rows if r['ses'] == 'bmo' and r['side'] < 0 and r['p']['11:00'] is not None and r['p']['static'] is not None]
for v in ('v2', 'v3', 'both'):
  for sl in (0, 60, 80):
    q = [r for r in B if r['pct'] >= sl and (v == 'both' or r['v'] == v)]
    show(f'E2 bmo shorts {v} >={sl} cover 11:00 minus 13:00', boot([(r['p']['11:00'] - r['p']['static']) * -1 for r in q], [r['day'] for r in q]))
for sd in (1, -1):
    q = [r for r in rows if r['ses'] == 'bmo' and r['p']['11:00'] is not None and r['p']['static'] is not None and r['side'] == sd]
    show(f'   raw stock drift 11:00 to 13:00, panel side {sd:+d}', boot([r['p']['static'] - r['p']['11:00'] for r in q], [r['day'] for r in q]))
print()
old = [x for x in json.load(open(R + '/researcher_us/analysis/open-lag-rows.json')) if x['session'] == 'amc' and x.get('open') and x.get('close') and x.get('c0')]
S = [(x['react_date'], (x['open'] / x['c0'] - 1) * 100, (x['close'] / x['open'] - 1) * 100) for x in old]
F = [(r['react'], r['gap'], leg(r, 'open', 'close')) for r in rows if r['ses'] == 'amc' and r['react'] >= '2026-10-21' and r['gap'] is not None]
for g in (2, 8):
    a = [(d, l * np.sign(k)) for d, k, l in S if abs(k) >= g]; c = [(d, l * np.sign(k)) for d, k, l in F if abs(k) >= g]
    A1, C1 = boot([x[1] for x in a], [x[0] for x in a]), boot([x[1] for x in c], [x[0] for x in c])
    se = lambda z: abs(z['mean'] / z['t']); df = C1['mean'] - A1['mean']
    print(f"E3 amc |gap|>={g} open to close on the gap side: old {A1['mean']:+.2f}, fresh {C1['mean']:+.2f}, difference {df:+.2f}, t {df / math.hypot(se(A1), se(C1)):.2f}")
    show('   fresh sample alone', C1)
    show('   both samples together', boot([x[1] for x in a + c], [x[0] for x in a + c]))
