"""Is the expectations failure just the run-up regime? E-P's whole panel for the run-up; v3b names for the partial."""
import numpy as np, pandas as pd, common as C, json
from scipy.stats import rankdata
rng = np.random.default_rng(3); cr = lambda x: rankdata(x)-(len(x)+1)/2
def prep(D, cols): return [np.column_stack([cr(g[c]) for c in cols]) for _, g in D.dropna(subset=cols).groupby('day') if len(g) >= 3]
def boot(D, cols, f, n=2000):
    P = prep(D, cols); o = f(np.vstack(P)); b = [f(np.vstack([P[i] for i in rng.integers(0, len(P), len(P))])) for _ in range(n)]
    return [round(float(o), 3)]+[round(float(x), 3) for x in (*np.quantile(b, [.05, .95]), np.mean(np.array(b) > 0))]+[f'{sum(map(len, P))} names {len(P)} days']
corr = lambda M: np.corrcoef(M.T)[0, 1]
def partial(M): c = np.corrcoef(M.T); return (c[0, 1]-c[0, 2]*c[1, 2])/np.sqrt((1-c[0, 2]**2)*(1-c[1, 2]**2))
p = C.panel.reset_index().rename(columns={'run_date': 'day'}); p['scaled'] = p.mv_close/p.expected_move; R = {}
for lab, m in (('v2', p['sample'] == 'v2'), ('v3_dev 10-29..11-12', p['sample'] == 'v3_dev'), ('v3 from 11-13', p.day >= '2026-11-13'), ('all v3', p['sample'] != 'v2')):
    for k in ('run_up_20d', 'run_up_5d'): R[f'{k} vs scaled move, {lab}'] = boot(p[m], [k, 'scaled'], corr)
d, it = C.load(); d['ru20'] = C.panel.run_up_20d.reindex(pd.MultiIndex.from_frame(d[['day', 'ticker']])).values
e = it[it.type == 'expectations'].groupby(['day', 'ticker']).w.sum(); d['exp'] = e.reindex(pd.MultiIndex.from_frame(d[['day', 'ticker']])).fillna(0).values
R['expectations vs scaled, given run-up'] = boot(d, ['exp', 'scaled', 'ru20'], partial); R['run-up vs scaled, given expectations'] = boot(d, ['ru20', 'scaled', 'exp'], partial)
R['v3b call vs scaled, given run-up'] = boot(d, ['v3b_signed', 'scaled', 'ru20'], partial); R['E-P call vs scaled, given run-up'] = boot(d, ['ep_signed', 'scaled', 'ru20'], partial)
R['v3b call vs run-up'] = boot(d, ['v3b_signed', 'ru20'], corr); R['E-P call vs run-up'] = boot(d, ['ep_signed', 'ru20'], corr)
json.dump(R, open(C.HERE/'runup.json', 'w'), indent=1); [print(k, v) for k, v in R.items()]
