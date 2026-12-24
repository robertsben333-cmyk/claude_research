"""Shared helpers for the judges track. Reads panel_discovery.csv ONLY (run days to 2026-11-30)."""
import os, itertools, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'../../data/panel_discovery.csv')
M=['opus5','opus55','sonnet55','fable51']; AB=dict(opus5='O5',opus55='O55',sonnet55='S55',fable51='F51')
SUBS=[c for k in range(1,5) for c in itertools.combinations(M,k)]
name=lambda s:'+'.join(AB[m] for m in s)
def load():
    d=pd.read_csv(D); assert d.run_date.max()<'2026-12-01'
    d['y']=(d.mv_strategy>0).astype(float)
    em=d.expected_move.fillna(d.hist_median_abs); d['em']=em.fillna(em.median()).clip(lower=2)
    d['mvs']=(d.mv_strategy/d.em)
    d['v3']=d['sample'].isin(['v3_dev','v3_nov'])
    return d.reset_index(drop=True)
def cols(kind,sub,pre='ep'): return [f'{pre}_{m}_{kind}' for m in sub]
def logit(p): p=np.clip(p,.01,.99); return np.log(p/(1-p))
sig=lambda x:1/(1+np.exp(-x))
def score(d,sub,agg='pct',pre='ep'):
    """Signed score of a (sub)panel. pct = live rule: mean of signed percentiles."""
    g=lambda k:d[cols(k,sub,pre)].to_numpy(float)
    if agg=='pct': return g('pct_signed').mean(1)
    if agg=='raw': return g('impact_sum').mean(1)
    if agg=='raw_scaled': return (g('impact_sum')/d.em.to_numpy()[:,None]).mean(1)
    if agg=='z':   x=g('impact_sum'); return (x/np.sqrt((x**2).mean(0))).mean(1)
    if agg=='pup': return g('p_up').mean(1)-50
    if agg=='pup_c': x=g('p_up'); return (x-x.mean(0)).mean(1)
    if agg=='median_pct': return np.median(g('pct_signed'),axis=1)
    if agg=='vote': return np.sign(g('pct_signed')).sum(1)
    if agg=='weakest': x=g('pct_signed'); s=np.sign(x.mean(1)); return s*np.clip((x*s[:,None]).min(1),0,None)
    raise KeyError(agg)
def wr(x,day):
    """Within-day rank, centred."""
    s=pd.Series(x).groupby(np.asarray(day)); return (s.rank()-(s.transform('size')+1)/2).to_numpy()
def rho_parts(s,o,day):
    a,b=wr(s,day),wr(o,day); return pd.DataFrame(dict(ab=a*b,aa=a*a,bb=b*b)).groupby(np.asarray(day)).sum()
def rho(p,w=None):
    p=p.to_numpy(); t=(w@p) if w is not None else p.sum(0)[None]; return t[:,0]/np.sqrt(t[:,1]*t[:,2])
def dayw(nd,B=4000,seed=7): return np.random.default_rng(seed).multinomial(nd,[1/nd]*nd,size=B)
def ci(x,l=2.5): x=x[np.isfinite(x)]; return np.percentile(x,[l,100-l])
def daymean(x,day,mask=None):
    """sum and count per day over all days; ratio bootstrap of the per-name mean."""
    day=np.asarray(day); m=np.ones(len(x),bool) if mask is None else mask
    return pd.DataFrame(dict(s=np.where(m,x,0),n=m.astype(float))).groupby(day).sum().to_numpy()
