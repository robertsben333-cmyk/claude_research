from lib import *
import json,sys,glob
d=load(); P=d[d.pct.notna()]
mk=json.load(open(os.path.abspath(H+'/../../../../..')+'/dashboard/data/markets.json'))['markets']
print('A research yield: run dirs, days with a hunted name, hunts, resolved rankable, panel names'); 
for m,v in mk.items():
    r=v['runs']; q=d[d.market==m]
    print(' ',m,'runs',len(r),'days with names',sum(x['n_hunts']>0 for x in r),'hunts',sum(x['n_hunts'] for x in r),'resolved',len(q),'panel',q.pct.notna().sum(),'last',max(x['run_date'] for x in r))
print('B pooling the panel rank across markets (US = discovery file, to 11-30)')
u=pd.read_csv(H+'/../../data/panel_discovery.csv',low_memory=False); u=u.assign(market='US',date=u.run_date,pct=u.panel_pct_signed,scaled=(u.mv_close/u.expected_move).clip(-5,5))
R={'EU':rho_day(P[P.market=='EU'],'pct','scaled'),'JP':rho_day(P[P.market=='JP'],'pct','scaled'),'US v2':rho_day(u[u['sample']=='v2'],'pct','scaled'),'US v3':rho_day(u[u['sample'].str.startswith('v3')],'pct','scaled')}
r=np.array([x['rho'] for x in R.values()]); se=np.array([(x['hi']-x['lo'])/3.92 for x in R.values()]); w=1/se**2; mu=(w*r).sum()/w.sum(); Q=(w*(r-mu)**2).sum(); t2=max(0,(Q-3)/(w.sum()-(w**2).sum()/w.sum())); w2=1/(se**2+t2); m2=(w2*r).sum()/w2.sum(); s2=w2.sum()**-.5
for k,x in R.items(): print('  ',k,x)
print('   fixed %.3f, Q %.2f on 3 df, tau2 %.4f, random effects %.3f [%.3f, %.3f]'%(mu,Q,t2,m2,m2-1.96*s2,m2+1.96*s2))
print('C hunter book vs panel book, same 122-name size, EU, paired day bootstrap of the difference (scaled units)')
E=P[P.market=='EU'].copy(); E['ha']=E.impact.abs(); a=E.nlargest(122,'ha'); a=a.assign(z=np.sign(a.impact)*a.scaled); b=E.nlargest(122,'apct'); D=sorted(E.date.unique()); ix={x:i for i,x in enumerate(D)}; G=len(D)
f=lambda q,c:(np.bincount(q.date.map(ix),q[c],G),np.bincount(q.date.map(ix),minlength=G)); sa,ka=f(a,'z'); sb,kb=f(b,'srt'); I=RNG.integers(0,G,(4000,G)); z=sb[I].sum(1)/kb[I].sum(1)-sa[I].sum(1)/ka[I].sum(1)
print('   overlap',len(set(a.index)&set(b.index)),'panel minus hunter %.2f [%.2f, %.2f]'%(b.srt.mean()-a.z.mean(),np.percentile(z,2.5),np.percentile(z,97.5)))
print('D leave-one-day-out range of the EU rho',(lambda v:(min(v),max(v)))([rho_day(E[E.date!=x],'pct','scaled',B=2)['rho'] for x in D]))
if len(sys.argv)>1:
    s=[]
    for p in sorted(glob.glob(sys.argv[1]+'/orders/*.json')):
        for q in json.load(open(p))['runs']:
            for o in q.get('sent',[]):
                g=o.get('fill') or {}
                if g.get('filled'):
                    c=.01 if q['section']=='open' else .02; sg=1 if o['side']=='BUY' else -1; ref=o['limit']/(1+sg*c); s.append((q['section'],sg*(g['avg_price']/ref-1)*100))
    s=pd.DataFrame(s,columns=['leg','slip']); print('E fill against the reference price the limit was set from (delayed quote, tick-rounded), % paid'); print(s.groupby('leg').slip.agg(['median','mean','min','max','size']).round(2))
