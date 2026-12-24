"""Three literature claims checked on the DISCOVERY file only (no December). Day bootstrap, 500 draws, seed 1.
1 effective votes of four judges  2 bullish tilt + trend chasing  3 log-odds pooling and extremising of p_up
4 are winners easier to call than losers (panel_pct >= 80, traded window, gross).
Target: mv_close (sign of the close-to-close move). Nothing here was tuned."""
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); M=['opus5','opus55','sonnet55','fable51']
d=pd.read_csv(H+'/../data/panel_discovery.csv')
tr=lambda c:d[c].astype(str).str.lower().isin(['true','1','1.0'])
d=d[~tr('pending')&~tr('duplicate_event')&d.mv_close.notna()&(d.mv_close!=0)]
d=d.dropna(subset=[f'ep_{m}_{k}' for m in M for k in('pct_signed','p_up')]).copy()
def boot(x,f,n=500):
    r=np.random.default_rng(1); g=[v for _,v in x.groupby('run_date')]; o=[]
    for _ in range(n):
        o.append(f(pd.concat([g[i] for i in r.integers(0,len(g),len(g))])))
    return np.nanpercentile(o,[2.5,97.5])
def show(l,x,f,n=500): a=boot(x,f,n); print(f'  {l:58s} {f(x):+.3f}  [{a[0]:+.3f}, {a[1]:+.3f}]')
def mpc(A): c=np.corrcoef(np.asarray(A,float).T); return c[np.triu_indices(4,1)].mean()
S=[f'ep_{m}_pct_signed' for m in M]; P=[f'ep_{m}_p_up' for m in M]
def neff(r): return 4/(1+3*r)
def wrong(x): u=(x.mv_close>0).values[:,None]; return ((x[S].values>0)!=u).astype(float)
def pool(x,a=1,how='log'):
    p=np.clip(x[P].values/100,.02,.98)
    if how=='mean': return p.mean(1)
    l=np.log(p/(1-p)).mean(1)*a; return 1/(1+np.exp(-l))
def brier(x,a=1,how='log'): return ((pool(x,a,how)-(x.mv_close>0))**2).mean()
def wdr(x,a,b):
    z=x[[a,b,'run_date']].dropna(); z=z.groupby('run_date').filter(lambda g:len(g)>=5)
    if len(z)<10: return np.nan
    r=z.groupby('run_date')[[a,b]].rank(pct=True)-z.groupby('run_date')[[a,b]].rank(pct=True).groupby(z.run_date).transform('mean')
    return np.corrcoef(r[a],r[b])[0,1]
for nm,x in(('v2 (to 10-28)',d[d['sample']=='v2']),('v3 (10-29..11-30)',d[d['sample']!='v2'])):
    up=(x.mv_close>0); print(f'\n{nm}: n={len(x)} names, {x.run_date.nunique()} days, up share {up.mean():.3f}')
    show('mean pairwise corr of signed percentiles',x,lambda z:mpc(z[S]))
    show('mean pairwise corr of right/wrong',x,lambda z:mpc(wrong(z)))
    show('effective votes out of 4 (right/wrong)',x,lambda z:neff(mpc(wrong(z))))
    hit=1-wrong(x).mean(0); print('  hit per judge ',{m:round(float(h),3) for m,h in zip(M,hit)})
    show('all four same sign: share of names',x,lambda z:(abs(np.sign(z[S].values).sum(1))==4).mean())
    show('hit when all four agree',x,lambda z:(lambda q:((q[S[0]]>0)==(q.mv_close>0)).mean())(z[abs(np.sign(z[S].values).sum(1))==4]))
    show('panel long share minus realised up share',x,lambda z:(z.panel_side>0).mean()-(z.mv_close>0).mean())
    show('mean p_up/100 minus realised up share',x,lambda z:z[P].values.mean()/100-(z.mv_close>0).mean())
    for w in('run_up_5d','run_up_20d'): show(f'within-day rho panel_pct_signed vs {w}',x,lambda z,w=w:wdr(z,'panel_pct_signed',w))
    print('  Brier: 50% =0.250; single judges',[round(float((((x[p]/100)-up)**2).mean()),4) for p in P])
    print('  Brier: mean %.4f  log-odds mean %.4f  extremised x1.73 %.4f  x0 = 0.2500  sd of pooled p %.3f'%(brier(x,how='mean'),brier(x),brier(x,3**.5),pool(x).std()))
    show('Brier change, log-odds mean -> x1.73',x,lambda z:brier(z,3**.5)-brier(z))
    show('Brier change, avg single judge -> log-odds mean',x,lambda z:brier(z)-np.mean([float((((z[p]/100)-(z.mv_close>0))**2).mean()) for p in P]))
    t=x[(x.panel_pct>=80)&x.ret_strategy.notna()]
    for sd,l in((1,'long'),(-1,'short')):
        q=t[t.panel_side==sd]; b=boot(q,lambda z:z.ret_strategy.mean(),500); r=np.sort(q.ret_strategy)
        print(f'  panel_pct>=80 {l:5s} n {len(q)} / {q.run_date.nunique()} days  mean {r.mean():+.2f}% [{b[0]:+.2f}, {b[1]:+.2f}]  median {np.median(r):+.2f}  hit {(r>0).mean():.2f}  without 3 largest moves {q.ret_strategy[q.ret_strategy.abs().rank(ascending=False)>3].mean():+.2f}')
