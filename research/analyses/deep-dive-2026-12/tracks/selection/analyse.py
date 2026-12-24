"""Bands, thresholds, weights, caps, sides. Writes results.txt via stdout."""
from common import *
from scipy.stats import spearmanr, norm
pd.set_option('display.width', 200)
d = load(); V = 0
def rob(x):
    x = np.sort(np.asarray(x)); a = np.argsort(np.abs(x - 0)); return np.median(x), x[a][:-3].mean() if len(x) > 6 else np.nan
print('noborrow at >=70 per era:\n', d[d.noborrow & (d.panel_pct >= 70)].groupby('era').ret.agg(['size', 'mean', 'median']))
for era in ('v2', 'v3', 'v3_dev', 'v3_nov'):
    e = d[(d.era == era) | (d['sample'] == era)]
    print(f'\n===== {era}: {len(e)} names, {e.run_date.nunique()} days =====')
    for lab, base in (('all names', np.ones(len(e), bool)), ('borrowable', ~e.noborrow.values)):
        print(f'-- bands, {lab}: n names, n days, mean [95% day bootstrap], median, mean without 3 largest, share right')
        for lo, hi in ((0, 60), (60, 70), (70, 80), (80, 90), (90, 101), (60, 80), (70, 101), (80, 101), (60, 101)):
            m = base & (e.panel_pct >= lo).values & (e.panel_pct < hi).values; x = e[m].ret; q = names_ci(e, m)
            print(f'{lo:3d}-{hi:3d} n={m.sum():3d} d={e[m].run_date.nunique():2d} {q[0]:+6.2f} [{q[1]:+6.2f},{q[2]:+6.2f}] med {rob(x)[0]:+5.2f} ex3 {rob(x)[1]:+5.2f} right {(x > 0).mean():.0%}')
        for lo in (0, 60, 70, 80):
            z = e[base & (e.panel_pct >= lo).values]; r1 = z.groupby('run_date').panel_pct.rank(pct=True); r2 = z.groupby('run_date').ret.rank(pct=True)
            g = z.groupby('run_date'); a = z.panel_pct.rank() ; rho = np.corrcoef(r1 - r1.groupby(z.run_date).transform('mean'), r2 - r2.groupby(z.run_date).transform('mean'))[0, 1]
            rng = np.random.default_rng(1); u = (r1 - r1.groupby(z.run_date).transform('mean')).values; v = (r2 - r2.groupby(z.run_date).transform('mean')).values
            gi = [np.where((z.run_date == q).values)[0] for q in z.run_date.unique()]; c = 0
            for _ in range(2000):
                pv = v.copy()
                for q in gi: pv[q] = v[rng.permutation(q)]
                c += abs(u @ pv) >= abs(u @ v)
            print(f'   within-day rank corr percentile vs return, names >= {lo}: {rho:+.3f} p={c/2000:.3f} (n={len(z)})')

print('\n===== v3: difference between bands, day bootstrap (names pooled) =====')
for era in ('v2', 'v3'):
  for lab, e in (('all', d[d.era == era]), ('borrowable', d[(d.era == era) & ~d.noborrow])):
    rng = np.random.default_rng(SEED); days = e.run_date.unique(); I = rng.integers(0, len(days), (B, len(days)))
    def S(m):
        t = e[m].groupby('run_date').ret.agg(['sum', 'size']).reindex(days).fillna(0).values; return t
    for A, C in (((80, 90), (70, 80)), ((80, 101), (70, 80)), ((90, 101), (80, 90)), ((80, 101), (60, 80)), ((60, 101), (0, 60)), ((70, 101), (0, 70))):
        a, c = (S((e.panel_pct >= x[0]) & (e.panel_pct < x[1])) for x in (A, C)); f = lambda t: t[I, 0].sum(1) / np.maximum(t[I, 1].sum(1), 1)
        q = f(a) - f(c); print(f'{era} {lab:10s} {A} minus {C}: {a[:,0].sum()/a[:,1].sum()-c[:,0].sum()/c[:,1].sum():+.2f} [{np.percentile(q,2.5):+.2f},{np.percentile(q,97.5):+.2f}]')

print('\n===== threshold scan: daily book (equal weight, cap 25% / 50%, borrowable), mean % a day, t, 50/50 costs =====')
T = (50, 60, 65, 70, 75, 80, 85, 90)
for era in ('v2', 'v3', 'v3_dev', 'v3_nov'):
    e = d[(d.era == era) | (d['sample'] == era)]; print(era)
    for t in T:
        s = ''
        for cap in (.25, .5):
            x = daily(e, lo=t, weight='equal', cap=cap); V += era == 'v3'; r = x.r * 100
            s += f' | cap{cap:.0%} {r.mean():+.2f} sd {r.std():.1f} t {r.mean()/r.std()*len(r)**.5:+.2f} expo {x.expo.mean():.0%} net0.5 {(r-.5*x.expo).mean():+.2f}'
        print(f'  >={t} names/day {x.n.mean():.1f}{s}')
