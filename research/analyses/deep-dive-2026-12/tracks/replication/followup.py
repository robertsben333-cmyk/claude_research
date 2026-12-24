"""Planned S1 (books, quoted spreads) and S2 (partly pooled type weights), plus checks added AFTER reading results.txt (marked post hoc)."""
from replicate import *
E=prep(d,'ep',it[it.stage=='edge-panel']);E['v3']=E.run_date>'2026-10-28'
SM={'new':E[E.run_date>'2026-11-12'],'dev':E[E['sample']=='v3_dev'],'v3 all':E[E.v3]}
def show(n,z,f,sg=1):
    v,b,N,D=boot(z,f);print(f'  {n:<58} {v:+7.3f} [{np.quantile(b,.05):+.3f},{np.quantile(b,.95):+.3f}] P {((b*sg)>0).mean():.3f} n {N} days {D}')
print('S1 quoted spread at entry, stage E-P orders');q=[]
for p in glob.glob(f'{R}/research/2026/1[012]/*/edge-panel/alpaca-orders*.json'):
    for e in json.load(open(p)).get('entries') or []:
        s=(e.get('quote_at_submit') or {}).get('spread_pct')
        if s is not None: q.append((p.split('/')[-3],e['symbol'],s,'live' in p))
q=pd.DataFrame(q,columns=['run_date','ticker','spread','live']).drop_duplicates(['run_date','ticker']).merge(E[['run_date','ticker','market_cap_usd','dollar_vol','panel_pct']],on=['run_date','ticker'])
q['cap']=pd.cut(q.market_cap_usd,[0,3e8,2e9,1e10,1e13],labels=['<0.3','0.3-2','2-10','>10'])
sp=q.groupby('cap',observed=True).spread.agg(['size','median','mean']);print(sp.round(2).to_string());print('all',len(q),q.spread.median(),q.spread.mean().round(2))
med=sp['median'].to_dict()
print('\nS1 daily books, equal weight; net = minus the median quoted spread of the cap bucket once (half in, half out); read it only for the >= 0.3bn rows: the feed is IEX-only and overstates micro caps')
for k,z in SM.items():
    z=setmv(z,'mv_strategy');z['cap']=pd.cut(z.market_cap_usd,[0,3e8,2e9,1e10,1e13],labels=['<0.3','0.3-2','2-10','>10']).astype(object);z['cap']=z['cap'].where(z['cap'].notna(),'<0.3');z['net']=z.ret-z.cap.map(med).astype(float)
    tr=(z.dollar_vol>=2e5)&~((z.panel_side<0)&(z.shortable.astype(str)=='False'))
    for n,g in(('>=60 tradable*',(z.panel_pct>=60)&tr),('>=80 tradable*',(z.panel_pct>=80)&tr),('>=60 not trad.',(z.panel_pct>=60)&~tr),('>=60',z.panel_pct>=60),('>=60 & 0.3-10bn',(z.panel_pct>=60)&mid(z)),('>=80',z.panel_pct>=80),('>=80 & >=0.3bn',(z.panel_pct>=80)&(z.market_cap_usd>=3e8)),('>=60 & <0.3bn',(z.panel_pct>=60)&(z.market_cap_usd<3e8)),('>=90',z.panel_pct>=90)):
        x=z[g];dd=x.groupby('run_date')[['ret','net']].mean();b=rng.integers(0,len(dd),(4000,len(dd)));m=dd.net.values[b].mean(1)
        print(f'  {k:<7}{n:<17} names {len(x):>3} days {len(dd):>2} | per name {x.ret.mean():+.2f} median {x.ret.median():+.2f} drop3 {x.ret.drop(x.ret.abs().nlargest(3).index).mean():+.2f} | per day gross {dd.ret.mean():+.2f} {f'net {dd.net.mean():+.2f} [{np.quantile(m,.05):+.2f},{np.quantile(m,.95):+.2f}]' if (x.cap!='<0.3').all() else 'net n/a (micro caps: no usable quote)'} up {int((dd.ret>0).sum())}')
print('\nS2 partly pooled type weights (Gibbs, scaled move, day removed, clipped at 3)')
def gibbs(z,n=6000):
    z=setmv(z,'mv_strategy','clip');z=z[z.ok];cs=[c for c in z if c.startswith('x_')];X=np.c_[[dm((z[c]/z.em).clip(-1,1),z.run_date).values for c in cs]].T;y=z.yr.values;K=len(cs)
    w=np.zeros(K);mu=0.;t2=1.;s2=1.;XX=X.T@X;Xy=X.T@y;o=[];M=[]
    for i in range(n):
        A=np.linalg.inv(XX/s2+np.eye(K)/t2);w=rng.multivariate_normal(A@(Xy/s2+mu/t2),A);mu=rng.normal(w.sum()/(K+t2/4),np.sqrt(t2/(K+t2/4)))
        t2=1/rng.gamma((K+2)/2,1/((((w-mu)**2).sum()+.5)/2));s2=1/rng.gamma(len(y)/2,1/(((y-X@w)**2).sum()/2))
        if i>999:o.append(w);M.append(mu)
    o=np.array(o);M=np.array(M);return cs,o,M
