"""How far do free sources already fill 'the bar the market really holds', and does the whisper gap say anything?
Coverage counts use every v3 / v3b hunt on disk (no outcomes). Outcome tests use discovery days only (<= 2026-11-30).
Run: python3 data_sources_check.py > data_sources_check.txt"""
import csv,glob,json,os,re,random,statistics as st,collections
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../..')
allr={(r['run_date'],r['ticker']):r for r in csv.DictReader(open(H+'/../data/panel_all.csv'))}
dis={(r['run_date'],r['ticker']):r for r in csv.DictReader(open(H+'/../data/panel_discovery.csv'))}
fl=lambda x: float(x) if x not in('',None) else None
def band(k):
    r=allr.get(k); m=fl(r['market_cap_usd']) if r else None
    return 'cap unknown' if not m else '<0.3bn' if m<3e8 else '0.3-2bn' if m<2e9 else '2-10bn' if m<1e10 else '>10bn'
ORD=['<0.3bn','0.3-2bn','2-10bn','>10bn','cap unknown']
def rk(v):
    s=sorted(range(len(v)),key=lambda i:v[i]); o=[0]*len(v); i=0
    while i<len(s):
        j=i
        while j+1<len(s) and v[s[j+1]]==v[s[i]]: j+=1
        for q in range(i,j+1): o[s[q]]=(i+j)/2
        i=j+1
    return o
def within(rows):      # rows (day,x,y): pooled correlation of day-centred ranks scaled to [0,1]
    d=collections.defaultdict(list)
    for a,x,y in rows: d[a].append((x,y))
    A=B=C=0
    for v in d.values():
        n=len(v)
        if n<3: continue
        a,b=rk([p[0] for p in v]),rk([p[1] for p in v]); m=(n-1)/2
        for i,j in zip(a,b): i=(i-m)/n; j=(j-m)/n; A+=i*j; B+=i*i; C+=j*j
    return A/(B*C)**.5 if B*C else None
def boot(rows,f,n=2000,seed=1):
    g=random.Random(seed); d=collections.defaultdict(list)
    for r in rows: d[r[0]].append(r)
    K=list(d); o=[]
    for _ in range(n):
        s=[(f'{i}',)+tuple(r[1:]) for i,k in enumerate(g.choices(K,k=len(K))) for r in d[k]]
        z=f(s)
        if z is not None: o.append(z)
    o.sort(); return o[int(.025*len(o))],o[int(.975*len(o))]
