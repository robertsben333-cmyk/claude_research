"""Does sizing a selected name by 1/expected move beat the live weight? EU, then the US discovery file as a second sample."""
from lib import *
d=load(); EU=d[(d.market=='EU')&d.pct.notna()].copy(); EU['ex']=EU.exp; EU['liq']=EU.turnover
u=pd.read_csv(H+'/../../data/panel_discovery.csv',low_memory=False); u=u[u.panel_pct_signed.notna()&u.mv_strategy.notna()&(u.pending!=True)].copy()
if u.duplicate_event.notna().any(): u=u[u.duplicate_event.astype(str)!='True']
u=u.assign(market='US',date=u.run_date,pct=u.panel_pct_signed,apct=u.panel_pct,ret=np.sign(u.panel_pct_signed)*u.mv_strategy,ex=u.expected_move,liq=u.dollar_vol,scaled=(u.mv_close/u.expected_move).clip(-5,5))
def book(f,wt,cap):
    out=[]
    for k,g in f.groupby('date'):
        w=wt(g).astype(float).values; w=w/w.sum()
        for _ in range(20):
            o=w>cap
            if not o.any() or o.all(): w=np.minimum(w,cap); break
            ex=(w[o]-cap).sum(); w[o]=cap; r=~o&(w<cap)
            if not r.any(): break
            w[r]+=ex*w[r]/w[r].sum()
        out.append((w*g.ret.values).sum())
    return np.array(out)
def rep(nm,f,cap=.5):
    f=f[f.ex>0]; W={'live pct-60':lambda g:g.apct-60,'equal':lambda g:g.apct*0+1,'1/exp':lambda g:1/g.ex,'(pct-60)/exp':lambda g:(g.apct-60)/g.ex}
    base=None
    for k,w in W.items():
        r=book(f,w,cap); base=r if base is None else base; I=RNG.integers(0,len(r),(4000,len(r))); df=(r-base)[I].mean(1)
        print(f"{nm:22s}{k:14s} day mean {r.mean():6.2f} med {np.median(r):6.2f} sd {r.std(ddof=1):6.2f} t {r.mean()/r.std(ddof=1)*len(r)**.5:5.2f} worst {r.min():7.2f} days {len(r)} names {len(f)} | minus live {(r-base).mean():.2f} [{np.percentile(df,2.5):.2f},{np.percentile(df,97.5):.2f}]")
for c in(70,80):
    rep(f'EU >={c} liq',EU[(EU.apct>=c)&(EU.liq>=2e5)]); 
rep('EU >=70 no NORSE',EU[(EU.apct>=70)&(EU.liq>=2e5)&(EU.ticker!='NORSE')])
for s in('v2','v3'):
    g=u[u['sample'].str.startswith(s)]; rep(f'US {s} >=80',g[(g.apct>=80)&(g.liq>=2e5)]); rep(f'US {s} >=70',g[(g.apct>=70)&(g.liq>=2e5)])
    print('US',s,'within-day rho pct~close move/exp',rho_day(g,'pct','scaled'))
print('largest expected-move tercile vs rest, EU >=70'); f=EU[EU.apct>=70]; q=pd.qcut(f.ex,3,labels=['low','mid','high'])
for v,g in f.groupby(q,observed=True): print(' ',v,g.ex.min().round(2),g.ex.max().round(2),mean_day(g,'ret'))
EU['a']=EU.anchor.map({'True':1,'False':0,True:1,False:0}); 
for nm,g in(('UK named',EU[(EU['sub']=='uk')&(EU.a==1)]),('UK not named',EU[(EU['sub']=='uk')&(EU.a==0)]),('non-UK named',EU[(EU['sub']!='uk')&(EU.a==1)]),('non-UK not named',EU[(EU['sub']!='uk')&(EU.a==0)])): print(nm,rho_day(g,'pct','scaled',minn=2))
