"""E-P ranked well on the 12 names stage H takes and not on the rest. H takes the 12 highest hunt_priority names.
Check that on the days before stage H existed. Reads October/November sweep files only. Run: python3 priority.py > priority.txt"""
import os, json, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); RP=H+'/../../../../..'; RNG=np.random.default_rng(3)
d=pd.read_csv(H+'/../../data/panel_discovery.csv'); assert d.run_date.max()<'2026-12-01'; P={}
for q in d.run_date.unique():
    p=f'{RP}/research/{q[:4]}/{q[5:7]}/{q}/edge-panel/sweep.json'
    if os.path.exists(p):
        for x in json.load(open(p)).get('names',[]): P[(q,x['ticker'])]=x.get('hunt_priority')
d['prio']=[P.get((a,b)) for a,b in zip(d.run_date,d.ticker)]; d=d.dropna(subset=['prio'])
d=d.sort_values(['run_date','prio','ticker'],ascending=[True,False,True]); d['rk']=d.groupby('run_date').cumcount()+1; d['top']=d.rk<=12
d['side']=np.sign(d.panel_pct_signed); d['ret']=d.side*d.mv_strategy
dr=lambda s,g:s.groupby(g).rank()-(s.groupby(g).transform('count')+1)/2
def rho(f):
    if len(f)<5: return np.nan
    a=dr(f.panel_pct_signed,f.run_date);b=dr(f.mv_strategy,f.run_date); return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
def line(lab,f):
    T=f[f.top];O=f[~f.top]; days=f.run_date.unique(); G={k:v for k,v in f.groupby('run_date')}; B=[];C=[]
    for _ in range(600):
        s=pd.concat([G[q].assign(run_date=str(i)) for i,q in enumerate(RNG.choice(days,len(days)))]); t=s[s.top];o=s[~s.top]; B.append(rho(t)-rho(o)); C.append(t.ret.mean()-o.ret.mean())
    print(f"{lab:30s} {len(days)}d top12 n {len(T)} rho {rho(T):+.3f} ret {T.ret.mean():+.2f} | rest n {len(O)} rho {rho(O):+.3f} ret {O.ret.mean():+.2f} | d rho [{np.nanpercentile(B,2.5):+.2f},{np.nanpercentile(B,97.5):+.2f}] d ret {T.ret.mean()-O.ret.mean():+.2f} [{np.percentile(C,2.5):+.1f},{np.percentile(C,97.5):+.1f}]")
    a,b=T[T.panel_pct>=80],O[O.panel_pct>=80]; print(f"{'':30s} panel_pct>=80: top12 n {len(a)} {a.ret.mean():+.2f} med {a.ret.median():+.2f} | rest n {len(b)} {b.ret.mean():+.2f} med {b.ret.median():+.2f}")
hd=d[d.h_evolving_p_up.notna()].run_date.unique(); h=d[d.run_date.isin(hd)]
print('agreement of rank<=12 with the names stage H took:',round((h.top==h.h_evolving_p_up.notna()).mean(),3), ' rho(prio, |move|)',round(d.prio.corr(d.mv_strategy.abs(),'spearman'),3))
v3=d['sample']!='v2'
line('H days (where it was seen)',h); line('v3 days before H (new)',d[v3&~d.run_date.isin(hd)]); line('v2 days (new, other prompt)',d[~v3]); line('all v3',d[v3])
