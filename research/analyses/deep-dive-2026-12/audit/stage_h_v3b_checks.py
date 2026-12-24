"""Checks behind audit/stage-h-and-v3b.md. Offline, read-only on the repo (temp tree for the revise test).
python3 research/analyses/deep-dive-2026-12/audit/stage_h_v3b_checks.py"""
import collections, csv, datetime as dt, glob, json, math, os, random, statistics as st, sys, tempfile, shutil
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT=Path(__file__).resolve().parents[4]; os.chdir(ROOT)
sys.path[:0]=[str(ROOT/'researcher_holistic/scripts'),str(ROOT/'researcher_us/scripts')]
import holistic as H, ensemble as EN
R=json.load(open(H.P['outcomes']))['rows']
evo={(r['run_date'],r['ticker']):r for r in R.values() if r['arm']=='evolving'}
ctl={(r['run_date'],r['ticker']):r for r in R.values() if r['arm']=='control'}
keys=sorted(k for k in evo if k in ctl)
D=[(k,evo[k]['playbook_version'],H.brier(evo[k])-H.brier(ctl[k]),evo[k]) for k in keys]
def clus(xs):   # [(day,value)] -> name t, day-clustered t (CR1)
    n=len(xs); m=sum(v for _,v in xs)/n; g=collections.defaultdict(float)
    for d,v in xs: g[d]+=v-m
    G=len(g); se=math.sqrt(sum(v*v for v in g.values())*G/(G-1))/n if G>1 else float('nan')
    nt=H.mean_t([v for _,v in xs]).get('t')
    return f'n {n} days {G} mean {m:+.4f} name-t {nt} day-t {m/se:+.2f}' if G>1 else f'n {n} days 1 mean {m:+.4f} name-t {nt}'
def boot(xs,B=4000,seed=1):
    g=collections.defaultdict(list)
    for d,v in xs: g[d].append(v)
    ds=list(g); r=random.Random(seed); o=[]
    for _ in range(B):
        s=[v for _ in ds for v in g[r.choice(ds)]]; o.append(sum(s)/len(s))
    o.sort(); return f'day-boot95 [{o[int(.025*B)]:+.4f},{o[int(.975*B)]:+.4f}]'
print('== 1 paired Brier difference by text')
sets={'lineage (published)':lambda k,v:True,'hp.v1 = control text':lambda k,v:v=='hp.v1','lineage without hp.v1':lambda k,v:v!='hp.v1',
 'hp.v3':lambda k,v:v=='hp.v3','hp.v5':lambda k,v:v=='hp.v5','hp.v3+hp.v5 (one text)':lambda k,v:v in('hp.v3','hp.v5'),'hp.v4':lambda k,v:v=='hp.v4',
 'random_share design (published)':lambda k,v:(evo[k].get('control_design') or H.LEGACY_CONTROL_DESIGN)!='all_names',
 'random_share, only different text':lambda k,v:(evo[k].get('control_design') or H.LEGACY_CONTROL_DESIGN)!='all_names' and v!='hp.v1'}
for n,f in sets.items():
    x=[(k[0],d) for k,v,d,_ in D if f(k,v)]; print(f'  {n:34s}',clus(x),boot(x))
for v in ('hp.v2','hp.v3','hp.v4','hp.v5'):
    x=[(k[0],d) for k,w,d,_ in D if w==v]; 
print('  bodies equal hp.v3/hp.v5:',EN.body_sha(H.P['versions']/'hp.v3.md')==EN.body_sha(H.P['versions']/'hp.v5.md'),' hp.v1/control:',EN.body_sha(H.P['versions']/'hp.v1.md')==EN.body_sha(H.P['control']))
print('== 2 binomial/t on single-arm leans, clustered')
def lean(rows,k): return [(r['run_date'],(1 if r['p_up']>50 else -1)*r['move_pct']) for r in rows if abs(r['p_up']-50)>=k and r['move_pct']]
for n,rows in (('hp.v5',[r for r in evo.values() if r['playbook_version']=='hp.v5']),('hp.v3+v5',[r for r in evo.values() if r['playbook_version'] in('hp.v3','hp.v5')]),('control',list(ctl.values()))):
    x=lean(rows,5); h=[(d,float(v>0)-.5) for d,v in x]; print('  ',n,'>=5 return',clus(x),'| hit-50%',clus(h))
    dd=[(r['run_date'],float((r['p_up']>50)==(r['move_pct']>0))-.5) for r in rows if r['p_up']!=50]; print('  ',n,'direction',clus(dd))
