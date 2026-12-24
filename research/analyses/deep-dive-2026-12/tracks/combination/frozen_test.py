"""The frozen rules of report.md, in one file, for the verifier. Not run on December by this track.
python3 frozen_test.py --csv ../../data/panel_all.csv --from 2026-12-01   (default: discovery v3 days, as a smoke test)
--from later than 2026-10-28 always; hunt_priority is read from each day's edge-panel/sweep.json."""
import argparse,os,json,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); ap=argparse.ArgumentParser(); ap.add_argument('--csv',default=H+'/../../data/panel_discovery.csv'); ap.add_argument('--from',dest='a',default='2026-10-29'); ap.add_argument('--to',default='2027-01-01'); A=ap.parse_args()
d=pd.read_csv(A.csv); d=d[(d.run_date>=A.a)&(d.run_date<=A.to)&d.mv_strategy.notna()&(d.pending!=True)].copy(); RNG=np.random.default_rng(1); RP=H+'/../../../../..'
d['EP']=d.panel_pct_signed; d['HE']=d.h_evolving_p_up-50; d['HC']=d.h_control_p_up-50; d['V3B']=d.v3b_pct_signed; d['SS']=d.searcher_sum; d['side']=np.sign(d.EP)
P={}
for q in d.run_date.unique():
    p=f'{RP}/research/{q[:4]}/{q[5:7]}/{q}/edge-panel/sweep.json'
    if os.path.exists(p): P.update({(q,x['ticker']):x.get('hunt_priority') for x in json.load(open(p)).get('names',[])})
d['prio']=[P.get((a,b)) for a,b in zip(d.run_date,d.ticker)]
def tab(f,x,y='mv_strategy'):
    dr=lambda s:s.groupby(f.run_date).rank()-(s.groupby(f.run_date).transform('count')+1)/2
    a,b=dr(f[x]),dr(f[y]); return pd.DataFrame(dict(xy=a*b,xx=a*a,yy=b*b,d=f.run_date)).groupby('d').sum()
R=lambda s:s[0]/np.sqrt(s[1]*s[2]) if s[1]*s[2]>0 else np.nan
def drho(f,x,ref,lab):
    if f.empty: print(lab,'no names'); return
    a,b=tab(f,x).to_numpy(),tab(f,ref).to_numpy(); k=len(a); B=[]
    for _ in range(2000): i=RNG.integers(0,k,k); B.append(R(a[i].sum(0))-R(b[i].sum(0)))
    print(f'{lab}: n {len(f)}/{k}d rho {R(a.sum(0)):+.3f} against {R(b.sum(0)):+.3f}, difference {R(a.sum(0))-R(b.sum(0)):+.3f} [{np.nanpercentile(B,2.5):+.2f},{np.nanpercentile(B,97.5):+.2f}] P>0 {np.nanmean(np.array(B)>0):.2f}')
def gap(f,m,y,lab):
    r=f.side*f[y]; ok=r.notna(); f,m,r=f[ok],m[ok],r[ok]
    if min(m.sum(),(~m).sum())<3: print(lab,'too few',m.sum(),(~m).sum()); return
    T=pd.DataFrame(dict(a=r.where(m,0),b=m*1,c=r.where(~m,0),e=(~m)*1,d=f.run_date)).groupby('d').sum().to_numpy(); B=[]
    for _ in range(2000):
        s=T[RNG.integers(0,len(T),len(T))].sum(0)
        if s[1] and s[3]: B.append(s[0]/s[1]-s[2]/s[3])
    a,b=r[m],r[~m]; c=r.clip(-20,20); print(f'{lab}: {len(a)} against {len(b)}/{len(T)}d, {a.mean():+.2f} ({(a>0).mean():.0%}, med {a.median():+.1f}) against {b.mean():+.2f} ({(b>0).mean():.0%}, med {b.median():+.1f}), gap {a.mean()-b.mean():+.2f} [{np.percentile(B,2.5):+.1f},{np.percentile(B,97.5):+.1f}], capped at 20: {c[m].mean()-c[~m].mean():+.2f}')
f=d.dropna(subset=['EP','HE']).copy(); f['c']=f.EP/54+f.HE/6; drho(f,'c','EP','C1 E-P + H evolving against E-P')
f=d.dropna(subset=['EP','HE','HC']).copy(); f['c']=f.EP/54+f.HE/6+f.HC/5.25; drho(f,'c','EP','C1b E-P + H evolving + H control against E-P')
f=d[(d.panel_pct>=60)&d.HE.notna()].copy(); f['h']=f.side*f[['HE','HC']].mean(axis=1)
for y in('mv_strategy','h_move'):
    gap(f,f.h>=5,y,f'C2 E-P>=60, mean H lean >=5 on its side [{y}]'); g=f[f.HC.notna()]; gap(g,g.side*g.HC>=5,y,f'C2b same, H control only [{y}]')
gap(f,f.h>0,'mv_strategy','C3 E-P>=60, H merely on the same side'); g=d[d.HE.notna()]; gap(g,g.side*g.HE>0,'mv_strategy','C3b any E-P score, H merely on the same side')
f=d.dropna(subset=['prio']).sort_values(['run_date','prio','ticker'],ascending=[True,False,True]).copy(); f['rk']=f.groupby('run_date').cumcount()+1
for lab,g in(('top 12',f[f.rk<=12]),('rest',f[f.rk>12])): g=g.copy(); g['zero']=0.0; t=tab(g,'EP').to_numpy(); print(f'C4 {lab}: n {len(g)} E-P rho {R(t.sum(0)):+.3f}')
gap(f,f.rk<=12,'mv_strategy','C4 return on the panel side, top 12 priority against rest')
drho(d.dropna(subset=['SS','EP']).copy(),'SS','EP','C5 searcher sum against E-P panel')
f=d.dropna(subset=['EP','V3B']).copy(); f['c']=f.EP/54+f.V3B/54; drho(f,'c','EP','C6 E-P + v3b against E-P')
