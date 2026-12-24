"""Independent check of the execution claims. Own joins from the raw repo files; the analyst's fills.csv is used only after
each price has been looked up again in that day's run log. No network, no broker."""
import json,glob,re,os,csv,math,statistics as st,random
from collections import defaultdict
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../..')); H=os.path.dirname(os.path.abspath(__file__))
J=lambda p: json.load(open(p)) if os.path.exists(p) else None
fz=J(R+'/dashboard/data/scorebord-frozen.json'); N=J(R+'/dashboard/data/ledger.json')['names_panel']
led={(r['run_date'],r['ticker']):r for r in N}
P=list(csv.DictReader(open(R+'/research/analyses/deep-dive-2026-12/data/panel_all.csv')))
F=lambda x: float(x) if x not in('',None) else None
rnd=random.Random(11)
def boot(rows,B=5000):  # rows=(day,value,weight)
    g=defaultdict(lambda:[0,0])
    for d,v,w in rows: g[d][0]+=v*w; g[d][1]+=w
    k=list(g.values()); m=sorted(sum(a for a,_ in s)/sum(b for _,b in s) for s in ([rnd.choice(k) for _ in k] for _ in range(B)))
    return m[int(.025*B)],m[int(.975*B)]
def show(lab,rows):
    if not rows: print(f'{lab}: none'); return
    v=[x[1] for x in rows]; w=[x[2] for x in rows]; m=sum(a*b for a,b in zip(v,w))/sum(w); lo,hi=boot(rows)
    d3=sorted(v,key=abs)[:-3]; dm=defaultdict(list); [dm[d].append(x) for d,x,_ in rows]; dd=[st.mean(x) for x in dm.values()]
    t=st.mean(dd)/st.stdev(dd)*len(dd)**.5 if len(dd)>2 else float('nan')
    print(f'{lab}: n {len(v)} days {len(dm)} mean {m:+.2f} [{lo:+.2f}, {hi:+.2f}] median {st.median(v):+.2f} drop3 {st.mean(d3) if d3 else float("nan"):+.2f} | equal-day mean {st.mean(dd):+.2f} t {t:.2f} | right {sum(x>0 for x in v)}')
print('=== 1 CLOCK (check that does not use the scorebord: the 16:00 grid price must equal the daily close)')
for lab,lo,hi in(('reaction day to 10-30','2026-10-14','2026-10-30'),('reaction day from 11-02','2026-11-02','2026-12-31')):
    x=[abs(r['hr_24']-r['mv_close']) for r in N if lo<=(r['reaction_date'] or '')<=hi and r.get('hr_24') is not None and r.get('mv_close') is not None]
    print(f' {lab}: n {len(x)} |hr_24-mv_close| median {st.median(x):.2f}, within 0.1 point {sum(a<.1 for a in x)/len(x):.0%}')
un=[r for r in N if r['run_date']>='2026-10-30' and f"{r['run_date']}|{r['ticker']}" not in fz and r.get('mv_strategy') is not None]
print(' winter names whose mv_strategy was built from the wrong clock (not in scorebord-frozen):',[(r['run_date'],r['ticker'],r['session'],r['panel_pct'],r['ret_strategy']) for r in un],'of',sum(r['run_date']>='2026-10-30' and r.get('mv_strategy') is not None for r in N))
# bmo opening error, from stage M's own resolver (zoned clock, daily open)
for ses in('amc','bmo'):
    e=[]
    for p in glob.glob(R+'/research/2026/1*/*/morning/morning-resolved.json'):
        d=J(p); 
        if d['date']<'2026-11-02': continue
        for r in d['rows']:
            z=[x for x in N if x['ticker']==r['ticker'] and x['reaction_date']==d['date']]
            if z and r['session']==ses and (r.get('px') or {}).get('open') and z[0]['px'].get('open'): e.append((abs(z[0]['px']['open']-r['px']['open'])/z[0]['entry_close']*100,d['date']))
    v=[a for a,_ in e]
    if v: print(f' stage M open vs ledger open, {ses}, 11-03..11-12: n {len(v)} days {len({b for _,b in e})} mean abs error {st.mean(v):.2f} median {st.median(v):.2f} over 1 point {sum(a>1 for a in v)/len(v):.0%} max {max(v):.1f}')
