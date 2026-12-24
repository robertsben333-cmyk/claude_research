"""Judges track, exploration. python3 judges.py > results.txt"""
from lib import *
d=load(); N=[0]
def rr(d,s,o='mvs'):
    p=rho_parts(s,d[o].to_numpy(),d.run_date); w=dayw(len(p)); b=rho(p,w); return rho(p)[0],*ci(b),b
def book(d,s,share=None,thr=None):
    a=np.abs(s); t=thr if thr is not None else np.quantile(a,1-share)
    m=(a>=t)&(s!=0); r=np.sign(s)*d.mv_strategy.to_numpy(); q=daymean(r,d.run_date,m); w=dayw(len(q)); t2=w@q
    b=t2[:,0]/np.maximum(t2[:,1],1); x=r[m]; 
    k=np.argsort(-np.abs(x))[3:]
    return dict(n=int(m.sum()),days=int((q[:,1]>0).sum()),hit=(x>0).mean(),mean=x.mean(),lo=ci(b)[0],hi=ci(b)[1],med=np.median(x),drop3=x[k].mean(),b=b,m=m)
f=lambda b:f"n {b['n']:3d}/{b['days']:2d}d hit {b['hit']:.0%} mean {b['mean']:+.2f} [{b['lo']:+.2f},{b['hi']:+.2f}] med {b['med']:+.2f} drop3 {b['drop3']:+.2f}"
S={'v3':d[d.v3].reset_index(drop=True),'v2':d[~d.v3].reset_index(drop=True)}
S['v3_dev']=d[d['sample']=='v3_dev'].reset_index(drop=True); S['v3_nov']=d[d['sample']=='v3_nov'].reset_index(drop=True)
for k,x in S.items(): print(k,len(x),x.run_date.nunique(),'days; base rate up',round(x.y.mean(),3),'mean mv',round(x.mv_strategy.mean(),2))
print('\n== 1 per judge & subset, live rule (mean signed percentile): within-day rank corr with move/expected move')
full={k:rr(x,score(x,M))[3] for k,x in S.items()}
for s in SUBS:
    o=[]
    for k in('v3','v2','v3_dev','v3_nov'):
        r,l,h,b=rr(S[k],score(S[k],s)); df=b-full[k]
        o.append(f"{k} {r:+.3f} [{l:+.2f},{h:+.2f}]"+(f" vs4 {np.mean(df):+.3f} [{ci(df)[0]:+.2f},{ci(df)[1]:+.2f}]" if k=='v3' else ''))
    print(f'{name(s):16s}',' | '.join(o))
print('\n== 2 books, same count: top 20% by |score| in the sample; return on the side, gross')
for k in('v3','v2'):
    F=book(S[k],score(S[k],M),.2)
    for s in SUBS:
        b=book(S[k],score(S[k],s),.2); df=b['b']-F['b']; print(k,f'{name(s):16s}',f(b),f"vs4 {b['mean']-F['mean']:+.2f} [{ci(df)[0]:+.2f},{ci(df)[1]:+.2f}] overlap {(b['m']&F['m']).sum()/F['m'].sum():.0%}")
print('\n== 2b live rule |pct|>=80 and >=60')
for k in S:
    for t in(80,60): print(k,t,f(book(S[k],score(S[k],M),thr=t)))
print('\n== 3 aggregation scale, four judges')
for k in('v3','v2'):
    for a in('pct','raw','raw_scaled','z','pup','pup_c','median_pct','vote','weakest'):
        s=score(S[k],M,a); r,l,h,b=rr(S[k],s); df=b-full[k]; r2=rr(S[k],s,'mv_strategy')[0]; rc=rr(S[k],s,'mv_close')[0]
        bk=f(book(S[k],s,.2)) if a!='vote' else f(book(S[k],s,thr=4))
        print(k,f'{a:11s} rho {r:+.3f} [{l:+.2f},{h:+.2f}] vs pct {r-rho(rho_parts(score(S[k],M),S[k].mvs.to_numpy(),S[k].run_date))[0]:+.3f} [{ci(df)[0]:+.2f},{ci(df)[1]:+.2f}] raw-mv {r2:+.3f} close {rc:+.3f} | {bk}')
print('\n== 4 direction: sign hit rate per judge, all names and by |own pct| band')
for k in('v3','v2'):
    x=S[k]
    for s in [(m,) for m in M]+[tuple(M)]:
        sc=score(x,s); o=[]
        for lo,hi in((0,101),(0,50),(50,80),(80,101)):
            m=(np.abs(sc)>=lo)&(np.abs(sc)<hi)&(sc!=0); ok=(np.sign(sc)*x.mv_strategy.to_numpy()>0).astype(float)
            q=daymean(ok,x.run_date,m); w=dayw(len(q)); t=w@q; b=t[:,0]/np.maximum(t[:,1],1); o.append(f"[{lo},{hi}) {ok[m].mean():.0%} ({m.sum()}) [{ci(b)[0]:.0%},{ci(b)[1]:.0%}]")
        print(k,f'{name(s):16s} share long {(sc>0).mean():.0%} |',' '.join(o))
