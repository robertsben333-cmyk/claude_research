"""Shared loading and day-clustered statistics for the features track. Reads panel_discovery.csv ONLY."""
import os, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(H,'../../data/panel_discovery.csv')
def load(path=F):
    d=pd.read_csv(path); d=d[~d.pending.astype(bool)&d.mv_strategy.notna()].copy()
    if path==F: assert d.run_date.max()<'2026-12-01'
    s=d.panel_side
    d['ret']=d.ret_strategy; d['v']=np.where(d['sample']=='v2','v2','v3')
    d['log_cap']=np.log10(d.market_cap_usd); d['log_dv']=np.log10(d.dollar_vol)
    d['mid_cap']=np.where(d.market_cap_usd.isna(),np.nan,((d.market_cap_usd>=3e8)&(d.market_cap_usd<1e10))*1.)
    d['large_cap']=np.where(d.market_cap_usd.isna(),np.nan,(d.market_cap_usd>=1e10)*1.)
    d['vol20']=d.realised_vol_20d; d['is_amc']=(d.session=='amc')*1.; d['is_long']=(s>0)*1.
    d['chain_ok']=np.where(d.opt_status.isna(),np.nan,(d.opt_status=='ok')*1.)
    d['imp_over_hist']=d.event_implied/d.hist_median_abs.where(d.hist_median_abs>.5)
    d['event_noise']=d.expected_move/(d.vol20/15.87)
    d['agree_runup5']=s*d.run_up_5d; d['agree_runup20']=s*d.run_up_20d
    d['agree_last']=s*d.last_reaction; d['agree_skew']=-s*d['skew']; d['agree_lean']=s*d.priced_lean
    d['agree_bar']=s*d.print_vs_bar; d['agree_52w']=s*(d.from_52w_high-d.from_52w_high.median())
    d['abs_runup20']=d.run_up_20d.abs(); d['day_size']=d.groupby('run_date').ticker.transform('size')
    d['px']=d.strategy_entry_px; d['full_hist']=np.where(d.hist_n.isna(),np.nan,(d.hist_n>=7)*1.)
    d['tech']=(d.sector=='Technology')*1.; d['judge_abs']=d[[f'ep_{m}_abs_move_pct' for m in('opus5','opus55','sonnet55','fable51')]].mean(axis=1)
    d['conv_over_vol']=d.searcher_sum.abs()/d.vol20
    return d
def dayt(df,col='ret'):
    """mean with day-clustered se: returns mean, t, n names, n days"""
    x=df[col]; n=len(x); m=x.mean(); k=df.run_date.nunique()
    if n<3 or k<3: return m,np.nan,n,k
    g=(x-m).groupby(df.run_date).sum(); se=np.sqrt((g**2).sum()*k/(k-1))/n
    return m,m/se,n,k
def diff_t(y,x,day):
    """slope of y on x, cluster-robust by day (x binary = difference in means)"""
    x=x-x.mean(); r=y-y.mean(); sx=(x**2).sum()
    if sx==0: return np.nan,np.nan
    b=(x*r).sum()/sx; e=r-b*x; u=np.unique(day,return_inverse=True)[1]; g=np.bincount(u,x*e); k=len(g)
    return b,b/(np.sqrt((g**2).sum()*k/(k-1))/sx)
def boot(df,fn,B=2000,seed=1):
    rg=np.random.default_rng(seed); days=df.run_date.unique(); ix={a:np.flatnonzero(df.run_date.values==a) for a in days}
    out=[]
    for _ in range(B):
        j=np.concatenate([ix[a] for a in rg.choice(days,len(days))]); out.append(fn(df.iloc[j]))
    return np.nanpercentile(out,[2.5,97.5])
