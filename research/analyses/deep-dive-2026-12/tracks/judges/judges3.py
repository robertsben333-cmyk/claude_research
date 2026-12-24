"""Third pass: Opus 5 against the panel on the other markets' live panels (Oct-Nov only), dissent, tails, cost, power."""
from lib import *
import json,glob,re
from judges_help import top,dm
d=load(); v3=d[d.v3].reset_index(drop=True); v2=d[~d.v3].reset_index(drop=True)
RT=os.path.join(H,'../../../../..')
mk=json.load(open(RT+'/dashboard/data/markets.json'))['markets']; rows=[]
for k,v in mk.items():
    for n in v['names']:
        if not ('2026-10-01'<=n['run_date']<'2026-12-01' and '/2026/12/' not in n['run']) or n['realised_move_pct'] is None or n['event_occurred'] is False or n['move_pending']: continue
        if str(n['event_date'])>='2026-12-01': continue
        p=f"{RT}/{n['run']}/edge-scores-panel.json"
        if not os.path.exists(p): continue
        e=next((r for r in json.load(open(p))['ranking'] if r['ticker']==n['ticker']),None)
        if not e or not all((e['members'].get(m) or {}).get('impact_sum') is not None for m in M): continue
        rows.append(dict(mkt=k,run_date=k+n['run_date'],mv_strategy=n['realised_move_pct'],**{f'ep_{m}_impact_sum':e['members'][m]['impact_sum'] for m in M},**{f'ep_{m}_p_up':e['members'][m].get('p_up') for m in M}))
x=pd.DataFrame(rows)
print('== G other markets, live panels, Oct-Nov',x.groupby('mkt').agg(n=('run_date','size'),days=('run_date','nunique')).to_dict('index'))
for m in M:
    v=x[f'ep_{m}_impact_sum']; x[f'ep_{m}_pct_signed']=np.sign(v)*v.abs().groupby(x.mkt).rank(pct=True,method='min')*100
for lab,z in [(k,g.reset_index(drop=True)) for k,g in x.groupby('mkt') if len(g)>50]+[('pooled',x)]:
    r=z.mv_strategy.to_numpy(); F=None
    for s in [tuple(M)]+[(m,) for m in M]+[('opus5','opus55')]:
        sc=score(z,s); p=rho_parts(sc,r,z.run_date); w=dayw(len(p)); b=rho(p,w); t,m=top(sc,r); q=daymean(np.sign(sc)*r,z.run_date,m); W=dayw(len(q)); u=W@q; bb=u[:,0]/np.maximum(u[:,1],1); F=(t,bb) if F is None else F
        print(f"  {lab:7s} {name(s):16s} n {len(z)} rho {rho(p)[0]:+.3f} [{ci(b)[0]:+.2f},{ci(b)[1]:+.2f}] top20 {t:+.2f} [{ci(bb)[0]:+.2f},{ci(bb)[1]:+.2f}] hit {(np.sign(sc)*r>0)[m].mean():.0%} n {m.sum()} vs4 {t-F[0]:+.2f} [{ci(bb-F[1])[0]:+.2f},{ci(bb-F[1])[1]:+.2f}]")
print('\n== H dissent: spread of p_up given |score| by period, and where Opus 5 differs from the mean of the other three')
for k in('v2','v3_dev','v3_nov'):
    z=d[d['sample']==k].reset_index(drop=True); s=score(z,M); a=np.abs(s); sp=z[cols('p_up',M)].to_numpy().std(1); rs=np.sign(s)*z.mvs.to_numpy(); st=lambda v:(v-v.mean())/v.std()
    b=np.linalg.lstsq(np.c_[np.ones(len(a)),st(a),st(sp)],rs,rcond=None)[0]; o3=score(z,M[1:]); df=score(z,('opus5',))-o3
    p=rho_parts(df,z.mvs.to_numpy(),z.run_date); w=dayw(len(p)); print(f"  {k} sd p_up effect {b[2]:+.3f}; O5 minus other three: rho with move {rho(p)[0]:+.3f} {ci(rho(p,w)).round(2)}")
print('\n== I tails of the mean p_up (v3 / v2): share up, day-bootstrap')
for lab,z in(('v3',v3),('v2',v2)):
    p=z[cols('p_up',M)].to_numpy().mean(1); y=(z.mv_strategy>0).astype(float).to_numpy()
    for lo,hi in((0,42),(42,46),(46,50),(50,54),(54,58),(58,101)):
        m=(p>=lo)&(p<hi); q=daymean(y,z.run_date,m); w=dayw(len(q)); u=w@q; c=ci(u[:,0]/np.maximum(u[:,1],1)); print(f'  {lab} p_up {lo}-{hi}: said {p[m].mean():.0f}% was {y[m].mean():.0%} [{c[0]:.0%},{c[1]:.0%}] n {m.sum()}, day mean up {pd.Series(y).groupby(z.run_date).transform("mean")[m].mean():.0%}')