print('=== 2 FILLS: is each hand-copied price in the run log next to its ticker?')
fl=list(csv.DictReader(open(H+'/fills.csv'))); bad=[]
for f in fl:
    if not f['entry_fill']: continue
    lg=open(f"{R}/research/{f['run_date'][:4]}/{f['run_date'][5:7]}/{f['run_date']}/_run-log.md").read()
    p=f['entry_fill'].rstrip('0').rstrip('.'); ok=any(p in lg[m.start():m.start()+160] for m in re.finditer(r'\b'+re.escape(f['ticker'])+r'\b',lg))
    if not ok: bad.append((f['run_date'],f['account'],f['ticker'],f['entry_fill']))
print(' priced fills',sum(bool(f['entry_fill']) for f in fl),'not found:',bad)
# books
def ordf(d,a): return J(f"{R}/research/2026/{d[5:7]}/{d}/edge-panel/alpaca-orders{'-live' if a=='live' else ''}.json")
def plan(d,a): return J(f"{R}/research/2026/{d[5:7]}/{d}/edge-panel/alpaca-plan{'-live' if a=='live' else ''}.json")
EQ=J(H+'/equity.json'); mism=[]
for k,v in EQ.items():
    d,a=k.split('|'); p=plan(d,a)
    if p and 'alpaca' in (p.get('equity_source') or '') and abs(p['equity_usd']-v)>1: mism.append((k,v,p['equity_usd']))
print(' equity.json entries that differ from the plan file:',mism)
B=defaultdict(list)
for f in fl: B[(f['run_date'],f['account'])].append(f)
out=[]; 
for a in('live','paper'):
    ds=sorted(k.split('|')[0] for k in EQ if k.endswith(a))
    for (d,x),b in sorted(B.items()):
        if x!=a: continue
        nx=[y for y in ds if y>d]; nx=nx[0] if d!='2026-11-25' else '2026-11-27'
        en={e['symbol']:e for e in ordf(d,a)['entries']}; g=s=0; ok=True
        for f in b:
            z=fz.get(f"{d}|{f['ticker']}"); n=float(f['qty'])*(F(f['entry_fill']) or en[f['ticker']]['price_at_plan']); g+=n
            if not z: ok=False; continue
            s+=n*int(f['side'])*z['move']/100
        pnl=EQ[f'{nx}|{a}']-EQ[f'{d}|{a}']; out.append(dict(a=a,d=d,g=g,s=s if ok else None,pnl=pnl,eq=EQ[f'{d}|{a}']))
for a in('live','paper'):
    for lab,lo,hi in(('all since 11-11','2026-11-11','2027'),('Nov','2026-11-11','2026-11-30~'),('DECEMBER','2026-12-01','2027')):
        x=[(o['d'],100*(o['pnl']-o['s'])/o['g'],o['g']) for o in out if o['a']==a and o['s'] is not None and lo<=o['d']<=hi]
        show(f' {a} book minus score, $-weighted, {lab}',x); show(f'    same, equal per book',[(d,v,1) for d,v,_ in x])
