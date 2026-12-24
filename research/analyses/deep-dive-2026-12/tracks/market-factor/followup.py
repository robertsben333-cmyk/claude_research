"""Follow-ups: size of the day factor with an interval, sector pairs, does the day's average view help, breadth, sector caps.
Discovery file only. Run: python3 followup.py"""
import os, itertools, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); rng=np.random.default_rng(11)
d=pd.read_csv(os.path.join(H,'../../data/panel_discovery.csv')); assert d.run_date.max()<'2026-12-01'
d=d[d.mv_strategy.notna()].copy(); d['s']=d.panel_side; d['era']=np.where(d['sample']=='v2','v2','v3'); d['r']=d.s*d.mv_strategy; d['w']=d.mv_strategy.clip(-25,25); d['rw']=d.s*d.w
d['e']=d.w-d.w.mean(); V=(d.e**2).mean()
def ci(v): return '[%+.3f,%+.3f]'%tuple(np.nanpercentile(v,[2.5,97.5]))
print('== 1. pair correlations of clipped moves (same day), day bootstrap')
P={k:g for k,g in d.groupby('run_date')}
def pairs(g,kind):
    S=n=0
    for a,b in itertools.combinations(range(len(g)),2):
        ss=g.sector.iloc[a]==g.sector.iloc[b]; ii=g.industry.iloc[a]==g.industry.iloc[b]
        if kind=='all' or (kind=='same sector' and ss) or (kind=='other sector' and not ss) or (kind=='same industry' and ii): S+=g.e.iloc[a]*g.e.iloc[b]; n+=1
    return S,n
for kind in('all','other sector','same sector','same industry'):
    A=np.array([pairs(g,kind) for g in P.values()]); i=rng.integers(0,len(A),(4000,len(A))); b=A[i].sum(1); print(f'  {kind:14} corr {A[:,0].sum()/A[:,1].sum()/V:+.3f} {ci(b[:,0]/b[:,1]/V)} ({int(A[:,1].sum())} pairs, {(A[:,1]>0).sum()} days)')
print(f'  single-name sd (clipped) {V**.5:.1f}%')
print('== 2. does the average view on the OTHER names of the day predict a name, beyond its own score?')
g=d.groupby('run_date').panel_pct_signed; n=g.transform('size'); d['o']=(g.transform('sum')-d.panel_pct_signed)/(n-1); d=d[n>=8].copy()
def ols(x):
    X=np.c_[np.ones(len(x)),x.panel_pct_signed/50,x.o/10]; return np.linalg.lstsq(X,x.w.values,rcond=None)[0]