print('\n== J the exact rule on live percentiles: Opus 5 own pct >= 80, its side (raw, day-demeaned, drop3, median); net of a cost c = raw - c')
for lab,z in(('v3',v3),('v2',v2),('all',d)):
    for nm,s in(('O5',score(z,('opus5',))),('panel',score(z,M))):
        m=np.abs(s)>=80; r=np.sign(s)*z.mv_strategy.to_numpy(); q=daymean(r,z.run_date,m); u=dayw(len(q))@q; c=ci(u[:,0]/np.maximum(u[:,1],1)); k=np.argsort(-np.abs(r[m]))[3:]; pd_=q[q[:,1]>0]; dd=pd_[:,0]/pd_[:,1]
        print(f"  {lab} {nm} n {m.sum()}/{len(pd_)}d mean {r[m].mean():+.2f} [{c[0]:+.2f},{c[1]:+.2f}] med {np.median(r[m]):+.2f} drop3 {r[m][k].mean():+.2f} hit {(r[m]>0).mean():.0%} dm {(np.sign(s)*dm(z))[m].mean():+.2f} | equal-day book {dd.mean():+.2f} t {dd.mean()/(dd.std(ddof=1)/len(dd)**.5):.2f} days up {(dd>0).mean():.0%} sd per name {r[m].std():.1f}")
print('\n== K how much of Opus 5 against the panel is one name? (v3, own top 20%, same count; paired day bootstrap)')
def pair(z,o,s1,s2):
    r=z[o].to_numpy() if isinstance(o,str) else o; out=[]
    for s in(s1,s2):
        sc=score(z,s); t,m=top(sc,r); q=daymean(np.sign(sc)*r,z.run_date,m); u=dayw(len(q))@q; out.append((t,u[:,0]/np.maximum(u[:,1],1)))
    D_=out[0][1]-out[1][1]; return f"{name(s1)} {out[0][0]:+.2f} vs {name(s2)} {out[1][0]:+.2f} diff {out[0][0]-out[1][0]:+.2f} [{ci(D_)[0]:+.2f},{ci(D_)[1]:+.2f}] P(diff>0) {(D_>0).mean():.3f}"
O=('opus5',); A=tuple(M); R3=M[1:]
print('  all names          ',pair(v3,'mv_strategy',O,A))
w=v3[v3.ticker!='AMBR'].reset_index(drop=True); print('  without AMBR (+75%, a $0.63 stock)',pair(w,'mv_strategy',O,A))
k=v3.mv_strategy.abs().rank(ascending=False)>3; print('  without 3 largest moves',list(v3[~k].ticker),pair(v3[k].reset_index(drop=True),'mv_strategy',O,A))
for c in(25,15,10): print(f'  moves capped at +-{c}',pair(v3,v3.mv_strategy.clip(-c,c).to_numpy(),O,A))
print('  sign only (points of hit rate)',pair(v3,np.sign(v3.mv_strategy).to_numpy()*50,O,A))
k=d.mv_strategy.abs()<75; print('  v2+v3 without AMBR ',pair(d[k].reset_index(drop=True),'mv_strategy',O,A))
print('  all, capped 25, v2+v3',pair(d,d.mv_strategy.clip(-25,25).to_numpy(),O,A))
for t in(60,70,80,90):
    for nm,s in(('O5',score(w,O)),('panel',score(w,A))):
        m=np.abs(s)>=t; r=np.sign(s)*w.mv_strategy.to_numpy(); print(f'   without AMBR own pct>={t} {nm} n {m.sum()} mean {r[m].mean():+.2f} hit {(r[m]>0).mean():.0%} dm {(np.sign(s)*dm(w))[m].mean():+.2f}',end=' |')
    print()
