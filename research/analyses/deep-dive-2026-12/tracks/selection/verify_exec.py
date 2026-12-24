"""Paper account of stage E-P against the assumed window: exit fill and entry reference in alpaca-orders.json versus ret_strategy; paper equity path from the plans."""
import json,glob,os
import numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../../..')
d=pd.read_csv(H+'/../../data/panel_all.csv').set_index(['run_date','ticker']); rows=[]; eq=[]
for f in sorted(glob.glob(R+'/research/2026/1[012]/*/edge-panel/alpaca-orders.json')):
    day=f.split('/')[-3]; o=json.load(open(f)); ex={}
    for v in (o.get('verifications') or []):
        for q in v.get('orders') or []:
            if q.get('filled_avg_price') and float(q.get('filled_qty') or 0)>0: ex.setdefault(v['symbol'],float(q['filled_avg_price']))
    for e in o.get('entries') or []:
        if not e.get('submitted'): continue
        q=e.get('quote_at_submit') or {}; px=e.get('price_at_plan'); t=e['symbol']; k=(day,t)
        if t in ex and px and k in d.index:
            s=1 if e['side']=='buy' else -1; r=d.loc[k]; rows.append((day,t,r.session,s,e['utc'][11:16],px,r.strategy_entry_px,ex[t],s*(ex[t]/px-1)*100,r.ret_strategy,q.get('spread_pct')))
for f in sorted(glob.glob(R+'/research/2026/1[012]/*/edge-panel/alpaca-plan.json')):
    p=json.load(open(f)); eq.append((f.split('/')[-3],p.get('equity_usd'),p.get('account_kind')))
z=pd.DataFrame(rows,columns='day t session side utc px model_entry exit_fill paper_ret model_ret spread'.split()); z['gap']=z.paper_ret-z.model_ret
print(z.round(2).to_string(index=False)); print(z.gap.describe().round(2),'median spread',z.spread.median()); print('by session',z.groupby('session').gap.agg(['size','mean','median']).round(2))
e=pd.DataFrame(eq,columns=['day','eq','kind']); e=e[e.kind=='paper'].dropna(); e['x']=(e.eq/e.eq.iloc[0]).round(3); print(e[['day','x']].to_string(index=False))
