#!/usr/bin/env python3
"""The readings PREREG.md names, printed and written to results.json."""
import json, os
from collections import defaultdict
import numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ALL = json.load(open(D + '/rows.json')); rng = np.random.default_rng(56); NP = 4000
NEW = {'opus56': 'opus55', 'sonnet56': 'sonnet55'}; PANEL = ('opus5', 'opus55', 'sonnet55', 'fable51')
LAB = dict(opus5='Opus 5', opus55='Opus 5.5', sonnet55='Sonnet 5.5', fable51='Fable 5.1', opus56='Opus 5.6', sonnet56='Sonnet 5.6', fable52='Fable 5.2', astra='GPT-6-Astra', sol61='sol61')
def ranks(a): _, i, c = np.unique(a, return_inverse=True, return_counts=True); return (np.cumsum(c) - (c - 1) / 2)[i]
def pctl(v): a = np.sort(np.abs(v)); return np.sign(v) * 100 * np.searchsorted(a, np.abs(v), 'left') / len(a)
def tst(v): return float(v.mean() / (v.std(ddof=1) / len(v) ** .5)) if len(v) > 2 and v.std() > 0 else None
class S:
    """one sample: percentiles are taken inside each reference group (set), over every judged US name"""
    def __init__(s, sets, keep=lambda r: True):
        R = [r for r in ALL if r['set'] in sets and r['region'] == 'us']; s.sc = {}; js = [j for j in LAB if all(j in r['judges'] for r in R)]
        g = np.array([r['set'] for r in R]); ok = np.array([r['move'] is not None and keep(r) for r in R])
        for j in js:
            v = np.array([r['judges'][j]['s'] for r in R]); q = np.zeros(len(R))
            for x in set(g): q[g == x] = pctl(v[g == x])
            s.sc[j] = (v[ok], q[ok])
        for m in NEW: v = np.array([r['bare'][m]['s'] for r in R]); s.sc['bare_' + m] = (v[ok], pctl(v)[ok])
        def pan(n, mem): q = np.mean([s.sc[m][1] for m in mem], 0); s.sc[n] = (q, q)
        pan('panel', PANEL); pan('panel_o56', ('opus5', 'opus56', 'sonnet55', 'fable51')); pan('panel_s56', ('opus5', 'opus55', 'sonnet56', 'fable51')); pan('panel_both', ('opus5', 'opus56', 'sonnet56', 'fable51'))
        s.mv = np.array([r['move'] for r, o in zip(R, ok) if o]); d = np.array([r['day'] for r, o in zip(R, ok) if o])
        s.days = [np.where(d == x)[0] for x in sorted(set(d))]; s.n = len(s.mv)
    def cen(s, v):
        o = np.zeros(s.n)
        for i in s.days:
            if len(i) >= 3: k = ranks(v[i]); o[i] = (k - k.mean()) / len(i)
        return o
    def rho(s, j):
        x, y = s.cen(s.sc[j][0]), s.cen(s.mv); den = (x @ x * (y @ y)) ** .5; obs = x @ y / den; Y = np.tile(y, (NP, 1))
        for i in s.days: Y[:, i] = rng.permuted(Y[:, i], axis=1)
        return float(obs), float((np.sum(np.abs(Y @ x / den) >= abs(obs) - 1e-12) + 1) / (NP + 1))
    def side(s, j): return np.sign(s.sc[j][0]) * s.mv
    def top(s, j, share=20, eq=None):
        q = np.abs(s.sc[j][1])
        if eq: m = np.zeros(s.n, bool); m[np.argsort(-q, kind='stable')[:eq]] = True
        else: m = q >= 100 - share
        v = s.side(j)[m]; return dict(n=int(m.sum()), mean=float(v.mean()) if len(v) else None, hit=float((v > 0).mean()) if len(v) else None, t=tst(v)), m
    def diff(s, a, b, B=3000):
        """a minus b, day bootstrap: rho, top 20% at an equal number of names, all signs"""
        k = round(.2 * s.n); xa, xb, y = s.cen(s.sc[a][0]), s.cen(s.sc[b][0]), s.cen(s.mv); ra, rb = s.side(a), s.side(b); ma, mb = s.top(a, eq=k)[1], s.top(b, eq=k)[1]
        cols = np.array([[(u[i] @ w[i]) for u, w in ((xa, y), (xa, xa), (y, y), (xb, y), (xb, xb))] + [ra[i][ma[i]].sum(), ma[i].sum(), rb[i][mb[i]].sum(), mb[i].sum(), (ra - rb)[i].sum(), len(i)] for i in s.days])
        f = lambda c: np.array([c[..., 0] / np.sqrt(c[..., 1] * c[..., 2]) - c[..., 3] / np.sqrt(c[..., 4] * c[..., 2]), c[..., 5] / c[..., 6] - c[..., 7] / c[..., 8], c[..., 9] / c[..., 10]])
        o = f(cols.sum(0))
        with np.errstate(all='ignore'): b_ = f(cols[rng.integers(0, len(cols), (B, len(cols)))].sum(1))
        return {n: dict(d=float(o[i]), lo=float(np.nanpercentile(b_[i], 2.5)), hi=float(np.nanpercentile(b_[i], 97.5))) for i, n in enumerate(('rho', f'top{k}', 'all_signs'))} | dict(shared_top=int((ma & mb).sum()), k=k)
