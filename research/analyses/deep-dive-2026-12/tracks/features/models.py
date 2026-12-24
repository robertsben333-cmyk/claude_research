"""Part 3: walk-forward models that let the panel's strength depend on the name. Trained on earlier run days only, clipped +-20,
ridge strength picked by leave-one-day-out inside the training days. Judged against panel_pct alone and short-everything."""
from common import *
from scipy.stats import spearmanr
from sklearn.ensemble import HistGradientBoostingRegressor
import warnings; warnings.filterwarnings('ignore')
d=load().sort_values(['run_date','ticker']).reset_index(drop=True); y=d.mv_strategy.clip(-20,20).values
s=d.panel_side.values; p=d.panel_pct.values/100; day=d.run_date.values; ps=s*p
COND=['log_cap','mid_cap','log_dv','vol20','retail_tilt','is_amc','is_long','tech','hist_n','hist_median_abs','expected_move','event_implied','atm_spread','chain_ok','imp_over_hist','event_noise','from_52w_high','day_size','panel_pct_sd','n_findings','conv_over_vol']
DIR=['run_up_5d','run_up_20d','last_reaction','skew','priced_lean','print_vs_bar']
em=d.expected_move.fillna(d.vol20/15.87*2.2).fillna(9.3).clip(2,25).values/9.3
def Z(cols,tr):
    X=d[cols].astype(float); m=X[tr].median(); sd=X[tr].std().replace(0,1); return ((X.fillna(m)-X[tr].mean())/sd).clip(-3,3).values
def oneh(cols): return pd.get_dummies(d[cols].astype(str)).values.astype(float)
capb=pd.cut(d.market_cap_usd,[0,3e8,2e9,1e10,1e14]).astype(str); d['capb']=capb; d['sess_side']=d.session+(s>0).astype(str)
def feats(name,tr):
    if name=='panel only (fit)': return ps[:,None]
    if name=='panel x exp.move': return (ps*em)[:,None]
    if name=='pooled groups': return np.c_[ps*3,p[:,None]*s[:,None]*oneh(['sector']),ps[:,None]*oneh(['capb']),ps[:,None]*oneh(['sess_side'])]
    if name=='interactions': return np.c_[ps*3,ps[:,None]*Z(COND,tr)]
    if name=='direct signed': return np.c_[ps*3,Z(DIR,tr)]
    if name=='all': return np.c_[ps*3,ps[:,None]*Z(COND,tr),Z(DIR,tr),Z(['log_cap','vol20','expected_move','from_52w_high'],tr)]
def ridge(X,y,a,w=None): return np.linalg.solve(X.T@X+a*np.eye(X.shape[1]),X.T@y)
AL=[3,10,30,100,300,1000]
def fitpred(name,tr,te):
    if name=='boosting':
        X=np.c_[ps,s,Z(COND+DIR,tr)]; return HistGradientBoostingRegressor(max_depth=2,max_iter=60,learning_rate=.05,min_samples_leaf=25,random_state=0).fit(X[tr],y[tr]).predict(X[te])
    X=feats(name,tr); D=np.unique(day[tr]); err=[]
    if X.shape[1]==1: a=10
    else:
        for a in AL: err.append(sum(((y[tr&(day==q)]-X[tr&(day==q)]@ridge(X[tr&(day!=q)],y[tr&(day!=q)],a))**2).sum() for q in D))
        a=AL[int(np.argmin(err))]
    return X[te]@ridge(X[tr],y[tr],a)
M=['panel only (fit)','panel x exp.move','pooled groups','interactions','direct signed','all','boosting']
v3=(d['sample']!='v2').values; D3=np.unique(day[v3]); test=D3[5:]
P={}
for train in('v3','v2+v3'):
    for m in M:
        o=np.full(len(d),np.nan)
        for q in test:
            tr=(day<q)&(v3 if train=='v3' else True); o[day==q]=fitpred(m,tr,day==q)
        P[f'{m} [{train}]']=o
P['raw panel_pct']=ps
P['run_up_5d sign']=np.sign(d.run_up_5d.fillna(0).values)*np.abs(d.run_up_5d.fillna(0).values)
P['minus run_up_20d']=-d.run_up_20d.fillna(0).values
P['panel x exp.move (no fit)']=ps*em
te=np.isin(day,test); T=d[te].copy(); T['mv']=d.mv_strategy[te]
print(f'test names {te.sum()} days {len(test)} {test[0]}..{test[-1]}; short-all {-T.mv.mean():+.2f}; long-all {T.mv.mean():+.2f}')
def met(x,c):
    r=[spearmanr(g[c],g.mv)[0] for _,g in x.groupby('run_date') if len(g)>=8]; rho=np.nanmean(r)
    al=(np.sign(x[c])*x.mv).mean(); g=x[x[c].abs()>=x[c].abs().groupby(x.run_date).transform(lambda q:q.quantile(.8))]; top=(np.sign(g[c])*g.mv); return rho,al,top.mean(),top.clip(-15,15).mean(),len(g)
def metb(x,rg,B=1000):
    return
cols=[]
for k,o in P.items(): T[k]=o[te]; cols.append(k)
# day bootstrap on per-day sums; Delta against raw panel
def perday(c):
    R=[]
    for q,g in T.groupby('run_date'):
        t=g[g[c].abs()>=g[c].abs().quantile(.8)]; R.append((spearmanr(g[c],g.mv)[0] if len(g)>=8 else np.nan,(np.sign(g[c])*g.mv).sum(),len(g),(np.sign(t[c])*t.mv).sum(),len(t)))
    return np.array(R,float)
A={c:perday(c) for c in cols}; rg=np.random.default_rng(5); J=rg.integers(0,len(test),(4000,len(test)))
def st(a): return np.nanmean(a[...,0],-1),a[...,1].sum(-1)/a[...,2].sum(-1),a[...,3].sum(-1)/a[...,4].sum(-1)
base=st(A['raw panel_pct'][J])
print(f"{'model':34s} within-day rho | all names | top 20% of day (n) clip15 | delta vs raw panel: rho [95%], all [95%], top [95%]")
for c in cols:
    b=st(A[c][J]); q=st(A[c]); q0=st(A['raw panel_pct']); m=met(T,c)
    ci=lambda i:'%+.2f [%+.2f,%+.2f]'%(q[i]-q0[i],*np.nanpercentile(b[i]-base[i],[2.5,97.5]))
    print(f'{c:34s} {q[0]:+.3f} | {q[1]:+.2f} | {q[2]:+.2f} ({m[4]}) {m[3]:+.2f} | {ci(0)}; {ci(1)}; {ci(2)}')
T['date']=T.run_date; T[['run_date','ticker','mv','panel_pct','panel_side']+cols].to_csv(os.path.join(H,'walkforward.csv'),index=False)
print('\nper-day rho of raw panel by sample')
for k,x in d.groupby('sample'):
    r=[spearmanr(g.panel_pct_signed,g.mv_strategy)[0] for _,g in x.groupby('run_date') if len(g)>=8]; r=np.array(r); print(k,round(r.mean(),3),'t',round(r.mean()/r.std(ddof=1)*len(r)**.5,2),len(r))
