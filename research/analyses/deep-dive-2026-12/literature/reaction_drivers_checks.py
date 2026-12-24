"""Pre-specified checks for reaction-drivers.md. Every predicted sign was taken from a paper before looking.
Discovery data only (run days to 2026-11-30). v2 and v3 are reported apart. Raw stock moves (mv_*), so the
price-based checks do not depend on any prompt. Day = cluster: per-day Spearman, weighted by n-1, day bootstrap."""
import json,os,collections,math
import numpy as np,pandas as pd
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); rng=np.random.default_rng(7)
d=pd.read_csv(D+'/panel_discovery.csv'); d=d[(~d.duplicate_event.astype(bool))&d.mv_strategy.notna()]
sub=collections.defaultdict(float)
for l in open(D+'/findings.jsonl'):
    f=json.loads(l); x=f.get('expected_impact_pct')
    if isinstance(x,(int,float)): sub[(f['run_date'],f['ticker'],f.get('lands_on'))]+=x
for k in('guidance','reported_quarter','positioning'): d['s_'+k]=[sub.get((a,b,k),0.0) for a,b in zip(d.run_date,d.ticker)]
def ic(x,sig,out,trim=False):
    if trim: x=x.drop(x[out].abs().nlargest(3).index)
    r=[]
    for _,g in x[[sig,out,'run_date']].dropna().groupby('run_date'):
        if len(g)>=5 and g[sig].nunique()>1: r.append((g[sig].rank().corr(g[out].rank()),len(g)-1,len(g)))
    a=np.array(r); 
    if len(a)<4: return None
    b=[np.average(a[i,0],weights=a[i,1]) for i in rng.integers(0,len(a),(4000,len(a)))]
    return np.average(a[:,0],weights=a[:,1]),np.percentile(b,2.5),np.percentile(b,97.5),int(a[:,2].sum()),len(a)
S={'v2':d[d['sample']=='v2'],'v3':d[d['sample'].isin(['v3_dev','v3_nov'])]}
T=[('T1 prior print reaction, optioned names (Milian): neg','last_reaction',lambda x:x[x.opt_status=='ok']),
   ('T2 5-day run-up reverses (So-Wang): neg','run_up_5d',lambda x:x),
   ('T3 put skew high = lower return (vol-spread papers): neg','skew',lambda x:x),
   ('T4a searcher guidance subtotal: pos','s_guidance',lambda x:x),
   ('T4b searcher reported-quarter subtotal: pos, weaker than T4a','s_reported_quarter',lambda x:x)]
n=0
print('opt_status',d.opt_status.value_counts().to_dict())
for name,s,flt in T:
    for sm,x in S.items():
        for out in('mv_strategy','mv_close'):
            r=ic(flt(x),s,out); t=ic(flt(x),s,out,True); n+=1
            print(f'{name:62s}{sm} {out:12s}',' '.join(f'{v:+.3f}' for v in r[:3]),f'n={r[3]} days={r[4]} | drop3 {t[0]:+.3f}')
print('variants',n)
# paired T4a - T4b, v3
for out in('mv_strategy','mv_close'):
    x=S['v3']; r=[(g.s_guidance.rank().corr(g[out].rank())-g.s_reported_quarter.rank().corr(g[out].rank()),len(g)-1) for _,g in x.groupby('run_date') if len(g)>=5]
    a=np.array(r); a=a[~np.isnan(a[:,0])]; b=[np.average(a[i,0],weights=a[i,1]) for i in rng.integers(0,len(a),(4000,len(a)))]
    print('T4a-T4b v3',out,round(np.average(a[:,0],weights=a[:,1]),3),np.percentile(b,[2.5,97.5]).round(3),len(a),'days')
# what R2 means for a trader (joint-normal arithmetic) and what we can detect
v=S['v3']; sd=v.mv_strategy.std(); mad=1.4826*(v.mv_strategy-v.mv_strategy.median()).abs().median()
print(f'v3 mv_strategy sd {sd:.2f}  robust sd {mad:.2f}  mv_close sd {v.mv_close.std():.2f}  mean abs {v.mv_strategy.abs().mean():.2f} n={len(v)}')
for R2 in(.0025,.01,.02,.04,.08,.15,.20):
    r=math.sqrt(R2); print(f'R2 {R2:.4f} r {r:.3f} hit {0.5+math.asin(r)/math.pi:.3f}  top-20% hit(sim)',end=' ')
    z=rng.standard_normal(400000); y=r*z+math.sqrt(1-R2)*rng.standard_normal(400000); k=np.abs(z)>1.2816
    print(f'{np.mean(np.sign(z[k])==np.sign(y[k])):.3f}  gross per top-20% trade {np.mean(np.sign(z[k])*y[k])*sd:+.2f}% (robust sd {np.mean(np.sign(z[k])*y[k])*mad:+.2f}%)  names for 80% power {int((2.8/r)**2) }')
p=.622; r=math.sin((p-.5)*math.pi); print('hit .622 equals r',round(r,3),'R2',round(r*r,3))
print('--- follow-up on T4, added after seeing it')
S['v3_dev']=d[d['sample']=='v3_dev']; S['v3_nov']=d[d['sample']=='v3_nov']
for sm in('v3_dev','v3_nov','v3'):
    for s in('s_guidance','s_reported_quarter','searcher_sum','panel_pct_signed'):
        for out in('mv_strategy','mv_close'):
            r=ic(S[sm],s,out); print(f'{sm:7s}{s:20s}{out:12s}',' '.join(f'{v:+.3f}' for v in r[:3]),f'n={r[3]} days={r[4]}')
x=S['v3'].copy(); print('names with a non-zero guidance subtotal',(x.s_guidance!=0).sum(),'of',len(x))
for s in('s_guidance','s_reported_quarter'):
    q=x[x[s].abs()>=x[s].abs().quantile(.8)]; r=np.sign(q[s])*q.mv_strategy; days=[g.values for _,g in r.groupby(q.run_date)]
    b=[np.concatenate([days[i] for i in rng.integers(0,len(days),len(days))]).mean() for _ in range(4000)]
    print(s,'top 20% |size| signed gross return',round(r.mean(),2),np.percentile(b,[2.5,97.5]).round(2),'median',round(r.median(),2),'drop3',round(r.drop(r.abs().nlargest(3).index).mean(),2),'hit',round((r>0).mean(),2),'n',len(q),'days',len(days))
# T2 is not reversal: does the run-up rank survive taking out the panel call? (within-day rank residual)
