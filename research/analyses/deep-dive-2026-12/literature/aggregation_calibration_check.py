"""Numbers behind aggregation-calibration.md. Discovery file only (never panel_all.csv, so December stays unseen).
v3 = v3_dev + v3_nov. Uncertainty: 4000 bootstrap draws of whole run days. No network. ~30 s."""
import os, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); rng=np.random.default_rng(20261224)
d=pd.read_csv(os.path.join(H,'../data/panel_discovery.csv'))
d=d[(d.pending!=True)&(d.duplicate_event!=True)&d.mv_strategy.notna()]
v=d[d['sample'].isin(['v3_dev','v3_nov'])].reset_index(drop=True)
M=['opus5','opus55','sonnet55','fable51']; B=4000
PC=v[[f'ep_{m}_pct_signed' for m in M]].values; PU=np.clip(v[[f'ep_{m}_p_up' for m in M]].values/100,.02,.98)
mv=v.mv_strategy.values; up=(mv>0)*1.; days=v.run_date.values; ud=np.unique(days); G=[np.where(days==x)[0] for x in ud]
def boot(f,g=G):
    s=[f(np.concatenate([g[i] for i in rng.integers(0,len(g),len(g))])) for _ in range(B)]
    return np.nanpercentile(s,[2.5,97.5]).round(2)
print('names',len(v),'days',len(ud))
print('\n1. DEPENDENCE'); 
for lab,X in(('pct_signed',PC),('p_up logit',np.log(PU/(1-PU)))):
    C=np.corrcoef(X.T); r=C[np.triu_indices(4,1)].mean(); print(lab,'mean pairwise r',r.round(3),'equivalent independent n',round(4/(1+3*r),2))
E=PU-up[:,None]; r=np.corrcoef(E.T)[np.triu_indices(4,1)].mean(); print('error (p_up-outcome) mean r',r.round(3),'(mostly the shared outcome, not evidence of shared mistakes)')
S=np.sign(PC); n_ag=(np.abs(S.sum(1))==4); print('all four same side',n_ag.mean().round(3),'n',n_ag.sum())
wr=(S*np.sign(mv)[:,None]<0); p=wr.mean(0); print('single-judge hit',(1-p).round(3),'all four wrong',wr.all(1).mean().round(3),'if independent',np.prod(p).round(3))
print('\n2. AGGREGATORS (within-day rho to mv_strategy; top 20% by |score|, matched count)')
srt=np.sort(PC,1); lo=np.log(PU/(1-PU))
A={'mean pct (live)':PC.mean(1),'median = 50% trimmed (4 judges)':srt[:,1:3].mean(1),'mean log-odds p_up':lo.mean(1),
 'unanimous min |pct|':np.where(n_ag,S[:,0]*np.abs(PC).min(1),0)}
for i,m in enumerate(M): A['single '+m]=PC[:,i]
def wrho(s):
    out=[]
    for g in G:
        if len(g)>=5 and np.ptp(s[g])>0: out.append((pd.Series(s[g]).corr(pd.Series(mv[g]),method='spearman'),len(g)))
        else: out.append((np.nan,0))
    return np.array(out)
def wavg(a): k=~np.isnan(a[:,0]); return (a[k,0]*a[k,1]).sum()/a[k,1].sum()
base=wrho(A['mean pct (live)']); K=int(round(.2*len(v))); T={}
for k,s in A.items():
    a=wrho(s); ix=rng.integers(0,len(G),(B,len(G))); ci=np.percentile([wavg(a[i]) for i in ix],[2.5,97.5]).round(2)
    df=np.percentile([wavg(a[i])-wavg(base[i]) for i in ix],[2.5,97.5]).round(2)
    t=np.argsort(-np.abs(s),kind='stable')[:K]; m=np.zeros(len(v),bool); m[t]=1; T[k]=m; rt=np.sign(s)*mv
    f=lambda q:rt[q][m[q]].mean() if m[q].any() else np.nan
    x=np.sort(rt[m]); drop=np.delete(rt[m],np.argsort(-np.abs(rt[m]))[:3]).mean()
    print(f"{k:34s} rho {wavg(a):+.3f} {ci} d-vs-live {df} | top{K}: mean {rt[m].mean():+.2f} {boot(f)} med {np.median(rt[m]):+.2f} drop3 {drop:+.2f} hit {(rt[m]>0).mean():.2f} days {len(set(days[m]))}")
