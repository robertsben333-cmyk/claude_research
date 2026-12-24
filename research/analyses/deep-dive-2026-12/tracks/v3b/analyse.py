"""Uncertainty, checks and the review's leads around the registered read (run_registered.py first). ~1 minute."""
import json, numpy as np, pandas as pd
import common as C
from scipy.stats import rankdata
rng = np.random.default_rng(11); B = 4000; R = {}
d, it = C.load()
d['em_fill'] = d.em.fillna(d.em_ep); d['scaled_fill'] = d.move/d.em_fill
d['strat_scaled'] = d.strat/d.em
days = sorted(d.day.unique())
cr = lambda x: rankdata(x)-(len(x)+1)/2
def suff(key, tgt, D=d):
    """per day: (sum xy, sum xx, sum yy) of centred ranks; zeros for days under 3 names (as registered)"""
    o = np.zeros((len(days), 3))
    for j, dd in enumerate(days):
        g = D[D.day == dd][[key, tgt]].dropna()
        if len(g) >= 3:
            a, b = cr(g[key]), cr(g[tgt]); o[j] = (a@b, a@a, b@b)
    return o
rho = lambda S: S[..., 0]/np.sqrt(S[..., 1]*S[..., 2])
W = rng.multinomial(len(days), np.ones(len(days))/len(days), B)
def ci(x): x = np.asarray(x, float); x = x[np.isfinite(x)]; return [round(float(np.quantile(x, q)), 3) for q in (.05, .95)]+[round(float((x > 0).mean()), 3)]
def single(k, t, D=d): S = suff(k, t, D); return dict(rho=round(float(rho(S.sum(0))), 3), lo90_hi90_pgt0=ci(rho(W@S)))
def delta(a, b, t, D=d):
    """a - b"""
    X, Y = suff(a, t, D), suff(b, t, D); return dict(delta=round(float(rho(X.sum(0))-rho(Y.sum(0))), 3), lo90_hi90_pgt0=ci(rho(W@X)-rho(W@Y)))
R['n'] = dict(names=len(d), days=len(days), days_with_3plus=int((d.groupby('day').size() >= 3).sum()), names_scaled=int(d.scaled.notna().sum()), largest_day_share=float(d.groupby('day').size().max()/len(d)))
R['rho'] = {f'{k}|{t}': single(k, t) for k in ('ep_signed', 'v3b_signed', 'parts') for t in ('scaled', 'move', 'strat')}
R['delta'] = {'registered scaled': delta('v3b_signed', 'ep_signed', 'scaled'), 'registered raw': delta('v3b_signed', 'ep_signed', 'move'),
  'parts minus E-P, scaled': delta('parts', 'ep_signed', 'scaled'), 'parts minus v3b, scaled': delta('parts', 'v3b_signed', 'scaled')}
f20 = d[d.day.isin(days[:20])]; big = d.drop(d.scaled.abs().nlargest(3).index)
d['w3'] = (d.v3b_signed-d.ep_signed).abs()
R['check'] = {'first 20 run days': delta('v3b_signed', 'ep_signed', 'scaled', f20), 'v3b on E-P scale': delta('v3b_epscale', 'ep_signed', 'scaled'),
  '7 missing expected moves filled from E-P': delta('v3b_signed', 'ep_signed', 'scaled_fill'), 'drop 3 largest moves': delta('v3b_signed', 'ep_signed', 'scaled', big),
  'traded window, raw': delta('v3b_signed', 'ep_signed', 'strat'), 'turnover >= $5m/day': delta('v3b_signed', 'ep_signed', 'scaled', d[d.dollar_vol >= 5e6]),
  'amc': delta('v3b_signed', 'ep_signed', 'scaled', d[d.session == 'amc']), 'bmo': delta('v3b_signed', 'ep_signed', 'scaled', d[d.session == 'bmo'])}
R['judges'] = {m: delta(f'v3b_{m}', f'ep_{m}', 'scaled') for m in C.MEM}
X, Y = suff('v3b_signed', 'scaled'), suff('ep_signed', 'scaled'); T = X.sum(0), Y.sum(0); obs = rho(T[0])-rho(T[1])
lo = [rho(T[0]-X[j])-rho(T[1]-Y[j]) for j in range(len(days))]; R['leave_one_day_out'] = [round(float(min(lo)), 3), round(float(max(lo)), 3)]
ok = X[:, 1] > 0; pd_ = rho(X[ok])-rho(Y[ok]); R['per_day_delta'] = dict(ranking_days=int(ok.sum()), v3b_better=int((pd_ > 0).sum()), v3b_worse=int((pd_ < 0).sum()))
# day-level label swap: exchange the two stages on whole days
s = rng.integers(0, 2, (20000, len(days))); P = s@X+(1-s)@Y; Q = (1-s)@X+s@Y; R['label_swap_two_sided_p'] = round(float((np.abs(rho(P)-rho(Q)) >= abs(obs)-1e-12).mean()), 4)
# where does the registered 30-day decision go? 7 more resolved days drawn from a Bayesian-bootstrap truth
dec = []
for _ in range(1500):
    p = rng.dirichlet(np.ones(len(days))); n = rng.choice(len(days), 7, p=p); XX, YY = np.vstack([X, X[n]]), np.vstack([Y, Y[n]])
    w = rng.multinomial(30, np.ones(30)/30, 400); dec.append((rho(w@XX)-rho(w@YY) > 0).mean())
