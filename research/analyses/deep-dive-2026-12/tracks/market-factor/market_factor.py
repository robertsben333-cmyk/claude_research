"""Day effect, net tilt, sector clustering and hedging of the stage E-P book. Discovery file only.
Run: python3 market_factor.py   (about 40 s). Prints everything report.md quotes."""
import os, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); rng=np.random.default_rng(7)
d=pd.read_csv(os.path.join(H,'../../data/panel_discovery.csv'))
assert d.run_date.max()<'2026-12-01'
d=d[d.mv_strategy.notna()].copy(); d['s']=d.panel_side; d['era']=np.where(d['sample']=='v2','v2','v3')
CL=25.; NB=4000
d['w']=d.mv_strategy.clip(-CL,CL); d['wc']=d.mv_close.clip(-CL,CL)
vol=d.expected_move.fillna(d.hist_median_abs); vol=vol.fillna(vol.median()).clip(lower=2); d['z']=(d.mv_strategy/vol).clip(-4,4)
day=lambda x:x.groupby('run_date')
def icc(x,g,y):
    "ANOVA variance share of the group; may be negative"
    x=x.dropna(subset=[y]); G=x.groupby(g)[y]; n=G.transform('size'); x=x[n>1]; G=x.groupby(g)[y]
    k=G.ngroups; N=len(x); ni=G.size(); ssw=((x[y]-G.transform('mean'))**2).sum(); ssb=(ni*(G.mean()-x[y].mean())**2).sum()
    msb,msw=ssb/(k-1),ssw/(N-k); n0=(N-(ni**2).sum()/N)/(k-1); return (msb-msw)/(msb+(n0-1)*msw),k,N
def perm(x,g,y,within=None,n=1000):
    o=icc(x,g,y); x=x.copy(); c=0; null=[]
    for _ in range(n):
        x['_']=x.groupby(within)[y].transform(lambda v:rng.permutation(v.values)) if within else rng.permutation(x[y].values)
        null.append(icc(x,g,'_')[0])
    return o,np.mean(np.array(null)>=o[0]-1e-12)
def bootdays(v,f=np.mean,n=NB):
    v=np.asarray(v,float); i=rng.integers(0,len(v),(n,len(v))); r=np.array([f(v[j]) for j in i]); return np.nanpercentile(r,[2.5,97.5])
print('== A. share of single-name move variance that is common to the day')
for e,x in(('all',d),('v2',d[d.era=='v2']),('v3',d[d.era=='v3'])):
    for y,l in(('mv_strategy','raw'),('w','clip25'),('z','/expected'),('wc','close clip25')):
        (r,k,N),p=perm(x,'run_date',y,n=500); print(f'{e:4}{l:14} share {r:+.3f} p {p:.3f} ({N} names {k} days)')
for ses in('amc','bmo'):
    (r,k,N),p=perm(d[d.session==ses],'run_date','w',n=500); print(f'all {ses} clip25 share {r:+.3f} p {p:.3f} ({N}, {k})')
print('== B. sector and industry clusters inside a day (day mean removed; permuted within day)')
d['wd']=d.w-day(d).w.transform('mean')
for g in('sector','industry'):
    x=d.dropna(subset=[g]).copy(); x['g']=x.run_date+x[g]
    for e,xx in(('all',x),('v2',x[x.era=='v2']),('v3',x[x.era=='v3'])):
        (r,k,N),p=perm(xx,'g','wd',within='run_date',n=300); print(f'{e} {g} within-day share {r:+.3f} p {p:.3f} ({N} names in {k} same-day groups of 2+)')
