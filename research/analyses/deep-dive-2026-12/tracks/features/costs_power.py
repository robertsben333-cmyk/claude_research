"""Part 5: quoted entry spreads by size (Oct-Nov order files only), the H1 book after 13 Nov against the live book, and what December can detect."""
from common import *
import glob,json
d=load(); d['cap']=pd.cut(d.market_cap_usd,[0,3e8,1e10,1e14],labels=['<0.3bn','0.3-10bn','>10bn'])
R={}
for m in('10','11'):
    for f in glob.glob(os.path.join(H,f'../../../../2026/{m}/*/edge-panel/alpaca-orders.json')):
        o=json.load(open(f)); day=f.split('/')[-3]
        if day>'2026-11-30': continue
        for e in o['entries']:
            s=(e.get('quote_at_submit') or {}).get('spread_pct')
            if s is not None: R.setdefault((day,e['symbol']),float(s))
q=pd.DataFrame([dict(run_date=a,ticker=b,spread=c) for (a,b),c in R.items()]).merge(d[['run_date','ticker','cap','dollar_vol','ret']],on=['run_date','ticker'])
print('quoted spread at entry, % of mid, orders with a quote:',len(q),'days',q.run_date.nunique()); print(q.groupby('cap',observed=True).spread.describe()[['count','25%','50%','75%','max']].round(2)); print(q.groupby(pd.cut(q.dollar_vol,[0,2e6,1e7,5e7,1e12]),observed=True).spread.describe()[['count','50%','75%']].round(2))
def bk(l,x,days):
    g=x.groupby('run_date').ret.agg(['mean','size']); r=(g['mean']*np.minimum(1,g['size']*.5)).reindex(days).fillna(0); print(f'{l:26s} per day {r.mean():+.2f} sd {r.std():.1f} t {r.mean()/r.std()*len(r)**.5:+.2f} up {int((r>0).sum())}/{len(r)} names {len(x)}  per name {x.ret.mean():+.2f} drop3 {x.drop(x.ret.abs().nlargest(3).index).ret.mean():+.2f}'); return r
for k in('v2','v3_dev','v3_nov'):
    x=d[d['sample']==k]; days=sorted(x.run_date.unique()); print(k)
    a=bk('live >=80',x[x.panel_pct>=80],days); b=bk('>=60 all',x[x.panel_pct>=60],days); c=bk('H1: >=60 & 0.3-10bn',x[(x.panel_pct>=60)&(x.mid_cap==1)],days); bk('>=60 & not Technology',x[(x.panel_pct>=60)&(x.tech==0)],days); bk('>=60 & side agrees 5d',x[(x.panel_pct>=60)&(x.agree_runup5>0)],days)
    z=(c-a); print('  H1 minus live per day %+.2f t %+.2f'%(z.mean(),z.mean()/z.std()*len(z)**.5))
v=d[(d.v=='v3')&(d.panel_pct>=60)]; sd=v.ret.std(); s=v.mid_cap.mean(); print('\nsd of ret at >=60, v3',round(sd,1),' share mid-cap',round(s,2))
for n in(50,100,200,400): print(n,'names >=60: gap detectable with 80%% power, two-sided 5%%: %.1f points; group mean (mid caps): %.1f'%(2.8*sd/np.sqrt(n*s*(1-s)),2.8*sd/np.sqrt(n*s)))
# intervals for the claims: day bootstrap on per-day sums
d['agree5']=np.where(d.run_up_5d.isna(),np.nan,(d.agree_runup5>0)*1.); d['nontech']=1-d.tech; d['bigmove']=np.where(d.expected_move.isna(),np.nan,(d.expected_move>=8.6)*1.)
print('\nday bootstrap 95% CI of (group minus rest); medians of group / rest')
rg=np.random.default_rng(1)
for c in('mid_cap','nontech','agree5','is_long','is_amc','bigmove','chain_ok'):
    for k,x in(('v2',d[d.v=='v2']),('v3',d[d.v=='v3']),('v3_nov',d[d['sample']=='v3_nov'])):
        out=[]
        for lo in(0,60):
            z=x[(x.panel_pct>=lo)&x[c].notna()]; g=z.groupby(['run_date',c]).ret.agg(['sum','size']).unstack(fill_value=0); a=np.c_[g['sum'][1.],g['size'][1.],g['sum'][0.],g['size'][0.]]
            b=a[rg.integers(0,len(a),(4000,len(a)))].sum(1); D=b[:,0]/b[:,1]-b[:,2]/b[:,3]; t=a.sum(0)
            out.append('>=%d %+.1f [%+.1f,%+.1f] n%d/%d med %+.1f/%+.1f'%(lo,t[0]/t[1]-t[2]/t[3],*np.nanpercentile(D,[2.5,97.5]),t[1],t[3],z[z[c]==1].ret.median(),z[z[c]==0].ret.median()))
        print(f'{c:9s}{k:7s}',' | '.join(out))
print('\npanel side minus shorting the SAME names, per name (equals twice the longs, zero for the shorts); then drop 3 largest')
for k,x in(('v2',d[d.v=='v2']),('v3_dev',d[d['sample']=='v3_dev']),('v3_nov',d[d['sample']=='v3_nov']),('v3',d[d.v=='v3'])):
    for lo in(0,60,80):
        z=x[x.panel_pct>=lo].copy(); z['ret']=z.ret+z.mv_strategy; m,t,n,kd=dayt(z); print(f'{k:7s}>={lo:2d} {m:+.2f} [{m-2.07*m/t:+.2f},{m+2.07*m/t:+.2f}] t{t:+.2f} n{n} d{kd} drop3 {z.drop(z.ret.abs().nlargest(3).index).ret.mean():+.2f}')