G={k:gibbs(SM[k]) for k in('dev','new')};cs=G['new'][0]
tab=pd.DataFrame({f'{k}_{c}':v for k,(_,o,M) in G.items() for c,v in(('w',o.mean(0)),('P>avg',(o>M[:,None]).mean(0)))},index=[c[2:] for c in cs]);print(tab.round(2).sort_values('new_w').to_string())
for k,(_,o,M) in G.items(): print(k,'average weight',M.mean().round(2),np.quantile(M,[.1,.9]).round(2),'P>0',(M>0).mean().round(3))
print('rank correlation of type weights dev vs new',np.corrcoef(rankdata(tab.dev_w),rankdata(tab.new_w))[0,1].round(2))
print('\nPOST HOC')
for k,z0 in SM.items():
    z=setmv(z0,'mv_strategy');c=setmv(z0,'mv_strategy','clip');print(k)
    show('P1 slope, clipped',*p1(c));show('P12 rho panel',*rho(z,'panel_pct_signed'))
    x=z[z.panel_pct>=60];show('gradient inside >=60: % per 10 points',x,reg(np.c_[np.ones(len(x)),x.panel_pct/10],x.ret.values))
    x=z[z.panel_pct>=60];w=x.ret.clip(-20,20);show('  same, returns clipped at 20',x,reg(np.c_[np.ones(len(x)),x.panel_pct/10],w.values))
    show('>=90 minus 60-79',*g_(z,z.panel_pct>=90,'diff',(z.panel_pct>=90)|z.panel_pct.between(60,79.99)))
    a=z[z.ok].copy();lp=np.log(a.pu/(100-a.pu));show('p_up: scaled move (day removed) per 10 pts p_up',a,reg(np.c_[dm(a.pu/10,a.run_date).values],a.yr.values))
    y=(z.mv>0)*1.;show('p_up Brier gain over 50% (x100)',z,lambda W,y=y,z=z:wmean(((.25-(z.pu/100-y)**2)*100).values,W))
    show('p_up Brier gain over the sample base rate (x100)',z,lambda W,y=y,z=z:wmean((((y.mean()-y)**2-(z.pu/100-y)**2)*100).values,W))
    show('p_up sign right',z[z.pu!=50],lambda W,z=z[z.pu!=50]:wmean((np.sign(z.mv)==np.sign(z.pu-50)).values*1.,W)-.5)
    e=z[z.pu.sub(50).abs()>=8];show('p_up >=58 or <=42: right minus claimed',e,lambda W,e=e:wmean(((np.sign(e.mv)==np.sign(e.pu-50))*1.-(50+(e.pu-50).abs())/100).values,W))
    l=z[z.last_reaction.notna()];show('P16 at >=60',*g_(l,np.sign(l.last_reaction)==l.panel_side,'diff',l.panel_pct>=60));show('P16 at <60',*g_(l,np.sign(l.last_reaction)==l.panel_side,'diff',l.panel_pct<60))
    show('no panel: follow the last reaction, all names',l,lambda W,l=l:wmean((np.sign(l.last_reaction)*l.mv).values,W))
    show('no panel: rho last reaction vs move',*rho(z,'last_reaction'))
    l=l.copy();s=np.sign(l.last_reaction)==l.panel_side;show('P16 agree-side mean',l[s],lambda W,x=l[s]:wmean(x.ret.values,W));show('P16 other-side mean',l[~s],lambda W,x=l[~s]:wmean(x.ret.values,W))
    m=z[(z.dollar_vol>=2e5)&~((z.panel_side<0)&(z.shortable.astype(str)=='False'))];show('P12 rho, tradable* only',*rho(m,'panel_pct_signed'));show('P13 >=60 minus <60, tradable*',*g_(m,m.panel_pct>=60));show('p_up logit slope, tradable*',*logit_slope(m));m=z[z.market_cap_usd>=3e8];show('p_up logit slope, cap>=0.3bn',*logit_slope(m));show('P16, cap>=0.3bn',*g_(m,np.sign(m.last_reaction)==m.panel_side,'diff',m.last_reaction.notna()));show('follow last reaction, cap>=0.3bn',*(lambda l:(l,lambda W:wmean((np.sign(l.last_reaction)*l.mv).values,W)))(m[m.last_reaction.notna()]));show('P12 rho, cap >= 0.3bn only',*rho(m,'panel_pct_signed'));show('P13 >=60 minus <60, cap >= 0.3bn',*g_(m,m.panel_pct>=60))
    n=z.groupby('run_date').ret.transform('size')>=3;show('>=60, other names of the day removed',*(lambda x:(x,lambda W:wmean((x.panel_side*(x.mv-x.dayo)).values,W)))(z.assign(dayo=(z.groupby('run_date').mv.transform('sum')-z.mv)/(z.groupby('run_date').mv.transform('size')-1))[lambda x:n&(x.panel_pct>=60)]))

print('\nMicro caps (< $0.3bn) at >= 60, new sample, by side and what Alpaca said about shorting')
z=setmv(SM['new'],'mv_strategy');z=z[(z.panel_pct>=60)&(z.market_cap_usd<3e8)];print(z.groupby([z.panel_side,z.shortable.astype(str)]).ret.agg(['size','mean','median']).round(2).to_string())
print('* tradable = turnover >= $200k a day and not a short Alpaca marked unshortable; shortable is blank for about half the names, blanks kept')
