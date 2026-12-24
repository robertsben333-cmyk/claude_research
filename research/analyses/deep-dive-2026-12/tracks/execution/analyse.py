"""All numbers in report.md. Day bootstrap: resample run days with replacement, 10,000 draws, 95% interval."""
import pandas as pd,numpy as np,json,glob,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../../..')
rng=np.random.default_rng(7)
def boot(df,col,w=None,day='run_date',B=10000):
    df=df[df[col].notna()]; 
    if not len(df): return 'n 0'
    ww=df[w] if w else pd.Series(1.0,index=df.index)
    g=pd.DataFrame({'s':df[col]*ww,'w':ww,'d':df[day]}).groupby('d').sum(); i=rng.integers(0,len(g),(B,len(g)))
    m=g.s.values[i].sum(1)/g.w.values[i].sum(1); x=df[col]
    t=x.drop(x.abs().nlargest(3).index).mean() if len(x)>5 else float('nan')
    return f"n {len(df):3d} days {len(g):2d} mean {g.s.sum()/g.w.sum():+.2f} [{np.percentile(m,2.5):+.2f}, {np.percentile(m,97.5):+.2f}] median {x.median():+.2f} drop3 {t:+.2f}"
t=pd.read_csv(H+'/trades.csv'); b=pd.read_csv(H+'/books.csv')
print('== 1. ENTRY'); print('submit time ET median',t.submit_et.sort_values().iloc[len(t)//2],'range',t.submit_et.min(),t.submit_et.max())
t['entry_mode']=np.where(t.run_date<'2026-11-16','market','later')
for a in('live','paper'):
    x=t[t.account==a]; print(a,'fill vs last trade seen at the plan (+ = worse)',boot(x,'entry_vs_last')); print(a,'fill vs the 13:30 price the score uses    ',boot(x,'entry_cost'))
one=t.sort_values('account').drop_duplicates(['run_date','ticker'],keep='last')  # one row a name (paper)
liq=pd.cut(one.dollar_vol/1e6,[0,3,25,1e9],labels=['<$3m','$3-25m','>$25m'])
for l in liq.cat.categories:
    x=one[liq==l]; print('paper entry by turnover',l,'vs last:',boot(x,'entry_vs_last'),'| vs 13:30:',boot(x,'entry_cost'))
for s in(1,-1): print('paper entry side',s,'vs last:',boot(one[one.side==s],'entry_vs_last'),'| vs 13:30:',boot(one[one.side==s],'entry_cost'))
q=one[one.quote_spread<2.5]; print('usable quotes (<2.5% wide)',len(q),'of',one.quote_spread.notna().sum(),'median quoted spread',q.quote_spread.median()); 
for l in liq.cat.categories: y=q[liq.reindex(q.index)==l]; print('   ',l,len(y),'median',round(y.quote_spread.median(),2),'mean',round(y.quote_spread.mean(),2))
print('== 2. OPEN EXIT (E-PX, market DAY order queued before the open) vs the opening price the score uses')
o=t[t.exit_kind=='open_fill']
for a in('live','paper'):
    x=o[o.account==a]; print(a,boot(x,'exit_cost'),'abs median',round(x.exit_cost.abs().median(),2),'abs mean',round(x.exit_cost.abs().mean(),2),'within 0.1%:',(x.exit_cost.abs()<.1).sum())
m=o.pivot(index=['run_date','ticker'],columns='account',values='exit_fill').dropna().reset_index(); s=o.drop_duplicates(['run_date','ticker']).set_index(['run_date','ticker'])
m['side']=[s.loc[(r.run_date,r.ticker),'side'] for r in m.itertuples()]; m['dv']=[s.loc[(r.run_date,r.ticker),'dollar_vol'] for r in m.itertuples()]
m['paper_minus_live']=m.side*(m.paper/m.live-1)*100; print('same leg, paper exit better than live by (points)',boot(m,'paper_minus_live'),'abs median',round(m.paper_minus_live.abs().median(),2),'abs max',round(m.paper_minus_live.abs().max(),1),'names off by >2 points',(m.paper_minus_live.abs()>2).sum())
print(m.assign(d=m.paper_minus_live.round(1))[['run_date','ticker','side','live','paper','d']].to_string(index=False))
print('== 3. BMO EXIT at 3s vs the 13:00 price'); 
f=t[(t.exit_kind=='flatten_mark')&(t.session=='bmo')]; print('exit clock',f.exit_et.min(),f.exit_et.max()); 
for a in('live','paper'): print(a,boot(f[f.account==a],'exit_cost'))
print('== 4. WHOLE BOOK: equity change on gross minus the score on the same positions (- = we got less than the score)')
b['short']=b.pnl_on_gross-b.score_on_gross; b['resid']=b.pnl_on_gross-b.fills_on_gross
late=b[(b.account=='paper')&(b.run_date<'2026-11-11')]; ok=b[b.run_date>='2026-11-11']
for a in('live','paper'):
    x=ok[ok.account==a]; print(a,'since 11-11, equal per book',boot(x,'short'),'| weighted by gross',boot(x,'short',w='gross'))
    print('    equity vs our own fills/marks (hidden cost of the bmo sale + fees)',boot(x,'resid'))
print('paper before E-PX (10-19..11-10): amc legs held to the next afternoon',boot(late,'short'))
a0=t[(t.exit_kind=='flatten_mark')&(t.session=='amc')].copy(); a0['late_gain']=-a0.exit_cost; print('   amc legs sold ~13:45 instead of the open, gain (points, + = later was better)',boot(a0,'late_gain'))
live=ok[ok.account=='live'].copy(); 
print('live shortfall per dollar traded, total: score',round((live.score_on_gross*live.gross).sum()/100,0),'actual (same books)',round(live[live.score_on_gross.notna()].pnl.sum(),0),'gross traded',round(live[live.score_on_gross.notna()].gross.sum(),0))
print('== 5. EQUITY'); eq=json.load(open(H+'/equity.json'))
for a in('paper','live'):
    e=[(k[:10],v) for k,v in eq.items() if k.endswith(a)]; v=np.array([x[1] for x in e]); dd=(v/np.maximum.accumulate(v)-1).min()*100
    x=b[b.account==a]; r=x.day_ret; print(a,e[0],e[-1],f'total {100*(v[-1]/v[0]-1):+.1f}% max drawdown {dd:.1f}% books {len(x)} up {(x.pnl>0).sum()} mean day {r.mean():+.2f}% sd {r.std():.2f} t {r.mean()/r.std()*len(r)**.5:.2f}; best 3 days',x.nlargest(3,'day_ret')[['run_date','day_ret']].round(1).values.tolist(), 'without them',f'{100*(np.prod(1+r.drop(r.nlargest(3).index)/100)-1):+.1f}%')
    x=x[x.score_on_gross.notna()]; print('   same books compounded at the score prices',f"{100*(np.prod(1+x.score_on_gross/100*x.gross/x.equity)-1):+.1f}%",'against actual',f"{100*(np.prod(1+x.day_ret/100)-1):+.1f}%",len(x),'books')
p=b[(b.account=='paper')]; 
for lo,hi in(('2026-10-19','2026-10-28'),('2026-10-29','2026-11-12'),('2026-11-13','2026-11-30'),('2026-12-01','2026-12-23')):
    for a in('paper','live'):
        x=b[(b.account==a)&(b.run_date>=lo)&(b.run_date<=hi)]
        if len(x): print('  ',lo,hi,a,len(x),'books',f"{100*(np.prod(1+x.day_ret/100)-1):+.1f}%")
print('== 6. WHAT COULD NOT BE TRADED')
d=pd.read_csv(R+'/research/analyses/deep-dive-2026-12/data/panel_all.csv'); d=d[(d.run_date>='2026-10-19')&(d.panel_pct>=80)&d.ret_strategy.notna()&(d.panel_n_members==4)].copy()
why={}
for f in glob.glob(R+'/research/2026/1*/*/edge-panel/alpaca-plan*.json'):
    pl=json.load(open(f)); 
    for r in pl['rejected']:
        z=r['reason']; k='not shortable' if 'shortable' in z else 'turnover floor' if 'turnover' in z else None
        if k and r['conviction']>=80: why[(f.split('/')[-3],r['ticker'])]=k
got=set(zip(t.run_date,t.ticker))
d['fate']=['traded' if (r.run_date,r.ticker) in got else why.get((r.run_date,r.ticker),'no book that day' if r.run_date not in set(t.run_date) else 'other') for r in d.itertuples()]
for k,x in d.groupby('fate'): print(f'{k:18s}',boot(x,'ret_strategy'),'short',(x.panel_side<0).sum()); 
print(d[d.fate!='traded'][['run_date','ticker','panel_side','fate','ret_strategy','dollar_vol']].to_string(index=False))
print('all >=80',boot(d,'ret_strategy')); tr=d[d.fate=='traded']; ns=d[d.fate=='not shortable']
print('traded shorts',boot(tr[tr.panel_side<0],'ret_strategy'),'| traded longs',boot(tr[tr.panel_side>0],'ret_strategy'))
days=sorted(set(d.run_date)); S=d[(d.panel_side<0)&d.fate.isin(['traded','not shortable'])]; diff=[]
g={k:x for k,x in S.groupby('run_date')}; ks=list(g)
for _ in range(4000):
    z=pd.concat([g[k] for k in rng.choice(ks,len(ks))]); u=z[z.fate=='not shortable'].ret_strategy; v=z[z.fate=='traded'].ret_strategy
    if len(u) and len(v): diff.append((u.mean()-v.mean(),u.median()-v.median()))
diff=np.array(diff); print('not-shortable minus traded shorts: mean',round(ns.ret_strategy.mean()-tr[tr.panel_side<0].ret_strategy.mean(),1),np.percentile(diff[:,0],[2.5,97.5]).round(1),'median',round(ns.ret_strategy.median()-tr[tr.panel_side<0].ret_strategy.median(),1),np.percentile(diff[:,1],[2.5,97.5]).round(1))
n3=tr[tr.run_date>='2026-10-29']; print('traded, v3 only (10-29 on)',boot(n3,'ret_strategy'))
c=[x for x in(0.5,1.0,1.5)]; print('traded net of cost',{k:round(tr.ret_strategy.mean()-k,2) for k in c})
print('== 7. EXTRAS')
x=t[t.run_date>='2026-11-11'].copy(); lo=o[o.account=='live']
for nm,y in(('live open exit, turnover >=$1m',lo[lo.dollar_vol>=1e6]),('live open exit, turnover <$1m',lo[lo.dollar_vol<1e6])): print(nm,boot(y,'exit_cost'))
for a in('live','paper'): print(a,'sd of (book result minus score), points of gross',round(ok[ok.account==a].short.std(),2))
one=t.sort_values('account').drop_duplicates(['run_date','ticker'],keep='last'); sh=d[(d.panel_side<0)&(d.fate!='no book that day')]
print('shorts >=80 on days a book was placed',len(sh),'could not be shorted or under the floor',(sh.fate!='traded').sum(),'days',sh.run_date.nunique())
big=ns[ns.dollar_vol>=200000]; print('not shortable, turnover >=$200k',boot(big,'ret_strategy'),'right',(big.ret_strategy>0).sum()); sm=ns[ns.dollar_vol<200000]; print('not shortable, turnover <$200k',boot(sm,'ret_strategy'),'right',(sm.ret_strategy>0).sum())
print('not shortable without AMBR',round(ns[ns.ticker!='AMBR'].ret_strategy.mean(),2))
print('all shorts >=80 incl. untradable',boot(sh,'ret_strategy'),'| tradable shorts',boot(sh[sh.fate=='traded'],'ret_strategy'))
r=b[(b.account=='paper')&b.score_on_gross.notna()]; g=r.pnl_on_gross; m,s=r.score_on_gross.mean(),r.score_on_gross.std()
print('score return per dollar per book day: mean',round(m,2),'sd',round(s,2),'t',round(m/s*len(r)**.5,2),'n',len(r)); 
for c in(0,.1,.5,1.0,1.5): print('  round-trip cost',c,'net mean',round(m-c,2),'t now',round((m-c)/s*len(r)**.5,2),'book days for t=2',int(np.ceil((2*s/(m-c))**2)))
print('traded name sd',round(tr.ret_strategy.std(),1))
first={}
for f in sorted(glob.glob(R+'/research/2026/1*/*/edge-panel/alpaca-orders*.json')):
    for e in json.load(open(f))['entries']: first.setdefault(e['type'],[]).append((f.split('/')[-3],'live' if 'live' in f else 'paper',e['symbol'],e.get('submitted')))
for k,v in first.items(): print(k,'entry orders',len(v),'first',v[0][0],'last',v[-1][0])
