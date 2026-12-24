"""Unregistered follow-ups on what analyse.py turned up. Every variant tried is printed."""
import json, numpy as np, pandas as pd, common as C
from scipy.stats import rankdata
rng = np.random.default_rng(5); d, it = C.load(); days = sorted(d.day.unique()); W = rng.multinomial(len(days), np.ones(len(days))/len(days), 4000)
q = C.panel.reindex(pd.MultiIndex.from_frame(d[['day', 'ticker']])); d['ru20'] = q.run_up_20d.values; d['ru5'] = q.run_up_5d.values; d['pct_sd'] = q.panel_pct_sd.values
cr = lambda x: rankdata(x)-(len(x)+1)/2; rho = lambda S: S[..., 0]/np.sqrt(S[..., 1]*S[..., 2])
def suff(a, b, D):
    o = np.zeros((len(days), 3))
    for j, dd in enumerate(days):
        g = D[D.day == dd][[a, b]].dropna()
        if len(g) >= 3: x, y = cr(g[a]), cr(g[b]); o[j] = (x@y, x@x, y@y)
    return o
ci = lambda x: [round(float(v), 3) for v in (*np.nanquantile(x, [.05, .95]), np.nanmean(np.asarray(x) > 0))]
one = lambda a, b, D=d: (round(float(rho(suff(a, b, D).sum(0))), 3), ci(rho(W@suff(a, b, D))))
R = {}
# decision forecast if the two stages were equal from here on (remaining days have stage labels flipped at random)
X, Y = suff('v3b_signed', 'scaled', d), suff('ep_signed', 'scaled', d); dec = []
for _ in range(1500):
    n = rng.integers(0, len(days), 7); s = rng.integers(0, 2, 7)[:, None]; XX = np.vstack([X, s*X[n]+(1-s)*Y[n]]); YY = np.vstack([Y, (1-s)*X[n]+s*Y[n]])
    w = rng.multinomial(30, np.ones(30)/30, 400); dec.append((rho(w@XX)-rho(w@YY) > 0).mean())
dec = np.array(dec); R['decision at 30 if equal from now on: P(worse), P(no difference), P(better)'] = [round(float(v), 3) for v in ((dec <= .1).mean(), ((dec > .1) & (dec < .9)).mean(), (dec >= .9).mean())]
# expectations items
tw = it.pivot_table(index=['day', 'ticker'], columns='type', values='w', aggfunc='sum').reindex(pd.MultiIndex.from_frame(d[['day', 'ticker']])).fillna(0)
d['tot'] = tw.sum(axis=1).values
R['v3b mean judged sum'] = one('tot', 'scaled'); d['epsum'] = d[[f'ep_{m}_imp' for m in C.MEM]].mean(axis=1); R['E-P mean judged sum'] = one('epsum', 'scaled')
R['share of absolute judged weight'] = (it.assign(a=it.w.abs()).groupby('type').a.sum()/it.w.abs().sum()).round(3).sort_values(ascending=False).head(6).to_dict()
for t in tw:
    d['x'] = d.tot-tw[t].values; d['only'] = tw[t].values; R[f'v3b sum without {t}'] = one('x', 'scaled')
d['exp'] = tw['expectations'].values
R['expectations items alone'] = one('exp', 'scaled'); R['expectations items alone, raw'] = one('exp', 'move'); R['expectations alone, traded window'] = one('exp', 'strat')
z = d[d.exp != 0]; R['expectations: positive items, share of names / mean move; negative'] = [(int((z.exp*s > 0).sum()), round(float(z[z.exp*s > 0].move.mean()), 2), round(float(z[z.exp*s > 0].move.median()), 2)) for s in (1, -1)]
R['expectations vs 20d run-up'] = one('exp', 'ru20'); R['20d run-up vs scaled move'] = one('ru20', 'scaled')
for a, b in ((0, 10), (10, 19), (19, 23)): R[f'expectations alone, run days {a+1}-{b}'] = one('exp', 'scaled', d[d.day.isin(days[a:b])])[0]
# F
for s in ('v3b', 'ep'):
    d['sr'] = d[f'{s}_side']*d.scaled; d['hit'] = (d[f'{s}_side']*d.move > 0)*1.; k = f'{s}_pup_sd'
    R[f'F {s}: p_up sd vs being right'] = one(k, 'hit'); R[f'F {s}: p_up sd vs |scaled move|'] = one(k, 'ab', d.assign(ab=d.scaled.abs())); R[f'F {s}: p_up sd vs panel_pct'] = one(k, f'{s}_pct')
    r = d.groupby('day')[k].rank(pct=True); 
    for lab, m in (('low third', r <= 1/3), ('high third', r > 2/3)): g = d[m]; R[f'F {s} {lab}: n, hit, mean, median side return'] = [len(g), round(float(g.hit.mean()), 2), round(float((g[f'{s}_side']*g.move).mean()), 2), round(float((g[f'{s}_side']*g.move).median()), 2)]
# agreement filter on E-P's calls
same = d.ep_side == d.v3b_side
for fl in (60, 80):
    for lab, conf in (('v3b >= 60 same side', same & (d.v3b_pct >= 60)), ('v3b same side, any size', same), ('v3b >= 80 same side', same & (d.v3b_pct >= 80))):
        for col in ('strat', 'move'):
            m = (d.ep_pct >= fl) & d[col].notna(); r = d.ep_side*d[col]; a, b = m & conf, m & ~conf
            s_ = np.array([[r[a & (d.day == y)].sum(), (a & (d.day == y)).sum(), r[b & (d.day == y)].sum(), (b & (d.day == y)).sum()] for y in days]); w = W@s_
            with np.errstate(all='ignore'): df = w[:, 0]/w[:, 1]-w[:, 2]/w[:, 3]
            f = lambda k: [int(k.sum()), round(float((r[k] > 0).mean()), 2), round(float(r[k].mean()), 2), round(float(r[k].median()), 2), round(float(r[k][r[k].abs().sort_values().index[:-3]].mean()), 2)]
            R[f'E-P >= {fl} | {lab} | {col}: confirmed, not [n, hit, mean, median, drop3], diff ci'] = [f(a), f(b), ci(df)]
json.dump(R, open(C.HERE/'followup.json', 'w'), indent=1)
for k, v in R.items(): print(k, v)
