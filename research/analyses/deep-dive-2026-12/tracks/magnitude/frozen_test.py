"""Frozen rules for the holdout. python3 frozen_test.py                      -> discovery (reproduces report.md)
                              python3 frozen_test.py panel_all.csv 2026-12-31 2026-12-01 -> December, run ONCE by the verifier."""
import sys; from load import *; from stats import *
import importlib,io,contextlib
a=sys.argv[1:]; d=load(*(a[:2] if a else [])); d=d[d.run_date>=(a[2] if len(a)>2 else '2026-01-01')]
if 'pending' in d: d=d[(d.pending.astype(str)!='True')&d.mv_close.notna()]
B=lambda t:f'{t[0]:.2f} [{t[1]:.2f}, {t[2]:.2f}]'
dev=lambda y,f:2*(y/f-1-np.log(y/f))
print(len(d),'names',d.run_date.nunique(),'days',d.run_date.min(),d.run_date.max())
u=d[d.imp.notna()]; h=d[d.imp.isna()&d.hmed.notna()]
print('M1 implied too high: sum|mv_close|/sum event_implied (pass: upper bound < 1)',len(u),B(bootsum(u.A,u.imp,u.run_date)))
r=[(x.A.sum()/x[f].sum()) for x,f in((h,'hmed'),(u,'imp'))]
print('M2a history fallback too low: same ratio on hist_median_abs, no usable implied (pass: lower bound > 1)',len(h),B(bootsum(h.A,h.hmed,h.run_date)),'; scale gap fallback/implied %.2f'%(r[0]/r[1]))
Y=h.A.clip(lower=.05); print('M2b judges beat history there: gamma deviance(1.09 x judge) - deviance(1.47 x hist) (pass: upper bound < 0)',B(bootsum(dev(Y,1.09*h.judge)-dev(Y,1.47*h.hmed),np.ones(len(h)),h.run_date)),'; same with absolute error',B(bootsum((h.A-1.09*h.judge).abs()-(h.A-1.47*h.hmed).abs(),np.ones(len(h)),h.run_date)))
Y=u.A.clip(lower=.05); print('M3 judges do NOT beat implied where it exists: deviance(.81 x judge) - deviance(.82 x implied) (null holds if the interval contains 0 or is above it)',B(bootsum(dev(Y,.81*u.judge)-dev(Y,.82*u.imp),np.ones(len(u)),u.run_date)))
from scipy.stats import norm
def mark(S,K,sig,t):
    s=np.maximum(sig*np.sqrt(np.maximum(t,0)),1e-9); d1=np.log(S/K)/s+s/2; d2=d1-s
    return S*norm.cdf(d1)-K*norm.cdf(d2)+K*norm.cdf(-d2)-S*norm.cdf(-d1)
c=d[d.strad.notna()&d.rvd.notna()&((d.entry_close/d.spot-1).abs()<=.15)].copy(); c['T']=np.maximum([np.busday_count(x,y,holidays=['2026-11-26','2026-12-25']) for x,y in zip(c.run_date,c.expiry)],1)
def net(x,side,k=1.):
    V=mark(x.entry_close*(1+x.mv_close/100),x.strike,x.rvd/100*k,x['T']-1)/x.spot*100
    return side*(V-x.strad)-.5*x.atm_spread*(x.strad+V)
t=c[c.atm_spread<=.10]
print('M4 LONG straddle net of spread, every name, share of premium (rule-out holds: upper bound < 0)',len(c),B(bootsum(net(c,1),c.strad,c.run_date)))
for k in(1.,1.3): n=net(t,-1,k); print(f'M5 SHORT straddle net, atm_spread<=.10, residual vol k={k} (pass only if lower bound > 0 at BOTH k)',len(t),t.run_date.nunique(),'d',B(bootsum(n,t.strad,t.run_date)),'per-name sd %.2f worst %.2f'%((n/t.strad).std(),(n/t.strad).min()))
e=c[c['T']==1]; n=net(e,-1); g=-(mark(e.entry_close*(1+e.mv_close/100),e.strike,e.rvd/100,0*e['T'])/e.spot*100-e.strad)
if len(e): print('M5x expiry on the reaction day, payoff exact (pass: net lower bound > 0 AND >=3 run days): short gross',len(e),e.run_date.nunique(),'d',B(bootsum(g,e.strad,e.run_date)),'net',B(bootsum(n,e.strad,e.run_date)))
def bk(x,f,tgt=None):
    o=[]
    for k,z in x.groupby('run_date'):
        w=f(z); w=w/w.sum(); G=1 if tgt is None else min(1,tgt/np.sqrt(((w*z.judge)**2).sum())); o.append((G*w*z.ret_strategy).sum())
    return np.array(o)
for cut in(60,80):
    x=d[d.panel_pct>=cut]; e_,i_=bk(x,lambda z:z.judge*0+1),bk(x,lambda z:1/z.judge); v=bk(x,lambda z:z.judge*0+1,5.); I=rng.integers(0,len(e_),(4000,len(e_))); s=lambda q:q[I].mean(1)/q[I].std(1,ddof=1); S=lambda q:q.mean()/q.std(ddof=1)
    for nm,q in(('1/judge weights',i_),('gross scaled to 5% predicted day risk',v)): print(f'M6 pct>={cut}, {nm} vs equal: day mean {q.mean():+.2f} vs {e_.mean():+.2f}, sd {q.std(ddof=1):.1f} vs {e_.std(ddof=1):.1f}, worst {q.min():+.1f} vs {e_.min():+.1f}, mean/sd diff {S(q)-S(e_):+.2f} [{np.percentile(s(q)-s(e_),2.5):+.2f}, {np.percentile(s(q)-s(e_),97.5):+.2f}] ({len(e_)} days; null holds if it contains 0)')
print('M7 panel_pct carries move size: within-day rho(panel_pct, judge size) (pass: lower bound > .2)',fmt(rhoCI(d,'panel_pct','judge'),2))
