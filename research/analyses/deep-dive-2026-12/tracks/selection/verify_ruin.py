"""Own version of S6: chance of ever being at or below half within 250 run days, net edge per dollar set to a value.
Differs from the track: (1) names on one day share a common shock (rho), (2) pools shown apart, (3) December days as a third book shape."""
import numpy as np,pandas as pd,sys,os,io,contextlib
H=os.path.dirname(os.path.abspath(__file__)); sys.argv=['x','v3_dec']
with contextlib.redirect_stdout(io.StringIO()): exec(open(H+'/verify_own.py').read())
rng=np.random.default_rng(11); N,T=5000,250
def W(e,name):
    M=[np.sort(rule(g.panel_pct.values,name))[::-1] for _,g in e.groupby('run_date')]; w=np.zeros((len(M),15))
    for i,m in enumerate(M): m=m[m>0]; w[i,:len(m)]=m
    return w
def ruin(w,pool,rho,edges):
    z=(pool-pool.mean())/100; srt=np.sort(z); I=rng.integers(0,len(w),(N,T)); 
    from scipy.stats import norm
    c=rng.standard_normal((N,T)); r=np.zeros((N,T))
    for j in range(15):
        if not w[:,j].any(): break
        u=norm.cdf(np.sqrt(rho)*c+np.sqrt(1-rho)*rng.standard_normal((N,T))); r+=w[I,j]*srt[np.minimum((u*len(srt)).astype(int),len(srt)-1)]
    ex=w.sum(1)[I]; o=[]
    for g in edges:
        k=np.cumsum(np.log1p(np.maximum(r+g/100*ex,-.999)),1); o.append(f'{(k.min(1)<=np.log(.5)).mean():.0%} x{np.exp(np.median(k[:,-1])):.2f}')
    return o
# realised same-day correlation of signed returns at >=60: pairwise product over variance
v3=d[d['sample']!='v2']; q=v3[v3.panel_pct>=60]; y=q.y-q.y.mean(); num=den=0
for _,g in y.groupby(q.run_date): num+=g.sum()**2-(g**2).sum(); den+=len(g)*(len(g)-1)
print('same-day correlation of signed returns at >=60, v3 incl. December: %.3f'%(num/den/y.var()))
disc=d[d['sample']!='v3_dec']; e3=d[d['sample'].isin(['v3_dev','v3_nov'])&~d.ref]; eD=d[(d['sample']=='v3_dec')&~d.ref]
pools={'all 560 discovery':disc.y.values,'>=70 discovery':disc[disc.panel_pct>=70].y.values,'>=70 v3 incl. December':v3[v3.panel_pct>=70].y.values}
for pk,p in pools.items(): print(f'pool {pk}: n {len(p)} sd {p.std():.1f} min {p.min():.0f}')
print('columns: net edge per dollar 0 / +0.5 / +1; cell = P(ever at half) and median multiple')
for days,e in (('book shapes of the 23 v3 days',e3),('book shapes of the 14 December days',eD)):
    for pk,p in pools.items():
        for rho in ((0,.1) if pk!='>=70 discovery' else (0,)):
            for n in ('live','live_half','eq70_20','eq70_10'):
                w=W(e,n); print(f'{days} | {pk} | rho {rho} | {n:9s} exposure {w.sum(1).mean():.0%} | '+' | '.join(ruin(w,p,rho,(0,.5,1.))))
