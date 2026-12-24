"""Do the parallel stages carry independent information about the same prints? Discovery data only (to 2026-11-30).
Run: python3 combine.py > results.txt"""
import os, itertools, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); RNG=np.random.default_rng(7); B=2000; COST=1.5
d=pd.read_csv(H+'/../../data/panel_discovery.csv'); assert d.run_date.max()<'2026-12-01'
MEM=['opus5','opus55','sonnet55','fable51']; Y='mv_strategy'
d['EP']=d.panel_pct_signed; d['V3B']=d.v3b_pct_signed; d['HE']=d.h_evolving_p_up-50; d['HC']=d.h_control_p_up-50
d['SP']=d.searcher_p_up-50; d['SS']=d.searcher_sum
d['EPp']=d[[f'ep_{m}_p_up' for m in MEM]].mean(axis=1)-50; d['V3Bp']=d[[f'v3b_{m}_p_up' for m in MEM]].mean(axis=1)-50
v3=d[d['sample']!='v2'].copy()
# fixed scales (discovery sd round numbers), so a combination needs no refit: value/scale
SC=dict(EP=54,V3B=54,HE=6,HC=5.25,SP=4,SS=1.4,EPp=6,V3Bp=6)
z=lambda f,k:f[k]/SC[k]
TRIED=0
def dayrank(s,g): return s.groupby(g).rank()-s.groupby(g).transform('count').add(1)/2
def rho_days(f,x,y=Y):
    """per-day sums so a day bootstrap is cheap; pooled within-day Spearman"""
    f=f[[x,y,'run_date']].dropna(); a=dayrank(f[x],f.run_date); b=dayrank(f[y],f.run_date)
    return pd.DataFrame(dict(xy=a*b,xx=a*a,yy=b*b,d=f.run_date)).groupby('d').sum()
R=lambda t:t.xy.sum()/np.sqrt(t.xx.sum()*t.yy.sum())
def boot(tabs,fn):
    days=tabs[0].index; n=len(days); out=[]
    arr=[t.reindex(days).to_numpy() for t in tabs]
    for _ in range(B):
        i=RNG.integers(0,n,n); out.append(fn([a[i].sum(0) for a in arr]))
    return np.nanpercentile(out,[2.5,97.5]),np.nanmean(np.array(out)>0)
r_=lambda s:s[0]/np.sqrt(s[1]*s[2])
def show_rho(f,x,ref=None,y=Y,lab=None):
    global TRIED; TRIED+=1
    t=rho_days(f,x,y); ci,p=boot([t],lambda s:r_(s[0])); s=f"  {lab or x:22s} n {int(f[[x,y]].dropna().shape[0]):3d}/{len(t):2d}d  rho {R(t):+.3f} [{ci[0]:+.2f},{ci[1]:+.2f}]"
    if ref: 
        u=rho_days(f,ref,y); c2,p2=boot([t,u],lambda s:r_(s[0])-r_(s[1])); s+=f"   minus {ref} {R(t)-R(u):+.3f} [{c2[0]:+.2f},{c2[1]:+.2f}] P>0 {p2:.2f}"
    print(s)
def book(f,side,lab,count=True):
    """equal-weight per name; CI by day bootstrap of the pooled mean"""
    global TRIED; TRIED+=count
    r=(side*f[Y])[side!=0].dropna()
    if len(r)<3: print(f"  {lab:46s} n {len(r)}"); return
    g=pd.DataFrame(dict(r=r,d=f.run_date)).dropna().groupby('d').r.agg(['sum','count']).to_numpy(); k=len(g)
    m=[]
    for _ in range(B):
        s=g[RNG.integers(0,k,k)].sum(0); m.append(s[0]/s[1])
    lo,hi=np.percentile(m,[2.5,97.5]); big=r.abs().nlargest(3).index
    print(f"  {lab:46s} n {len(r):3d}/{k:2d}d  right {(r>0).mean():.0%}  mean {r.mean():+.2f} [{lo:+.1f},{hi:+.1f}] net {r.mean()-COST:+.2f}  median {r.median():+.2f}  ex-3 {r.drop(big).mean():+.2f}")
