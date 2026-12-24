"""Independent check of track 'combination'. Own code; nothing imported from the analyst. python3 verify.py > verify.txt"""
import json, os, sys, numpy as np, pandas as pd
from scipy.stats import spearmanr, rankdata
ROOT='/home/user/claude_research'; rng=np.random.default_rng(20261224)
A=pd.read_csv(ROOT+'/research/analyses/deep-dive-2026-12/data/panel_all.csv')
A=A[A['sample']!='v2'].copy()
pr={}
for d in A.run_date.unique():
    p=f'{ROOT}/research/{d[:4]}/{d[5:7]}/{d}/edge-panel/sweep.json'
    if os.path.exists(p):
        for x in json.load(open(p))['names']: pr[d,x['ticker']]=x.get('hunt_priority')
    else: print('no sweep',d)
A['prio']=[pr.get(k) for k in zip(A.run_date,A.ticker)]
A['EP']=A.panel_pct_signed; A['s']=np.sign(A.EP); A['ret']=A.s*A.mv_strategy; A['reth']=A.s*A.h_move; A['retc']=A.s*A.mv_close
A['H']=A.h_evolving_p_up-50; A['C']=A.h_control_p_up-50; A['M']=A[['H','C']].mean(axis=1).where(A.H.notna())
DISC=A[A['sample']!='v3_dec']; DEC=A[A['sample']=='v3_dec']

def daysums(f,x,y):
    out={}
    for d,g in f[[x,y,'run_date']].dropna().groupby('run_date'):
        a=rankdata(g[x]); b=rankdata(g[y]); a=a-a.mean(); b=b-b.mean(); out[d]=(a@b,a@a,b@b,len(g))
    return out
def pr_(rows): r=np.sum(rows,axis=0); return r[0]/np.sqrt(r[1]*r[2]) if r[1]*r[2]>0 else np.nan
def rhocmp(lab,f,x,ref,y='mv_strategy',B=4000):
    f=f.dropna(subset=[x,ref,y]); a=daysums(f,x,y); b=daysums(f,ref,y); D=list(a); a=np.array([a[d] for d in D]); b=np.array([b[d] for d in D])
    bs=[];ba=[];bb=[]
    for _ in range(B):
        i=rng.integers(0,len(D),len(D)); u,v=pr_(a[i]),pr_(b[i]); bs.append(u-v);ba.append(u);bb.append(v)
    q=lambda z:'[%+.2f,%+.2f]'%tuple(np.nanpercentile(z,[2.5,97.5]))
    # mean of daily rhos, days of >=5 names: other weighting
    dd=[(r[0]/np.sqrt(r[1]*r[2]))-(s[0]/np.sqrt(s[1]*s[2])) for r,s in zip(a,b) if r[3]>=5 and r[1]*r[2]*s[1]*s[2]>0]
    print(f'{lab}: n {len(f)}/{len(D)}d new {pr_(a):+.3f} {q(ba)} ref {pr_(b):+.3f} {q(bb)} diff {pr_(a)-pr_(b):+.3f} {q(bs)}; mean daily diff {np.mean(dd):+.3f}, days better {np.sum(np.array(dd)>0)}/{len(dd)}')
def gap(lab,f,m,r='ret',B=4000,perm=4000):
    ok=f[r].notna(); f=f[ok]; m=np.asarray(m)[ok.to_numpy()]; v=f[r].to_numpy(); d=f.run_date.to_numpy(); D=np.unique(d)
    if m.sum()<3 or (~m).sum()<3: print(lab,'too few',m.sum(),(~m).sum()); return
    T=np.array([[v[(d==k)&m].sum(),((d==k)&m).sum(),v[(d==k)&~m].sum(),((d==k)&~m).sum()] for k in D]); bs=[]
    for _ in range(B):
        t=T[rng.integers(0,len(D),len(D))].sum(0)
        if t[1] and t[3]: bs.append(t[0]/t[1]-t[2]/t[3])
    g=v[m].mean()-v[~m].mean(); nul=[]
    for _ in range(perm):           # shuffle the flag inside each day
        q=m.copy()
        for k in D: j=np.where(d==k)[0]; q[j]=rng.permutation(q[j])
        nul.append(v[q].mean()-v[~q].mean())
    c=np.clip(v,-20,20); big=np.argsort(-np.abs(v))[:3]; k=np.ones(len(v),bool); k[big]=False
    lo=[v[m&(d!=x)].mean()-v[~m&(d!=x)].mean() for x in D if (m&(d!=x)).sum() and (~m&(d!=x)).sum()]
    print(f'{lab}: {m.sum()} v {(~m).sum()}/{len(D)}d mean {v[m].mean():+.2f} v {v[~m].mean():+.2f} hit {(v[m]>0).mean():.0%} v {(v[~m]>0).mean():.0%} med {np.median(v[m]):+.1f} v {np.median(v[~m]):+.1f} | GAP {g:+.2f} [{np.percentile(bs,2.5):+.1f},{np.percentile(bs,97.5):+.1f}] within-day perm p {np.mean(np.abs(nul)>=abs(g)):.3f} | cap20 {c[m].mean()-c[~m].mean():+.2f} ex3 {v[m&k].mean()-v[~m&k].mean():+.2f} LOO-day [{min(lo):+.1f},{max(lo):+.1f}]')
    return g
