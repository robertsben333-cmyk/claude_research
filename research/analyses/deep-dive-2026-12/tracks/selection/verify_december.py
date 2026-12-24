"""Frozen claims S1-S5, for the verifier to run ONCE on the holdout:  python3 verify_december.py
Written and tested on November only (python3 verify_december.py v3_nov). It was not run on December by this track."""
import sys, common as C
from common import *
S = sys.argv[1] if len(sys.argv) > 1 else 'v3_dec'
if S == 'v3_dec':
    d = pd.read_csv(H + '/../../data/panel_all.csv'); nb = set()
    for f in glob.glob(R + '/research/2026/12/*/edge-panel/alpaca-plan.json'):
        for r in json.load(open(f)).get('rejected') or []:
            if 'not shortable' in (r.get('reason') or ''): nb.add((f.split('/')[-3], r['ticker']))
    d['noborrow'] = [(a, b) in nb or (s == -1 and str(x) == 'False') for a, b, s, x in zip(d.run_date, d.ticker, d.panel_side, d.shortable)]
    d['ret'] = d.ret_strategy
else: d = load()
d = d[(d['sample'] == S) & d.ret.notna() & (d.panel_n_members == 4)]; d = d[~d.duplicate_event.astype(bool)]
e = d[~d.noborrow]; days = e.run_date.unique(); rng = np.random.default_rng(SEED); I = rng.integers(0, len(days), (B, len(days)))
ci = lambda x: '[%+.2f, %+.2f]' % tuple(np.percentile(x, [2.5, 97.5]))
def gap(lab, a, c):
    t = lambda m: e[m].groupby('run_date').ret.agg(['sum', 'size']).reindex(days).fillna(0).values
    A, D = t(a), t(c); f = lambda x: x[I, 0].sum(1) / np.maximum(x[I, 1].sum(1), 1)
    print(f'{lab}: n {int(A[:,1].sum())} vs {int(D[:,1].sum())}, {A[:,0].sum()/A[:,1].sum():+.2f} vs {D[:,0].sum()/D[:,1].sum():+.2f}, gap {A[:,0].sum()/A[:,1].sum()-D[:,0].sum()/D[:,1].sum():+.2f} {ci(f(A)-f(D))}')
print(S, len(e), 'borrowable names,', len(days), 'days'); p = e.panel_pct
gap('S1  >=70 minus <70 (claim: gap > 0)', p >= 70, p < 70)
gap('S2  >=80 minus 70-79 (claim: no advantage; refuted if the interval is wholly above 0)', p >= 80, (p >= 70) & (p < 80))
L, Q = daily(e, topup=True), daily(e, lo=70, weight='equal', cap=.2); W = I[:, :len(L)]
sh = lambda x: x.mean() / x.std()
print(f'S3  70+ equal cap 20 against the live rule: sd ratio {Q.r.std()/L.r.std():.2f} (claim <= 0.80); mean/sd per day {sh(L.r):.2f} live, {sh(Q.r):.2f} new; per dollar traded {100*L.r.sum()/L.expo.sum():+.2f} live, {100*Q.r.sum()/Q.expo.sum():+.2f} new; mean a day {100*L.r.mean():+.2f} / {100*Q.r.mean():+.2f}; worst day {100*L.r.min():+.1f} / {100*Q.r.min():+.1f}')
a, b = daily(e).r * 100, daily(e, weight='equal').r * 100; x = (a - b).values
print(f'S4  >=80, weight pct-60 minus equal weight, cap 50: {x.mean():+.2f} a day {ci(x[I].mean(1))} (claim: interval holds 0, |mean| < 0.5)')
gap('S5  longs minus shorts at >=70 (claim: interval holds 0, sign not predictable)', (p >= 70) & (e.panel_side == 1), (p >= 70) & (e.panel_side == -1))
for n, z in (('live', L), ('70+ equal cap 20', Q), ('70+ equal cap 10', daily(e, lo=70, weight='equal', cap=.1))):
    print(f'S6  {n}: ' + ', '.join(f'cost {c}: x{np.prod(1+z.r-c/100*z.expo):.2f} DD {dd((z.r-c/100*z.expo).values):.0%}' for c in (0, .2, .5, 1.)))