for l,x in(('all',d),('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    G=[y for _,y in x.groupby('run_date')]; o=ols(x); B=np.array([ols(pd.concat([G[j] for j in rng.integers(0,len(G),len(G))])) for _ in range(800)])
    print(f'  {l}: own score (per 50 pts) {o[1]:+.2f} {ci(B[:,1])}; others mean (per 10 pts) {o[2]:+.2f} {ci(B[:,2])} ({len(x)} names {len(G)} days)')
    for t in(60,70,80):
        q=x[x.panel_pct>=t]; ag=np.sign(q.o)==q.s; da,db=q[ag].groupby('run_date').r.mean(),q[~ag].groupby('run_date').r.mean()
        qs=q.assign(ag=ag); D=sorted(q.run_date.unique()); T=qs.groupby(['run_date','ag']).r.agg(['sum','size']).unstack(fill_value=0).reindex(D).fillna(0)
        f=lambda i:(T['sum'][True].values[i].sum()/max(T['size'][True].values[i].sum(),1)-T['sum'][False].values[i].sum()/max(T['size'][False].values[i].sum(),1))
        bb=[f(rng.integers(0,len(D),len(D))) for _ in range(3000)]
        print(f'    >={t}: side agrees with the rest of the day {q.r[ag].mean():+.2f} (n{ag.sum()}, median {q.r[ag].median():+.2f}, right {(q.r[ag]>0).mean():.0%}) against {q.r[~ag].mean():+.2f} (n{(~ag).sum()}, median {q.r[~ag].median():+.2f}, right {(q.r[~ag]>0).mean():.0%}); gap {f(np.arange(len(D))):+.2f} {ci(bb)}')
print('== 3. day-demeaning the SIGNAL: pooled rank correlation and a same-size book')
for l,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    x=x.copy(); x['dm']=x.panel_pct_signed-x.o; 
    print(f'  {l} rho raw {x.panel_pct_signed.corr(x.w,method="spearman"):+.3f} demeaned {x.dm.corr(x.w,method="spearman"):+.3f}',end=' ')
    for t in(60,80):
        q=x[x.panel_pct>=t]; q2=x.assign(a=x.dm.abs()).nlargest(len(q),'a'); print(f'| >={t} (n{len(q)}) raw {q.r.mean():+.2f}, demeaned pick {(np.sign(q2.dm)*q2.mv_strategy).mean():+.2f}, overlap {len(q.index.intersection(q2.index))}',end=' ')
    print()
print('== 4. breadth: daily book on equity, equal weight, per-name cap; idle cash earns 0')
def eq(x,t,cap): q=x[x.panel_pct>=t]; a=q.groupby('run_date').r.agg(['sum','size']); return (a['sum']*np.minimum(1/a['size'],cap)).reindex(sorted(x.run_date.unique())).fillna(0)
for l,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    ref=eq(x,80,.5).values
    for t,cap in((80,.5),(80,.25),(70,.33),(70,.25),(60,.25),(60,.2),(50,.2)):
        v=eq(x,t,cap).values; sh=lambda a:a.mean()/a.std(ddof=1); I=rng.integers(0,len(v),(3000,len(v))); bb=[sh(v[i])-sh(ref[i]) for i in I]; m=[v[i].mean() for i in I]
        print(f'  {l} >={t} cap {cap:.0%}: mean {v.mean():+.2f} {ci(m)} sd {v.std(ddof=1):.2f} mean/sd {sh(v):+.2f} worst day {v.min():+.1f}; d(mean/sd) against >=80 cap 50%: {sh(v)-sh(ref):+.2f} {ci(bb)}')
print('== 5. sector concentration in the book: selected pairs, same day (signed clipped returns)')
for t in(60,70):
    q=d[d.panel_pct>=t].copy(); q['e']=q.rw-q.rw.mean(); VV=(q.e**2).mean()
    for kind in('all','same sector','other sector'):
        A=np.array([pairs(g,kind) for _,g in q.groupby('run_date')]); i=rng.integers(0,len(A),(4000,len(A))); b=A[i].sum(1); b=b[b[:,1]>0]; print(f'  >={t} {kind:13} corr {A[:,0].sum()/A[:,1].sum()/VV:+.3f} {ci(b[:,0]/b[:,1]/VV)} ({int(A[:,1].sum())} pairs)')
print('== 6. pairing against the plain book on the same days (v3 and v2), difference in daily mean and mean/sd')
for l,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    for t in(60,70):
        q=x[x.panel_pct>=t]; g=q.groupby(['run_date','s']).mv_strategy.mean().unstack().dropna(); p=((g[1]-g[-1])/2).values; a=q.groupby('run_date').r.mean().reindex(g.index).values
        sh=lambda a:a.mean()/a.std(ddof=1); I=rng.integers(0,len(p),(3000,len(p))); print(f'  {l} >={t}: {len(p)} two-sided days of {q.run_date.nunique()}; pair minus plain mean {p.mean()-a.mean():+.2f} {ci([(p[i]-a[i]).mean() for i in I])}, mean/sd {sh(p)-sh(a):+.2f} {ci([sh(p[i])-sh(a[i]) for i in I])}')
