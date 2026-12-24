"""C. (1) Gap continuation after amc prints in the earlier, separate open-lag sample (to 20 Oct) and
in the fresh one, by gap direction and net of the day's average leg. (2) Exit rules for amc legs,
decided on the 09:25 pre-market price, so they could really have been queued. (3) bmo alternatives."""
from common import *
rows = load(); leg = lambda r, a, b: None if r['p'][a] is None or r['p'][b] is None else ((1 + r['p'][b] / 100) / (1 + r['p'][a] / 100) - 1) * 100
print('--- 1. leg after the open on the side of the gap (positive = continues)')
old = json.load(open(R + '/researcher_us/analysis/open-lag-rows.json'))
O = []
for x in old:
    if x.get('open') and x.get('c0'):
        O.append(dict(day=x['react_date'], ses=x['session'], gap=(x['open'] / x['c0'] - 1) * 100, l10=(x['p5_1000'] / x['open'] - 1) * 100 if x.get('p5_1000') else None, lc=(x['close'] / x['open'] - 1) * 100 if x.get('close') else None))
N = [dict(day=r['react'], ses=r['ses'], gap=r['gap'], l10=leg(r, 'open', '10:00'), l13=leg(r, 'open', '13:00'), lc=leg(r, 'open', 'close')) for r in rows if r['react'] >= '2026-10-21' and r['gap'] is not None and r['open_basis'] == 'true']
for nm, S in (('old to 20 Oct', O), ('fresh from 21 Oct', N)):
  for ses in ('amc', 'bmo'):
    for g in (2, 8):
      for k in ('l10', 'l13', 'lc'):
        q = [x for x in S if x['ses'] == ses and abs(x['gap']) >= g and x.get(k) is not None]
        if q: show(f'{nm} {ses} |gap|>={g} {k}', boot([x[k] * np.sign(x['gap']) for x in q], [x['day'] for x in q]))
for g in (2, 8):
  for sgn, nm in ((1, 'gap up'), (-1, 'gap down')):
    q = [x for x in N if x['ses'] == 'amc' and x['gap'] * sgn >= g]; show(f'fresh amc {nm} >={g} l13 signed', boot([x['l13'] * sgn for x in q], [x['day'] for x in q]))
  dm = {}
  for x in N:
    if x['ses'] == 'amc': dm.setdefault(x['day'], []).append(x['l13'])
  q = [x for x in N if x['ses'] == 'amc' and abs(x['gap']) >= g and len(dm[x['day']]) >= 3]
  show(f'fresh amc |gap|>={g} l13 net of the day mean', boot([(x['l13'] - np.mean(dm[x['day']])) * np.sign(x['gap']) for x in q], [x['day'] for x in q]))
for v0, lo, hi in (('to 6 Nov', '2026-10-21', '2026-11-08'), ('from 9 Nov', '2026-11-09', '2026-12-31')):
  for g in (2, 8):
    q = [x for x in N if x['ses'] == 'amc' and abs(x['gap']) >= g and lo <= x['day'] <= hi]; show(f'fresh amc |gap|>={g} {v0} l13', boot([x['l13'] * np.sign(x['gap']) for x in q], [x['day'] for x in q]))

print('\n--- 2. amc exit rules minus "sell at the open", decision at 09:25 (no pre-market price -> open)')
def rule(r, kind, t, g=0):
    w = r['pm25']
    if w is None or r['p'][t] is None: return r['p']['open'], False
    win = w * r['side'] > 0; gp = abs(((1 + w / 100) * r['entry'] / r['entry_close'] - 1) * 100)
    hold = {'hold all': True, 'hold winners': win, 'hold losers': not win, 'hold big winners': win and gp >= 8}[kind]
    return (r['p'][t] if hold else r['p']['open']), hold
for v in ('v2', 'v3', 'both'):
  for sl in (0, 60, 80):
    q = [r for r in rows if r['ses'] == 'amc' and r['p']['open'] is not None and r['pct'] >= sl and (v == 'both' or r['v'] == v) and r['p']['13:00'] is not None]
    show(f'{v} >={sl} level sell at open', boot([r['p']['open'] * r['side'] for r in q], [r['day'] for r in q]))
    for kind in ('hold all', 'hold winners', 'hold big winners', 'hold losers'):
      for t in ('13:00', 'close'):
        z = [rule(r, kind, t) for r in q]
        show(f'{v} >={sl} {kind} to {t} [{sum(h for _, h in z)} held]', boot([(a - r['p']['open']) * r['side'] for (a, _), r in zip(z, q)], [r['day'] for r in q]))
print('\n--- the live-type book: panel_pct >= 80, amc, one equal-weight book a day, daily mean and sd')
for v in ('v2', 'v3', 'both'):
    q = [r for r in rows if r['ses'] == 'amc' and r['p']['open'] is not None and r['pct'] >= 80 and (v == 'both' or r['v'] == v) and r['p']['13:00'] is not None]
    for lab, fx in (('open', lambda r: r['p']['open']), ('hold winners 13:00', lambda r: rule(r, 'hold winners', '13:00')[0]), ('all 13:00', lambda r: r['p']['13:00'])):
        b = {}
        for r in q: b.setdefault(r['day'], []).append(fx(r) * r['side'])
        x = [np.mean(z) for z in b.values()]; print(f'  {v:<5}{lab:<20} days {len(x)} mean/day {np.mean(x):+.2f} sd {np.std(x, ddof=1):.1f}')
print('\n--- 3. bmo: earlier exits minus 13:00, both versions (true or 09:25-proxy open)')
for sl in (0, 60, 80):
  for sd, nm in ((0, 'both sides'), (1, 'long'), (-1, 'short')):
    for t in ('open', '10:00', '11:00'):
      q = [r for r in rows if r['ses'] == 'bmo' and r['pct'] >= sl and (not sd or r['side'] == sd) and r['p'][t] is not None and r['p']['static'] is not None]
      show(f'bmo >={sl} {nm} {t}-13:00', boot([(r['p'][t] - r['p']['static']) * r['side'] for r in q], [r['day'] for r in q]))