def prio_rank(f):
    f=f.dropna(subset=['prio']).sort_values(['run_date','prio','ticker'],ascending=[True,False,True]).copy(); f['rk']=f.groupby('run_date').cumcount()+1; return f
def c4(lab,f,cut=12,full=True):
    f=prio_rank(f); T=f[f.rk<=cut]; O=f[f.rk>cut]; a=daysums(T,'EP','mv_strategy'); b=daysums(O,'EP','mv_strategy'); D=sorted(set(f.run_date)); z=(0,0,0,0)
    a_=np.array([a.get(d,z) for d in D]); b_=np.array([b.get(d,z) for d in D]); bs=[]
    for _ in range(4000): i=rng.integers(0,len(D),len(D)); bs.append(pr_(a_[i])-pr_(b_[i]))
    print(f'{lab} top{cut} n {len(T)} rho {pr_(a_):+.3f} | rest n {len(O)} on {O.run_date.nunique()}d rho {pr_(b_):+.3f} | diff {pr_(a_)-pr_(b_):+.3f} [{np.nanpercentile(bs,2.5):+.2f},{np.nanpercentile(bs,97.5):+.2f}]')
    if full: gap('   return',f,(f.rk<=cut).to_numpy()); dd=O.run_date.unique(); g=f[f.run_date.isin(dd)]; gap('   return, only days that have a rest',g,(g.rk<=cut).to_numpy())
    return f
def corr(lab,f):
    f=f.copy(); f['V']=f.v3b_pct_signed; N={'EP':'E-P','V':'v3b','H':'Hev','C':'Hctl'}; K=list(N); o=[]
    for i in range(4):
        for j in range(i+1,4):
            g=f.dropna(subset=[K[i],K[j]]); w=g[(g[K[i]]!=0)&(g[K[j]]!=0)&(g.mv_strategy!=0)&g.mv_strategy.notna()]; p=np.sign(w[K[i]])==np.sign(w.mv_strategy); q=np.sign(w[K[j]])==np.sign(w.mv_strategy)
            o.append(f'{N[K[i]]}/{N[K[j]]} {spearmanr(g[K[i]],g[K[j]])[0]:.2f} (phi {np.corrcoef(p,q)[0,1]:.2f}, n {len(g)})')
    g=f.dropna(subset=K); m=np.mean([spearmanr(g[a],g[b])[0] for i,a in enumerate(K) for b in K[i+1:]]); J=[f'ep_{x}_pct_signed' for x in('opus5','opus55','sonnet55','fable51')]
    jm=np.mean([spearmanr(*f[[a,b]].dropna().to_numpy().T)[0] for i,a in enumerate(J) for b in J[i+1:]])
    print(lab,'; '.join(o)); print(f'   all four n {len(g)}/{g.run_date.nunique()}d mean {m:.2f} -> {4/(1+3*m):.2f} opinions; gain from averaging: two at .60 x{np.sqrt(2/1.6):.3f}, four x{np.sqrt(4/(1+3*m)):.3f}; judges {jm:.2f} -> {4/(1+3*jm):.2f}; searcher p_up/E-P {spearmanr(*f[["searcher_p_up","EP"]].dropna().to_numpy().T)[0]:.2f}')