print('== 3 drift alarm: composition and false-alarm rate')
g=H.cfg()['gates']; days=sorted({k[0] for k in keys})
def looks(vals,cur_only=False):
    out=[]
    for i,d in enumerate(days):
        w=[v for (k,ver,_,_),v in zip(D,vals) if k[0]<=d]; w=w[-g['drift_window_pairs']:]
        m=H.mean_t(w); out.append((d,m.get('n',0),m.get('t'),m.get('mean')))
    return out
real=looks([x[2] for x in D])
print('   real daily t:',[(d[5:],n,t) for d,n,t,_ in real])
for d in ('2026-12-04','2026-12-07','2026-12-08','2026-12-09'):
    w=[x for x in D if x[0][0]<=d][-60:]; print('   window at',d,collections.Counter(x[1] for x in w))
rnd=random.Random(3); B=1500; hit=t1=0
for _ in range(B):
    s={d:rnd.choice((-1,1)) for d in days}; v=[x[2]*s[x[0][0]] for x in D]
    hit+=any(n>=g['drift_min_pairs'] and t is not None and m>0 and t>=g['drift_t'] for _,n,t,m in looks(v))
    # hp.v4's revert test: 37 pairs over 4 days, mean>+0.01 and name t>1
    w=[a*1 for (x,a) in zip(D,v) if x[1]=='hp.v4' and x[0][0]<='2026-12-02']; m=H.mean_t(w); t1+=bool(m['mean']>.01 and m['t']>1)
print(f'   day-sign-flip null, {B} draws: drift alarm fires at least once in {len(days)} looks {hit/B:.3f}; ')
w=[(x[0][0],x[2]) for x in D if x[1]=='hp.v4' and x[0][0]<='2026-12-02']; print('   hp.v4 at the revert:',clus(w),' day sums',{d:round(sum(v for a,v in w if a==d),3) for d in sorted({a for a,_ in w})},f'null P(trigger) {t1/B:.3f} (16 sign patterns)')
w=[(x[0][0],x[2]) for x in D if x[1]=='hp.v4']; print('   hp.v4 all resolved:',clus(w))
print('== 4 zero moves counted as down')
for k,r in evo.items():
    if r['move_pct']==0: print('  ',k,'evolving',r['p_up'],'control',(ctl.get(k) or {}).get('p_up'))
x=[(k[0],d) for k,v,d,r in D if r['move_pct']!=0]; print('   lineage without zero moves',clus(x))
x=[(k[0],d) for k,v,d,r in D if r['move_pct']!=0 and v=='hp.v1']; print('   hp.v1 without zero moves',clus(x))
print('== 5 half days: late_at in UTC against the actual entry (13:00 ET = 18:00 UTC)')
for d in ('2026-11-27','2026-12-24'): print('  ',d,'research deadline',H.et_deadline_utc(d,H.cfg()['research_deadline_et']),'late_at',H.et_deadline_utc(d,'16:00'))
print('== 6 names with an ok view that never resolve')
led=json.load(open('dashboard/data/ledger.json')); N={(n['run_date'],n['ticker']):n for n in led['names_panel']}
for f in sorted(glob.glob('research/*/*/*/edge-holistic/recommendations.json')):
    d=json.load(open(f))
    for x in d['names']:
        if x['status']=='ok' and x['arm']=='evolving' and (d['run_date'],x['ticker']) not in evo:
            n=N.get((d['run_date'],x['ticker'])) or {}
            c=next((y for y in d['names'] if y['ticker']==x['ticker'] and y['arm']=='control'),{})
            print('  ',d['run_date'],x['ticker'],x['session'],'p_up evo/ctl',x['p_up'],c.get('p_up'),'ledger strategy move',n.get('mv_strategy'),'close move',n.get('mv_close'),'midday',n.get('mv_midday'))
print('== 7 revise gate accepts one name cited three times (temp tree)')
import io, contextlib
saved=dict(H.P); tmp=Path(tempfile.mkdtemp())
try:
    shutil.copytree(saved['h']/'playbook',tmp/'researcher_holistic/playbook'); (tmp/'researcher_holistic/analysis').mkdir(parents=True)
    shutil.copy(saved['outcomes'],tmp/'researcher_holistic/analysis/outcomes.json'); H.configure(tmp)
    p=tmp/'p.json'; k=next(f'{r["run_date"]}/{r["ticker"]}' for r in R.values() if r['playbook_version']=='hp.v1')
    p.write_text(json.dumps({'decision':'revise','diagnosis':'x','ops':[{'op':'edit','id':'P7','text':'Test text.','rationale':'r','predicted_effect':'e','revert_if':'x','evidence_names':[k]*3}]}))
    with contextlib.redirect_stdout(io.StringIO()): e=H.cmd_revise(p)
    print('  ',k,'x3 (an hp.v1 name, current is hp.v5):',e['status'],e.get('to_version'),e['reasons'])
