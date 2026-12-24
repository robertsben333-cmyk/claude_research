"""Blind re-judge by the newest models against the live panel, same evidence packs. Discovery = to 30 Nov, holdout = December."""
import pandas as pd, numpy as np, json, glob, os
rng=np.random.default_rng(1); H=os.path.dirname(os.path.abspath(__file__))
d=pd.read_csv(H+'/../data/panel_all.csv'); d=d[d.run_date>='2026-10-29'].copy()
for m in('opus5','opus55','sonnet55','fable51'): d['live_'+m]=d[f'ep_{m}_impact_sum']; d['p_live_'+m]=d[f'ep_{m}_p_up']
arms=[]
for a in('opus-latest','sonnet-latest','fable-latest'):
    r=[]
    for f in glob.glob(f'{H}/out/{a}/*.json'):
        for x in json.load(open(f)): r.append((os.path.basename(f)[:10],x['id'].split('/')[-1],x['impact_sum'],x['p_up'],x['abs_move_pct']))
    r=pd.DataFrame(r,columns=['run_date','ticker',a,'p_'+a,'abs_'+a]).drop_duplicates(['run_date','ticker']); d=d.merge(r,how='left',on=['run_date','ticker']); arms.append(a); print(a,len(r),'names',r.run_date.nunique(),'days')
rk=lambda c: d.groupby('run_date')[c].transform(lambda s:s.rank())
d['panel_live']=d.panel_pct_signed
pc=lambda c:(d[c].abs().rank(pct=True)*np.sign(d[c])*100)   # own-scale percentile over the whole sample: descriptive, not point in time
d['panel_new2']=(pc('opus-latest')+pc('sonnet-latest'))/2
d['panel_live4_same_scale']=sum(pc('live_'+m) for m in('opus5','opus55','sonnet55','fable51'))/4
d['live4_plus_new2']=(4*d.panel_live4_same_scale+2*d.panel_new2)/6
def wr(x,c,y):
    x=x[x[c].notna()&x[y].notna()]; x=x[x.groupby('run_date')[c].transform('size')>=3]
    a=x.groupby('run_date')[c].rank(); b=x.groupby('run_date')[y].rank(); g=x.run_date
    a=a-a.groupby(g).transform('mean'); b=b-b.groupby(g).transform('mean'); return pd.DataFrame(dict(g=g,ab=a*b,aa=a*a,bb=b*b)).groupby('g').sum()
def rho(x,c,y):
    s=wr(x,c,y).values; f=lambda z:z[:,0].sum()/np.sqrt(z[:,1].sum()*z[:,2].sum()); b=[f(s[rng.integers(0,len(s),len(s))]) for _ in range(2000)]
    return f(s),*np.quantile(b,[.05,.95]),len(s)
def top(x,c,y,q=.2):
    x=x[x[c].notna()&x[y].notna()]; k=x[c].abs()>=x[c].abs().quantile(1-q); s=np.sign(x[c])*x[y]; s=s[k&(x[c]!=0)]; g=s.groupby(x.run_date).agg(['sum','count']).values
    b=[(lambda z:z[:,0].sum()/z[:,1].sum())(g[rng.integers(0,len(g),len(g))]) for _ in range(2000)]
    return len(s),(s>0).mean()*100,s.mean(),*np.quantile(b,[.05,.95]),s.median()
A=['panel_live','live_opus5','live_opus55','live_sonnet55','live_fable51','opus-latest','sonnet-latest','fable-latest','panel_new2','panel_live4_same_scale','live4_plus_new2']
for nm,x in(('ALL v3',d),('to 30 Nov',d[d.run_date<='2026-11-30']),('December',d[d.run_date>'2026-11-30']),('cap>=0.3bn',d[d.market_cap_usd>=3e8])):
    print(f'\n== {nm}: {len(x)} names {x.run_date.nunique()} days, traded window')
    for c in A:
        r=rho(x,c,'mv_strategy'); t=top(x,c,'mv_strategy'); print(f'{c:24s} n{x[c].notna().sum():4d} rho {r[0]:+.3f} [{r[1]:+.3f},{r[2]:+.3f}]  top20% n{t[0]:3d} hit {t[1]:.0f}% mean {t[2]:+.2f} [{t[3]:+.1f},{t[4]:+.1f}] med {t[5]:+.2f}')
x=d.dropna(subset=['opus-latest','sonnet-latest'])
print('\npaired delta rho vs live panel (day bootstrap), same names')
for c in('opus-latest','sonnet-latest','panel_new2','live4_plus_new2'):
    p,q=wr(x,c,'mv_strategy').values,wr(x,'panel_live','mv_strategy').values; f=lambda z:z[:,0].sum()/np.sqrt(z[:,1].sum()*z[:,2].sum())
    b=[f(p[i])-f(q[i]) for i in(rng.integers(0,len(p),len(p)) for _ in range(3000))]; print(c,round(f(p)-f(q),3),np.round(np.quantile(b,[.05,.95]),3),'P>0',round(np.mean(np.array(b)>0),2))
y=(x.mv_strategy>0)*1.; ok=x.mv_strategy!=0
for c in['p_live_opus5','p_live_opus55','p_live_sonnet55','p_live_fable51','p_opus-latest','p_sonnet-latest']: print(c,'Brier',round((((x[c]/100-y)**2)[ok]).mean(),4),'sd p',round(x[c].std(),1),'med |sum|')
print(x[['live_opus5','live_opus55','live_sonnet55','live_fable51','opus-latest','sonnet-latest']].corr('spearman').round(2).to_string()); print(x[['live_opus5','live_opus55','live_sonnet55','live_fable51','opus-latest','sonnet-latest']].abs().median().to_string())