def run(lab,f):
    print('\n=====',lab,len(f),'names',f.run_date.nunique(),'days, moves missing',f.mv_strategy.isna().sum())
    f=f.copy(); f['c1']=f.EP/54+f.H/6; f['c1b']=f.c1+f.C/5.25; f['c7']=f.EP+f.v3b_pct_signed; f['c1c']=f.c1b+f.v3b_pct_signed/54
    rhocmp('C1 E-P+H v E-P',f,'c1','EP'); rhocmp('C1b +control',f,'c1b','EP'); rhocmp('C1c all four',f,'c1c','EP'); rhocmp('C1x H alone v E-P',f,'H','EP')
    g=f[(f.panel_pct>=60)&f.H.notna()]
    for r,n in(('ret','mv_strategy'),('reth','h_move')):
        gap(f'C2 [{n}]',g,(g.s*g.M>=5).to_numpy(),r); k=g[g.C.notna()]; gap(f'C2b control [{n}]',k,(k.s*k.C>=5).to_numpy(),r); gap(f'C2c evolving [{n}]',g,(g.s*g.H>=5).to_numpy(),r)
    k=f[f.H.notna()]; gap('C3 any score, same side',k,(k.s*k.H>0).to_numpy()); gap('C3 E-P>=60, mean H same side',g,(g.s*g.M>0).to_numpy())
    c4('C4',f)
    rhocmp('C5 searcher_sum v panel',f,'searcher_sum','EP'); rhocmp('C5b searcher p_up v panel',f,'searcher_p_up','EP')
    rhocmp('C7 E-P+v3b v E-P',f,'c7','EP'); rhocmp('C7b v3b alone v E-P',f,'v3b_pct_signed','EP'); corr('C6',f)
run('DISCOVERY v3 (reproduction)',DISC); run('DECEMBER (frozen rules, one shot)',DEC)
print('\n===== EXTRA, after the one shot: diagnosis, not tests of the frozen rules')
print('December E-P>=60 with an H view'); g=DEC[(DEC.panel_pct>=60)&DEC.H.notna()].assign(lean=lambda x:x.s*x.M); print(g[['run_date','ticker','session','EP','H','C','lean','ret','reth']].round(1).to_string(index=False))
run_all=A.copy(); g=A[(A.panel_pct>=60)&A.H.notna()]; gap('all v3 C2 (contains discovery)',g,(g.s*g.M>=5).to_numpy()); gap('all v3 C2 h_move',g,(g.s*g.M>=5).to_numpy(),'reth'); k=g[g.C.notna()]; gap('all v3 C2b',k,(k.s*k.C>=5).to_numpy())
for lab,F in(('disc',DISC),('dec',DEC)):
    g=F[(F.panel_pct>=80)&F.H.notna()]; gap(f'{lab} E-P>=80 mean H>=5',g,(g.s*g.M>=5).to_numpy())
    g=F[(F.panel_pct<60)&F.H.notna()]; gap(f'{lab} E-P<60 mean H>=5',g,(g.s*g.M>=5).to_numpy())
print('C4 other cut points'); 
for lab,F in(('disc',DISC),('dec',DEC),('all',A)):
    for c in(8,10,12,14): c4(lab,F,c,full=False)
    f=prio_rank(F); f['one']=1
    for lo in(60,80): h=f[f.panel_pct>=lo]; gap(f'   {lab} panel>={lo} top12 v rest',h,(h.rk<=12).to_numpy())
c4('all v3 pooled (contains discovery)',A)
print('C4 day-label placebo: shuffle priority inside each day, discovery and all: share of shuffles with a rho difference at least as large')
for lab,F in(('disc',DISC),('dec',DEC)):
    f=prio_rank(F); f=f.dropna(subset=['mv_strategy'])
    def dif(t): a=daysums(f[t],'EP','mv_strategy'); b=daysums(f[~t],'EP','mv_strategy'); return pr_(list(a.values()))-pr_(list(b.values()))
    t=(f.rk<=12).to_numpy(); o=dif(t); dv=f.run_date.to_numpy(); idx=[np.where(dv==k)[0] for k in np.unique(dv)]; n=[]
    for _ in range(300):
        q=t.copy()
        for j in idx: q[j]=rng.permutation(q[j])
        n.append(dif(q))
    print(lab,round(o,3),'one-sided p',np.mean(np.array(n)>=o))
print('C4 does size explain it: |move| top12/rest',{l:(round(x[x.rk<=12].mv_strategy.abs().mean(),1),round(x[x.rk>12].mv_strategy.abs().mean(),1)) for l,x in(('disc',prio_rank(DISC)),('dec',prio_rank(DEC)))})
