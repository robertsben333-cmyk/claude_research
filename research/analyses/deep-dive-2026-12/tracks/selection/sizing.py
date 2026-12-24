"""Compounding book: costs, drawdown, chance of losing half the account, size against edge uncertainty."""
from common import *
d = load(); N = 10000; DAYS = 250
v3, v2 = d[d.era == 'v3'], d[d.era == 'v2']; rng = np.random.default_rng(SEED)
L = dict(topup=True); E70 = lambda c, **k: dict(lo=70, weight='equal', cap=c, **k)
BOOK = {'live rule (cap 50, 100% gross)': (L, 1), 'live rule at half size': (L, .5), 'live rule at quarter size': (L, .25),
        '70+ equal, cap 50': (E70(.5), 1), '70+ equal, cap 25': (E70(.25), 1), '70+ equal, cap 20': (E70(.2), 1), '70+ equal, cap 15': (E70(.15), 1), '70+ equal, cap 10': (E70(.10), 1),
        '70+ equal, cap 5': (E70(.05), 1), '60+ equal, cap 10': (dict(lo=60, weight='equal', cap=.1), 1)}
def paths(r, I):
    """r: per-day net return array or (N, days) table. Returns end multiple, max drawdown, ever at or below half."""
    x = np.log1p(np.maximum(r[I] if r.ndim == 1 else np.take_along_axis(r, I, 1), -.999)); e = np.cumsum(x, 1)
    pk = np.maximum(np.maximum.accumulate(e, 1), 0); return np.exp(e[:, -1]), np.exp((e - pk).min(1)) - 1, (e.min(1) <= np.log(.5))
def line(lab, t): m, w, h = t; print(f'  {lab:34s} median x{np.median(m):8.2f}  5%-95% x{np.percentile(m,5):.2f}-x{np.percentile(m,95):.2f}  median maxDD {np.median(w):4.0%}  P(lose half) {h.mean():5.1%}  P(end below start) {(m<1).mean():4.0%}')
print('1. What actually happened, compounded day by day (borrowable names)')
for lab, e in (('v2, 11 days', v2), ('v3, 23 days', v3)):
    print(lab)
    for k, (kw, s) in BOOK.items():
        x = daily(e, **kw); o = ''
        for c in (0, .2, .5, 1.): r = s * (x.r - c / 100 * x.expo); o += f' | cost {c}: x{np.prod(1+r):.2f} DD {dd(r.values):4.0%}'
        print(f'  {k:34s}{o}')
print('\n2. 250 trading days, days drawn from v3. (a) sample taken as the truth; (b) sample itself redrawn per path, so the edge is uncertain')
for unb in (False, True):
  print('*** borrowable names' if not unb else '*** ALSO the names Alpaca refused to lend (holds AMBR, -75% on a short): tail stress')
  for c in (.2, .5, 1.):
    print(f'cost {c}% per round trip')
    for k, (kw, s) in BOOK.items():
        if unb and (c != .5): continue
        x = daily(v3, tradable=not unb, **kw); r = (s * (x.r - c / 100 * x.expo)).values; n = len(r)
        I = rng.integers(0, n, (N, DAYS)); 
        if not unb: line('(a) ' + k, paths(r, I))
        W = rng.integers(0, n, (N, n)); line('(b) ' + k, paths(r[W], I))
print('\n3. Same day-to-day noise, but the edge SET to a value. Net edge = gross return per dollar traded minus round-trip cost. 250 days: median multiple / P(lose half)')
G = (-1., -.5, 0., .5, 1., 1.5, 2., 3.); print(' ' * 36 + ''.join(f'{g:+.1f}%'.rjust(15) for g in G))
def centred(kw, s, unb=False):
    x = daily(v3, tradable=not unb, **kw); return s * (x.r - x.expo * x.r.sum() / x.expo.sum()).values, s * x.expo.values
for unb in (False, True):
  print('borrowable' if not unb else 'incl. unborrowable (tail)')
  for k, (kw, s) in BOOK.items():
    z, ex = centred(kw, s, unb); I = rng.integers(0, len(z), (N, DAYS)); o = ''
    for g in G: m, w, h = paths(z + g / 100 * ex, I); o += f'x{np.median(m):.2f}/{h.mean():.0%}'.rjust(15)
    print(f'  {k:34s}{o}   mean exposure {ex.mean():.0%}')
print('\n4. How much edge to believe: gross return per dollar traded, day bootstrap se, shrunk to zero with a normal prior')
K = {}
for k in ('live rule (cap 50, 100% gross)', '70+ equal, cap 20'):
    x = daily(v3, **BOOK[k][0]); W = rng.integers(0, len(x), (B, len(x))); q = x.r.values[W].sum(1) / x.expo.values[W].sum(1) * 100; h = x.r.sum() / x.expo.sum() * 100; se = q.std()
    print(f'  {k}: {h:+.2f}% per dollar traded, se {se:.2f}', '; '.join(f'prior sd {t}: {h*t*t/(t*t+se*se):+.2f} (sd {(t*t*se*se/(t*t+se*se))**.5:.2f})' for t in (.5, 1, 2))); K[k] = (h, se)
print('\n5. Size under that belief (prior sd 1, cost 0.5): edge drawn per path from the posterior. Gross scale g times the book; growth = median yearly log growth')
for k, (h, se) in K.items():
  for t in (1, 2):
    pm, ps = h * t * t / (t * t + se * se), (t * t * se * se / (t * t + se * se)) ** .5
    for c in (.2, .5, 1.):
        o = ''
        for s in (.1, .25, .5, .75, 1.):
            z, ex = centred(BOOK[k][0], s); I = rng.integers(0, len(z), (N, DAYS)); mu = rng.normal(pm, ps, (N, 1)) - c
            m, w, hh = paths(z[None] + mu / 100 * ex[None], I); o += f' | {s:.0%}: x{np.median(m):.2f}, mean log {np.log(m).mean():+.2f}, lose half {hh.mean():.0%}'
        print(f'  {k}, prior sd {t}, cost {c}{o}')
print('\n6. Growth-optimal multiple of the book (Kelly) per bootstrap sample of days, cost 0.5')
F = np.linspace(0, 3, 61)
for k in ('live rule (cap 50, 100% gross)', '70+ equal, cap 20'):
  for lab, e in (('v3', v3), ('v2', v2)):
    x = daily(e, **BOOK[k][0]); r = (x.r - .005 * x.expo).values; g = np.log1p(np.maximum(F[:, None] * r[None], -.999)); W = rng.integers(0, len(r), (4000, len(r))); best = F[g[:, W].mean(2).argmax(0)]
    print(f'  {k} {lab}: sample {F[g.mean(1).argmax()]:.2f}; bootstrap 5/25/50% {np.percentile(best,[5,25,50])}; share at 0: {(best==0).mean():.0%} (search stops at 3)')
print('\n7. Single-name shocks: worst signed returns at panel_pct >= 70, all names, and what they cost at a cap')
q = d[d.panel_pct >= 70].nsmallest(8, 'ret')[['run_date', 'ticker', 'era', 'panel_pct', 'panel_side', 'ret', 'noborrow']]; print(q.to_string(index=False))
a = d.mv_strategy.abs(); print('names moving over 30% / 50%:', (a > 30).sum(), (a > 50).sum(), 'of', len(d))
