"""Proof of the one-hour clock error, and how good the 09:25 proxy for the open is."""
from common import *; import glob
rows = load(True); q = lambda x: np.percentile(np.abs(x), [50, 90]).round(2)
for lab, fn in (('reaction before 2 Nov', lambda r: not r['est']), ('reaction from 2 Nov', lambda r: r['est'])):
    a = [(r['raw_mv_open'], r['gap'], r['p']) for r in rows if fn(r) and r['ses'] == 'amc' and r['gap'] is not None and r['raw_mv_open'] is not None]
    print(lab, 'amc n', len(a), '|mv_open - true open| median,p90', q([x[0] - x[1] for x in a]), 'share within 0.1:', round(np.mean([abs(x[0]-x[1]) < .1 for x in a]), 2))
    b = [r['p']['13:00'] - r['p']['static'] for r in rows if fn(r) and r['ses'] == 'bmo' and r['p']['13:00'] is not None and r['p']['static'] is not None]
    print('   bmo repaired 13:00 vs frozen 13:00: n', len(b), 'median,p90', q(b))
a = [r['pm25'] - r['p']['open'] for r in rows if r['est'] and r['ses'] == 'amc' and r['pm25'] is not None]
print('09:25 proxy against the true open, amc from 2 Nov: n', len(a), 'median,p90 abs', q(a), 'mean', round(np.mean(a), 2))
K = {(r['react'], r['t']): r for r in rows}; z = []
for fn in glob.glob(R + '/research/2026/1[01]/*/morning/morning-resolved.json'):
    d = json.load(open(fn))
    for x in d['rows']:
        r = K.get((d['date'], x['ticker']))
        if r and not x.get('pending') and r['est']:
            z.append((x['session'], [abs(r['p'][t] - (x['px'][k] / r['entry'] - 1) * 100) if r['p'][t] is not None and x['px'].get(k) else np.nan for t, k in (('open', 'open'), ('10:00', 'px_1000'), ('13:00', 'px_1300'), ('close', 'close'))]))
for s in ('amc', 'bmo'):
    m = np.array([a for ss, a in z if ss == s]); print('stage M prices against repaired grid', s, len(m), 'median abs diff open,10:00,13:00,close', np.nanmedian(m, 0).round(2))
print('\nwhat the error does to "sell at the open" for amc names, panel side, reaction from 2 Nov')
for sl in (0, 60, 80):
    a = [r for r in rows if r['est'] and r['ses'] == 'amc' and r['pct'] >= sl and r['gap'] is not None and r['raw_mv_open'] is not None]
    show(f'  >={sl} dataset ret_open', boot([r['raw_mv_open'] * r['side'] for r in a], [r['day'] for r in a])); show(f'  >={sl} true open, same close base', boot([r['gap'] * r['side'] for r in a], [r['day'] for r in a]))
    print('   off by more than 1 point:', sum(abs(r['raw_mv_open'] - r['gap']) > 1 for r in a), 'of', len(a))