print('== C. the book by threshold')
# leave-one-out day mean of the hunted universe, clipped (cannot contain the name's own move), and shrunk to 0
D=day(d).w; n=D.transform('size'); d['loo']=((D.transform('sum')-d.w)/(n-1).where(n>1)).fillna(0)
rho=max(icc(d,'run_date','w')[0],0); d['blup']=d.loo*((n-1)*rho/(1+(n-2).clip(lower=0)*rho))
def book(x,col='ret_strategy',thr=80): return x[x.panel_pct>=thr].groupby('run_date')[col].mean()
d['r']=d.s*d.mv_strategy; d['r_h1']=d.s*(d.mv_strategy-d.loo); d['r_h2']=d.s*(d.mv_strategy-d.blup)
def stat(v): 
    lo,hi=bootdays(v); return f'mean {v.mean():+.2f} [{lo:+.2f},{hi:+.2f}] sd {v.std():.2f} mean/sd {v.mean()/v.std():+.2f} median {np.median(v):+.2f} drop3 {np.sort(v)[:-3].mean():+.2f} days {len(v)}'
for e,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    for t in(0,60,70,80):
        q=x[x.panel_pct>=t]; print(f'{e} >={t}: names {len(q)} long share {(q.s>0).mean():.2f} | raw',stat(book(x,'r',t)))
        # name-level attribution, name weighted
        tl=q.s*q.loo; ow=q.s*(q.mv_strategy-q.loo); st=q.s.mean()*q.mv_strategy.mean()
        print(f'      name mean {q.r.mean():+.2f} = side x day {tl.mean():+.2f} + own {ow.mean():+.2f}; static tilt (mean side x mean move) {st:+.2f}; names long {q.r[q.s>0].mean():+.2f} (n{(q.s>0).sum()}) short {q.r[q.s<0].mean():+.2f} (n{(q.s<0).sum()}); drift of universe {x.mv_strategy.mean():+.2f}')
print('== D. variance of the daily book: observed against names shuffled across days (sides and counts fixed)')
for e,x in(('v3',d[d.era=='v3']),('all',d)):
    for t in(60,70,80):
        q=x[x.panel_pct>=t].copy(); q['r']=q.s*q.w; o=q.groupby('run_date').r.mean().var(); nn=q.groupby('run_date').r.size(); nul=[]
        for _ in range(1500):
            q['_']=q.s*rng.permutation(q.w.values); nul.append(q.groupby('run_date')._.mean().var())
        # net exposure and the part the shrunk day factor explains
        b=q.groupby('run_date').agg(r=('r','mean'),net=('s','mean')); q['f']=q.s*q.blup; f=q.groupby('run_date').f.mean()
        print(f'{e} >={t}: daily var {o:.1f} vs independent {np.mean(nul):.1f}, ratio {o/np.mean(nul):.2f} p {np.mean(np.array(nul)>=o):.3f}; mean |net| {b.net.abs().mean():.2f}, fully one-sided days {(b.net.abs()==1).sum()}/{len(b)}; var of tilt x day factor {f.var():.2f} = {f.var()/o:.0%} of daily var; corr(net,day mean) {np.corrcoef(b.net,day(x).w.mean().reindex(b.index))[0,1]:+.2f}')
print('== E. hedged and paired books (daily; per unit of gross in the stock book)')
def paired(x,t):
    q=x[x.panel_pct>=t]; g=q.groupby(['run_date','s']).mv_strategy.mean().unstack(); g=g.dropna(); return (g[1]-g[-1])/2
def topbot(x,k,key='panel_pct_signed'):
    o={}
    for dd,g in x.groupby('run_date'):
        if len(g)>=2*k+4: g=g.sort_values(key); o[dd]=(g.mv_strategy.iloc[-k:].mean()-g.mv_strategy.iloc[:k].mean())/2
    return pd.Series(o)
def tb_scaled(x,k): # short leg chosen only where panel agrees
    return None
for e,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    for t in(60,70,80):
        a=book(x,'r',t); print(e,f'>={t} raw        ',stat(a))
        for c,l in(('r_h1','hedge day mean'),('r_h2','hedge shrunk  ')):
            b=book(x,c,t); ds=lambda j:b.values[j].mean()/b.values[j].std(ddof=1)-a.values[j].mean()/a.values[j].std(ddof=1)
            bs=[ds(rng.integers(0,len(a),len(a))) for _ in range(2000)]; print(e,f'>={t} {l}',stat(b),f'| d(mean/sd) {ds(np.arange(len(a))):+.2f} [{np.nanpercentile(bs,2.5):+.2f},{np.nanpercentile(bs,97.5):+.2f}]')
        p=paired(x,t); aa=a.reindex(p.index)
        if len(p)>3: print(e,f'>={t} paired 50/50 ',stat(p),'| raw same days',stat(aa))
    for k in(2,3,5): 
        p=topbot(x,k); print(e,f'top{k}-bottom{k} signed',stat(p)); 
        q=x.copy(); q['rr']=rng.random(len(q))
