"""Live IBKR fills (branch eu-ibkr-log, extracted to argv[1]) against the scored close-to-close return.
Writes live-fills.csv (no account identifiers, no sizes)."""
import json,glob,sys,re
from lib import *
d=load(); d=d[d.market=='EU'].set_index(['date','ticker'])
op=[];ex=[]; days={}
for p in sorted(glob.glob(sys.argv[1]+'/orders/*.json')):
    day=p[-27:-17]
    for r in json.load(open(p))['runs']:
        for s in r.get('sent',[]):
            f=s.get('fill') or {}; t=s['ticker'].split()[0].replace('.','_')
            (op if r['section']=='open' else ex).append(dict(day=day,at=r['at_utc'],t=t,side=s['side'],px=f.get('avg_price') if f.get('filled') else None))
        if r['section']=='open': days[day]=r.get('meta',{}).get('equity_base') is not None
rows=[]
for o in op:
    n=d.loc[(o['day'],o['t'])]; x=next((e for e in ex if e['t']==o['t'] and e['at']>o['at'] and e['px']),None)
    sg=1 if o['side']=='BUY' else -1
    w=dict(date=o['day'],ticker=o['t'],sub=n['sub'],side=sg,pct=n.pct,filled=o['px'] is not None,scored_ret=n.ret,sealed_spot=n.spot,close_prev=n.buy,close=n.sell)
    if o['px'] and x:
        w.update(entry=o['px'],exit=x['px'],exit_at=x['at'][:16],live_ret=round(sg*(x['px']/o['px']-1)*100,2),entry_vs_prev_close=round(-sg*(o['px']/n.buy-1)*100,2) if n.buy==n.buy else None)
    rows.append(w)
f=pd.DataFrame(rows); f.to_csv(H+'/live-fills.csv',index=False); print(f.to_string(index=False))
z=f[f.live_ret.notna()]; z1=z[z.exit_at.str[:10]<=z.date.map(lambda s:(pd.Timestamp(s)+pd.Timedelta(days=4)).strftime('%Y-%m-%d'))]
print('round trips',len(z),'live mean',z.live_ret.mean().round(2),'scored mean',z.scored_ret.mean().round(2),'| exited on time',len(z1),z1.live_ret.mean().round(2),z1.scored_ret.mean().round(2),'diff med',(z1.live_ret-z1.scored_ret).median().round(2),'entry edge vs prev close mean',z.entry_vs_prev_close.mean().round(2))
e=d.reset_index(); e=e[(e.date>='2026-11-12')&(e.pct.abs()>=70)]; print('names at/over 70 since 11-12',len(e),'scored mean',e.ret.mean().round(2),'hit',(e.ret>0).mean().round(2),'orders sent',len(f),'filled',f.filled.sum()); print('>=200k turnover',len(e[e.turnover>=2e5]))
print('all-gateway days',sum(days.values()),'of',len(days)); m=e.merge(f[['date','ticker','filled']],how='left',on=['date','ticker']); print('missed names scored mean',m[m.filled!=True].ret.mean().round(2),len(m[m.filled!=True]),'filled names',m[m.filled==True].ret.mean().round(2))