v=[(o['pnl']-o['s'])/o['g']*100 for o in out if o['a']=='live' and o['s'] is not None]; se=st.stdev(v)/len(v)**.5; print(f' live, equal per book, 95% t-interval {st.mean(v)-2.145*se:+.2f} to {st.mean(v)+2.145*se:+.2f}, n {len(v)}; per book',[round(q,2) for q in v])
print(' books left out:',[(o['a'],o['d'],round(100*o['pnl']/o['g'],1)) for o in out if o['s'] is None])
# worst leg shares
print('=== 3 GROSS RETURN of traded names, panel_pct>=80, four judges')
tr={(f['run_date'],f['ticker']) for f in fl}
q=[r for r in P if F(r['panel_pct']) is not None and F(r['panel_pct'])>=80 and r['panel_n_members'] in('4','4.0') and F(r['ret_strategy']) is not None and r['run_date']>='2026-10-19']
S=lambda c:[(r['run_date'],F(r['ret_strategy']),1) for r in q if c(r)]
T=lambda r:(r['run_date'],r['ticker']) in tr
show(' all',S(T)); show(' v2 (to 10-28)',S(lambda r:T(r) and r['sample']=='v2'))
for s in('v3_dev','v3_nov','v3_dec'): show(' '+s,S(lambda r:T(r) and r['sample']==s))
show(' v3 without December',S(lambda r:T(r) and r['sample'] in('v3_dev','v3_nov'))); show(' v3 all',S(lambda r:T(r) and r['sample'].startswith('v3')))
show(' HOLDOUT v3_dec, every name >=80 (untradable included)',S(lambda r:r['sample']=='v3_dec'))
show(' HOLDOUT v3_dec longs',S(lambda r:T(r) and r['sample']=='v3_dec' and F(r['panel_side'])>0)); show(' HOLDOUT v3_dec shorts',S(lambda r:T(r) and r['sample']=='v3_dec' and F(r['panel_side'])<0))
# market direction: every name in the panel on those days
for lab,ss in(('v3 to 11-30',('v3_dev','v3_nov')),('v3_dec',('v3_dec',))): show(f' reference: ALL panel names, ret on the panel side, {lab}',[(r['run_date'],F(r['ret_strategy']),1) for r in P if r['sample'] in ss and F(r['ret_strategy']) is not None and F(r['panel_side'])])
bk=[(o['d'],100*o['s']/o['g']) for o in out if o['a']=='paper' and o['s'] is not None]; y=[v for _,v in bk]; m,s=st.mean(y),st.stdev(y); print(f' paper books at score prices: n {len(y)} mean {m:.2f} sd {s:.2f} t {m/s*len(y)**.5:.2f}; books for t=2 at 0.5% cost {(2*s/(m-.5))**2:.0f} (a 50% chance), for 80% power {(2.8*s/(m-.5))**2:.0f}')
for lab,c in(('to 11-30',lambda d:d<'2026-12'),('December',lambda d:d>='2026-12')): z=[v for d,v in bk if c(d)]; print(f'   {lab}: books {len(z)} mean {st.mean(z):+.2f} sd {st.stdev(z):.1f}')
print('=== 4 PAPER vs LIVE open exits')
def ex(a):
    o={}
    for p in glob.glob(R+'/research/2026/1*/*/edge-panel/alpaca-orders'+('-live' if a=='live' else '')+'.json'):
        for v in J(p).get('verifications') or []:
            pr=(v['orders'] or [{}])[-1].get('filled_avg_price')
            if pr: o[(p.split('/')[-3],v['symbol'])]=float(pr)
    return o
Lx,Px=ex('live'),ex('paper'); k=sorted(set(Lx)&set(Px)); sd={(f['run_date'],f['ticker']):int(f['side']) for f in fl}
k=[i for i in k if i in sd]; d=[(i[0],sd[i]*(Px[i]/Lx[i]-1)*100,1) for i in k]; show(' paper minus live, our side',d); print(f'  abs median {st.median(abs(x[1]) for x in d):.2f} >2 points {sum(abs(x[1])>2 for x in d)} max {max(abs(x[1]) for x in d):.1f}')
print('=== 6 OPEN EXIT live vs score open')
z=[(i[0],-sd[i]*(Lx[i]/fz['|'.join(i)]['exit']-1)*100,1,i,led[i]['dollar_vol']) for i in Lx if i in sd and '|'.join(i) in fz]
show(' all live legs (+ worse)',[x[:3] for x in z]); show(' >=1m',[x[:3] for x in z if x[4]>=1e6]); show(' <1m',[x[:3] for x in z if x[4]<1e6]); print('  <1m legs',[(x[3],round(x[1],1),int(x[4])) for x in z if x[4]<1e6],'worst three >=1m',sorted((round(x[1],1),x[3][1]) for x in z if x[4]>=1e6)[-3:]); show(' DECEMBER all',[x[:3] for x in z if x[0]>='2026-12'])
print('  within 0.1%',sum(abs(x[1])<.1 for x in z),'of',len(z),'paper-side check, thin legs on paper:',[(i,round(-sd[i]*(Px[i]/fz['|'.join(i)]['exit']-1)*100,1)) for i in Px if i in sd and '|'.join(i) in fz and led[i]['dollar_vol']<1e6])
print('=== 5 SHORTS that were refused')
why=defaultdict(set)
for p in glob.glob(R+'/research/2026/1*/*/edge-panel/alpaca-plan*.json'):
    for r in J(p).get('rejected') or []: why[(p.split('/')[-3],r['ticker'])].add(r['reason'][:90])
