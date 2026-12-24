"""3. Implied move: too high or too low, and does an ATM straddle survive the quoted spread?
Straddle bought or sold at the sealed mid (about 13:08 ET on the run day) and marked at the close of the reaction day.
Remaining life is valued with Black-Scholes at the pre-print 20d realised vol x k (k=1.0 base, 0.8 / 1.3 shown): the exit quote is NOT observed.
Spread: atm_spread is the WORST leg's bid-ask width as a fraction of its mid, so half of it x premium is the cost per crossing (an upper bound).
"""
from load import *; from stats import *; from scipy.stats import norm
d=load(); c=d[d.strad.notna()].copy(); print('dropped for a spot/close mismatch >15%:',c[(c.entry_close/c.spot-1).abs()>.15][['run_date','ticker','spot','entry_close']].values.tolist())
c=c[(c.entry_close/c.spot-1).abs()<=.15].dropna(subset=['rvd']); c['T']=[np.busday_count(a,b,holidays=['2026-11-26','2026-12-25']) for a,b in zip(c.run_date,c.expiry)]; c['T']=c['T'].clip(lower=1)
def mark(S,K,sig,t):
    s=np.maximum(sig*np.sqrt(np.maximum(t,0)),1e-9); d1=np.log(S/K)/s+s/2; d2=d1-s
    return S*norm.cdf(d1)-K*norm.cdf(d2)+K*norm.cdf(-d2)-S*norm.cdf(-d1)
c['Sx']=c.entry_close*(1+c.mv_close/100)
for k in (.8,1,1.3): c[f'V{k}']=mark(c.Sx,c.strike,c.rvd/100*k,c['T']-1)/c.spot*100
c['intr']=(c.spot-c.strike).abs()/c.spot*100
c['day']=c.run_date
def pnl(x,k=1): return x[f'V{k}']-x.strad   # long, % of spot, mid to mid
def cost(x): return .5*x.atm_spread*x.strad, .5*x.atm_spread*x[f'V1']
if __name__=='__main__':
    print(f'{len(c)} straddles, {c.day.nunique()} days; median premium {c.strad.median():.1f}% of spot, median worst-leg spread {c.atm_spread.median():.2f}, expiry on the reaction day: {(c["T"]==1).sum()}, within 5 sessions: {(c["T"]<=5).sum()}')
    def line(lab,x):
        if len(x)<15: return
        r=[bootsum(pnl(x,k),x.strad,x.day) for k in (.8,1,1.3)]; e,o=cost(x); f=lambda s:s.sum()/x.strad.sum()
        rs=bootsum(-pnl(x)-e-o,x.strad,x.day); rl=bootsum(pnl(x)-e-o,x.strad,x.day); ro=(-pnl(x)-e-o)/x.strad
        ii=x[x.imp.notna()]; im=bootsum(ii.A,ii.imp,ii.day)
        print(f'  {lab:22s} n {len(x):3d}/{x.day.nunique():2d}d |move|/event-implied {im[0]:.2f} [{im[1]:.2f},{im[2]:.2f}] | long mid-mid % of premium {100*r[1][0]:+.0f} [{100*r[1][1]:+.0f},{100*r[1][2]:+.0f}] (k .8/1.3: {100*r[0][0]:+.0f}/{100*r[2][0]:+.0f}) | cost in+out {100*f(e+o):.0f} | SHORT net {100*rs[0]:+.0f} [{100*rs[1]:+.0f},{100*rs[2]:+.0f}] med {100*ro.median():+.0f} win {(ro>0).mean():.2f} worst {100*ro.min():+.0f} | LONG net {100*rl[0]:+.0f}')
    C={'all':c.A>=0}
    for a,b in [(0,.1),(.1,.2),(.2,.35),(.35,.8)]: C[f'spread {a}-{b}']=(c.atm_spread>a)&(c.atm_spread<=b)
    C.update({'expiry<=5 sessions':c['T']<=5,'expiry>5':c['T']>5,'tight & short expiry':(c.atm_spread<=.15)&(c['T']<=5),'tight, any expiry':c.atm_spread<=.15,'amc':c.session=='amc','bmo':c.session=='bmo','cap<2bn':c.market_cap_usd<2e9,'cap 2-10bn':c.market_cap_usd.between(2e9,1e10),'cap>10bn':c.market_cap_usd>1e10,'implied<7':c.imp<7,'implied 7-12':c.imp.between(7,12),'implied>12':c.imp>12,'v2':c['sample']=='v2','v3_dev':c['sample']=='v3_dev','v3_nov':c['sample']=='v3_nov','judge<=implied':c.judge<=c.imp,'judge>1.1 implied':c.judge>1.1*c.imp,'implied>1.5 hist':c.imp>1.5*c.hmed,'implied<=hist':c.imp<=c.hmed})
    print('\npremium-weighted (every short sells the same number of premium dollars per % premium)'); [line(k,c[m]) for k,m in C.items()]
    print('\ndrop the 3 largest moves:'); line('all',c.drop(c.A.nlargest(3).index)); line('expiry<=5 sessions',c[c['T']<=5].drop(c[c['T']<=5].A.nlargest(3).index))
    print('\nequal premium per trade (mean over names of pnl/premium):')
    for lab,x in {'all':c,'expiry<=5':c[c['T']<=5],'tight&short':c[C['tight & short expiry']],'tight':c[c.atm_spread<=.15]}.items():
        e,o=cost(x); g=-pnl(x)/x.strad; ne=g-(e+o)/x.strad; dm=ne.groupby(x.day).mean()
        print(f'  {lab:12s} short gross {100*g.mean():+.1f}% net {100*ne.mean():+.1f}% {[round(100*v,1) for v in bootsum(ne,np.ones(len(x)),x.day)]}; day means: mean {100*dm.mean():+.1f} sd {100*dm.std():.0f} worst {100*dm.min():.0f} days>0 {(dm>0).sum()}/{len(dm)}')
    print('\nbreak-even spread for the short (fraction of mid per round trip = 2 half-spreads on premium and exit):')
    for lab,x in {'all':c,'expiry<=5':c[c['T']<=5]}.items(): print('  ',lab,round(-pnl(x).sum()/(.5*(x.strad+x.V1).sum()),2))
