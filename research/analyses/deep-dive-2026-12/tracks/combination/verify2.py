"""Follow-ups to verify.py (own code): fragility and confounds of C4, pooled C1/C3/C5, within-day overlap. python3 verify2.py > verify2.txt"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from verify import *
print('C4 per day (days with a rest): rho top12, rho rest, return top12, return rest')
F=prio_rank(A); hd=[d for d,g in F.groupby('run_date') if (g.rk>12).sum()>=3]
for lab,days in(('all',hd),):
    for d in days:
        g=F[F.run_date==d];t=g[g.rk<=12];o=g[g.rk>12]; print(' ',d,len(t),len(o),f'{spearmanr(t.EP,t.mv_strategy)[0]:+.2f} {spearmanr(o.EP,o.mv_strategy)[0]:+.2f}  {t.ret.mean():+.1f} {o.ret.mean():+.1f}')
def dif(f): return pr_(list(daysums(f[f.rk<=12],'EP','mv_strategy').values()))-pr_(list(daysums(f[f.rk>12],'EP','mv_strategy').values()))
G=F[F['sample']=='v3_dec']; print('Dec rho diff leaving out one day',[f'{d[-2:]}:{dif(G[G.run_date!=d]):+.2f}' for d in hd if d>='2026-12'])
G=F.copy(); S=np.sort
print('rest alone, all v3: rho CI'); 
for lab,g in(('top12',F[F.rk<=12]),('rest',F[F.rk>12])):
    a=np.array(list(daysums(g,'EP','mv_strategy').values())); b=[pr_(a[rng.integers(0,len(a),len(a))]) for _ in range(4000)]; print('  ',lab,round(pr_(a),3),np.percentile(b,[2.5,97.5]).round(2))
print('same split for other scores on the same names (rho top12 / rest)')
for x in('searcher_sum','searcher_p_up','v3b_pct_signed'):
    for lab,f in(('disc',F[F['sample']!='v3_dec']),('dec',F[F['sample']=='v3_dec'])):
        f=f.dropna(subset=[x]); print('  ',x,lab,[(int((q).sum()),round(pr_(list(daysums(f[q],x,'mv_strategy').values())),3)) for q in(f.rk<=12,f.rk>12)])
print('confounds: who is in the rest'); F['top']=F.rk<=12; F['amc']=F.session=='amc'; F['opt']=F.event_implied.notna(); g=F[F.run_date.isin(hd)]
print(g.groupby('top')[['dollar_vol','market_cap_usd','realised_vol_20d','expected_move','n_findings','panel_pct','atm_spread']].median().round(2).to_string()); print(g.groupby('top')[['amc','opt']].mean().round(2).to_string())
for lab,q in(('options quoted',g.opt),('no options',~g.opt),('amc',g.amc),('bmo',~g.amc),('turnover above median',g.dollar_vol>g.dollar_vol.median()),('turnover below',g.dollar_vol<=g.dollar_vol.median()),('longs',g.s>0),('shorts',g.s<0)): h=g[q]; gap('  C4 return within '+lab,h,h.top.to_numpy(),B=1500,perm=1500)
gap('C4 vs close-to-close move',F,F.top.to_numpy(),'retc')
print('pooled v3 (contains discovery)'); f=A.copy(); f['c1']=f.EP/54+f.H/6; f['c1b']=f.c1+f.C/5.25; f['c7']=f.EP+f.v3b_pct_signed
rhocmp('C1',f,'c1','EP'); rhocmp('C1b',f,'c1b','EP'); rhocmp('C5',f,'searcher_sum','EP'); rhocmp('C5b p_up',f,'searcher_p_up','EP'); rhocmp('C7',f,'c7','EP')
k=f[f.H.notna()]; gap('C3',k,(k.s*k.H>0).to_numpy()); gap('C3 leaving out H exactly 50',k[k.H!=0],((k.s*k.H)[k.H!=0]>0).to_numpy()); z=k[(k.s*k.H>0)]; print('  names with H exactly 50:',(k.H==0).sum())
j=DEC[DEC.H.notna()]; gap('C3 Dec leaving out H exactly 50',j[j.H!=0],((j.s*j.H)[j.H!=0]>0).to_numpy())
gap('C2 threshold 3 dec',*(lambda g:(g,(g.s*g.M>=3).to_numpy()))(DEC[(DEC.panel_pct>=60)&DEC.H.notna()])); gap('C2 threshold 7 dec',*(lambda g:(g,(g.s*g.M>=7).to_numpy()))(DEC[(DEC.panel_pct>=60)&DEC.H.notna()]))
def wd(a,b):
    g=A.dropna(subset=[a,b]); return round(pr_(list(daysums(g,a,b).values())),2)
print('within-day overlap, all v3: EP/H',wd('EP','H'),'EP/C',wd('EP','C'),'EP/v3b',wd('EP','v3b_pct_signed'),'H/C',wd('H','C'),'v3b/H',wd('v3b_pct_signed','H'))
d=dict(C1=.046); print('days to detect a 0.02 gain (80% power, two-sided) from the C1 interval width: disc',round(15*((2.8*.041)/.02)**2),'dec',round(14*((2.8*.046)/.02)**2))
from math import sqrt
print('unequal skill: best weighting of r1=.18 and r2=0..18 at overlap .6:',[(r,round(sqrt((.18**2+r*r-1.2*.18*r)/(1-.36))/.18,2)) for r in(0,.05,.108,.15,.18)])
