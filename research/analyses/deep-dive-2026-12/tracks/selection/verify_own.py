"""Independent check of claims S1-S8 (sceptic's own code, nothing imported from the track).
python3 verify_own.py v3    -> discovery replication + robustness;  python3 verify_own.py v3_dec -> frozen December test."""
import sys, json, glob, os
import numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../../..')
WHICH=sys.argv[1]; NB=20000; rng=np.random.default_rng(7)
d=pd.read_csv(H+('/../../data/panel_all.csv' if WHICH=='v3_dec' else '/../../data/panel_discovery.csv'))
ref=set()
for f in glob.glob(R+'/research/2026/1[012]/*/edge-panel/alpaca-plan.json'):
    day=f.split('/')[-3]
    for r in json.load(open(f)).get('rejected') or []:
        if 'not shortable' in (r.get('reason') or ''): ref.add((day,r['ticker']))
key=[(a,b) in ref for a,b in zip(d.run_date,d.ticker)]
d['ref_plan']=key
d['ref']=d.ref_plan|((d.panel_side==-1)&(d.shortable.astype(str)=='False'))
d['y']=d.panel_side*d.mv_strategy                      # recompute the signed return
assert (d.y-d.ret_strategy).abs().max()<1e-6
d=d[~d.duplicate_event.astype(bool)&~d.pending.astype(bool)&(d.panel_n_members==4)]

def pct(x): return '[%+.2f, %+.2f]'%tuple(np.nanpercentile(x,[2.5,97.5]))
def diff(e,a,b,col='y',show=True,lab=''):
    """pooled mean(a)-mean(b), day bootstrap; also day-cluster-robust t"""
    days,inv=np.unique(e.run_date,return_inverse=True); D=len(days); y=e[col].values
    def agg(m): m=np.asarray(m,float); return np.bincount(inv,m*y,D),np.bincount(inv,m,D)
    sa,na=agg(a); sb,nb=agg(b); I=rng.integers(0,D,(NB,D))
    ma,mb=sa.sum()/na.sum(),sb.sum()/nb.sum()
    with np.errstate(all='ignore'): q=sa[I].sum(1)/na[I].sum(1)-sb[I].sum(1)/nb[I].sum(1)
    u=(sa-na*ma)/na.sum()-(sb-nb*mb)/nb.sum(); se=np.sqrt((u**2).sum()*D/(D-1))
    ya,yb=y[np.asarray(a)],y[np.asarray(b)]
    trim=lambda v: v[np.argsort(np.abs(v))][:-3].mean() if len(v)>6 else np.nan
    print(f'  {lab:46s} n {int(na.sum()):3d}/{int(nb.sum()):3d} days {D:2d} ({(na>0).sum()} with A)  {ma:+.2f} vs {mb:+.2f} gap {ma-mb:+.2f} {pct(q)} t {(ma-mb)/se:+.2f} | median A {np.median(ya):+.2f} B {np.median(yb):+.2f} | A,B without 3 largest {trim(ya):+.2f} {trim(yb):+.2f} | hit A {np.mean(ya>0):.0%} B {np.mean(yb>0):.0%}')
    return ma-mb
def water(w,cap,gross):
    w=np.asarray(w,float); a=np.zeros(len(w)); free=w>0; left=gross
    cap=np.broadcast_to(cap,w.shape).astype(float)
    while free.any() and left>1e-12:
        s=left*w/w[free].sum(); over=free&(s>=cap-1e-12)
        if not over.any(): a[free]=s[free]; break
        a[over]=cap[over]; left-=cap[over].sum(); free&=~over
    return a
def rule(p,name):
    w=np.zeros(len(p)); s=p>=80; m=(p>=70)&(p<80)
    if name=='live':
        w=water(np.where(s,p-60,0),.5,1.)
        if s.sum()<=1 and m.any(): w=w+water(m.astype(float),.25 if s.sum() else .33,1-w.sum())
    elif name=='live_half': w=.5*rule(p,'live')
    elif name=='lin80': w=water(np.where(s,p-60,0),.5,1.)
    elif name=='eq80': w=water(s.astype(float),.5,1.)
    elif name.startswith('eq70'): w=water((p>=70).astype(float),float(name[5:])/100,1.)
    return w
def book(e,name,col='y'):
    r=[];x=[]
    for _,g in e.groupby('run_date'):
        w=rule(g.panel_pct.values,name); r.append((w*g[col].values).sum()); x.append(w.sum())
    return np.array(r),np.array(x)
