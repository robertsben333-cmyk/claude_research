import numpy as np,pandas as pd
rng=np.random.default_rng(20261224)
def dayboot(d,f,B=2000):
    """day-cluster bootstrap of f(frame); returns point, 2.5%, 97.5%, share of draws <=0"""
    g=[x for _,x in d.groupby('run_date')]; n=len(g); p=f(d)
    r=np.array([f(pd.concat([g[i] for i in rng.integers(0,n,n)])) for _ in range(B)])
    return p,np.nanpercentile(r,2.5),np.nanpercentile(r,97.5),np.nanmean(r<=0)
def wd_rank(d,c):
    return d.groupby('run_date')[c].rank(pct=True)-d.groupby('run_date')[c].rank(pct=True).groupby(d.run_date).transform('mean')
def wdrho(d,a,b):
    x,y=wd_rank(d,a),wd_rank(d,b); return (x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum())
def bootsum(num,den,day,B=4000):
    """ratio of sums, day bootstrap (fast)"""
    g=pd.DataFrame(dict(n=np.asarray(num,float),d=np.asarray(den,float),k=np.asarray(day))).groupby('k').sum(); a=g.values; i=rng.integers(0,len(a),(B,len(a)))
    s=a[i].sum(axis=1); r=s[:,0]/s[:,1]; return a[:,0].sum()/a[:,1].sum(),*np.percentile(r,[2.5,97.5])
def fmt(t,k=3): return f'{t[0]:+.{k}f} [{t[1]:+.{k}f}, {t[2]:+.{k}f}]'

def _rs(d,a,b):
    x,y=wd_rank(d,a).values,wd_rank(d,b).values
    return pd.DataFrame(dict(xy=x*y,xx=x*x,yy=y*y,k=d.run_date.values)).groupby('k').sum().values
def rhoCI(d,a,b='A',minus=None,B=4000):
    """within-day rho (pooled centred ranks) with a day bootstrap; minus = a second predictor for a paired difference"""
    P=_rs(d,a,b); i=rng.integers(0,len(P),(B,len(P))); f=lambda s:s[...,0]/np.sqrt(s[...,1]*s[...,2])
    p=f(P.sum(0)); r=f(P[i].sum(1))
    if minus: Q=_rs(d,minus,b); p=p-f(Q.sum(0)); r=r-f(Q[i].sum(1))
    return p,*np.percentile(r,[2.5,97.5]),(r<=0).mean()
