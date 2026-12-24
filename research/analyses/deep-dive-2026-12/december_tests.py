"""The frozen December tests of the tracks, run once, written after the claims and without the analysts' code.
Gross, traded window (mv_strategy). 95% day-bootstrap intervals."""
import pandas as pd, numpy as np, json, glob
rng=np.random.default_rng(7); R='/home/user/claude_research/'
a=pd.read_csv('data/panel_all.csv'); a=a[a['sample']!='v2'].copy(); a['r']=a.panel_side*a.mv_strategy
pr={}
for f in glob.glob(R+'research/2026/1[012]/*/edge-panel/sweep.json'):
    x=json.load(open(f)); day=f.split('/')[-3]
    rows=x if isinstance(x,list) else next((v for k,v in x.items() if isinstance(v,list) and v and isinstance(v[0],dict) and 'hunt_priority' in v[0]),[])
    for q in rows:
        if isinstance(q,dict) and q.get('hunt_priority') is not None: pr[(day,q['ticker'])]=float(q['hunt_priority'])
a['prio']=[pr.get(k) for k in zip(a.run_date,a.ticker)]
a=a.sort_values(['run_date','prio','ticker'],ascending=[True,False,True]); a['prk']=a.groupby('run_date').cumcount()+1; a.loc[a.prio.isna(),'prk']=np.nan
a['o']=a.groupby('run_date').panel_pct_signed.transform(lambda s:(s.sum()-s)/(len(s)-1) if len(s)>1 else np.nan); a['n_day']=a.groupby('run_date').ticker.transform('size')
h=a[['h_evolving_p_up','h_control_p_up']].mean(axis=1); a['hconf']=np.where(h.isna(),np.nan,((h-50)*a.panel_side>=5)*1.)
a['refused']=(a.shortable.astype(str)=='False')&(a.panel_side<0)
def gap(x,m,col='r',B=4000):
    x=x[x[col].notna()]; m=m.reindex(x.index).astype(bool); g=x.assign(m=m)
    t=g.groupby('run_date').apply(lambda z:pd.Series([z[col][z.m].sum(),z.m.sum(),z[col][~z.m].sum(),(~z.m).sum()]),include_groups=False).values
    f=lambda z:z[:,0].sum()/max(z[:,1].sum(),1e-9)-z[:,2].sum()/max(z[:,3].sum(),1e-9)
    b=np.array([f(t[rng.integers(0,len(t),len(t))]) for _ in range(B)]); b=b[np.abs(b)<200]
    A,C=x[col][m],x[col][~m]; ab=x[col].abs(); k=ab<ab.nlargest(3).min()
    return f"{len(A):3d} v {len(C):3d}, {len(t):2d}d: {A.mean():+6.2f} v {C.mean():+6.2f} gap {f(t):+6.2f} [{np.quantile(b,.025):+.1f},{np.quantile(b,.975):+.1f}] med {A.median()-C.median():+.2f} no-top3 {x[col][m&k].mean()-x[col][~m&k].mean():+.2f}"
def mean(x,col='r'):
    t=x.groupby('run_date')[col].agg(['sum','count']).values; b=[(lambda z:z[:,0].sum()/z[:,1].sum())(t[rng.integers(0,len(t),len(t))]) for _ in range(4000)]
    return f"n {len(x):3d}, {len(t):2d}d mean {x[col].mean():+.2f} [{np.quantile(b,.025):+.1f},{np.quantile(b,.975):+.1f}] med {x[col].median():+.2f} hit {(x[col]>0).mean()*100:.0f}%"
