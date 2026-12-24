"""(1) Is a judged point worth more in one evidence class than in another? (2) What do the screen's few hints do to the book, in percent?
The frozen tests are in holdout.py."""
import sys,numpy as np,pandas as pd
from features import build
import warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(3)
def dboot(d,f,n=2000):
    G=[x for _,x in d.groupby('run_date')]; r=[]
    for _ in range(n):
        v=f(pd.concat([G[k] for k in rng.integers(0,len(G),len(G))])); r.append(v)
    return np.nanpercentile(r,[2.5,97.5])
def fast_mean_diff(d,m,col,n=4000):
    """mean(col|m)-mean(col|~m), day bootstrap on day sums."""
    t=pd.DataFrame(dict(g=d.run_date,a=d[col]*m,na=m.astype(float),b=d[col]*~m,nb=(~m).astype(float))).groupby('g').sum().to_numpy(); K=rng.integers(0,len(t),(n,len(t))); s=t[K].sum(1)
    with np.errstate(all='ignore'): r=s[:,0]/s[:,1]-s[:,2]/s[:,3]; o=t.sum(0)
    return o[0]/o[1]-o[2]/o[3],np.nanpercentile(r,[2.5,97.5])
def trim(x,k=3):
    x=np.asarray(x); return x[np.argsort(np.abs(x))[:-k]].mean() if len(x)>k+2 else np.nan
def line(d,m,lab):
    a,b=d[m],d[~m]; df,(lo,hi)=fast_mean_diff(d,m,'ret_strategy'); dd,(l2,h2)=fast_mean_diff(d,m,'raw_dm')
    f=lambda x:f"n {len(x):3d}/{x.run_date.nunique():2d}d mean {x.ret_strategy.mean():+6.2f} med {x.ret_strategy.median():+5.2f} drop3 {trim(x.ret_strategy):+5.2f} right {(x.ret_strategy>0).mean()*100:3.0f}%" if len(x) else 'n 0'
    print(f'  {lab:34s} YES {f(a)} | NO {f(b)} | gap {df:+.2f} [{lo:+.2f},{hi:+.2f}] day-demeaned {dd:+.2f} [{l2:+.2f},{h2:+.2f}]')
def rules(q):
    return {'R1 searcher sign = panel sign':q.Q_searcher_agrees==1,'R2 <=7 filed findings':q.Q_nfind<=7,'R3 one-sided evidence >=0.30':q.Q_onesided>=.30,
            'R4 <=1/3 of weight fresh (<=14d)':q.Q_fresh14<=1/3,'R5 primary share >=1/3':q.Q_primary>=1/3}
if __name__=='__main__':
    hold=False; q=build()
    if not hold:
        print('1. Slope of the scaled day-demeaned move on scaled judged points, two classes fitted together, day bootstrap')
        for a,b in(('S_primary','S_secondary'),('S_fresh14','S_old60'),('S_unpriced','S_priced'),('S_indep','S_shared'),('S_numeric','S_wordy'),('S_line_guidance','S_line_reported_quarter')):
            for lab,d in(('v3',q[q['sample']!='v2']),('v2',q[q['sample']=='v2'])):
                X=pd.DataFrame({k:(d[k]/d.scale) for k in(a,b)}); X=X-X.groupby(d.run_date).transform('mean'); X['y']=d.yd; X['run_date']=d.run_date
                def fit(z): return np.linalg.lstsq(z[[a,b]].to_numpy(),z.y.to_numpy(),rcond=None)[0]
                c=fit(X); G=[x.drop(columns='run_date').to_numpy() for _,x in X.groupby('run_date')]; XX=np.array([g[:,:2].T@g[:,:2] for g in G]); XY=np.array([g[:,:2].T@g[:,2] for g in G])
                r=[]
                for _ in range(2000):
                    k=rng.integers(0,len(G),len(G)); w=np.linalg.solve(XX[k].sum(0),XY[k].sum(0)); r.append(w[0]-w[1])
                lo,hi=np.percentile(r,[2.5,97.5]); print(f'  {lab} {a:18s}{c[0]:+.2f}  {b:26s}{c[1]:+.2f}  difference {c[0]-c[1]:+.2f} [{lo:+.2f},{hi:+.2f}]')
    print('2. Book, traded window, percent on the panel side, gross')
    for lab,s in((('Dec',['v3_dec']),) if hold else (('v3',['v3_dev','v3_nov']),('v3_dev',['v3_dev']),('v3_nov',['v3_nov']),('v2',['v2']))):
        for f in (60,) if hold else (0,60,80):
            d=q[q['sample'].isin(s)&(q.panel_pct>=f)]
            if len(d)<8: continue
            print(f' {lab} panel_pct>={f}: {len(d)} names'); [line(d,m,k) for k,m in rules(d).items()]
