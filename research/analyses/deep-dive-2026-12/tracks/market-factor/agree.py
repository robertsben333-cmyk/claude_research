"""Stress test of one lead: a selected name pays more when its side agrees with the average signed score of the OTHER names that day.
Discovery file only. Run: python3 agree.py"""
import os, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); rng=np.random.default_rng(5)
d=pd.read_csv(os.path.join(H,'../../data/panel_discovery.csv')); assert d.run_date.max()<'2026-12-01'
d=d[d.mv_strategy.notna()].copy(); d['era']=np.where(d['sample']=='v2','v2','v3'); d['s']=d.panel_side
g=d.groupby('run_date'); n=g.s.transform('size'); d['o']=(g.panel_pct_signed.transform('sum')-d.panel_pct_signed)/(n-1)
d['maj']=(g.s.transform('sum')-d.s)/(n-1); d['oup']=(g.searcher_p_up.transform('sum')-d.searcher_p_up)/(n-1)-50
d['oth']=[ (lambda q:q.panel_pct_signed.mean() if len(q) else np.nan)(P[(P.sector!=c)]) for dd,c in zip(d.run_date,d.sector) for P in [g.get_group(dd)]]
d=d[n>=8]
def gap(x,key,y): a=np.sign(x[key])==x.s; b=(np.sign(x[key])==-x.s); return x.s[a].mul(x[y][a]).mean()-x.s[b].mul(x[y][b]).mean()
def test(x,key,y,nb=1500):
    o=gap(x,key,y); D=[q for _,q in x.groupby('run_date')]; bb=[gap(pd.concat([D[j] for j in rng.integers(0,len(D),len(D))]),key,y) for _ in range(300)]
    m=x.groupby('run_date')[key].mean(); nul=[]
    z=x.copy()
    for _ in range(nb): z['_']=z.run_date.map(dict(zip(m.index,rng.permutation(m.values)))); nul.append(gap(z,'_',y))
    nul=np.array(nul); return f'gap {o:+.2f} [{np.percentile(bb,2.5):+.2f},{np.percentile(bb,97.5):+.2f}] day-permutation p(one-sided) {np.mean(nul>=o):.3f}'
d['cl']=d.mv_strategy.clip(-15,15)
for t in(0,60,70):
    for e,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2']),('all',d)):
        q=x[x.panel_pct>=t]; print(f'>={t} {e} n{len(q)} days {q.run_date.nunique()}: mean score of others:',test(q,'o','mv_strategy'))
q=d[d.panel_pct>=60]
print('variants, >=60, both samples:'); 
for k,y,l in(('o','cl','moves clipped at 15'),('o','mv_close','close to close'),('o','mv_open','to the open'),('maj','mv_strategy','majority of sides of others'),('oup','mv_strategy','searcher p_up of others'),('oth','mv_strategy','only names from other sectors')): print('  ',l,test(q.dropna(subset=[k]),k,y))
for l,x in(('longs',q[q.s>0]),('shorts',q[q.s<0])):
    a=np.sign(x.o)==x.s; r=x.s*x.mv_strategy; print(f'   {l}: agree {r[a].mean():+.2f} (n{a.sum()}) disagree {r[~a].mean():+.2f} (n{(~a).sum()})')
r=(q.s*q.mv_strategy); a=np.sign(q.o)==q.s
print('   drop 3 largest |moves| :',round(r[a].drop(r.abs().nlargest(3).index,errors='ignore').mean()-r[~a].drop(r.abs().nlargest(3).index,errors='ignore').mean(),2))
print('sign of the day score',d.groupby('run_date').o.mean().gt(0).value_counts().to_dict())
print('== live book against alternatives, share of equity, idle cash 0')
def capw(w,cap):
    w=np.array(w,float); w=w/w.sum(); fix=np.zeros(len(w),bool)
    for _ in range(9):
        ov=(w>cap+1e-12)&~fix
        if not ov.any(): break
        fix|=ov; w[fix]=cap; free=~fix
        if free.any(): w[free]=w[free]/w[free].sum()*max(1-cap*fix.sum(),0)
    return np.minimum(w,cap)
def live(x):
    a=x[x.panel_pct>=80]; b=x[(x.panel_pct>=70)&(x.panel_pct<80)]; r=lambda q:(q.s*q.mv_strategy).values
    if len(a)>=2: return float((capw(a.panel_pct-60,.5)*r(a)).sum()),float(capw(a.panel_pct-60,.5).sum())
    if len(a)==1:
        if len(b)==0: return float(.5*r(a)[0]),.5
        q=pd.concat([a,b]); w=min(1/len(q),.25); return w*r(q).sum(),w*len(q)
    if len(b)==0: return 0.,0.
    w=min(1/len(b),.33); return w*r(b).sum(),w*len(b)
def eq(x,t,cap,agree=False):
    q=x[x.panel_pct>=t]; q=q[np.sign(q.o)==q.s] if agree else q
    if not len(q): return 0.,0.
    w=min(1/len(q),cap); return w*(q.s*q.mv_strategy).sum(),w*len(q)
sh=lambda a:a.mean()/a.std(ddof=1)
for e,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    D=[q for _,q in x.groupby('run_date')]; L=np.array([live(q) for q in D])
    for l,f in(('live rule',live),('>=60 equal cap 25%',lambda q:eq(q,60,.25)),('>=70 equal cap 25%',lambda q:eq(q,70,.25)),('>=60 and agrees, cap 25%',lambda q:eq(q,60,.25,True))):
        A=np.array([f(q) for q in D])
        for c in(0,1.0):
            v=A[:,0]-c*A[:,1]; ref=L[:,0]-c*L[:,1]; I=rng.integers(0,len(v),(4000,len(v))); bb=[sh(v[i])-sh(ref[i]) for i in I]; mm=[(v[i]-ref[i]).mean() for i in I]
            print(f'{e} {l:26} cost {c:.1f}%: mean {v.mean():+.2f} sd {v.std(ddof=1):.2f} mean/sd {sh(v):+.2f} worst {v.min():+.1f} invested {A[:,1].mean():.0%} | against live: mean {(v-ref).mean():+.2f} [{np.percentile(mm,2.5):+.2f},{np.percentile(mm,97.5):+.2f}], mean/sd {sh(v)-sh(ref):+.2f} [{np.percentile(bb,2.5):+.2f},{np.percentile(bb,97.5):+.2f}] ({len(v)} days)')
print('== sensitivity: without the single worst live-rule day, and the December power')
x=d[d.era=='v3']; D=[q for _,q in x.groupby('run_date')]; L=np.array([live(q)[0] for q in D]); k=L.argmin(); q=D[k]; print('  worst day',q.run_date.iloc[0],q[q.panel_pct>=60][['ticker','panel_pct','s','mv_strategy']].round(1).values.tolist())
for l,f in(('live',live),('>=60 cap 25',lambda q:eq(q,60,.25)),('>=70 cap 25',lambda q:eq(q,70,.25))): v=np.delete(np.array([f(q)[0] for q in D]),k); print(f'  {l}: mean {v.mean():+.2f} sd {v.std(ddof=1):.2f} mean/sd {sh(v):+.2f} ({len(v)} days)')
q=d[d.panel_pct>=60]; D=[z for _,z in q.groupby('run_date')]; b=[gap(pd.concat([D[j] for j in rng.integers(0,len(D),12)]),'o','mv_strategy') for _ in range(600)]; print(f'  se of the agree gap on 12 days: {np.std(b):.1f} points')