for nm,d in(('DISCOVERY (v3 to 30 Nov)',a[a.run_date<='2026-11-30']),('DECEMBER holdout',a[a.run_date>'2026-11-30'])):
    s60=d[d.panel_pct>=60]; ok=d[~d.refused]; tr=ok
    print('\n==',nm,len(d),'names',d.run_date.nunique(),'days')
    print('S1 >=70 v <70 (not refused)   ',gap(ok,ok.panel_pct>=70)); x=ok[ok.panel_pct>=70]; print('S2 >=80 v 70-79               ',gap(x,x.panel_pct>=80))
    print('F1 cap 0.3-10bn v rest (>=60) ',gap(s60,s60.market_cap_usd.between(3e8,1e10,inclusive='left')))
    print('F2 not Technology (>=60)      ',gap(s60,s60.sector!='Technology'))
    print('F3 with the 5d run-up (>=60)  ',gap(s60,s60.panel_side*s60.run_up_5d>0))
    x=s60[s60.hconf.notna()]; print('C2 stage H confirms (>=60)    ',gap(x,x.hconf==1))
    x=d[d.prk.notna()]; print('C4 top-12 hunt_priority       ',gap(x,x.prk<=12))
    x=s60[s60.n_day>=8]; print('MF4 side = rest of the day    ',gap(x,np.sign(x.o)==x.panel_side))
    print('T1 <=7 findings (>=60)        ',gap(s60,s60.n_findings<=7)); d=d.assign(dm=d.r-d.groupby('run_date').r.transform('mean')); print('T2 searcher sign agrees       ',gap(d,np.sign(d.searcher_sum)==d.panel_side,'dm'))
    j=d.assign(rj=np.sign(d.ep_opus5_pct_signed)*d.mv_strategy.clip(-25,25)); print('J1 Opus 5 >=80, clip 25       ',mean(j[j.ep_opus5_pct_signed.abs()>=80],'rj'))
    k=lambda c:j[j[c].abs()>=j[c].abs().quantile(.8)]; o=k('ep_opus5_impact_sum'); p=k('panel_pct_signed'); print('J2 top20 Opus5 / panel, clip25',round((np.sign(o.ep_opus5_impact_sum)*o.mv_strategy.clip(-25,25)).mean(),2),'/',round((p.panel_side*p.mv_strategy.clip(-25,25)).mean(),2))
    vt=d.groupby('run_date').realised_vol_20d.rank(pct=True)>2/3; l=s60[s60.panel_side>0]; print('V  volatile longs v other longs',gap(l,vt.reindex(l.index)))
    m=d[d.event_implied.notna()&d.mv_close.notna()]; print('M1 realised/implied           ',round(m.mv_close.abs().sum()/m.event_implied.sum(),2),len(m)); print('ALL >=80 not refused          ',mean(ok[ok.panel_pct>=80])); print('short everything              ',mean(d.assign(s=-d.mv_strategy),'s'))
    # books: equal weight or live-like weight, 0.5% round trip
    for lab,sel,w,cap in(('live-like >=80, w=pct-60, cap 50',ok.panel_pct>=80,'p',.5),('>=70 equal, cap 20',ok.panel_pct>=70,'e',.2),('>=70 equal, cap 10',ok.panel_pct>=70,'e',.1)):
        out=[]
        for _,g in ok.groupby('run_date'):
            z=g[sel.reindex(g.index)]
            if not len(z): out.append(0.); continue
            q=(z.panel_pct-60).values if w=='p' else np.ones(len(z)); q=np.minimum(q/q.sum(),cap); out.append(float((q*(z.r.values-.5)).sum()))
        o=np.array(out); eq=np.cumprod(1+o/100); print(f'BOOK {lab:34s} mean/day {o.mean():+.2f} sd {o.std(ddof=1):.2f} ratio {o.mean()/o.std(ddof=1):.2f} worst {o.min():+.1f} end x{eq[-1]:.2f}')
f=[]
for p in glob.glob('rejudge/out/fable-latest/*.json'):
    for x in json.load(open(p)): f.append((p.split('/')[-1][:10],x['id'].split('/')[-1],x['impact_sum']))
f=pd.DataFrame(f,columns=['run_date','ticker','fable_new']); x=a.merge(f,on=['run_date','ticker'])
print('\nNewest Fable against the live judges, SAME names',len(x),x.run_date.nunique(),'days')
for c in('fable_new','panel_pct_signed','ep_opus5_impact_sum','ep_fable51_impact_sum'):
    t=x[x[c].abs()>=x[c].abs().quantile(.8)]; u=x.groupby('run_date')[[c,'mv_strategy']].rank(); u=u-u.groupby(x.run_date).transform('mean'); print(f'{c:24s} rho {(u[c]*u.mv_strategy).sum()/np.sqrt((u[c]**2).sum()*(u.mv_strategy**2).sum()):+.3f} ',mean(t.assign(q=np.sign(t[c])*t.mv_strategy),'q'))