bd={d for d,_ in tr}; sh=[r for r in q if F(r['panel_side'])<0 and r['run_date'] in bd]; no=[r for r in sh if not T(r)]
print(' shorts >=80 on book days',len(sh),'days',len({r['run_date'] for r in sh}),'not placed',len(no)); [print('  ',r['run_date'],r['ticker'],r['ret_strategy'],int(F(r['dollar_vol'])),sorted(why[(r['run_date'],r['ticker'])])) for r in no]
print(' longs >=80 on book days not placed:',[(r['run_date'],r['ticker'],sorted(why[(r['run_date'],r['ticker'])])) for r in q if F(r['panel_side'])>0 and r['run_date'] in bd and not T(r)])
isn=lambda r: any('shortable' in w for w in why[(r['run_date'],r['ticker'])])
E=lambda c:[(r['run_date'],F(r['ret_strategy']),1) for r in no if c(r)]
show(' not lendable',E(isn)); show(' not lendable >=200k',E(lambda r:isn(r) and F(r['dollar_vol'])>=2e5)); show(' any refused >=200k, before December',E(lambda r:isn(r) and F(r['dollar_vol'])>=2e5 and r['run_date']<'2026-12')); show(' DECEMBER refused >=200k',E(lambda r:isn(r) and F(r['dollar_vol'])>=2e5 and r['run_date']>='2026-12')); show(' DECEMBER refused <200k',E(lambda r:isn(r) and F(r['dollar_vol'])<2e5 and r['run_date']>='2026-12'))
show(' refused >=100k',E(lambda r:isn(r) and F(r['dollar_vol'])>=1e5)); show(' refused >=500k',E(lambda r:isn(r) and F(r['dollar_vol'])>=5e5)); show(' refused >=1m',E(lambda r:isn(r) and F(r['dollar_vol'])>=1e6))
show(' traded shorts',S(lambda r:T(r) and F(r['panel_side'])<0)); print('  same split on the shorts that WERE traded, under 1m:'); show('   traded <1m',S(lambda r:T(r) and F(r['panel_side'])<0 and F(r['dollar_vol'])<1e6))
allsh=lambda c:[(r['run_date'],F(r['ret_strategy']),1) for r in q if F(r['panel_side'])<0 and c(F(r['dollar_vol']))]
show(' ALL shorts >=80, >=200k',allsh(lambda v:v>=2e5)); show(' ALL shorts >=80, <200k',allsh(lambda v:v<2e5))
print('=== 7 MISSED'); 
for t in('BOSC','HMR','PXS'): r=[x for x in P if x['ticker']==t]; print(' ',[(x['run_date'],x['session'],x['panel_pct'],x['panel_side'],x['ret_strategy']) for x in r])
x=[r for r in P if r['run_date']=='2026-10-21' and F(r['panel_pct'])and F(r['panel_pct'])>=80]; print('  10-21 >=80',len(x),st.mean(F(r['ret_strategy']) for r in x))
print('=== 8 EQUITY')
for a in('paper','live'):
    e=[(k[:10],v) for k,v in sorted(EQ.items()) if k.endswith(a)]; pk=0; dd=0
    for _,v in e: pk=max(pk,v); dd=min(dd,v/pk-1)
    r=[o['pnl']/o['eq'] for o in out if o['a']==a]; w=sorted(r)[:-3]; dec=[o['pnl']/o['eq'] for o in out if o['a']==a and o['d']>='2026-12']
    pr=lambda v: 100*(math.prod(1+i for i in v)-1)
    print(f'  {a} {e[0]} {e[-1]} total {100*(e[-1][1]/e[0][1]-1):+.1f}% dd {100*dd:.1f}% books {len(r)} up {sum(i>0 for i in r)} t {st.mean(r)/st.stdev(r)*len(r)**.5:.2f} sd {100*st.stdev(r):.1f} no best3 {pr(w):+.1f}% no worst3 {pr(sorted(r)[3:]):+.1f}% December {pr(dec):+.1f}%')
