"""One follow-up, decided AFTER pre_event_signals_quick.py flagged 20-day volatility: is it money or only a median shift,
does it add to the panel's own call, and how big an effect could this sample see at all? Discovery days only.
Run with: python3 -B pre_event_signals_vol.py"""
import statistics as st, random
from pre_event_signals_quick import D, f, rk
for r in D: r['rv'] = f(r['realised_vol_20d'])
G = {'v3': [r for r in D if r['sample'] != 'v2'], 'v2': [r for r in D if r['sample'] == 'v2']}
def boot(rows, fn, n=4000):
    d = {}
    for r in rows: d.setdefault(r['run_date'], []).append(r)
    L = list(d.values()); rng = random.Random(3); o = []
    for _ in range(n):
        try: o.append(fn([x for v in rng.choices(L, k=len(L)) for x in v]))
        except st.StatisticsError: pass
    o.sort(); return round(o[int(.025*len(o))], 2), round(o[int(.975*len(o))], 2), len(L)
Y = lambda r: f(r['mv_strategy'])
for g, rows in G.items():
    rows = [r for r in rows if r['rv'] is not None and Y(r) is not None]
    d = {}
    for r in rows: d.setdefault(r['run_date'], []).append(r)
    for v in d.values():
        for r, a in zip(v, rk([r['rv'] for r in v])):
            r['t'] = 0 if len(v) < 3 else 1 if a <= len(v)/3 else 3 if a > 2*len(v)/3 else 2
    for t in (1, 2, 3):
        a = [Y(r) for r in rows if r['t'] == t]
        print(g, 'vol third', t, 'n', len(a), 'mean', round(st.mean(a), 2), 'median', round(st.median(a), 2), 'share up', round(sum(x > 0 for x in a)/len(a), 2))
    sp = lambda x: st.mean([Y(r) for r in x if r['t'] == 1]) - st.mean([Y(r) for r in x if r['t'] == 3])
    k = sorted(rows, key=lambda r: abs(Y(r)))[:-3]
    print(g, 'low minus high: mean', round(sp(rows), 2), '95% day bootstrap, days', boot(rows, sp), 'drop 3 largest', round(sp(k), 2))
    for nm, c in (('panel_pct>=60', lambda r: f(r['panel_pct']) >= 60), ('all names', lambda r: True)):
        for s in (1, -1):
            pick = lambda t: [f(r['ret_strategy']) for r in rows if c(r) and r['t'] == t and int(float(r['panel_side'] or 0)) == s]
            a, b = pick(3), pick(1)
            if a and b: print('  ', g, nm, 'long' if s == 1 else 'short', 'high-vol n', len(a), 'mean ret', round(st.mean(a), 2), '| low-vol n', len(b), 'mean ret', round(st.mean(b), 2))
    print(g, 'sd of mv_strategy', round(st.stdev([Y(r) for r in rows]), 2))
sd = st.stdev([Y(r) for r in D if Y(r) is not None])
print('sd all', round(sd, 2), '; names per arm to detect a 1.0 / 1.5 / 2.44 point difference, 80% power, independent names:', [round(2*(2.8*sd/x)**2) for x in (1, 1.5, 2.44)])