print('  correlation of each subset score with the 4-judge score (v3):',{name(s):round(np.corrcoef(score(v3,s),score(v3,A))[0,1],3) for s in SUBS[:-1]})
print('  same side as the 4-judge panel / same top 20%:',{name(s):(round((np.sign(score(v3,s))==np.sign(score(v3,A))).mean(),2),round((top(score(v3,s),v3.mv_strategy.to_numpy())[1]&top(score(v3,A),v3.mv_strategy.to_numpy())[1]).sum()/75,2)) for s in SUBS[:-1]})
print('\n== L reweighting toward Opus 5: weight on O5 (rest equal), v3 without AMBR and v2')
for wt in(.25,.4,.55,.7,1):
    o=[]
    for z in(w,v2):
        s=wt*score(z,O)+(1-wt)*score(z,R3); t,m=top(s,z.mv_strategy.to_numpy()); o.append(f"rho {rho(rho_parts(s,z.mvs.to_numpy(),z.run_date))[0]:+.3f} top20 {t:+.2f}")
    print(f'  {wt}',' | '.join(o))
print('\n== M raw size against percentile: same judges, raw impact threshold vs own pct (agreement of the top 20%)')
for lab,z in(('v3',w),('v2',v2)):
    a=top(score(z,A,'raw'),z.mv_strategy.to_numpy()); b=top(score(z,A),z.mv_strategy.to_numpy()); print(' ',lab,'overlap',round((a[1]&b[1]).sum()/b[1].sum(),2),'raw',round(a[0],2),'pct',round(b[0],2))
    p=rho_parts(score(z,A,'raw'),z.mvs.to_numpy(),z.run_date); u=dayw(len(p)); q=rho_parts(score(z,A),z.mvs.to_numpy(),z.run_date); print('   rho diff raw-pct',round(rho(p)[0]-rho(q)[0],3),ci(rho(p,u)-rho(q,u)).round(3))
iss=v3[v3.ticker=='AMBR'][['run_date','ticker','mv_strategy','mv_close','mv_open']+cols('pct_signed',M)+['panel_pct_signed','strategy_entry_px','traded']]; print(iss.to_string())
print('\n== N tradable names only: entry >= $1, $200k+ a day, shorts only when shortable')
for lab,z in(('v3',v3),('v3_dev',v3[v3['sample']=='v3_dev']),('v3_nov',v3[v3['sample']=='v3_nov']),('v2',v2)):
    z=z[(z.strategy_entry_px>=1)&(z.dollar_vol>=2e5)].reset_index(drop=True)
    for nm,s in(('O5',score(z,O)),('panel',score(z,A)),('O5+O55',score(z,('opus5','opus55')))):
        m=(np.abs(s)>=80)&((s>0)|(z.shortable.astype(str)=='True').to_numpy()); r=np.sign(s)*z.mv_strategy.to_numpy(); q=daymean(r,z.run_date,m); u=dayw(len(q))@q; c=ci(u[:,0]/np.maximum(u[:,1],1))
        print(f"  {lab} {nm} n {m.sum()}/{int((q[:,1]>0).sum())}d {r[m].mean():+.2f} [{c[0]:+.2f},{c[1]:+.2f}] med {np.median(r[m]):+.2f} drop3 {r[m][np.argsort(-np.abs(r[m]))[3:]].mean():+.2f} hit {(r[m]>0).mean():.0%} dm {(np.sign(s)*dm(z))[m].mean():+.2f}")
z=v3[(v3.strategy_entry_px>=1)&(v3.dollar_vol>=2e5)].reset_index(drop=True); print('  same count top20 tradable:',pair(z,'mv_strategy',O,A)); print('  same count top20 tradable, capped 25:',pair(z,z.mv_strategy.clip(-25,25).to_numpy(),O,A))
print('\n== O family-wise p of O5 minus panel (max over the 14 other subsets) without AMBR, v3, moves capped at 25')
rng=np.random.default_rng(1); out=w.mv_strategy.clip(-25,25).to_numpy(); W=[]
for s in SUBS: _,m=top(score(w,s),out); W.append(np.where(m,np.sign(score(w,s)),0)/m.sum())
W=np.array(W); obs=W@out; gi=list(w.groupby('run_date').indices.values()); P=[]
for _ in range(3000):
    o=out.copy()
    for i in gi: o[i]=out[rng.permutation(i)]
    P.append(W@o)
P=np.array(P); Dp=P-P[:,[14]]; Do=obs-obs[14]; sd=Dp.std(0); sd[14]=1; print('  diff',round(Do[0],2),'single p',(Dp[:,0]>=Do[0]).mean().round(4),'family p',((Dp-Dp.mean(0))/sd).max(1).__ge__(((Do-Dp.mean(0))/sd)[0]).mean().round(4),'| O5 level single p',(P[:,0]>=obs[0]).mean().round(4),'family',(((P-P.mean(0))/P.std(0)).max(1)>=((obs-P.mean(0))/P.std(0))[0]).mean().round(4),'| all4 single p',(P[:,14]>=obs[14]).mean().round(4))
