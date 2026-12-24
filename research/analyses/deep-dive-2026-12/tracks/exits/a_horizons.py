"""A. Panel-side return from the 13:30 ET entry at every exit time, and paired difference
against the static exit (amc open, bmo 13:00), per session, prompt version, and score band."""
from common import *
rows = load()
print(len(rows), 'names', len({r['day'] for r in rows}), 'days')
SL = [('all', lambda r: True), ('>=60', lambda r: r['pct'] >= 60), ('>=80', lambda r: r['pct'] >= 80)]
for v in ('v2', 'v3'):
  for ses in ('amc', 'bmo'):
    for sl, fn in SL:
      for side in (0, 1, -1):
        if side and sl == '>=80': continue
        q = [r for r in rows if r['p']['static'] is not None and r['v'] == v and r['ses'] == ses and fn(r) and (not side or r['side'] == side)]
        name = {0: 'both', 1: 'long', -1: 'short'}[side]
        if not q: continue
        print(f'\n== {v} {ses} {sl} {name}  static level:', end=' '); show('', boot([r['p']['static'] * r['side'] for r in q], [r['day'] for r in q]))
        for t in TIMES:
          if t == '20:00': continue
          if side and t not in ('open', '10:00', '13:00', 'close'): continue
          z = [r for r in q if r['p'][t] is not None and r['p']['static'] is not None]
          if ses == 'amc' and t == 'open' or ses == 'bmo' and t == '13:00': continue
          if ses=='bmo' and t in ('17:00','18:00','19:00','20:00'): continue
          show(f'   {t} minus static', boot([(r['p'][t] - r['p']['static']) * r['side'] for r in z], [r['day'] for r in z]))