f = lambda x, s='+.2f': '   -  ' if x is None else format(x, s)
def main():
    res = {}
    SM = [('A+B', S('AB')), ('A', S('A')), ('B', S('B')), ('A+B named', S('AB', lambda r: not r['anon'])), ('C', S('C')), ('C v3', S('C', lambda r: r['version'] == 'us-panel.v3')), ('C v2', S('C', lambda r: r['version'] == 'us-panel.v2')), ('C Nov', S('C', lambda r: r['day'] >= '2026-11'))]
    for n, s in SM:
        res[n] = R = dict(n=s.n, days=len(s.days), short_all=float(-s.mv.mean()), judges={}); print(f'\n=== {n}: {s.n} resolved US names, {len(s.days)} days; short everything {-s.mv.mean():+.2f}%')
        for j in s.sc:
            r, p = s.rho(j); t20, t30, t10 = (s.top(j, x)[0] for x in (20, 30, 10)); v = s.side(j)[s.sc[j][0] != 0]
            R['judges'][j] = dict(rho=r, p=p, top10=t10, top20=t20, top30=t30, all=dict(n=len(v), mean=float(v.mean()) if len(v) else None, hit=float((v > 0).mean()) if len(v) else None, t=tst(v)))
            print(f"  {LAB.get(j, j):14s} rho {r:+.3f} p {p:.3f} | top20 {t20['n']:3d} {f(t20['mean'])}% {f(t20['hit'], '.0%')} t {f(t20['t'])} | top10 {t10['n']:3d} {f(t10['mean'])}% | top30 {t30['n']:3d} {f(t30['mean'])}% | all {f(v.mean() if len(v) else None)}% {f((v > 0).mean() if len(v) else None, '.0%')}")
        R['diff'] = {}
        for a, b in [('opus56', 'opus55'), ('sonnet56', 'sonnet55'), ('panel_o56', 'panel'), ('panel_s56', 'panel'), ('panel_both', 'panel')]:
            x = R['diff'][a] = s.diff(a, b); print(f'  {a} - {b}: ' + ' | '.join(f"{k} {v['d']:+.3f} [{v['lo']:+.2f}, {v['hi']:+.2f}]" for k, v in x.items() if isinstance(v, dict)) + f" | shared top {x['shared_top']}/{x['k']}")
    print('\n=== scale and agreement, all judged US names')
    for n, sets in (('A+B', 'AB'), ('C', 'C')):
        R = [r for r in ALL if r['set'] in sets and r['region'] == 'us']; js = [j for j in LAB if all(j in r['judges'] for r in R)]; V = {j: np.array([r['judges'][j]['s'] for r in R]) for j in js}; K = {j: ranks(V[j]) for j in js}
        res[n]['scale'] = {}; print(n, len(R))
        for j in js:
            a = np.abs(V[j]); p = np.array([r['judges'][j]['p'] for r in R]); c = {k: float(np.corrcoef(K[j], K[k])[0, 1]) for k in js}; res[n]['scale'][j] = dict(median=float(np.median(a)), p80=float(np.quantile(a, .8)), p90=float(np.quantile(a, .9)), p_up_sd=float(p.std()), long=float((V[j] > 0).mean()), zero=int((a == 0).sum()), corr=c)
            print(f"  {LAB[j]:12s} median {np.median(a):.2f} p80 {np.quantile(a, .8):.2f} p90 {np.quantile(a, .9):.2f} max {a.max():.1f} long {(V[j] > 0).mean():.0%} p_up sd {p.std():.1f} | corr " + ' '.join(f'{k} {v:.2f}' for k, v in c.items()))
    print('\n=== outside the US (set A), all signs'); X = [r for r in ALL if r['region'] != 'us']; res['ex_us'] = {}
    for j in LAB:
        if all(j in r['judges'] for r in X):
            v = np.array([np.sign(r['judges'][j]['s']) * r['move'] for r in X if r['judges'][j]['s']]); res['ex_us'][j] = dict(n=len(v), mean=float(v.mean()), hit=float((v > 0).mean())); print(f'  {LAB[j]:12s} n {len(v)} mean {v.mean():+.2f}% right {(v > 0).mean():.0%}')
    json.dump(res, open(D + '/results.json', 'w'), indent=1)
main()