R['decision_at_30_forecast'] = dict(p_worse=round(float(np.mean(np.array(dec) <= .1)), 3), p_none=round(float(np.mean((np.array(dec) > .1) & (np.array(dec) < .9))), 3), p_better=round(float(np.mean(np.array(dec) >= .9)), 3))
# books
def boot(x, day, f=np.mean):
    """day bootstrap of the pooled mean"""
    s_ = np.array([[x[day == q].sum(), (day == q).sum()] for q in days]); w = W@s_; return ci(w[:, 0]/np.maximum(w[:, 1], 1))
def book(m, side, col): g = d[m & (side != 0) & d[col].notna()]; r = (side[g.index]*g[col]).values; return r, g.day.values
R['book'] = {}
for s_ in ('ep', 'v3b'):
    for fl in (80, 60):
        m = d[f'{s_}_full'] & (d[f'{s_}_pct'] >= fl); o = {}
        for col in ('move', 'scaled', 'strat'):
            r, q = book(m, d[f'{s_}_side'], col); big3 = np.argsort(np.abs(r))[:-3]
            o[col] = dict(n=len(r), days=len(set(q)), hit=round(float((r > 0).mean()), 3), mean=round(float(r.mean()), 3), median=round(float(np.median(r)), 3), drop3=round(float(r[big3].mean()), 3), lo90_hi90_pgt0=boot(r, q))
        R['book'][f'{s_} >= {fl}'] = o
# Brier
g = d[(d.move != 0)]; y = (g.move > 0)*1.; b = {k: ((g[f'{k}_pup']/100-y)**2) for k in ('ep', 'v3b')}
R['brier'] = {k: round(float(v.mean()), 4) for k, v in b.items()}; R['brier'].update(coin=0.25, base_rate_up=round(float(y.mean()), 3), base_rate_brier=round(float(y.mean()*(1-y.mean())), 4),
  v3b_minus_ep=round(float((b['v3b']-b['ep']).mean()), 4), v3b_minus_ep_ci=boot((b['v3b']-b['ep']).values, g.day.values), sd_ep=round(float(g.ep_pup.std(ddof=0)), 2), sd_v3b=round(float(g.v3b_pup.std(ddof=0)), 2),
  sd_diff_ci=ci([g.loc[g.day.isin([]) | True].iloc[ix].v3b_pup.std(ddof=0)-g.iloc[ix].ep_pup.std(ddof=0) for ix in (np.concatenate([np.flatnonzero(g.day.values == days[j]) for j in np.repeat(np.arange(len(days)), w)]) for w in W[:1000])]))
# ---- leads A-F
it['t'] = np.where(it.type == 'peer', np.where(it.link.isna() | it.link.astype(str).str.lower().str.startswith('none'), 'peer_unlinked', 'peer_linked'), it.type)
types = sorted(it.t.unique()); M = it.pivot_table(index=['day', 'ticker'], columns='t', values='w', aggfunc='sum').reindex(pd.MultiIndex.from_frame(d[['day', 'ticker']])).fillna(0)[types].values
def gibbs(yy, XX, dd, n=6000, burn=1500):
    """y = day effect + sum w_t x_t + e;  w_t ~ N(mu, tau2);  returns draws of w"""
    N, K = XX.shape; Z = np.eye(len(days))[[days.index(q) for q in dd]]; w = np.zeros(K); mu = 0.; t2 = 1.; s2 = 1.; g2 = .1; A = np.zeros(len(days)); out = []
    XtX = XX.T@XX; nd = Z.sum(0)
    for k in range(n):
        r = yy-XX@w; v = 1/(nd/s2+1/g2); A = v*(Z.T@r)/s2+np.sqrt(v)*rng.standard_normal(len(days))
        V_ = np.linalg.inv(XtX/s2+np.eye(K)/t2); w = V_@(XX.T@(yy-Z@A)/s2+mu/t2)+np.linalg.cholesky(V_)@rng.standard_normal(K)
        v = 1/(K/t2+1/4); mu = v*w.sum()/t2+np.sqrt(v)*rng.standard_normal()
        t2 = (0.5+((w-mu)**2).sum()/2)/rng.gamma(1+K/2); g2 = (0.05+(A**2).sum()/2)/rng.gamma(1+len(days)/2)
        e = yy-XX@w-Z@A; s2 = (0.5+(e@e)/2)/rng.gamma(1+N/2)
        if k >= burn: out.append(w.copy())
    return np.array(out)