finally: H.P.clear(); H.P.update(saved); shutil.rmtree(tmp)
print('== 8 v3b_compare: run days against days that can enter the primary')
import v3b_compare as V, edge_resolve as ER
cnt={}
for d,ep,v3 in V.day_runs(): cnt[d]=len(set(V.rows_of(ep))&set(V.rows_of(v3)))
print('  ',len(cnt),'day directories; common names:',cnt); print('   counted by len(by_day):',sum(v>0 for v in cnt.values()),' usable by pooled() (>=3 names):',sum(v>=3 for v in cnt.values()))
print('== 9 v3b_compare caches a partial bar')
ER.bars=lambda t,days=120:[{'date':'2026-12-21','close':10.0},{'date':'2026-12-22','close':10.0},{'date':'2026-12-23','close':10.5}]  # last bar = live price at 11:00 ET
run=[v for d,_,v in V.day_runs() if d=='2026-12-22'][0]; t=sorted(V.rows_of(run))
for x in t:
    c={}; m,b=V.move_for(c,run,x,False)
    ER2=ER.bars; ER.bars=lambda t,days=120:[{'date':'2026-12-22','close':10.0},{'date':'2026-12-23','close':9.0}]
    m2,_=V.move_for(c,run,x,False); ER.bars=ER2
    print('  ',x,b.get('event_date'),b.get('session'),'in-session',m,'after the real close (cache kept)',m2,c)
print('== 10 v3b book on its own scale against stage E-P scale, 16-30 November and all')
tot=collections.Counter()
for d,ep,v3 in V.day_runs():
    A,E=V.rows_of(v3),V.rows_of(ep); B={r['ticker']:r for r in (V.load(v3/'edge-scores-panel-epscale.json') or {}).get('ranking') or []}
    for t in set(A)&set(E):
        for w in ('all',)+(('nov',) if d<'2026-12' else ()):
            for n,s in (('own',A),('epscale',B),('E-P',E)):
                if t in s: tot[w,n,'n']+=1; tot[w,n,'80']+=s[t]['panel_pct']>=80; tot[w,n,'60']+=s[t]['panel_pct']>=60
for w in ('nov','all'): print('  ',w,{n:(tot[w,n,'n'],tot[w,n,'60'],tot[w,n,'80']) for n in ('own','epscale','E-P')},'(names, >=60, >=80)')
jf=collections.Counter(len(o) for _,_,v in V.day_runs() for o in V.judge_files(v).values()); print('   judge objects per name',dict(jf))
print('== 11 v3b decision rule under the null (stage labels swapped at random per name, November + December names, ledger close move)')
pan={(r['run_date'],r['ticker']):r for r in csv.DictReader(open('research/analyses/deep-dive-2026-12/data/panel_all.csv'))}
by=collections.defaultdict(list)
for (d,t),r in pan.items():
    try: by[d].append((float(r['panel_pct_signed']),float(r['v3b_pct_signed']),float(r['mv_close'])/float(r['expected_move'])))
    except (ValueError,ZeroDivisionError): pass
by={d:v for d,v in by.items() if len(v)>=3}; print('   days',len(by),'names',sum(map(len,by.values())))
# per-day sufficient statistics so the bootstrap is fast
def stats(v,a,b):
    x,y=ER.centred_ranks([i[a] for i in v]),ER.centred_ranks([i[b] for i in v]); return sum(p*q for p,q in zip(x,y)),sum(p*p for p in x),sum(q*q for q in y)
rnd=random.Random(5); out=[]
def p_gt0(days,B=300):
    s=[(stats(v,0,2),stats(v,1,2)) for v in days]; k=0
    for _ in range(B):
        q=[rnd.choice(s) for _ in s]; r=[sum(z[i][0] for z in q)/math.sqrt(sum(z[i][1] for z in q)*sum(z[i][2] for z in q)) for i in (0,1)]; k+=r[1]>r[0]
    return k/B
ds=sorted(by)
def ever(ps): return any(p>=.9 for p in ps)
one=two=rep=0; T=300
for _ in range(T):
    n=[[(b,a,m) if rnd.random()<.5 else (a,b,m) for a,b,m in by[d]] for d in ds]
    p=[p_gt0(n[:k]) for k in range(8,len(n)+1)]; one+=p[-1]>=.9; two+=p[-1]<=.1; rep+=ever(p)
print(f'   {T} null data sets: single final look says better {one/T:.2f}, says worse {two/T:.2f}; reading after every day from the 8th on says better at least once {rep/T:.2f}')