print('== F. can the day effect be predicted at entry? day level, clipped day mean of the hunted universe')
d['mc']=np.log(d.market_cap_usd); d['up1']=d.searcher_p_up
X=day(d).agg(n=('w','size'),y=('w','mean'),sig=('panel_pct_signed','mean'),netside=('s','mean'),n80=('panel_pct',lambda v:(v>=80).mean()),ru5=('run_up_5d','median'),ru20=('run_up_20d','median'),hi52=('from_52w_high','median'),vol=('realised_vol_20d','median'),iv=('atm_iv','median'),em=('expected_move','median'),skew=('skew','median'),pcr=('pcr_oi','median'),lean=('priced_lean','median'),bar=('print_vs_bar','mean'),pup=('searcher_p_up','mean'),amc=('session',lambda s:(s=='amc').mean()),tech=('sector',lambda s:(s=='Technology').mean()),mcap=('mc','median'))
X['lag_day']=X.y.shift(1); X['lag2']=(X.y.shift(1)+X.y.shift(2))/2
X['lag_book']=d.assign(rr=d.s*d.w)[d.panel_pct>=60].groupby('run_date').rr.mean().reindex(X.index).shift(1)
X['monfri']=[(pd.Timestamp(i).weekday()) for i in X.index]; X=X[X.n>=10]
C=[c for c in X if c not in('n','y')]; Z=X[C].rank().fillna((len(X)+1)/2); Z=(Z-Z.mean())/Z.std(ddof=0); yy=X.y.rank(); yy=((yy-yy.mean())/yy.std(ddof=0)).values
co=(Z.values*yy[:,None]).mean(0); nul=np.array([np.abs((Z.values*rng.permutation(yy)[:,None]).mean(0)) for _ in range(5000)])
for c,r,p in sorted(zip(C,co,(nul>=np.abs(co)).mean(0)),key=lambda t:t[2]): print(f'  {c:8} rho {r:+.2f} p {p:.3f}')
print(f'  {len(C)} variables, {len(X)} days, family-wise p of the best {np.mean(nul.max(1)>=np.abs(co).max()):.3f}')
sel=np.argsort(-np.abs(co))[:3]
# split half for the leaders
for j in sel:
    a=X.iloc[:len(X)//2]; b=X.iloc[len(X)//2:]; print('   split half',C[j],round(a[C[j]].corr(a.y,method='spearman'),2),round(b[C[j]].corr(b.y,method='spearman'),2))
print('== G. is the panel skill inside the day or between days?')
for e,x in(('v3',d[d.era=='v3']),('v2',d[d.era=='v2'])):
    x=x[day(x).w.transform('size')>=8]; W=pd.Series({k:g.panel_pct_signed.corr(g.mv_strategy,method='spearman') for k,g in day(x)}); m=day(x).agg(a=('panel_pct_signed','mean'),b=('w','mean'),n=('w','size'))
    lo,hi=bootdays(W); print(f'{e} within-day rho {W.mean():+.3f} [{lo:+.3f},{hi:+.3f}] ({len(W)} days); between-day rho {m.a.corr(m.b,method="spearman"):+.2f}')
print('== H. net exposure as risk: worst days of the >=70 book')
q=d[d.panel_pct>=70]; b=q.groupby('run_date').agg(n=('r','size'),net=('s','mean'),r=('r','mean'),own=('r_h1','mean'),top_sector=('sector',lambda v:v.value_counts().iloc[0] if v.notna().any() else 0)); b['day']=day(d).w.mean(); print(b.sort_values('r').head(6).round(2).to_string())
