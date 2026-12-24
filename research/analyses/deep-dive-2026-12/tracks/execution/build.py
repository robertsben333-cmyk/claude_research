"""Join every stage E-P order with its fill, exit, sealed baseline and the scorebord's assumed prices.
fills.csv: entry fills copied by hand from the step 6b lines in research/*/_run-log.md (the order files never re-read an entry fill).
Reads files only, no network, no broker."""
import json,glob,csv,os
from datetime import datetime
from zoneinfo import ZoneInfo
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../../..')
J=lambda p: json.load(open(p)) if os.path.exists(p) else None
ET=ZoneInfo('America/New_York'); et=lambda s: datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(ET)
fz=J(R+'/dashboard/data/scorebord-frozen.json'); L=J(R+'/dashboard/data/ledger.json')
led={(r['run_date'],r['ticker']):r for r in L['names_panel']}
runs=sorted(glob.glob(R+'/research/2026/*/*/edge-panel')); D=[p.split('/')[-2] for p in runs]
F=lambda a: 'alpaca-orders.json' if a=='paper' else 'alpaca-orders-live.json'
P=lambda a: 'alpaca-plan.json' if a=='paper' else 'alpaca-plan-live.json'
ords={(d,a):J(f'{p}/{F(a)}') for p,d in zip(runs,D) for a in('paper','live')}
plans={(d,a):J(f'{p}/{P(a)}') for p,d in zip(runs,D) for a in('paper','live')}
# equity at the plan of each run = after the previous book is flat, before the new one
eq={k:v['equity_usd'] for k,v in plans.items() if v and 'alpaca' in (v.get('equity_source') or '')}
eq[('2026-10-21','paper')]=11068.23   # run log 10-21
eq[('2026-12-23','paper')]=23464.62; eq[('2026-12-23','live')]=3260.46  # run log 12-23
eq[('2026-11-17','paper')]=21479.48; eq[('2026-11-17','live')]=2900.76 # first plan of that day, before entries
flat={}
for (d,a),o in ords.items():
    for l in (o or {}).get('log',[]):
        if l['action']=='flatten' and l.get('positions_before') and not l.get('positions_after'):
            for p in l['positions_before']: flat[(d,a,p['symbol'])]=(float(p['unrealized_plpc']),l['utc'])
rows=[]
for f in csv.DictReader(open(H+'/fills.csv')):
    d,a,t=f['run_date'],f['account'],f['ticker']; s=int(f['side']); q=float(f['qty']); e=float(f['entry_fill']) if f['entry_fill'] else None
    o=ords[(d,a)]; en=next(x for x in o['entries'] if x['symbol']==t); z=fz.get(f'{d}|{t}') or {}; l=led.get((d,t)) or {}
    qt=en.get('quote_at_submit') or {}; nxt=D[D.index(d)+1]
    w=dict(run_date=d,account=a,ticker=t,side=s,qty=q,session=en['session'],pct=en['value'],dollar_vol=l.get('dollar_vol'),notional=(e or en['price_at_plan'])*q,equity=eq[(d,a)],
      entry_fill=e,entry_assumed=z.get('entry'),exit_assumed=z.get('exit'),last_at_plan=en['price_at_plan'],quote_spread=qt.get('spread_pct'),mid=qt.get('mid'),bid=qt.get('bid'),ask=qt.get('ask'),
      submit_et=et(en['utc']).strftime('%H:%M'),adv_frac=(e or en['price_at_plan'])*q/l['dollar_vol'] if l.get('dollar_vol') else None,ret_score=s*z['move'] if z.get('move') is not None else None)
    v=next((v for v in o.get('verifications') or [] if v['symbol']==t),None)
    if v: w.update(exit_fill=float(v['orders'][-1]['filled_avg_price']),exit_kind='open_fill')
    elif (nxt,a,t) in flat and e:
        pl,u=flat[(nxt,a,t)]; w.update(exit_fill=e*(1+s*pl),exit_kind='flatten_mark',exit_et=et(u).strftime('%H:%M'))
    elif (nxt,a,t) in flat: w.update(real_mark=flat[(nxt,a,t)][0]*100,exit_kind='flatten_mark_no_entry',exit_et=et(flat[(nxt,a,t)][1]).strftime('%H:%M'))
    else: w.update(exit_kind='unknown')
    if e and w.get('exit_fill'): w['ret_real']=s*(w['exit_fill']/e-1)*100
    elif 'real_mark' in w: w['ret_real']=w['real_mark']
    if e and z.get('entry'): w['entry_cost']=s*(e/z['entry']-1)*100          # + = worse than the 13:30 price
    if e: w['entry_vs_last']=s*(e/en['price_at_plan']-1)*100                 # + = worse than the last trade at the plan
    if w.get('exit_fill') and z.get('exit'): w['exit_cost']=-s*(w['exit_fill']/z['exit']-1)*100  # + = worse than assumed exit
    rows.append(w)
K=list(dict.fromkeys(k for r in rows for k in r))
with open(H+'/trades.csv','w',newline='') as fh: c=csv.DictWriter(fh,K); c.writeheader(); c.writerows(rows)
# daily book: equity change against the scorebord's return on the same positions
book=[]
for a in('paper','live'):
    ds=[d for d in D if (d,a) in eq]
    for i,d in enumerate(ds[:-1]):
        b=[r for r in rows if r['run_date']==d and r['account']==a]
        if not b: continue
        g=sum(r['notional'] for r in b); m=[r for r in b if r['ret_score'] is not None]
        nx=ds[i+1] if d!='2026-11-25' else '2026-11-27'   # FINV (Thanksgiving) was only covered at the 11-27 open
        chg=eq[(nx,a)]-eq[(d,a)]; kn=[r for r in b if r.get('ret_real') is not None]
        book.append(dict(run_date=d,account=a,n=len(b),n_scored=len(m),gross=g,equity=eq[(d,a)],equity_next=eq[(nx,a)],pnl=chg,pnl_on_gross=chg/g*100,
          score_on_gross=sum(r['notional']*r['ret_score'] for r in m)/g if len(m)==len(b) else None, fills_on_gross=sum(r['notional']*r['ret_real'] for r in kn)/g if len(kn)==len(b) else None, day_ret=chg/eq[(d,a)]*100,has_unknown_exit=any(r['exit_kind']=='unknown' for r in b)))
with open(H+'/books.csv','w',newline='') as fh: c=csv.DictWriter(fh,list(book[0])); c.writeheader(); c.writerows(book)
json.dump({f'{d}|{a}':v for (d,a),v in sorted(eq.items(),key=lambda x:(x[0][1],x[0][0]))},open(H+'/equity.json','w'),indent=0)
print(len(rows),'orders',len(book),'books')
