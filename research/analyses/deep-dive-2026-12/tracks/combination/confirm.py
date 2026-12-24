"""Stress the one lead of combine.py: does a STRONG stage H lean on E-P's side mark the better E-P calls? And who are the names H takes?
Run: python3 confirm.py > confirm.txt"""
import os, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); RNG=np.random.default_rng(11)
d=pd.read_csv(H+'/../../data/panel_discovery.csv'); assert d.run_date.max()<'2026-12-01'
d=d[d['sample']!='v2'].copy(); d['side']=np.sign(d.panel_pct_signed)
d['he']=d.side*(d.h_evolving_p_up-50); d['hc']=d.side*(d.h_control_p_up-50); d['v3']=d.side*d.v3b_pct_signed
d['both']=d[['he','hc']].mean(axis=1).where(d.he.notna())   # mean of the H views present
d['ys']=100*d.mv_strategy/d.expected_move.fillna(d.expected_move.median())/100
n=0
def gap(f,m,y,lab):
    """gap between confirmed and other calls: day bootstrap CI, and permutation of the mask within half-splits of panel_pct"""
    global n; n+=1
    r=(f.side*f[y]).to_numpy(); m=m.to_numpy(); ok=~np.isnan(r); r,m,f=r[ok],m[ok],f[ok]
    if min(m.sum(),(~m).sum())<4: print(f'  {lab}: too few {m.sum()}/{(~m).sum()}'); return
    days=f.run_date.to_numpy(); u=np.unique(days); T=np.array([[r[(days==x)&m].sum(),((days==x)&m).sum(),r[(days==x)&~m].sum(),((days==x)&~m).sum()] for x in u]); b=[]
    for _ in range(2000):
        s=T[RNG.integers(0,len(u),len(u))].sum(0)
        if s[1] and s[3]: b.append(s[0]/s[1]-s[2]/s[3])
    c=np.clip(r,-20,20) if y!='ys' else np.clip(r,-3,3); st=(f.panel_pct>f.panel_pct.median()).to_numpy(); o=r[m].mean()-r[~m].mean(); oc=c[m].mean()-c[~m].mean(); N=[];NC=[]
    for _ in range(3000):
        q=m.copy()
        for s in (0,1): i=np.where(st==s)[0]; q[i]=RNG.permutation(q[i])
        N.append(r[q].mean()-r[~q].mean()); NC.append(c[q].mean()-c[~q].mean())
    print(f"  {lab:34s} {m.sum():3d} vs {(~m).sum():3d} /{len(u)}d  {r[m].mean():+6.2f} ({(r[m]>0).mean():.0%}) vs {r[~m].mean():+6.2f} ({(r[~m]>0).mean():.0%})  gap {o:+.2f} [{np.percentile(b,2.5):+.1f},{np.percentile(b,97.5):+.1f}] p {np.mean(np.abs(N)>=abs(o)):.3f} | capped at 20: {oc:+.2f} p {np.mean(np.abs(NC)>=abs(oc)):.3f} | medians {np.median(r[m]):+.1f}/{np.median(r[~m]):+.1f}")
W=[('mv_strategy','entry 13:30 ET (H not out yet)'),('h_move','entry at the close (H known)'),('ys','in expected moves')]
for y,yl in W:
    print('##',yl)
    for lo in (60,70,80):
        for k in ('he','hc','both'):
            f=d[(d.panel_pct>=lo)&d[k].notna()]
            for t in ((3,5,7) if lo==60 else (5,)): gap(f,f[k]>=t,y,f'E-P>={lo} {k}>={t}')
print('## v3b strong confirmation'); 
for lo in (60,70,80): f=d[(d.panel_pct>=lo)&d.v3.notna()]; gap(f,f.v3>=60,'mv_strategy',f'E-P>={lo} v3b>=60')
print('## does a strong lean mark better calls or only bigger moves? mean |move|, confirmed vs not, E-P >= 60')
f=d[(d.panel_pct>=60)&d.he.notna()]; m=f.he>=5; print('  |move|',f.mv_strategy.abs()[m].mean().round(2),f.mv_strategy.abs()[~m].mean().round(2),' panel_pct',f.panel_pct[m].mean().round(1),f.panel_pct[~m].mean().round(1),' long share',(f.side[m]>0).mean().round(2),(f.side[~m]>0).mean().round(2))
print('## E-P calls on names H took against names it did not take, on H days')
days=d[d.he.notna()].run_date.unique(); g=d[d.run_date.isin(days)]
for lo in (0,60,80): f=g[g.panel_pct>=lo]; gap(f,f.he.notna(),'mv_strategy',f'E-P>={lo}, H took it')
h=g.he.notna(); print(g.groupby(h)[['dollar_vol','realised_vol_20d','expected_move','n_findings','panel_pct']].median().round(2).to_string())
print('## where the losses of unconfirmed E-P>=80 calls sit'); f=d[(d.panel_pct>=80)&(d.he<=0)]; print(f[['run_date','ticker','panel_pct_signed','h_evolving_p_up','mv_strategy']].to_string())
print('## repeat: first and second half of the H days, E-P>=60 he>=5'); s=sorted(days)
for lab,q in (('first',s[:len(s)//2]),('second',s[len(s)//2:])): f=d[(d.panel_pct>=60)&d.he.notna()&d.run_date.isin(q)]; gap(f,f.he>=5,'mv_strategy',lab)
print('tests here:',n)