# whisper / consensus EPS pairs read by hand from expectations.whisper_or_buyside_bar, 2026-11-16..11-30
W={'2026-11-16':dict(AS=(.41,.34),DIS=(1.74,1.67),ESLT=(4.08,3.97),JD=(.95,.88),OPRA=(.35,.35),RCAT=(-.23,-.20),TME=(.23,.22)),
'2026-11-17':dict(BLSH=(.07,.06),DLB=(1.26,1.19),GLBE=(.35,.33),TGT=(2.17,2.03)),
'2026-11-18':dict(BABA=(1.56,1.63),JOYY=(1.42,1.345),KLIC=(1.61,1.44),LQDT=(.47,.44),P=(.81,.77),RRGB=(-.60,-.68),SBLK=(1.37,1.33),WSM=(2.23,2.17)),
'2026-11-19':dict(BJ=(1.28,1.24),GAP=(.75,.73),GLOB=(1.52,1.47),KEYS=(3.49,3.36),ROST=(1.91,1.82)),
'2026-11-24':dict(ADSK=(3.16,3.07),AMBA=(.37,.32),DELL=(7.25,6.63),HPQ=(.90,.75),NTNX=(.71,.60),WDAY=(2.83,2.74)),
'2026-11-27':dict(NAT=(.10,.10))}
print('== 1. What the v3b searchers found with free tools, by market cap (all v3b hunts, coverage only)')
C=collections.defaultdict(collections.Counter); days=set(); rows=[]; agree=[]
nf=lambda s:(not str(s or '').strip()) or bool(re.match(r"\s*(not found|none|unknown|no |n/a|unavailable)",str(s),re.I))
for f in sorted(glob.glob(R+'/research/2026/1[12]/*/edge-panel-v3b/hunts/*.json')):
    h=json.load(open(f)); e=h.get('expectations')
    if not e: continue
    d=f.split('/')[-4]; k=(d,h['ticker']); b=band(k); days.add(d); w=str(e.get('whisper_or_buyside_bar') or '')
    num=bool(re.search(r"whisper[^.;]{0,60}?-?\$-?\d|whisper[^.;]{0,40}?\(\$",w,re.I)) and not re.search(r'no whisper|no numeric whisper|whisper not found|not found',w[:140],re.I)
    rx=num
    if d<='2026-11-30' : num = h['ticker'] in W.get(d,{}) or (d,h['ticker']) in {('2026-11-16','ENR'),('2026-11-19','ESE'),('2026-11-19','ESTC')}
    if d<='2026-11-30': agree.append((rx,num))
    g=h.get('next_guide') or {}
    for z in(b,'ALL'):
        c=C[z]; c['n']+=1; c['whisper']+=num; c['next_q']+=not nf(g.get('street_next_quarter')); c['fy']+=not nf(g.get('street_full_year'))
        c['short']+=not nf(e.get('short_interest_trend'))
    rows.append((k,e.get('real_bar_vs_consensus')))
print(len(rows),'hunts',len(days),'days; whisper counts: hand-read to 11-30, text match after. On the hand-read days the match agrees on',sum(a==b for a,b in agree),'of',len(agree),'(false hits',sum(a and not b for a,b in agree),'misses',sum(b and not a for a,b in agree),')')
for b in ORD+['ALL']:
    c=C[b]; n=c['n']
    if n: print(f"{b:12s} n={n:3d} whisper number {c['whisper']/n:.0%}  street next quarter {c['next_q']/n:.0%}  street full year {c['fy']/n:.0%}  short interest {c['short']/n:.0%}")
print('\n== 2. Usable event-implied move in the sealed baseline (panel_all, coverage only)')
c=collections.defaultdict(lambda:[0,0])
for k,r in allr.items():
    for z in(band(k),'ALL'): c[z][0]+=1; c[z][1]+=bool(r['event_implied'])
for b in ORD+['ALL']: print(f'{b:12s} {c[b][1]}/{c[b][0]} = {c[b][1]/c[b][0]:.0%}')
print('\n== 3. Searcher says free consensus numbers conflict (E-P v3 hunts, text match in "bar")')
P=re.compile(r'disput|disagree|conflict|differ across|sources differ|inconsisten',re.I); c=collections.defaultdict(lambda:[0,0]); cf={}
for k in allr:
    if k[0]<'2026-10-29': continue
    f=f"{R}/research/{k[0][:4]}/{k[0][5:7]}/{k[0]}/edge-panel/hunts/{k[1]}.json"
    if not os.path.exists(f): continue
    t=json.dumps(json.load(open(f)).get('bar') or ''); x=bool(P.search(t)); cf[k]=x
    for z in(band(k),'ALL'): c[z][0]+=1; c[z][1]+=x
for b in ORD+['ALL']:
    if c[b][0]: print(f'{b:12s} {c[b][1]}/{c[b][0]} = {c[b][1]/c[b][0]:.0%}')
print('\n== 4. Whisper gap, discovery days only')
g=[((d,t),(w-c)/abs(c)*100) for d,x in W.items() for t,(w,c) in x.items()]
print('pairs',len(g),'days',len(W),'above',sum(v>0 for _,v in g),'equal',sum(v==0 for _,v in g),'below',sum(v<0 for _,v in g),'median gap % of consensus',round(st.median(v for _,v in g),1))
for col in('mv_strategy','mv_close'):
    q=[(k[0],v,fl(dis[k][col])) for k,v in g if k in dis and dis[k][col]]
    print(col,'n',len(q),'days',len({a for a,_,_ in q}),'within-day rho gap vs raw move',round(within(q),3),'95%',[round(x,2) for x in boot(q,within)])
