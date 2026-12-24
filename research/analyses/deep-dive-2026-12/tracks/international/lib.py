import pandas as pd, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); RNG=np.random.default_rng(20261224)
def load():
    d=pd.read_csv(H+'/intl.csv',low_memory=False)
    d['scaled']=(d.move/d.exp).clip(-5,5)              # move in units of the sealed expected move
    d['ret']=np.sign(d.pct)*d.move; d['apct']=d.pct.abs()
    d['srt']=np.sign(d.pct)*d.scaled
    g=d.groupby(['market','date'])
    d['dm']=d.move-g.move.transform('mean'); d['retdm']=np.sign(d.pct)*d.dm   # day-demeaned = market-neutral proxy
    d['period']=np.where(d.date<='2026-11-30','disc','dec')
    d['stamp']=np.where(d.pct>0,d['sub'].map({'uk':.5,'fr':.4,'es':.2,'it':.2}).fillna(0),0.)  # buy taxes, EXECUTION.md
    return d
def rho_day(d,x,y,minn=3,B=2000):
    """Pooled within-day rank correlation (day-centred ranks), day bootstrap CI, within-day permutation p."""
    d=d[[ 'market','date',x,y]].dropna(); d=d[d.groupby(['market','date'])[x].transform('size')>=minn]
    if len(d)<12: return None
    k=d.groupby(['market','date'],sort=False); a=k[x].rank(); b=k[y].rank()
    m=k[x].transform('size'); a=(a-(m+1)/2)/m; b=(b-(m+1)/2)/m; code=k.ngroup().values; G=code.max()+1
    sab=np.bincount(code,a*b,G); saa=np.bincount(code,a*a,G); sbb=np.bincount(code,b*b,G)
    r=sab.sum()/np.sqrt(saa.sum()*sbb.sum())
    I=RNG.integers(0,G,(B,G)); bs=sab[I].sum(1)/np.sqrt(saa[I].sum(1)*sbb[I].sum(1))
    # permutation within day
    av,bv=a.values,b.values; P=[]
    for _ in range(1000):
        o=np.lexsort((RNG.random(len(av)),code)); o0=np.argsort(code,kind='stable'); z=np.empty(len(av)); z[o0]=bv[o]; P.append((av*z).sum())
    p=(1+np.sum(np.abs(P)>=abs((av*bv).sum())-1e-12))/1001
    return dict(rho=round(r,3),lo=round(np.nanpercentile(bs,2.5),3),hi=round(np.nanpercentile(bs,97.5),3),p=round(p,3),n=len(d),days=G)
def mean_day(d,y,B=4000):
    """Name-weighted mean, day-clustered bootstrap CI, median, hit rate, mean without the 3 largest |moves|."""
    d=d.dropna(subset=[y]); n=len(d)
    if n==0: return dict(n=0)
    c=d.groupby(['market','date']).ngroup().values; G=c.max()+1; s=np.bincount(c,d[y],G); k=np.bincount(c,minlength=G)
    w=np.bincount(c,(d[y]>0).astype(float),G); I=RNG.integers(0,G,(B,G)); bs=s[I].sum(1)/k[I].sum(1); bh=w[I].sum(1)/k[I].sum(1)
    t=d.loc[d[y].abs().sort_values().index[:-3],y].mean() if n>6 else np.nan
    q=np.nanpercentile
    return dict(mean=round(d[y].mean(),2),lo=round(q(bs,2.5),2),hi=round(q(bs,97.5),2),med=round(d[y].median(),2),drop3=round(t,2),hit=round(100*(d[y]>0).mean(),1),hlo=round(100*q(bh,2.5),1),hhi=round(100*q(bh,97.5),1),n=n,days=G)
