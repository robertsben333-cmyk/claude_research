"""2. Walk-forward combination of size forecasts (gamma GLM, log link; train on earlier run days only, first 6 days are burn-in).
Loss: gamma deviance (QLIKE family) and absolute error after a walk-forward level constant. Also: is the judges' gain only in badly quoted chains?"""
from load import *; from stats import *; import statsmodels.api as sm,warnings; warnings.filterwarnings('ignore')
d=load(); c=d.dropna(subset=['imp','hmed','rvd']).sort_values('run_date').reset_index(drop=True); c['Y']=c.A.clip(lower=.05)
def wf(x,cols,y='Y',burn=6,fixed=False):
    out=pd.Series(np.nan,index=x.index); days=sorted(x.run_date.unique())
    for k in range(burn,len(days)):
        tr,te=x[x.run_date<days[k]],x[x.run_date==days[k]]
        if fixed: out[te.index]=te[cols[0]]*tr[y].sum()/tr[cols[0]].sum(); continue
        g=lambda z:np.column_stack([np.ones(len(z))]+[np.log(z[k2]) for k2 in cols])
        m=sm.GLM(tr[y],g(tr),family=sm.families.Gamma(sm.families.links.Log())).fit(); out[te.index]=m.predict(g(te))
    return out
def dev(y,f): return 2*(y/f-1-np.log(y/f))
def table(x,specs,lab,base):
    F={k:wf(x,v,fixed=fx) for k,(v,fx) in specs.items()}; ok=F[base].notna(); t=x[ok]
    print(f'\n## {lab}: scored {ok.sum()} names, {t.run_date.nunique()} days (first 6 days burn-in). Negative difference = better than "{base}"')
    for k,f in F.items():
        f=f[ok]; dd=dev(t.Y,f)-dev(t.Y,F[base][ok]); ae=(t.A-f).abs()-(t.A-F[base][ok]).abs()
        z=t.assign(f=f); r=rhoCI(z,'f')
        one=np.ones(len(t))
        print(f'  {k:28s} deviance {dev(t.Y,f).mean():.3f} diff {fmt(bootsum(dd,one,t.run_date))} | MAE {(t.A-f).abs().mean():.2f} diff {fmt(bootsum(ae,one,t.run_date),2)} | medAE {(t.A-f).abs().median():.2f} | rho {r[0]:+.3f}')
    return F
sp={'implied x const':(['imp'],True),'hist x const':(['hmed'],True),'judge x const':(['judge'],True),'searcher x const':(['searcher_abs'],True),'implied fit':(['imp'],False),'implied+judge':(['imp','judge'],False),'implied+judge+rv+hist':(['imp','judge','rvd','hmed'],False)}
c['gm']=np.sqrt(c.imp*c.judge); c['gm4']=(c.imp*c.judge*c.searcher_abs)**(1/3); sp['geo mean(implied,judge) x c']=(['gm'],True)
F=table(c,sp,'usable implied','implied x const')
n=d[d.imp.isna()].dropna(subset=['hmed','rvd']).sort_values('run_date').reset_index(drop=True); n['Y']=n.A.clip(lower=.05)
table(n,{'hist x const':(['hmed'],True),'judge x const':(['judge'],True),'searcher x const':(['searcher_abs'],True),'hist+rv':(['hmed','rvd'],False),'judge+hist+rv':(['judge','hmed','rvd'],False)},'no usable implied','hist x const')
print('\n## Is the judges\' gain only in badly quoted chains? partial within-day rho: rank of judge/implied against |move|/implied (>0 = the disagreement is informative)')
c['q']=c.judge/c.imp; c['r']=c.A/c.imp; c['s_q']=c.searcher_abs/c.imp
for lab,m in {'all':c.A>=0,'spread<=.15':c.atm_spread<=.15,'spread .15-.35':(c.atm_spread>.15)&(c.atm_spread<=.35),'spread>.35':c.atm_spread>.35,'dte<=7':c.dte<=7,'dte>7':c.dte>7,'v2':c['sample']=='v2','v3_dev':c['sample']=='v3_dev','v3_nov':c['sample']=='v3_nov'}.items():
    x=c[m]; print(f'  {lab:15s} n {len(x):3d} days {x.run_date.nunique():2d} judges {fmt(rhoCI(x,"q","r"))}  searcher {fmt(rhoCI(x,"s_q","r"))}')
print('\n## realised/implied by judge/implied ratio'); c['b']=pd.cut(c.q,[0,.9,1.0,1.1,9])
for b,x in c.groupby('b',observed=True): print('  ',b,len(x),x.run_date.nunique(),'mean ratio %.2f [%.2f,%.2f]'%bootsum(x.A,x.imp,x.run_date),'median %.2f'%x.r.median(),'median spread %.2f'%x.atm_spread.median())
