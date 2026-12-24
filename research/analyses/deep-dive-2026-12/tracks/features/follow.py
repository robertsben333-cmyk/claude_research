"""Part 4: the one selection change that looked useful (panel_pct x expected move), and the surviving candidates, taken apart."""
from common import *
from scipy.stats import spearmanr
d=load(); d['emi']=d.expected_move.fillna(d.vol20/15.87*2.2).fillna(9.3).clip(2,25)
d['score']=d.panel_pct*d.emi; d['ret_u']=d.ret/d.emi
d['jscore']=d.panel_pct*d.judge_abs; d['raw_sum']=d[[f'ep_{m}_impact_sum' for m in('opus5','opus55','sonnet55','fable51')]].mean(axis=1).abs()
G={'v2':d[d.v=='v2'],'v3_dev':d[d['sample']=='v3_dev'],'v3_nov':d[d['sample']=='v3_nov'],'v3':d[d.v=='v3']}
def top(x,c,q=.2): return x[x[c].rank(ascending=False,method='first').groupby(x.run_date).rank()<=np.ceil(q*x.groupby('run_date').ticker.transform('size'))]
def line(l,g):
    m,t,n,k=dayt(g); mu,tu,_,_=dayt(g,'ret_u'); day=g.groupby('run_date').ret.mean(); tr=g.drop(g.ret.abs().nlargest(3).index)
    print(f'{l:34s} {m:+6.2f} t{t:+.2f} n{n} d{k} med{g.ret.median():+6.2f} hit{(g.ret>0).mean()*100:3.0f} sd{g.ret.std():5.1f} drop3 {tr.ret.mean():+.2f} | per unit exp.move {mu:+.3f} t{tu:+.2f} | daily book {day.mean():+.2f} sharpe/day {day.mean()/day.std():+.2f}')
for k,x in G.items():
    print('\n'+k+'  top 20% of each day by:')
    for c in('panel_pct','score','jscore','raw_sum','emi','vol20'): line(c,top(x.assign(vol20=x.vol20.fillna(0)),c))
    a,b=top(x,'score'),top(x,'panel_pct'); f=lambda z:top(z,'score').ret.mean()-top(z,'panel_pct').ret.mean()
    # bootstrap days (precompute)
    A=a.groupby('run_date').ret.agg(['sum','size']);B=b.groupby('run_date').ret.agg(['sum','size']); rg=np.random.default_rng(2); j=rg.integers(0,len(A),(4000,len(A)))
    D=A['sum'].values[j].sum(1)/A['size'].values[j].sum(1)-B['sum'].values[j].sum(1)/B['size'].values[j].sum(1)
    print(f'  score minus panel_pct {a.ret.mean()-b.ret.mean():+.2f} CI {np.percentile(D,[2.5,97.5]).round(2)} overlap {len(set(a.index)&set(b.index))}/{len(a)}')
    line('live: panel_pct>=80',x[x.panel_pct>=80]); line('  >=80 & exp.move above med',x[(x.panel_pct>=80)&(x.emi>=8.6)]); line('  >=80 & exp.move below med',x[(x.panel_pct>=80)&(x.emi<8.6)])
    line('  60-80 & above med',x[(x.panel_pct>=60)&(x.panel_pct<80)&(x.emi>=8.6)])
    line('  all names, exp.move above med',x[x.emi>=8.6]); line('  all names, below med',x[x.emi<8.6])
print('\n5-day momentum: is it the panel or just momentum? mean of sign(run_up_5d)*move')
for k,x in G.items():
    for lab,q in(('all',x),('panel<40',x[x.panel_pct<40]),('panel>=60',x[x.panel_pct>=60])):
        z=q[q.run_up_5d.notna()].assign(ret=lambda w:np.sign(w.run_up_5d)*w.mv_strategy); m,t,n,kd=dayt(z); print(f'{k:7s}{lab:10s}{m:+.2f} t{t:+.2f} n{n} d{kd}')
print('\nTech, long/short at >=60'); 
for k,x in G.items():
    for lab,q in(('tech long',x[(x.tech==1)&(x.panel_side>0)]),('tech short',x[(x.tech==1)&(x.panel_side<0)]),('other long',x[(x.tech==0)&(x.panel_side>0)]),('other short',x[(x.tech==0)&(x.panel_side<0)])): line(k+' '+lab,q[q.panel_pct>=60])
print('\nsectors, v2 / v3, all names (mean ret, n), then shrunk (empirical Bayes, v3)')
x=G['v3']; mu=x.ret.mean(); g=x.groupby('sector').ret.agg(['mean','size']); s2=x.ret.var(); Q=((g['mean']-mu)**2*g['size']/s2).sum(); tau2=max(0,s2*(Q-(len(g)-1))/(g['size'].sum()-(g['size']**2).sum()/g['size'].sum()))
g['shrunk']=mu+(g['mean']-mu)*tau2/(tau2+s2/g['size']); g['v2']=G['v2'].groupby('sector').ret.mean(); g['n2']=G['v2'].groupby('sector').size(); print('Q',round(Q,1),'df',len(g)-1,'between-sector sd',round(tau2**.5,2)); print(g.round(2).to_string())
print('\nAcross-version combination: z=(t_v2+t_v3)/sqrt2, panel_pct>=0 and >=60, vs whole-day sign flips over 33 features x 2')
import cuts_features as cf
rg=np.random.default_rng(9); T={};mx=np.zeros(1000)
pre={}
for v in('v2','v3'):
    x=G[v]; days=x.run_date.unique(); di=pd.Categorical(x.run_date,categories=days).codes; fl=np.vstack([np.ones(len(days)),rg.choice([-1,1],(1000,len(days)))])
    Y=(fl[:,di]*x.ret.clip(-20,20).values).T
    for lo in(0,60):
        for f in cf.FE:
            k=(x[f].notna()&(x.panel_pct>=lo)).values
            if k.sum()<30: continue
            r=x[f][k].rank(pct=True).values; r=r-r.mean(); yy=Y[k]; yy=yy-yy.mean(0); b=r@yy/(r@r); e=(yy-np.outer(r,b))*r[:,None]; u=np.unique(di[k],return_inverse=True)[1]; K=u.max()+1
            g=np.zeros((K,yy.shape[1])); np.add.at(g,u,e); T[(f,lo,v)]=b/(np.sqrt((g**2).sum(0)*K/(K-1))/(r@r))
Zc={(f,lo):(T[(f,lo,'v2')]+T[(f,lo,'v3')])/2**.5 for f in cf.FE for lo in(0,60) if(f,lo,'v2') in T and (f,lo,'v3') in T}
mx=np.max(np.abs(np.array([z[1:] for z in Zc.values()])),0)
for k,z in sorted(Zc.items(),key=lambda a:-abs(a[1][0]))[:14]: print(f'{k[0]:16s}>={k[1]:2d} z {z[0]:+.2f} (v2 {T[(*k,"v2")][0]:+.2f}, v3 {T[(*k,"v3")][0]:+.2f}) single p {(np.abs(z[1:])>=abs(z[0])).mean():.3f} family-wise p {(mx>=abs(z[0])).mean():.2f}')