def tests(e,lab,full=True):
    # days with no borrowable name do not exist in e; a day whose names are all below the line is a zero day
    print(f'\n## {lab}: {len(e)} names, {e.run_date.nunique()} days')
    p=e.panel_pct.values; s=e.panel_side.values
    diff(e,p>=70,p<70,lab='S1 >=70 minus <70')
    if full:
        diff(e,p>=70,p<70,col='yc',lab='S1 close-to-close')
        z=e.copy(); z['y']=z.y-z.groupby('run_date').y.transform('mean'); diff(z,p>=70,p<70,lab='S1 within-day demeaned')
        z=e.copy(); z['y']=z.y.clip(-15,15); diff(z,p>=70,p<70,lab='S1 returns clipped at 15')
        for q in (60,65,75): diff(e,p>=q,p<q,lab=f'S1 line at {q}')
    diff(e,p>=80,(p>=70)&(p<80),lab='S2 >=80 minus 70-79')
    if full: diff(e,p>=80,(p>=60)&(p<70),lab='   >=80 minus 60-69'); diff(e,(p>=70)&(p<80),p<70,lab='   70-79 minus <70')
    diff(e,(p>=70)&(s==1),(p>=70)&(s==-1),lab='S5 long minus short at >=70')
    B={k:book(e,k) for k in ('live','live_half','lin80','eq80','eq70_20','eq70_10')}; D=len(B['live'][0]); I=rng.integers(0,D,(NB,D))
    L,Q=B['live'][0],B['eq70_20'][0]
    sr=lambda v:v[I].mean(1)/v[I].std(1)
    print(f'  S3 sd ratio {Q.std()/L.std():.2f} {pct(Q[I].std(1)/L[I].std(1))}; mean/sd live {L.mean()/L.std():+.3f} cap20 {Q.mean()/Q.std():+.3f}, diff {pct(sr(Q)-sr(L))}')
    x=B['lin80'][0]-B['eq80'][0]; print(f'  S4 linear minus equal at >=80: {x.mean():+.2f} a day {pct(x[I].mean(1))}, days that differ {np.sum(np.abs(x)>1e-9)}')
    for k,(r,ex) in B.items():
        o=''
        for c in (.2,.5,1.):
            n=np.cumprod(1+(r-c*ex)/100); n0=np.r_[1,n]; o+=f' | cost {c}: x{n[-1]:.2f} fall {(n0/np.maximum.accumulate(n0)-1).min():.0%}'
        print(f'  book {k:10s} mean {r.mean():+.2f} {pct(r[I].mean(1))} sd {r.std():.1f} worst {r.min():+.1f} median {np.median(r):+.2f} exposure {ex.mean():.0%} per dollar {r.sum()/ex.sum():+.2f}{o}')
d['yc']=d.panel_side*d.mv_close
if WHICH=='v3_dec':
    e=d[d['sample']=='v3_dec']; tests(e[~e.ref],'December, borrowable (the frozen test)'); tests(e,'December, all names (sensitivity)',False); tests(e[~e.ref_plan],'December, only day-of refusals removed (sensitivity)',False)
    print(e[e.panel_pct>=70][['run_date','ticker','session','panel_side','panel_pct','y','yc','ref','ref_plan']].sort_values('run_date').to_string(index=False))
    o=e[e.panel_side==-1]
    v=d[d['sample']!='v2']; tests(v[~v.ref],'v3 discovery + December pooled, borrowable (not a clean test)')
else:
    for s in (['v2'],['v3_dev','v3_nov'],['v3_dev'],['v3_nov']):
        e=d[d['sample'].isin(s)]; tests(e[~e.ref],'+'.join(s)+' borrowable',s!=['v2']); 
    e=d[d['sample']!='v2']; tests(e,'v3 all names',True)
    # borrow screen is one-sided: 70-79 shorts were hardly ever checked. Longs only is free of it.
    b=e[(e.panel_side==1)]; print('\nlongs only (no borrow question)'); diff(b,b.panel_pct>=70,b.panel_pct<70,lab='S1 longs'); diff(b,b.panel_pct>=80,b.panel_pct.between(70,79.999),lab='S2 longs')
    # leave one day out
    b=e[~e.ref]; o=[]
    for day in b.run_date.unique():
        z=b[b.run_date!=day]; o.append((z[z.panel_pct>=70].y.mean()-z[z.panel_pct<70].y.mean(),day))
    print('S1 leave one day out: lowest',min(o),'highest',max(o))
    # within-day label shuffle, one threshold and the best of 8
    T=(50,60,65,70,75,80,85,90)
    for lab,z in (('borrowable',b),('all',e)):
        G=[(g.panel_pct.values,g.y.values) for _,g in z.groupby('run_date')]
        def st(shuf):
            A=np.zeros((len(T),len(G)))
            for j,(p,y) in enumerate(G):
                q=rng.permutation(p) if shuf else p; c=y-y.mean()
                for i,t in enumerate(T): A[i,j]=c[q>=t].sum()
            return A.sum(1)/np.sqrt((A**2).sum(1)+1e-12)
        ob=st(0); N=np.array([st(1) for _ in range(3000)]); print(lab,'within-day shuffle p per line',dict(zip(T,(N>=ob).mean(0).round(3))),'best of 8',(N.max(1)>=ob.max()).mean().round(3))
    # shorts refused
    q=e[e.ref&(e.panel_pct>=70)]; print('refused >=70',len(q),'mean',q.y.mean().round(2),'without AMBR',q[q.ticker!='AMBR'].y.mean().round(2),'median',q.y.median(),'| refused at >=80',(q.panel_pct>=80).sum(),'of',((e.panel_pct>=80)&(e.panel_side==-1)).sum(),'shorts; by plan only',(q.ref_plan&(q.panel_pct>=80)).sum())
    g=e[(e.run_date=='2026-11-30')&(~e.ref|(e.ticker=='AMBR'))]; w=rule(g.panel_pct.values,'live'); print('30 Nov live weights with AMBR lendable',[(t,round(a,2),r) for t,a,r in zip(g.ticker,w,g.y) if a>0],'day',(w*g.y.values).sum().round(1))
    print('signed return < -30: all',(d.y<-30).sum(),'of',len(d),'; borrowable v3 >=70',((b.panel_pct>=70)&(b.y<-30)).sum(),'worst',b[b.panel_pct>=70].y.min())
