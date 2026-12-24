"""B. What happens after the open. (1) Does the gap fade? open-lag.md measured that on events to
2026-10-20; reaction days after that are fresh. (2) Does the panel's side predict the leg after the
open? (3) Is it different when the open already agrees with the panel? amc = true opens; bmo from
2 Nov uses the 09:25 proxy, whose own noise shows up as a false fade, so amc is the main read."""
from common import *
rows = [r for r in load() if r['p']['open'] is not None]
leg = lambda r, t: None if r['p'][t] is None else ((1 + r['p'][t] / 100) / (1 + r['p']['open'] / 100) - 1) * 100
fresh = [r for r in rows if r['react'] >= '2026-10-21']
print('--- 1. leg after the open, signed by the gap (negative = the gap fades); |gap| >= 2; reaction days from 21 Oct')
for ses, q0 in (('amc', [r for r in fresh if r['ses'] == 'amc']), ('bmo to 30 Oct (true open)', [r for r in fresh if r['ses'] == 'bmo' and not r['est']]), ('bmo from 2 Nov (proxy)', [r for r in fresh if r['ses'] == 'bmo' and r['est']])):
  for g, lo, hi in (('|gap|>=2', 2, 999), ('2-8', 2, 8), ('>=8', 8, 999)):
    for t in ('10:00', '13:00', 'close'):
      q = [r for r in q0 if r['gap'] is not None and lo <= abs(r['gap']) < hi and leg(r, t) is not None]
      show(f'{ses} {g} open->{t}', boot([leg(r, t) * np.sign(r['gap']) for r in q], [r['day'] for r in q]))
print('--- 2/3. leg after the open signed by the PANEL side')
for v in ('v2', 'v3'):
  for ses in ('amc', 'bmo'):
    for sl, fn in (('all', lambda r: True), ('>=60', lambda r: r['pct'] >= 60), ('>=80', lambda r: r['pct'] >= 80)):
      for st, gn in (('any', lambda r: True), ('open is winning', lambda r: r['p']['open'] * r['side'] > 0), ('open is losing', lambda r: r['p']['open'] * r['side'] <= 0)):
        for t in ('10:00', '13:00', 'close'):
          q = [r for r in rows if r['v'] == v and r['ses'] == ses and fn(r) and gn(r) and leg(r, t) is not None]
          show(f'{v} {ses} {sl} {st} open->{t}', boot([leg(r, t) * r['side'] for r in q], [r['day'] for r in q]))