def split(f,side,mask,lab,within=None):
    """mean(mask)-mean(~mask) of side*move, null = shuffle the mask within |EP| strata (above/below median)"""
    global TRIED; TRIED+=1
    r=(side*f[Y]).to_numpy(); m=mask.to_numpy().astype(bool)
    if min(m.sum(),(~m).sum())<3: print('  too few',lab,m.sum(),(~m).sum()); return
    st=(f.EP.abs()>f.EP.abs().median()).to_numpy(); obs=r[m].mean()-r[~m].mean(); hit=(r[m]>0).mean()-(r[~m]>0).mean(); null=[]
    for _ in range(4000):
        q=m.copy()
        for s in (0,1): i=np.where(st==s)[0]; q[i]=RNG.permutation(q[i])
        null.append(r[q].mean()-r[~q].mean())
    print(f"  {lab:46s} gap {obs:+.2f}pp  hit gap {hit:+.0%}  permutation p (two-sided) {(np.abs(null)>=abs(obs)).mean():.3f}")

print('## 1. Overlap of the signals (v3 names, Spearman; and partial on the realised move)')
K=['EP','V3B','HE','HC','SP','SS']; print(v3[K].corr('spearman').round(2).to_string())
f=v3.dropna(subset=['EP','V3B','HE','HC']); c=f[['EP','V3B','HE','HC']].corr('spearman').to_numpy(); mr=c[np.triu_indices(4,1)].mean()
print(f"  4 stages on the same {len(f)} names/{f.run_date.nunique()}d: mean pairwise rho {mr:.2f} -> effective independent opinions {4/(1+3*mr):.2f} of 4")
j=[f'ep_{m}_pct_signed' for m in MEM]; cj=v3[j].corr('spearman').to_numpy(); a=cj[np.triu_indices(4,1)].mean(); print(f"  the 4 judges inside E-P: mean pairwise rho {a:.2f} -> {4/(1+3*a):.2f} of 4")
print('  error correlation: phi of right/wrong, and same-side share, on names where both take a side')
for p,q in itertools.combinations(['EP','V3B','HE','HC'],2):
    g=v3[[p,q,Y]].dropna(); g=g[(g[p]!=0)&(g[q]!=0)&(g[Y]!=0)]; s=np.sign(g[p])==np.sign(g[Y]); t=np.sign(g[q])==np.sign(g[Y])
    print(f"    {p}/{q}: n {len(g)} same side {(s==t).mean():.0%} phi {np.corrcoef(s,t)[0,1]:+.2f}; both right {(s&t).mean():.0%} both wrong {(~s&~t).mean():.0%}")
    # residual of standardised move after own best linear forecast
print('\n## 2. Each signal alone and combined, within-day rho with the traded move')
C={}
def combo(f,ks): return sum(z(f,k) for k in ks)/len(ks)
for lab,need in [('all v3 names',['EP']),('H names',['EP','HE']),('v3b names',['EP','V3B']),('H+control names',['EP','HE','HC']),('all four stages',['EP','V3B','HE','HC'])]:
    f=v3.dropna(subset=need).copy(); print(lab)
    show_rho(f,'EP')
    for k in need[1:]+['SP','SS']: show_rho(f,k,'EP')
    if len(need)>1:
        for n in range(2,len(need)+1):
            for ks in itertools.combinations(need,n): f['c']=combo(f,ks); show_rho(f,'c','EP',lab='+'.join(ks))
print('names stage H did not take (v3, H ran that day)'); hd=v3[v3.HE.notna()].run_date.unique()
show_rho(v3[v3.run_date.isin(hd)&v3.HE.isna()],'EP')
print('same, move divided by the sealed expected move'); 
f=v3.dropna(subset=['EP','HE']).copy(); f['ys']=f[Y]/f.expected_move.fillna(f.expected_move.median()); f['c']=combo(f,['EP','HE']); show_rho(f,'EP',y='ys'); show_rho(f,'HE','EP',y='ys'); show_rho(f,'c','EP',y='ys',lab='EP+HE')
print('searcher on all days incl. v2 (v2 is another prompt: shown apart)'); 
g=d[d['sample']=='v2']; show_rho(g,'EP'); show_rho(g,'SP','EP')

print('\n## 3. Incremental: within-day rank regression of the move on the signals (day-clustered t)')
def reg(f,ks,y=Y):
    global TRIED; TRIED+=1
    f=f.dropna(subset=ks+[y]); X=np.column_stack([dayrank(f[k],f.run_date)/f.groupby('run_date')[y].transform('count') for k in ks]); yy=(dayrank(f[y],f.run_date)/f.groupby('run_date')[y].transform('count')).to_numpy()
    A=np.linalg.inv(X.T@X); b=A@X.T@yy; e=yy-X@b; M=np.zeros((len(ks),)*2); D=f.run_date.to_numpy()
    for q in np.unique(D): s=X[D==q].T@e[D==q]; M+=np.outer(s,s)
    G=len(np.unique(D)); se=np.sqrt(np.diag(A@M@A)*G/(G-1)); print(f"  n {len(f)}/{G}d "+'  '.join(f"{k} {x:+.2f} (t {x/s:+.1f})" for k,x,s in zip(ks,b,se)))