print('\n== 5. Searcher view "real bar above/below consensus", discovery days only, raw move')
m={'above':1,'at':0,'below':-1}
for col in('mv_strategy','mv_close'):
    q=[(k[0],m[v],fl(dis[k][col])) for k,v in rows if v in m and k in dis and dis[k][col]]
    print(col,'n',len(q),'days',len({a for a,_,_ in q}),'rho',round(within(q),3),'95%',[round(x,2) for x in boot(q,within)],
      {n:(sum(x==s for _,x,_ in q),round(st.mean([y for _,x,y in q if x==s] or [0]),2),round(st.median([y for _,x,y in q if x==s] or [0]),2)) for n,s in m.items()})
print('-- below consensus against the rest')
def dd(s):
    a=[r[2] for r in s if r[1]<0]; b=[r[2] for r in s if r[1]>=0]
    return st.mean(a)-st.mean(b) if a and b else None
for col in('mv_strategy','mv_close'):
    q=[(k[0],m[v],fl(dis[k][col])) for k,v in rows if v in m and k in dis and dis[k][col]]
    z=sorted(q,key=lambda r:-abs(r[2]))[3:]
    a=[r[2] for r in z if r[1]<0]
    print(col,'diff',round(dd(q),2),'95%',[round(x,2) for x in boot(q,dd)],'| without the 3 largest moves',round(dd(z),2),[round(x,2) for x in boot(z,dd)])
print('-- is it already in the panel? traded window, raw move, by E-P side (descriptive)')
bs=[(k,m[v]<0,fl(dis[k]['panel_side']),fl(dis[k]['panel_pct_signed']),fl(dis[k]['v3b_pct_signed']),fl(dis[k]['mv_strategy'])) for k,v in rows if v in m and k in dis and dis[k]['mv_strategy']]
for lab,x in(('below',True),('rest',False)):
    z=[r for r in bs if r[1]==x]
    print(lab,'n',len(z),'mean signed panel pct E-P',round(st.mean([r[3] for r in z if r[3] is not None]),1),'v3b',round(st.mean([r[4] for r in z if r[4] is not None]),1),
      {s:(len(y),round(st.mean(y),2),round(st.median(y),2)) for s in(1,-1) for y in [[r[5] for r in z if r[2]==s]] if y})
print('below, per day:',[(d,len(y),round(st.mean(y),1)) for d in sorted({r[0][0] for r in bs}) for y in [[r[5] for r in bs if r[0][0]==d and r[1]]] if y])
print('\n== 6. Panel return (mv signed by side, traded window) when free consensus conflicts, v3 discovery, panel_pct>=60')
def diff(s):
    a=[r[2] for r in s if r[1]]; b=[r[2] for r in s if not r[1]]
    return st.mean(a)-st.mean(b) if a and b else None
for lo in(0,60):
    q=[(k[0],cf[k],fl(dis[k]['ret_strategy'])) for k in cf if k in dis and dis[k]['ret_strategy'] and fl(dis[k]['panel_pct'] or 0)>=lo]
    a=[y for _,x,y in q if x]; b=[y for _,x,y in q if not x]
    print('panel_pct >=',lo,'conflict n',len(a),'mean',round(st.mean(a),2),'median',round(st.median(a),2),'| clean n',len(b),'mean',round(st.mean(b),2),'median',round(st.median(b),2),'| days',len({d for d,_,_ in q}),'diff',round(diff(q),2),'95%',[round(x,2) for x in boot(q,diff)])
print('\nOutcome comparisons tried in total: 8 (gap x2 exits, bar rank x2 exits, bar below against rest x2 exits, conflict x2 cuts)')