R['leads_model'] = {}
for lab, m, clip in (('as measured', d.em.notna(), 1e9), ('robust: scaled move clipped at 3, expected move >= 1.5%', d.em >= 1.5, 3.)):
    m = m.values; yy = np.clip(d.scaled.values[m].astype(float), -clip, clip); XX = M[m]/d.em.values[m][:, None]; w = gibbs(yy, XX, d.day.values[m]); a = w.mean(1)
    o = {'n': int(m.sum()), 'average type': [round(float(a.mean()), 2), round(float((a > 0).mean()), 2)]}
    for k, t in enumerate(types): o[t] = dict(names=int((np.abs(XX[:, k]) > 0).sum()), weight=round(float(w[:, k].mean()), 2), lo80=round(float(np.quantile(w[:, k], .1)), 2), hi80=round(float(np.quantile(w[:, k], .9)), 2), p_above_avg=round(float((w[:, k] > a).mean()), 2))
    R['leads_model'][lab] = o
# items pointing the right way, name level (net judged weight of that type vs sign of move)
R['type_direction'] = {}
for k, t in enumerate(types):
    z = (np.abs(M[:, k]) > 1e-9) & (d.move.values != 0); h = np.sign(M[z, k]) == np.sign(d.move.values[z]); R['type_direction'][t] = dict(names=int(z.sum()), right=round(float(h.mean()), 3), lo90_hi90=boot(h*1., d.day.values[z])[:2])
# C: main item of a call at >= 60
it2 = it.merge(d[['day', 'ticker', 'v3b_side', 'v3b_pct']], on=['day', 'ticker']); it2['on'] = it2.w*it2.v3b_side; mi = it2[it2.on > 0].sort_values('on').groupby(['day', 'ticker']).tail(1).set_index(['day', 'ticker'])
d['main'] = [mi.t.get((a, b_)) for a, b_ in zip(d.day, d.ticker)]
h = d[(d.v3b_pct >= 60)]; R['main_item_60'] = {}
for t, g_ in h.groupby('main'):
    r = g_.v3b_side*g_.move; R['main_item_60'][t] = dict(n=len(g_), days=g_.day.nunique(), hit=round(float((r > 0).mean()), 2), mean=round(float(r.mean()), 2), median=round(float(r.median()), 2))
c1 = h[h.main == 'mid_quarter_statement']; c0 = h[h.main != 'mid_quarter_statement']
cd = [ (lambda a, b_: (a.v3b_side*a.move).mean()-(b_.v3b_side*b_.move).mean())(*[pd.concat([x[x.day == days[j]] for j in np.flatnonzero(w) for _ in range(w[j])]) for x in (c1, c0)]) for w in W[:600]]
R['lead_C_diff_vs_other_calls'] = dict(diff=round(float((c1.v3b_side*c1.move).mean()-(c0.v3b_side*c0.move).mean()), 2), lo90_hi90_pgt0=ci(cd))
# F: judges' p_up disagreement vs side return, within-day rank correlation
R['lead_F'] = {}
for s_ in ('v3b', 'ep'):
    d[f'{s_}_sr'] = d[f'{s_}_side']*d.scaled; R['lead_F'][s_] = single(f'{s_}_pup_sd', f'{s_}_sr')
    R['lead_F'][s_+' >=60'] = single(f'{s_}_pup_sd', f'{s_}_sr', d[d[f'{s_}_pct'] >= 60])
# ---- not registered: do the two stages add up?
d['avg'] = (d.ep_signed+d.v3b_signed)/2; R['unregistered'] = {'rho of the average of both': single('avg', 'scaled')}
for lab, m in (('both >= 60, same side', (d.ep_pct >= 60) & (d.v3b_pct >= 60) & (d.ep_side == d.v3b_side)), ('E-P >= 60, v3b opposite or below 60', (d.ep_pct >= 60) & ~((d.v3b_pct >= 60) & (d.ep_side == d.v3b_side))), ('v3b >= 60, E-P opposite or below 60', (d.v3b_pct >= 60) & ~((d.ep_pct >= 60) & (d.ep_side == d.v3b_side)))):
    sd = d.v3b_side if lab.startswith('v3b') else d.ep_side
    for col in ('move', 'strat'):
        r, q = book(m, sd, col); R['unregistered'][f'{lab} | {col}'] = dict(n=len(r), days=len(set(q)), hit=round(float((r > 0).mean()), 2), mean=round(float(r.mean()), 2), median=round(float(np.median(r)), 2), lo90_hi90_pgt0=boot(r, q))
r = -d.move; R['unregistered']['short every common name, raw'] = dict(mean=round(float(r.mean()), 2), lo90_hi90_pgt0=boot(r.values, d.day.values))
for s_ in ('ep', 'v3b'):
    for sd, l in ((1, 'long'), (-1, 'short')):
        g_ = d[(d[f'{s_}_pct'] >= 60) & (d[f'{s_}_side'] == sd)]; r = sd*g_.move; R['unregistered'][f'{s_} >= 60 {l}'] = dict(n=len(g_), hit=round(float((r > 0).mean()), 2), mean=round(float(r.mean()), 2), median=round(float(r.median()), 2))
    R['unregistered'][f'{s_} share long (all)'] = round(float((d[f'{s_}_side'] == 1).mean()), 3)
json.dump(R, open(C.HERE/'results.json', 'w'), indent=1); print(json.dumps(R, indent=None).replace('}, "', '},\n "'))