for ks in (['EP','HE'],['EP','V3B'],['EP','HE','HC'],['EP','V3B','HE','HC'],['EP','SP'],['EP','SS']): reg(v3,ks)

print('\n## 4. Does confirmation pay? E-P calls, split by an independent stage')
ALL=v3.copy(); ALL['side']=np.sign(ALL.EP)
def conf(f,k,thr=0): return f.side*f[k]
for lo in (80,70,60,0):
    for k,thr in (('HE',5),('HC',5),('V3B',60)):
        f=ALL[(ALL.EP.abs()>=lo)&ALL[k].notna()]
        s=f.side*f[k]; print(f"E-P >= {lo}, names where {k} exists"); book(f,f.side,'all')
        book(f[s>0],f[s>0].side,f'{k} same side'); book(f[s<=0],f[s<=0].side,f'{k} other side or 50',0); book(f[s>=thr],f[s>=thr].side,f'{k} same side, strong (>= {thr})')
        split(f,f.side,s>0,'confirmed minus not')
print('searcher confirmation (v3)')
for lo in (80,60,0):
    f=ALL[ALL.EP.abs()>=lo]; s=f.side*f.SP; print(f'E-P >= {lo}'); book(f[s>=5],f[s>=5].side,'searcher same side by >= 5'); book(f[s<5],f[s<5].side,'searcher less',0); split(f,f.side,s>=5,'gap')
print('independent stage confirmed by E-P, the other way round')
for k,thr in (('HE',5),('HC',5),('V3B',80)):
    f=v3[(v3[k].abs()>=thr)].copy(); sd=np.sign(f[k]); a=sd*f.EP; book(f,sd,f'{k} strong, all'); book(f[a>=60],sd[a>=60],f'  and E-P >= 60 same side'); book(f[a<60],sd[a<60],f'  and E-P weaker or against',0)

print('\n## 5. Same number of bets: E-P ranking against combinations, top share of names by |score| (pooled)')
for lab,need in [('H names',['EP','HE']),('H+control names',['EP','HE','HC']),('v3b names',['EP','V3B']),('all four',['EP','V3B','HE','HC'])]:
    f=v3.dropna(subset=need).copy(); f['c']=combo(f,need); print(lab)
    for q in (.2,.35):
        for k in ('EP','c'):
            g=f[f[k].abs()>=f[k].abs().quantile(1-q)]; book(g,np.sign(g[k]),f'top {q:.0%} by '+('E-P' if k=='EP' else '+'.join(need)))
print('unanimity: every stage present on E-P\'s side, any strength, whatever E-P\'s score')
f=v3[v3.HE.notna()].copy(); K4=['V3B','HE','HC']; sd=np.sign(f.EP); un=pd.concat([(sd*f[k]>0)|f[k].isna() for k in K4],axis=1).all(axis=1); book(f[un],sd[un],'unanimous'); book(f[~un],sd[~un],'not unanimous',0); split(f.assign(side=sd),sd,un,'gap')

print('\n## 6. Walk-forward ridge weights against the equal average (fit on earlier days only)')
for need in (['EP','HE'],['EP','HE','HC'],['EP','V3B','HE'],['EP','V3B']):
    for lam in (10,50):
        f=v3.dropna(subset=need).copy(); days=sorted(f.run_date.unique()); f['wf']=np.nan; f['eq']=combo(f,need); W=[]
        for i,q in enumerate(days):
            tr=f[f.run_date<q]
            if tr.run_date.nunique()<5 or len(tr)<40: continue
            X=np.column_stack([z(tr,k) for k in need]); y=tr[Y].clip(-20,20).to_numpy(); w=np.linalg.solve(X.T@X+lam*np.eye(len(need)),X.T@y); W.append(w)
            te=f.run_date==q; f.loc[te,'wf']=np.column_stack([z(f[te],k) for k in need])@w
        g=f.dropna(subset=['wf']); print('+'.join(need),'ridge',lam,'last weights',np.round(W[-1],2) if W else None)
        if len(g)>15: show_rho(g,'wf','eq',lab='walk-forward'); show_rho(g,'eq','EP',lab='equal average')
print('\nresults computed in this script (rows with a verdict):',TRIED)
