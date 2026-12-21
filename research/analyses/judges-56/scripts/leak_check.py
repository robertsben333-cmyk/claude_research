#!/usr/bin/env python3
"""Not in PREREG.md, added after the no-evidence control ranked set A+B for Sonnet 5.6: does each
5.6 judge's within-day rank survive removing what it says without evidence?"""
import json, os
import numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ALL = json.load(open(D + '/rows.json')); rng = np.random.default_rng(1)
def rk(a): _, i, c = np.unique(a, return_inverse=True, return_counts=True); return (np.cumsum(c) - (c - 1) / 2)[i]
def cen(v, days):
    o = np.zeros(len(v))
    for i in days:
        if len(i) >= 3: k = rk(v[i]); o[i] = (k - k.mean()) / len(i)
    return o
cor = lambda a, b: float(a @ b / ((a @ a) * (b @ b)) ** .5)
def p_of(x, y, days, n=4000):
    Y = np.tile(y, (n, 1))
    for i in days: Y[:, i] = rng.permuted(Y[:, i], axis=1)
    return float((np.sum(np.abs(Y @ x) >= abs(x @ y) - 1e-12) + 1) / (n + 1))
for lab, sets in (('A+B', 'AB'), ('A', 'A'), ('B', 'B'), ('C', 'C')):
    R = [r for r in ALL if r['set'] in sets and r['region'] == 'us' and r['move'] is not None]; d = np.array([r['day'] for r in R]); days = [np.where(d == x)[0] for x in sorted(set(d))]; y = cen(np.array([r['move'] for r in R]), days)
    for m in ('opus56', 'sonnet56'):
        x = cen(np.array([r['judges'][m]['s'] for r in R]), days); b = cen(np.array([r['bare'][m]['s'] for r in R]), days); e = x - b * (x @ b) / (b @ b); mv = np.array([r['move'] for r in R]); bs = np.array([r['bare'][m]['s'] for r in R]); q = np.abs(bs) >= 0.3
        print(f"{lab:4s} {m:9s} judge {cor(x, y):+.3f} | bare {cor(b, y):+.3f} (p {p_of(b, y, days):.3f}) | judge with bare removed {cor(e, y):+.3f} (p {p_of(e, y, days):.3f}) | judge~bare {cor(x, b):+.2f} | bare calls n {q.sum()} right {(np.sign(bs) * mv > 0)[q].mean():.0%}, short {(bs[q] < 0).mean():.0%}")
