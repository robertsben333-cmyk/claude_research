"""Shared loading, book rules and day bootstrap. Discovery rows only (run days up to 2026-11-30)."""
import os, json, glob
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/../../../../..')
SEED = 20261224; B = 10000

def noborrow():
    """(run_date, ticker) refused as 'not shortable at Alpaca' in the plans of run days up to 30 Nov."""
    s = set()
    for f in glob.glob(R + '/research/2026/1[01]/*/edge-panel/alpaca-plan.json'):
        day = f.split('/')[-3]; assert day <= '2026-11-30'
        for r in json.load(open(f)).get('rejected') or []:
            if 'not shortable' in (r.get('reason') or ''): s.add((day, r['ticker']))
    return s

def load(path=None):
    d = pd.read_csv(path or H + '/../../data/panel_discovery.csv')
    if path is None: assert d.run_date.max() <= '2026-11-30'
    nb = noborrow()
    d['noborrow'] = [(a, b) in nb or (s == -1 and str(x) == 'False')
                     for a, b, s, x in zip(d.run_date, d.ticker, d.panel_side, d.shortable)]
    d['era'] = np.where(d['sample'] == 'v2', 'v2', 'v3')
    d['ret'] = d.ret_strategy
    return d

def fill(budget, caps, w):
    """Water-filling, the same as alpaca_trade.allocate."""
    n = len(caps); a = np.zeros(n); left = budget; op = [i for i in range(n) if w[i] > 0]
    while op and left > 1e-12:
        t = sum(w[i] for i in op); sh = {i: left * w[i] / t for i in op}
        hit = [i for i in op if caps[i] <= sh[i] + 1e-12]
        if not hit:
            for i in op: a[i] = sh[i]
            break
        for i in hit: a[i] = caps[i]; left -= caps[i]
        op = [i for i in op if i not in hit]
    return a

def book(g, lo=80, hi=101, zero=60, weight='linear', cap=.5, gross=1., topup=False, side=0,
         topn=None, equity=None):
    """Weights (fractions of equity) for one day's rows g. equity: applies the 1%-of-turnover cap."""
    w = np.zeros(len(g)); p = g.panel_pct.values
    ok = (p >= lo) & (p < hi) & ((side == 0) | (g.panel_side.values == side))
    if topn is not None:
        idx = np.where(ok)[0]; idx = idx[np.argsort(-p[idx])][:topn]; ok = np.zeros(len(g), bool); ok[idx] = True
    adv = np.ones(len(g)) if equity is None else np.nan_to_num(.01 * g.dollar_vol.values / equity, nan=0.)
    i = np.where(ok)[0]
    if len(i):
        if weight == 'linear': ww = p[i] - zero
        elif weight == 'equal': ww = np.ones(len(i))
        elif weight == 'invvol':
            em = g.expected_move.values[i].astype(float); em = np.where(np.isnan(em), 9., em); ww = 1 / np.maximum(em, 3)
        w[i] = fill(gross, np.minimum(cap, adv[i]), ww)
    if topup and len(i) <= 1:
        j = np.where((p >= 70) & (p < 80))[0]
        if len(j):
            c = .25 if len(i) == 1 else .33
            w[j] = fill(gross - w.sum(), np.minimum(c, adv[j]), np.ones(len(j)))
    return w

def daily(d, tradable=True, **k):
    """Gross daily book return (fraction), gross exposure, names, per run day. No name = 0."""
    out = []
    for day, g in d.groupby('run_date'):
        if tradable: g = g[~g.noborrow]
        w = book(g, **k); out.append((day, (w * g.ret.values).sum() / 100, w.sum(), (w > 0).sum()))
    return pd.DataFrame(out, columns=['day', 'r', 'expo', 'n']).set_index('day')

def bmean(x, rng=None, b=B):
    rng = rng or np.random.default_rng(SEED); x = np.asarray(x); i = rng.integers(0, len(x), (b, len(x)))
    m = x[i].mean(1); return x.mean(), *np.percentile(m, [2.5, 97.5]), (m <= 0).mean()

def names_ci(d, mask, col='ret', b=B):
    """Per-name mean with a bootstrap over days."""
    rng = np.random.default_rng(SEED); g = d.assign(m=mask).groupby('run_date')
    s = g.apply(lambda x: x.loc[x.m, col].sum()).values; n = g.m.sum().values
    i = rng.integers(0, len(s), (b, len(s))); den = n[i].sum(1); m = np.where(den > 0, s[i].sum(1) / np.maximum(den, 1), np.nan)
    return s.sum() / n.sum(), *np.nanpercentile(m, [2.5, 97.5])

def dd(r):
    e = np.concatenate([[1], np.cumprod(1 + np.maximum(r, -1))]); return (e / np.maximum.accumulate(e) - 1).min()
