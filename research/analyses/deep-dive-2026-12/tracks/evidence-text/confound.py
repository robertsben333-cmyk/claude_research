"""Are the two consistent hints (few findings, searcher agrees) their own thing, or size / score in disguise? All samples, within-day ranks, 5000 permutations."""
import numpy as np,pandas as pd
from features import build
from analyse_lib import wr,resid
rng=np.random.default_rng(5); q=build(); q['lcap']=np.log(q.market_cap_usd).fillna(np.log(q.market_cap_usd).median()); q['lvol']=np.log(q.dollar_vol).fillna(np.log(q.dollar_vol).median()); q['rv']=q.realised_vol_20d.fillna(q.realised_vol_20d.median())
q['few']=-q.Q_nfind
print(q[['Q_nfind','lcap','lvol','rv','panel_pct','scale','Q_words','Q_nsources']].corr('spearman').round(2).iloc[0].to_dict())
print('names per count',q.groupby('sample').Q_nfind.agg(['mean','median']).round(2).to_dict())
for lab,s,f in(('all versions',None,0),('v3',('v3_dev','v3_nov'),0),('v2',('v2',),0),('all versions pct>=60',None,60),('v3 pct>=60',('v3_dev','v3_nov'),60)):
    d=q if s is None else q[q['sample'].isin(s)]; d=d[d.panel_pct>=f]; d=d[d.groupby('run_date').ticker.transform('size')>=4].reset_index(drop=True); g=d.run_date; ii=[np.where(g==k)[0] for k in g.unique()]
    for x in('few','Q_searcher_agrees'):
        for cl,cs in(('score',['panel_pct']),('score,cap,volume,vol',['panel_pct','lcap','lvol','rv'])):
            C=[wr(d[c],g) for c in cs]; a=resid(wr(d[x],g),C); y=resid(wr(d.ret_dm,g),C); r=(a*y).sum()/np.sqrt((a**2).sum()*(y**2).sum()); N=[]
            for _ in range(2000):
                v=y.copy()
                for i in ii: v[i]=y[rng.permutation(i)]
                N.append((a*v).sum()/np.sqrt((a**2).sum()*(v**2).sum()))
            print(f'{lab:22s} {len(d):3d}/{len(ii)}d {x:18s} given {cl:22s} rho {r:+.3f} p(two-sided) {(np.abs(N)>=abs(r)).mean():.3f}')
v=q
print('by number of findings, all versions and v3, mean day-demeaned side return, pct>=60')
v['b']=pd.cut(v.Q_nfind,[0,5,6,7,8,9,20],labels=['<=5','6','7','8','9','10+'])
print(v[v.panel_pct>=60].groupby(['b'],observed=True).agg(n=('raw_dm','size'),mean=('raw_dm','mean'),med=('raw_dm','median'),raw=('ret_strategy','mean')).round(2))
print(v[(v['sample']!='v2')&(v.panel_pct>=60)].groupby(['b'],observed=True).agg(n=('raw_dm','size'),mean=('raw_dm','mean'),med=('raw_dm','median'),raw=('ret_strategy','mean')).round(2))
v['cap']=pd.cut(v.market_cap_usd,[0,3e9,2e10,1e14],labels=['<3bn','3-20bn','>20bn']); e=v[v.panel_pct>=60]
print(e.groupby(['cap',e.Q_nfind<=7],observed=True).agg(n=('raw_dm','size'),mean=('raw_dm','mean'),med=('raw_dm','median')).round(2))