# family-wise: is any threshold better than labels shuffled within the day? statistic = max over T of t of per-day selected-minus-day-mean
e = d[(d.era == 'v3')]; days = [g for _, g in e.groupby('run_date')]; rng = np.random.default_rng(3)
def stat(perm):
    out = np.zeros((len(T), len(days))); 
    for j, g in enumerate(days):
        p = g.panel_pct.values; p = p[rng.permutation(len(p))] if perm else p; r = g.ret.values
        for i, t in enumerate(T):
            m = p >= t; out[i, j] = m.sum() and (r[m].sum() - m.sum() * r.mean())
    return out.sum(1) / np.sqrt((out ** 2).sum(1) + 1e-9)
o = stat(False); N = np.array([stat(True) for _ in range(2000)]); print('v3 all names, selected minus day mean, t by threshold', dict(zip(T, o.round(2))), 'per-threshold p', ((N >= o).mean(0)).round(3), 'family-wise p of the best', (N.max(1) >= o.max()).mean())

print('\n===== weighting, same names, paired daily difference against equal weight (cap 50%, borrowable) =====')
for era in ('v2', 'v3'):
    e = d[d.era == era]
    for lo in (60, 70, 80):
        b = daily(e, lo=lo, weight='equal').r * 100
        for w, z in (('linear', 60), ('invvol', 0)):
            x = daily(e, lo=lo, weight=w, zero=z if lo > 60 else 50).r * 100; q = bmean(x - b); V += era == 'v3'
            print(f'{era} >={lo} {w}: {x.mean():+.2f} sd {x.std():.1f} vs equal {b.mean():+.2f} sd {b.std():.1f}; diff {q[0]:+.2f} [{q[1]:+.2f},{q[2]:+.2f}]')
print('\n===== live book variants, borrowable names, % a day gross =====')
VAR = {'live rule today (80+, linear, cap50, top-up)': dict(topup=True), 'no top-up': dict(), '70+ equal cap50': dict(lo=70, weight='equal'), '70+ equal cap25': dict(lo=70, weight='equal', cap=.25),
  '70+ equal cap20': dict(lo=70, weight='equal', cap=.2), '70+ equal cap10': dict(lo=70, weight='equal', cap=.1), '60+ equal cap20': dict(lo=60, weight='equal', cap=.2), '60+ equal cap10': dict(lo=60, weight='equal', cap=.1), '60+ equal cap50': dict(lo=60, weight='equal'),
  '80+ equal cap20': dict(weight='equal', cap=.2), '70-79 only equal cap25': dict(lo=70, hi=80, weight='equal', cap=.25), 'top1': dict(lo=0, topn=1), 'top3 of >=60 equal': dict(lo=60, topn=3, weight='equal'), 'top5 of >=60 equal cap20': dict(lo=60, topn=5, weight='equal', cap=.2),
  'long only 70+ cap25': dict(lo=70, weight='equal', cap=.25, side=1), 'short only 70+ cap25': dict(lo=70, weight='equal', cap=.25, side=-1), 'long only 80+ live': dict(side=1), 'short only 80+ live': dict(side=-1)}
for era in ('v2', 'v3'):
    e = d[d.era == era]; print(era, e.run_date.nunique(), 'days')
    for k, v in VAR.items():
        x = daily(e, **v); r = x.r * 100; q = bmean(r); a = daily(e, tradable=False, **v).r * 100; V += era == 'v3'
        r3 = np.sort(r.values)[:-1].mean()
        print(f'  {k:45s} {q[0]:+5.2f} [{q[1]:+5.2f},{q[2]:+5.2f}] sd {r.std():4.1f} median {r.median():+5.2f} w/o best day {r3:+5.2f} expo {x.expo.mean():4.0%} breakeven cost {r.mean()/x.expo.mean():+5.2f}% maxDD {dd(x.r.values):4.0%} worst day {r.min():+5.1f} | incl. unborrowable {a.mean():+5.2f} worst {a.min():+.1f}')
print('\n===== long against short, borrowable, per name =====')
for era in ('v2', 'v3', 'v3_dev', 'v3_nov'):
    e = d[((d.era == era) | (d['sample'] == era))]
    for lo in (0, 60, 70, 80):
        for s in (1, -1):
            for lab, m in (('borrowable', ~e.noborrow), ('all', e.noborrow | True)):
                if s == 1 and lab == 'all': continue
                m = (m & (e.panel_pct >= lo) & (e.panel_side == s)).values; q = names_ci(e, m); x = e[m].ret
                print(f'{era} >={lo} {"long " if s==1 else "short"} {lab:10s} n={m.sum():3d} d={e[m].run_date.nunique():2d} {q[0]:+.2f} [{q[1]:+.2f},{q[2]:+.2f}] median {x.median():+.2f} right {(x>0).mean():.0%}')
print('short everything / long everything raw, v3:', (-d[d.era=='v3'].mv_strategy).mean().round(2))
print('\nvariants counted on v3:', V)
