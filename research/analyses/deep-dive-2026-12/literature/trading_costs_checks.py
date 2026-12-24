"""Three small checks that tie the trading-cost literature to our own names. DISCOVERY days only (holdout untouched), v3 prompts.
A. square-root impact: what an order costs at different account sizes.  B. growth-optimal size with an uncertain edge.
C. tail of a single position, by side.  Usage: python3 trading_costs_checks.py > trading_costs_checks.txt"""
import pandas as pd, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); d=pd.read_csv(H+'/../data/panel_discovery.csv'); rng=np.random.default_rng(7)
d=d[d['sample'].isin(['v3_dev','v3_nov'])&d.ret_strategy.notna()]
def ci(f,g,n=4000):  # g: list of per-day frames
    x=[f(pd.concat([g[i] for i in rng.integers(0,len(g),len(g))])) for _ in range(n)]; return np.percentile(x,[2.5,97.5])
top=d[d.panel_pct>=70].copy(); ok=top[top.shortable.astype(str)!='False']
print('v3 discovery names',len(d),'days',d.run_date.nunique(),'| pct>=70',len(top),'names',top.run_date.nunique(),'days | not refused by Alpaca',len(ok),ok.run_date.nunique())
print('\nA. ONE-SIDE impact = Y*sigma*sqrt(order/ADV), Y=1, sigma = 20-day realised vol a day. In % of the position. A model, not a measurement.')
a=ok[ok.dollar_vol.notna()&ok.realised_vol_20d.notna()].copy(); sig=a.realised_vol_20d/np.sqrt(252)
print('daily sigma median %.2f%%; ADV median $%.1fm, share under $1m a day %.0f%%'%(sig.median(),a.dollar_vol.median()/1e6,100*(a.dollar_vol<1e6).mean()))
for eq in (3300,23500,100000,500000,2000000):
    for w in (.10,.33):
        o=np.minimum(eq*w,.01*a.dollar_vol); c=sig*np.sqrt(o/a.dollar_vol)
        print(f'  equity ${eq:>9,} name {w:.0%}: median {c.median():.2f}  p90 {c.quantile(.9):.2f}  round trip mean {2*c.mean():.2f}  share of names held back by the 1%-of-ADV limit {100*(eq*w>.01*a.dollar_vol).mean():.0f}%')
print('\nB. GROWTH-OPTIMAL FRACTION per name (one bet at a time), pct>=70, 0.5% round trip')
F=np.arange(0,2.01,.01)
def fstar(r): 
    g=np.log1p(np.maximum(np.outer(F,r),-.999)).mean(1); return F[g.argmax()]
for lab,x in (('not refused',ok),('all, with refused shorts',top)):
    r=x.ret_strategy.values/100-.005; g=[q for _,q in x.groupby('run_date')]
    m,s=r.mean(),r.std(ddof=1); b=np.array([pd.concat([g[i] for i in rng.integers(0,len(g),len(g))]).ret_strategy.mean()/100-.005 for _ in range(4000)]); se=b.std()
    k=m*m/(m*m+se*se)
    print(f'  {lab}: n {len(r)} days {len(g)} net mean {100*m:+.2f}% [{100*np.percentile(b,2.5):+.2f}, {100*np.percentile(b,97.5):+.2f}] sd {100*s:.1f}% day-clustered se {100*se:.2f}  mean/var {m/s**2:.2f}  Kelly on the sample itself {fstar(r):.2f}  shrink factor m2/(m2+se2) {k:.2f} -> {k*fstar(r):.2f}')
    fs=[]
    for _ in range(1000): fs.append(fstar(pd.concat([g[i] for i in rng.integers(0,len(g),len(g))]).ret_strategy.values/100-.005))
    print('     Kelly fraction over day bootstraps: p5 %.2f median %.2f p95 %.2f'%tuple(np.percentile(fs,[5,50,95])))
    for true in (.0,.01,.02,.03):
        q=r-m+true; print(f'     if the true net edge is {true:.0%}: optimal fraction {fstar(q):.2f}')
print('  What a day-level shift means: judged against a prior edge of 0 with sd 1 or 2 points (normal shrinkage of the mean)')
r=ok.ret_strategy.values/100-.005; g=[q for _,q in ok.groupby('run_date')]; b=np.array([pd.concat([g[i] for i in rng.integers(0,len(g),len(g))]).ret_strategy.mean()/100-.005 for _ in range(4000)])
for pr in (.01,.02):
    pm=r.mean()*pr**2/(pr**2+b.var()); print(f'     prior sd {pr:.0%}: posterior net edge {100*pm:+.2f}%  optimal fraction {fstar(r-r.mean()+pm):.2f}  half of it {fstar(r-r.mean()+pm)/2:.2f}')
print('\nC. TAIL of the traded window, every v3 name as a long and as a short (no selection)')
mv=d.mv_strategy.dropna()
for lab,x in (('long',mv),('short',-mv)):
    print(f'  {lab}: 1% worst {x.quantile(.01):+.1f}  5% worst {x.quantile(.05):+.1f}  worst {x.min():+.1f}  share losing 20%+ {100*(x<=-20).mean():.1f}%  30%+ {100*(x<=-30).mean():.1f}%')
print('  n',len(mv),'days',d.run_date.nunique())
hi=d[d.realised_vol_20d>=d.realised_vol_20d.median()]; lo=d[d.realised_vol_20d<d.realised_vol_20d.median()]
for lab,x in (('high-vol half',hi),('low-vol half',lo)): print(f'  {lab}: |move| >= 20 in {100*(x.mv_strategy.abs()>=20).mean():.1f}% of {len(x)}')
for lab,x in (('under $3m a day',d[d.dollar_vol<3e6]),('$3-25m',d[(d.dollar_vol>=3e6)&(d.dollar_vol<25e6)]),('over $25m',d[d.dollar_vol>=25e6])):
    print(f'  {lab}: n {len(x)}  up 20%+ {100*(x.mv_strategy>=20).mean():.1f}%  down 20%+ {100*(x.mv_strategy<=-20).mean():.1f}%')
