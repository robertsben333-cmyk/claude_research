"""Free pre-event signals named by the literature, tested on the DISCOVERY days only (holdout untouched).
Signs fixed from the papers before running. Statistic: mean within-day Spearman weighted by names-1, signed so
positive = the paper's direction; 95% interval and p from 5,000 day-bootstrap draws / day sign flips.
Winsorising is by ranks. Usage: python3 pre_event_signals_quick.py"""
import csv,json,os,random,statistics as st
from datetime import date
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../..')
D=[r for r in csv.DictReader(open(H+'/../data/panel_discovery.csv')) if r['duplicate_event']!='True' and r['pending']!='True']
f=lambda x: float(x) if x not in('',None,'nan') else None
rk=lambda v:[ (sum(b<a for b in v)+sum(b<=a for b in v)+1)/2 for a in v]
def rho(x,y):
    a,b=rk(x),rk(y); ma,mb=st.mean(a),st.mean(b)
    sa=sum((i-ma)**2 for i in a); sb=sum((i-mb)**2 for i in b)
    return sum((i-ma)*(j-mb) for i,j in zip(a,b))/(sa*sb)**.5 if sa and sb else None
iso=date.fromisoformat
for r in D:
    p=f"{R}/research/{r['run_date'][:4]}/{r['run_date'][5:7]}/{r['run_date']}/edge-panel/baselines/{r['ticker']}.json"
    b=json.load(open(p)) if os.path.exists(p) else {}
    h=b.get('history') or {}; exact='8-K' in str(h.get('basis')); ev=iso(r['event_date'])
    past=[(iso(m['event_date']),m.get('move_pct')) for m in h.get('moves') or []] if exact else []
    # same fiscal quarter last year: a print 330-400 days ago. Positive = later than 364 days on.
    ya=[(d,m) for d,m in past if 330<=(ev-d).days<=400]
    r['late_vs_last_year']=(min(ya,key=lambda q:abs((ev-q[0]).days-364))[0]-ev).days*-1-364 if ya else None
    r['same_q_last_year_move']=min(ya,key=lambda q:abs((ev-q[0]).days-364))[1] if ya else None
for r in D:
    # mean reaction of same-industry names whose window closed before this run day (last 21 days)
    pe=[f(q['mv_close']) for q in D if q['industry'] and q['industry']==r['industry'] and q['ticker']!=r['ticker'] and q['event_date']<r['run_date'] and (iso(r['run_date'])-iso(q['event_date'])).days<=21 and f(q['mv_close']) is not None]
    r['peer_move']=st.mean(pe) if pe else None
    r['iv_or_vol']=f(r['realised_vol_20d'])
    r['big_late']=None if r['late_vs_last_year'] is None else (1 if r['late_vs_last_year']>=6 else -1 if r['late_vs_last_year']<=-6 else 0)
S=[('late_vs_last_year',-1,'later than last year -> worse'),('skew',-1,'put skew -> worse'),('run_up_5d',-1,'5-day reversal'),('run_up_20d',-1,'20-day reversal'),
('from_52w_high',1,'near high -> better (anomaly long leg)'),('iv_or_vol',-1,'high vol -> worse (anomaly short leg)'),('pcr_oi',-1,'put/call open interest -> worse'),
('same_q_last_year_move',1,'same quarter last year repeats'),('last_reaction',1,'last reaction repeats'),('peer_move',-1,'over-read of peers corrects')]
def test(rows,s,sg,y,mn=4):
    days={}
    for r in rows:
        a=r[s] if not isinstance(r[s],str) else f(r[s]); b=f(r[y])
        if a is not None and b is not None: days.setdefault(r['run_date'],[]).append((a,b))
    q=[(rho(*zip(*v)),len(v)-1) for v in days.values() if len(v)>=mn]; q=[(sg*a,w) for a,w in q if a is not None]
    if len(q)<5: return None
    m=lambda z: sum(a*w for a,w in z)/sum(w for _,w in z); rng=random.Random(7); o=m(q)
    bs=sorted(m(rng.choices(q,k=len(q))) for _ in range(5000)); fl=sum(abs(m([(a*rng.choice((1,-1)),w) for a,w in q]))>=abs(o)-1e-12 for _ in range(5000))/5000
    return dict(n=sum(w+1 for _,w in q),days=len(q),rho=round(o,3),lo=round(bs[125],3),hi=round(bs[4875],3),p=round(fl,3))
if __name__=='__main__':
    v3=[r for r in D if r['sample']!='v2']; v2=[r for r in D if r['sample']=='v2']; out={}
    for y in('mv_strategy','mv_close'):
        print('\n##',y)
        for s,sg,t in S:
            out[f'{y}/{s}']=x=dict(v3=test(v3,s,sg,y),v2=test(v2,s,sg,y),all=test(D,s,sg,y)); print(f'{t:42}',*(f"{k}: {v}" for k,v in x.items()),sep='\n    ')
    print('\n## premium: equal-weight long every name, day means')
    for nm,g in(('v3',v3),('v2',v2)):
        for y in('mv_strategy','mv_close'):
            dd={}
            for r in g:
                if f(r[y]) is not None: dd.setdefault(r['run_date'],[]).append(f(r[y]))
            a=[x for v in dd.values() for x in v]; rng=random.Random(7); L=list(dd.values())
            bs=sorted(st.mean([x for v in rng.choices(L,k=len(L)) for x in v]) for _ in range(5000))
            s=sorted(a,key=abs)[:-3]; print(nm,y,'n',len(a),'days',len(L),'mean',round(st.mean(a),2),'median',round(st.median(a),2),'ci',round(bs[125],2),round(bs[4875],2),'drop3',round(st.mean(s),2))
            out[f'premium/{nm}/{y}']=[len(a),len(L),round(st.mean(a),3),round(bs[125],3),round(bs[4875],3)]
    print('\n## date moved >=6 calendar days vs last year (v3 | v2)')
    for nm,g in(('v3',v3),('v2',v2)):
        for k in(1,0,-1):
            a=[f(r['mv_strategy']) for r in g if r['big_late']==k and f(r['mv_strategy']) is not None]
            if a: print(nm,{1:'later',0:'on time',-1:'earlier'}[k],len(a),'days',len({r['run_date'] for r in g if r['big_late']==k}),'mean',round(st.mean(a),2),'median',round(st.median(a),2))
    json.dump(out,open(H+'/pre_event_signals_quick.json','w'),indent=1)