print('\n3. RECALIBRATION / EXTREMISING  p = 1/(1+exp(-a*mean logodds)); Brier vs 0.25; stock-up')
L=lo.mean(1); 
def br(a,q): return ((1/(1+np.exp(-a*L[q]))-up[q])**2).mean()
q0=np.arange(len(v)); dv=np.where(v['sample']=='v3_dev')[0]; nv=np.where(v['sample']=='v3_nov')[0]
grid=np.arange(-3,8.01,.05); fit=lambda q:grid[np.argmin([br(a,q) for a in grid])]
print('best a on dev',fit(dv).round(2),'on nov',fit(nv).round(2),'all',fit(q0).round(2))
print('best a, day bootstrap 95%',np.percentile([fit(np.concatenate([G[i] for i in rng.integers(0,len(G),len(G))])) for _ in range(500)],[2.5,97.5]))
for a in(0,1,1.485,1.732,fit(dv)): print(f'a={a:.3f} Brier dev {br(a,dv):.4f} nov {br(a,nv):.4f} all {br(a,q0):.4f} all minus coin {br(a,q0)-.25:+.4f}', np.percentile([br(a,np.concatenate([G[i] for i in rng.integers(0,len(G),len(G))]))-.25 for _ in range(1000)],[2.5,97.5]).round(4))
print('\n4. ABSTENTION: signed return of live panel by |panel_pct| kept share')
s=A['mean pct (live)']; rt=np.sign(s)*mv; o=np.argsort(-np.abs(s),kind='stable')
for sh in(.1,.2,.3,.5,1):
    k=int(round(sh*len(v))); m=np.zeros(len(v),bool); m[o[:k]]=1
    print(f"keep {sh:.0%} n {k} days {len(set(days[m]))} mean {rt[m].mean():+.2f} {boot(lambda q:rt[q][m[q]].mean() if m[q].any() else np.nan)} median {np.median(rt[m]):+.2f} hit {(rt[m]>0).mean():.3f} {boot(lambda q:(rt[q][m[q]]>0).mean() if m[q].any() else np.nan)}")
sl=lambda q:np.polyfit(np.abs(s[q]),rt[q],1)[0]*10
print('slope: points of signed return per 10 points of panel_pct',sl(q0).round(3),boot(sl))
print('\n5. DISAGREEMENT at fixed |panel_pct|: OLS signed return on |pct| and sd of judges')
sd=PC.std(1,ddof=1); f=lambda q:np.linalg.lstsq(np.c_[np.ones(len(q)),np.abs(s[q]),sd[q]],rt[q],rcond=None)[0][2]*10
print('points per +10 sd',f(q0).round(2),boot(f))
print('\n6. DIVERSITY: correlation with the live panel mean')
for c in['v3b_pct_signed','h_evolving_p_up','h_control_p_up','searcher_sum','priced_lean','neg_runup']:
    x=v[c].values.astype(float); k=~np.isnan(x); print(c,'n',k.sum(),'days',len(set(days[k])),'r',np.corrcoef(x[k],s[k])[0,1].round(2) if k.sum()>9 else None)
print('\n7. POWER AND COST')
hit=(rt>0)*1.
def icc(y):
    k=len(y); n=np.array([len(g) for g in G]); n0=(k-(n**2).sum()/k)/(len(G)-1)
    msb=sum(len(g)*(y[g].mean()-y.mean())**2 for g in G)/(len(G)-1); msw=sum(((y[g]-y[g].mean())**2).sum() for g in G)/(k-len(G)); return (msb-msw)/(msb+(n0-1)*msw)
