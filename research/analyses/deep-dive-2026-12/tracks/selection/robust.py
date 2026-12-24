"""Return against risk per book (paired by day), and the lose-half table with fat-tailed names instead of the observed days."""
from common import *
d = load(); v3 = d[d.era == 'v3']; v2 = d[d.era == 'v2']; rng = np.random.default_rng(SEED)
L = dict(topup=True); E70 = lambda c: dict(lo=70, weight='equal', cap=c)
print('A. Against the live rule, paired day bootstrap, borrowable, gross. Ratio = mean/sd per day')
for lab, e in (('v2', v2), ('v3', v3)):
    a = daily(e, **L); W = rng.integers(0, len(a), (B, len(a)))
    for k, kw in (('70+ equal cap 50', E70(.5)), ('70+ equal cap 25', E70(.25)), ('70+ equal cap 20', E70(.2)), ('70+ equal cap 10', E70(.1)), ('live rule, cap 25', dict(topup=True, cap=.25)), ('live rule without top-up', dict())):
        b = daily(e, **kw); ra, rb = a.r.values, b.r.values; f = lambda x: x[W].mean(1) / np.maximum(x[W].std(1), 1e-9)
        dr = (rb - ra)[W].mean(1) * 100; ds = f(rb) - f(ra); vr = rb[W].std(1) / np.maximum(ra[W].std(1), 1e-9); p = lambda x: '[%+.2f,%+.2f]' % tuple(np.percentile(x, [2.5, 97.5]))
        ea, eb = a.expo.values, b.expo.values; pd_ = rb[W].sum(1) / eb[W].sum(1) - ra[W].sum(1) / ea[W].sum(1)
        print(f'  {lab} {k:26s} mean diff {100*(rb-ra).mean():+.2f} {p(dr)} | per dollar traded {100*(rb.sum()/eb.sum()-ra.sum()/ea.sum()):+.2f} {p(pd_*100)} | sd ratio {rb.std()/ra.std():.2f} {p(vr)} | ratio {ra.mean()/ra.std():.2f} -> {rb.mean()/rb.std():.2f} {p(ds)}')
print('\nB. Adverse moves: names with signed return below -30%:', (d.ret < -30).sum(), 'of', len(d), '; at >=70 and borrowable in v3:', ((v3.panel_pct >= 70) & ~v3.noborrow & (v3.ret < -30)).sum(), 'of', ((v3.panel_pct >= 70) & ~v3.noborrow).sum(), '; |move| > 30% in all names', (d.mv_strategy.abs() > 30).sum())
print('\nC. Fat-tailed simulation: weights of a random v3 day, each name drawn from the centred signed returns of ALL 560 names (AMBR included). 250 days: median multiple / lose half')
G = (-.5, 0., .5, 1., 1.5, 2.); N = 6000; T = 250
pool = {'all 560': d.ret.values, '>=60, 185-208 names': d[d.panel_pct >= 60].ret.values}
BOOK = {'live rule, 100%': (L, 1), 'live rule, 50%': (L, .5), 'live rule, 25%': (L, .25), '70+ equal, cap 25': (E70(.25), 1), '70+ equal, cap 20': (E70(.2), 1), '70+ equal, cap 15': (E70(.15), 1), '70+ equal, cap 10': (E70(.1), 1), '70+ equal, cap 5': (E70(.05), 1)}
for pk, pv in pool.items():
    z = (pv - pv.mean()) / 100; print(f'pool {pk}: n {len(z)}, sd {z.std():.1%}, min {z.min():.0%}' + ''.join(f'{g:+.1f}%'.rjust(13) for g in G))
    for k, (kw, s) in BOOK.items():
        M = [np.sort(book(g[~g.noborrow], **kw))[::-1] for _, g in v3.groupby('run_date')]; w = np.zeros((len(M), 12)); 
        for i, m in enumerate(M): m = m[m > 0]; w[i, :len(m)] = m[:12]
        assert max((m > 0).sum() for m in M) <= 12; w *= s; I = rng.integers(0, len(M), (N, T)); r = np.zeros((N, T))
        for j in range(12): r += w[I, j] * z[rng.integers(0, len(z), (N, T))]
        ex = w.sum(1)[I]; o = ''
        for g in G:
            c = np.cumsum(np.log1p(np.maximum(r + g / 100 * ex, -.999)), 1); o += f'x{np.exp(np.median(c[:, -1])):.2f}/{(c.min(1) <= np.log(.5)).mean():.0%}'.rjust(13)
        print(f'  {k:20s} exposure {w.sum(1).mean():.0%}'.ljust(44) + o)
print('\nD. Run days needed for t = 2 if the net edge per dollar traded is 0.5 / 1 / 2 / 3%')
for k, (kw, s) in BOOK.items():
    if s == 1: x = daily(v3, **kw); print(f'  {k:20s}', [int(np.ceil((2 * x.r.std() / (g / 100 * x.expo.mean())) ** 2)) for g in (.5, 1, 2, 3)])
print('\nE. Refused shorts at >=80 in v3:', (v3[(v3.panel_pct >= 80) & (v3.panel_side == -1)].noborrow).agg(['sum', 'size']).to_dict())
x = v3[v3.noborrow & (v3.panel_pct >= 70)].sort_values('run_date'); print(x[['run_date', 'ticker', 'panel_pct', 'ret']].to_string(index=False)); print('without AMBR mean', x[x.ticker != 'AMBR'].ret.mean().round(2))
a = v3[(v3.panel_pct >= 80)]; 
