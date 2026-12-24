"""Univariate screen: does any evidence feature carry information beyond the panel score?
S_ features against the signed scaled move; Q_ features against the panel's side return (is the panel right?) and against |move|.
All within run day (ranks), controlled for the panel score, null by permuting outcomes within day (1000x), family-wise by max |statistic|."""
import sys,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from features import build
from analyse_lib import wr,resid
rng=np.random.default_rng(7); NP=1000; NB=1000
q=build(); pd.set_option('display.width',220)
def screen(d,cols,ycol,ctrl,label,top=8,show=True):
    d=d[d.groupby('run_date').ticker.transform('size')>=4].reset_index(drop=True); g=d.run_date
    C=[wr(d[c],g) for c in ctrl]; y=wr(d[ycol],g); yr=resid(y,C) if C else y
    X=np.column_stack([resid(wr(d[c].fillna(d[c].median()),g),C) if C else wr(d[c].fillna(0),g) for c in cols]); sd=X.std(0); keep=sd>1e-3; X=X[:,keep]; cols=[c for c,k in zip(cols,keep) if k]
    Xn=X/np.sqrt((X**2).sum(0)); cor=lambda v:(Xn.T@v)/np.sqrt((v**2).sum())
    r=cor(yr); idx=[np.where(g==k)[0] for k in g.unique()]
    N=np.empty((NP,len(cols)))
    for b in range(NP):
        v=yr.copy()
        for i in idx: v[i]=yr[rng.permutation(i)]
        N[b]=cor(v)
    p=((np.abs(N)>=np.abs(r)).sum(0)+1)/(NP+1); mx=np.abs(N).max(1); fw=[(mx>=abs(a)).mean() for a in r]
    B=np.empty((NB,len(cols)))
    for b in range(NB):
        i=np.concatenate([idx[k] for k in rng.integers(0,len(idx),len(idx))]); x=X[i]; v=yr[i]; B[b]=(x*v[:,None]).sum(0)/np.sqrt((x**2).sum(0)*(v**2).sum())
    lo,hi=np.percentile(B,[2.5,97.5],axis=0)
    t=pd.DataFrame(dict(rho=r,lo=lo,hi=hi,p=p,fw=fw),index=cols).round(3)
    if show: print(f'\n== {label}: {len(d)} names, {len(idx)} days, {len(cols)} features; expected p<.05 by chance {len(cols)*.05:.1f}, seen {(p<.05).sum()}; mean |rho| {np.abs(r).mean():.3f} vs shuffled {np.abs(N).mean():.3f}')
    if show: print(t.reindex(t.rho.abs().sort_values(ascending=False).index).head(top).to_string())
    return t
S=[c for c in q if c.startswith('S_')]; Q=[c for c in q if c.startswith('Q_')]
v3=q[q['sample']!='v2']; v2=q[q['sample']=='v2']
print('zero-judge rows',(q[['Q_onesided','Q_top_share']].sum(1)==0).sum())
for y in('yd','ycd'):
    a=screen(v3,S+['P'],y,[],f'signed, no control, v3, {y}',12)
    b=screen(v3,S,y,['P'],f'signed, given panel, v3, {y}',10); c=screen(v2,S,y,['P'],f'signed, given panel, v2, {y}',6)
    print('sign agreement v3/v2',(np.sign(b.rho)==np.sign(c.rho.reindex(b.index))).mean(),'rank corr of rhos',b.rho.corr(c.rho.reindex(b.index),'spearman').round(2))
v3=v3.assign(rc=v3.panel_side*v3.ycd); v2=v2.assign(rc=v2.panel_side*v2.ycd); 
for y in('ret_dm','rc'):
    for lab,f in(('all',0),('panel_pct>=60',60)):
        b=screen(v3[v3.panel_pct>=f],Q,y,['panel_pct'],f'panel right?, v3 {lab}, {y}',8); c=screen(v2[v2.panel_pct>=f],Q,y,['panel_pct'],f'panel right?, v2 {lab}, {y}',4)
        j=b.join(c,rsuffix='_v2'); print('sign agreement',(np.sign(j.rho)==np.sign(j.rho_v2)).mean().round(2),'rank corr',j.rho.corr(j.rho_v2,'spearman').round(2)); print(j[(j.p<.1)][['rho','p','rho_v2','p_v2']].to_string())
for d,l in((v3,'v3'),(v2,'v2')):
    d=d.assign(absm=d.mv_strategy.abs()/d.scale); screen(d,Q,'absm',['panel_pct'],f'size of move / expected, {l}',8)