for lab,y in(('hit',hit),('signed ret',rt),('raw mv',mv)): print('ICC within day',lab,round(icc(y),3))
from scipy.stats import norm
for h in(.55,.575,.6,.65): 
    for lab,za in(('one-sided 5%',1.645),('t>3 hurdle',3.)): print(f'hit {h}: {lab}, 80% power: independent events n = {((za*.5+.8416*np.sqrt(h*(1-h)))/(h-.5))**2:.0f}')
top=T['mean pct (live)']; m_=np.abs(mv); print('mean |mv_strategy| all',m_.mean().round(2),'median',np.median(m_).round(2),'top20',m_[top].mean().round(2),'sd signed top20',rt[top].std(ddof=1).round(2),'all',rt.std(ddof=1).round(2))
for c in(.25,.5,1.,1.5): print(f'round-trip cost {c}: break-even hit {0.5+c/(2*m_.mean()):.3f} (if wins and losses are equally large)')
for e in(1,2,3,4): print(f'true mean net {e}% per name: n for 80% power one-sided 5% at top20 sd = {((1.645+.8416)*rt[top].std(ddof=1)/e)**2:.0f}')
print('names per run day in top20',(K/len(ud)).__round__(2))

print('\n8. IS THE BEST SINGLE JUDGE REAL? (chosen after seeing section 2; best of 8 scores)')
def tops(ss,y,k): t=np.argsort(-np.abs(ss),kind='stable')[:k]; return (np.sign(ss[t])*y[t]).mean()
obs={k:tops(x,mv,K) for k,x in A.items()}; mx=[]
for _ in range(2000):
    y=mv.copy()
    for g in G: y[g]=y[rng.permutation(g)]
    mx.append([tops(x,y,K) for x in A.values()])
mx=np.array(mx); zz=(np.array(list(obs.values()))-mx.mean(0))/mx.std(0); zm=((mx-mx.mean(0))/mx.std(0)).max(1)
for k,q,c in zip(A,zz,range(8)): print(f'{k:34s} z {q:+.2f} single p {(mx[:,c]>=obs[k]).mean():.3f} family-wise p {(zm>=q).mean():.3f}')
o5=A['single opus5']; a,b=T['single opus5'],T['mean pct (live)']; r5=np.sign(o5)*mv
dfn=lambda q:r5[q][a[q]].mean()-rt[q][b[q]].mean() if a[q].any() and b[q].any() else np.nan
print('opus5 top75 minus live top75',dfn(q0).round(2),boot(dfn),'overlap',(a&b).sum())
for smp in('v2','v3_dev','v3_nov'):
    w=d[d['sample']==smp]; X=w[[f'ep_{m}_pct_signed' for m in M]]; ok=X.notna().all(axis=1); w=w[ok]; X=X[ok].values; y=w.mv_strategy.values; k=int(round(.2*len(w)))
    print(smp,'n',len(w),'days',w.run_date.nunique(),'top',k,{**{m:round(tops(X[:,i],y,k),2) for i,m in enumerate(M)},'panel mean':round(tops(X.mean(1),y,k),2),'always short':round(-y.mean(),2)})
print('\n9. CHECKS ON SECTION 8')
bs=[dfn(np.concatenate([G[i] for i in rng.integers(0,len(G),len(G))])) for _ in range(B)]
print('99.3% interval (7 alternatives to the live mean, Bonferroni)',np.nanpercentile(bs,[.36,99.64]).round(2))
print('short share: opus5 top75',(np.sign(o5)[a]<0).mean().round(2),'live top75',(np.sign(s)[b]<0).mean().round(2))
print('only opus5 picks',(a&~b).sum(),'mean',r5[a&~b].mean().round(2),'| only live picks',(b&~a).sum(),'mean',rt[b&~a].mean().round(2))
for lab,x in(('opus5',o5),('live mean',s)):
    m=np.abs(x)>=80; y=np.sign(x)*mv; print(lab,'real-time rule |pct|>=80: n',m.sum(),'days',len(set(days[m])),'mean',y[m].mean().round(2),'median',np.median(y[m]).round(2),'drop3',np.delete(y[m],np.argsort(-np.abs(y[m]))[:3]).mean().round(2),boot(lambda q:y[q][m[q]].mean() if m[q].any() else np.nan))
