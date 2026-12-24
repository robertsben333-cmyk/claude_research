"""4. Does a size forecast improve position sizing? Traded window (mv_strategy), gross. Weights use only pre-print fields. Cap 50% of equity a name, max 100% gross, like the live book."""
from load import *; from stats import *
d=load(); d['ret']=d.ret_strategy
# one calibrated size per name: implied x .82 where usable, else judges x 1 (constants from forecast.py; level does not matter for weights within a day except between the two groups)
d['size']=d.imp.fillna(np.nan)*.82; d['size']=d['size'].fillna(d.judge)
def cap(w,c=.5):
    w=w/w.sum()
    for _ in range(20):
        o=w>c
        if not o.any(): break
        ex=(w[o]-c).sum(); w=w.where(~o,c); r=w<c
        if not r.any() or w[r].sum()==0: break
        w=w+(ex*w/w[r].sum()).where(r,0)
    return w
W={'equal':lambda x:pd.Series(1.,x.index),'live (pct-60)':lambda x:(x.panel_pct-60).clip(lower=1),'1/judge':lambda x:1/x.judge,'1/size':lambda x:1/x['size'],'1/realised vol':lambda x:1/x.rvd.fillna(x.rvd.median() if x.rvd.notna().any() else 4),'live/judge':lambda x:(x.panel_pct-60).clip(lower=1)/x.judge,'judge (bigger=more)':lambda x:x.judge}
def book(x):
    o={}
    for k,g in x.groupby('run_date'):
        o[k]={n:(cap(f(g))*g.ret).sum() for n,f in W.items()}; o[k]['n']=len(g)
    return pd.DataFrame(o).T
def show(lab,x):
    b=book(x); i=rng.integers(0,len(b),(4000,len(b))); print(f'\n## {lab}: {len(x)} names, {len(b)} days')
    e=b['equal'].values
    for n in W:
        v=b[n].values; s=v[i]; sh=v.mean()/v.std(ddof=1); ds=np.percentile(s.mean(1)/s.std(1)-e[i].mean(1)/e[i].std(1),[2.5,97.5]) if n!='equal' else (0,0)
        dm=np.percentile((v-e)[i].mean(1),[2.5,97.5]); print(f'  {n:20s} day mean {v.mean():+.2f} sd {v.std(ddof=1):.2f} mean/sd {sh:+.2f} (vs equal [{ds[0]:+.2f},{ds[1]:+.2f}]) worst {v.min():+.1f} | mean vs equal {(v-e).mean():+.2f} [{dm[0]:+.2f},{dm[1]:+.2f}]')
v3=d[d['sample']!='v2']
for lab,x in {'pct>=80, all versions':d[d.panel_pct>=80],'pct>=80, v3':v3[v3.panel_pct>=80],'pct>=60, v3':v3[v3.panel_pct>=60],'pct>=60, v2':d[(d['sample']=='v2')&(d.panel_pct>=60)]}.items(): show(lab,x)
print('\n## how much of panel_pct is move size? within-day rho of panel_pct with judge size, and the per-name view')
for s,x in [('v2',d[d['sample']=='v2']),('v3',v3)]:
    print('  ',s,'rho(panel_pct, judge size)',fmt(rhoCI(x,'panel_pct','judge')),'| rho(panel_pct, |traded move|)',fmt(rhoCI(x,'panel_pct','As')),'| rho(panel_pct, ret)',fmt(rhoCI(x,'panel_pct','ret')),'| rho(size, ret)',fmt(rhoCI(x,'judge','ret')))
print('\n## names >=60 by forecast size tercile (v3): return, hit, |move|')
x=v3[v3.panel_pct>=60].copy(); x['t']=pd.qcut(x.judge,3,labels=['small','mid','large'])
for t,g in x.groupby('t',observed=True): print('  ',t,len(g),f'judge {g.judge.min():.1f}-{g.judge.max():.1f}',f'ret {g.ret.mean():+.2f} median {g.ret.median():+.2f} hit {(g.ret>0).mean():.2f} sd {g.ret.std():.1f}  ret/size {(g.ret/g.judge).mean():+.2f}')
print('\n## can the size forecast predict BOOK risk? equal-weight pct>=60 days, independent names: predicted sd of the day vs |day return|')
for lab,x in {'pct>=60':d[d.panel_pct>=60],'pct>=80':d[d.panel_pct>=80],'every name shorted':d}.items():
    r=x.ret if 'short' not in lab else -x.mv_strategy
    g=x.assign(r=r).groupby('run_date').agg(r=('r','mean'),p=('judge',lambda s:np.sqrt((s**2).sum())/len(s)),n=('r','size')); print('  ',lab,len(g),'days; spearman(pred sd, |day ret|)',round(g.p.corr(g.r.abs(),method='spearman'),2),'| rms(day ret)/rms(pred)',round(np.sqrt((g.r**2).mean()/(g.p**2).mean()),2))
print('\n## level constants for the traded window: mean |mv_strategy| / forecast')
for s in ('amc','bmo'):
    z=d[d.session==s]; print('  ',s,'judge %.2f [%.2f,%.2f]'%bootsum(z.As,z.judge,z.run_date),'| implied %.2f [%.2f,%.2f]'%bootsum(z[z.imp.notna()].As,z[z.imp.notna()].imp,z[z.imp.notna()].run_date))
print('\n## expected_move_pct as shipped (implied where usable, else median history): |close-close move| over it')
for lab,z in {'implied':d[d.imp.notna()],'history fallback':d[d.imp.isna()&d.hmed.notna()&d.expected_move.notna()]}.items():
    q=z.A/z.expected_move; print('  ',lab,len(z),z.run_date.nunique(),'d mean ratio %.2f [%.2f,%.2f]'%bootsum(z.A,z.expected_move,z.run_date),f'median name ratio {q.median():.2f}; share of names above it {(q>1).mean():.2f}; |move|>2x: {(q>2).mean():.2f}; judge on the same names %.2f [%.2f,%.2f]'%bootsum(z.A,z.judge,z.run_date),f'median {(z.A/z.judge).median():.2f} >2x {(z.A/z.judge>2).mean():.2f}')
