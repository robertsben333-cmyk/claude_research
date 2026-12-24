"""Part 1: the claims frozen on 2026-11-13 scored on the names after that date. Part 2: a scan of 30 features with a
family-wise correction (whole days sign-flipped, max |t| over features)."""
from common import *
d=load(); S={'v2':d[d.v=='v2'],'v3_dev':d[d['sample']=='v3_dev'],'v3_nov':d[d['sample']=='v3_nov'],'v3':d[d.v=='v3'],'all':d}
print('BASE RATES (ret = move on the panel side, gross)')
for k,x in S.items():
    for lo in(0,60,80):
        q=x[x.panel_pct>=lo]; m,t,n,kd=dayt(q); print(f'{k:7s} >={lo:2d} {m:+.2f} t{t:+.2f} n{n} d{kd} med{q.ret.median():+.2f} hit{(q.ret>0).mean()*100:.0f} short-all {-q.mv_strategy.mean():+.2f}')
print('\nPART 1: frozen 11-13 claims. diff = group minus rest')
C={'H1 cap .3-10bn':d.mid_cap,'H2 px 10-50':((d.px>=10)&(d.px<50))*1.,'H3 side agrees 5d':(d.agree_runup5>0)*1.,'H4 long':d.is_long,'H5 chain ok':d.chain_ok,'H6 not tech':1-d.tech}
for c,g in C.items():
  for lo in((0,60,80)):
    for k in('v2','v3_dev','v3_nov','v3'):
        x=S[k]; x=x[(x.panel_pct>=lo)&g.loc[x.index].notna()]; gg=g.loc[x.index]
        a=x[gg==1]; b=x[gg==0]
        if len(a)<4 or len(b)<4: print(f'{c:18s}>={lo:2d} {k:7s} too few {len(a)}/{len(b)}'); continue
        b_,t=diff_t(x.ret.values,gg.values,x.run_date.values); m,ta,n,kd=dayt(a)
        print(f'{c:18s}>={lo:2d} {k:7s} in {m:+.2f} (t{ta:+.1f} n{n} d{kd} med{a.ret.median():+.2f} hit{(a.ret>0).mean()*100:.0f}) out {b.ret.mean():+.2f} (n{len(b)}) diff {b_:+.2f} t{t:+.2f}')
x=S['v3_nov']; q=x[(x.panel_pct>=60)&x.mid_cap.notna()]
f=lambda z:z[z.mid_cap==1].ret.mean()-z[z.mid_cap==0].ret.mean()
print('H1 v3_nov >=60 diff CI',boot(q,f),'group CI',boot(q[q.mid_cap==1],lambda z:z.ret.mean()))
for lab,w in(('drop 3 largest |move|',q.drop(q.ret.abs().nlargest(3).index)),('clip 15',q.assign(ret=q.ret.clip(-15,15)))): print(' ',lab,f(w),w[w.mid_cap==1].ret.mean())
print('\nPART 2: scan. t = day-clustered t of ret on the within-sample rank of the feature')
FE=['log_cap','mid_cap','log_dv','vol20','retail_tilt','churn_pct','px','is_amc','is_long','tech','hist_n','hist_median_abs','expected_move','event_implied','atm_iv','atm_spread','chain_ok','imp_over_hist','event_noise','agree_runup5','agree_runup20','agree_last','agree_skew','agree_lean','agree_bar','agree_52w','abs_runup20','from_52w_high','day_size','panel_pct_sd','panel_pct','n_findings','conv_over_vol']
rg=np.random.default_rng(3)
def scan(x,met):
    T={};M=[]
    y={'ret':x.ret,'scaled':(x.ret/x.vol20.fillna(x.vol20.median())*15).clip(-20,20),'clip':x.ret.clip(-15,15)}[met]
    days=x.run_date.unique(); fl=rg.choice([-1,1],(400,len(days))); di=pd.Categorical(x.run_date,categories=days).codes
    z={}
    for f in FE:
        k=x[f].notna().values
        if k.sum()<30 or x[f][k].nunique()<2: continue
        r=x[f][k].rank(pct=True).values
        b,t=diff_t(y.values[k],r,x.run_date.values[k]); T[f]=(b,t,k.sum()); z[f]=(k,r)
    for s in fl:
        yy=y.values*s[di]; M.append(np.nanmax([abs(diff_t(yy[k],r,x.run_date.values[k])[1]) for k,r in z.values()]))
    M=np.array(M); return {f:(b,t,n,(M>=abs(t)).mean()) for f,(b,t,n) in T.items()}
for lo in(0,60):
  for met in('ret','clip'):
    R={k:scan(S[k][S[k].panel_pct>=lo],met) for k in('v2','v3_dev','v3_nov','v3')}
    print(f'\n--- panel_pct>={lo}, metric {met}; slope = bottom to top of rank; fwp = family-wise p')
    for f in sorted(R['v3'],key=lambda f:-abs(R['v3'][f][1])):
        print(f'{f:16s}'+' | '.join(f"{k} {R[k][f][0]:+6.2f} t{R[k][f][1]:+.2f}"+(f" fwp{R[k][f][3]:.2f}" if k in('v2','v3') else '') if f in R[k] else f'{k} n/a' for k in R))
