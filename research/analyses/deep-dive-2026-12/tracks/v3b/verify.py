"""Independent check of the v3b track. Own loader and own statistics; imports nothing from the analyst or v3b_compare.
Usage: python3 verify.py  (writes verify.json, prints everything). About a minute."""
import json, glob, os
import numpy as np, pandas as pd
from scipy.stats import rankdata, spearmanr, binom, wilcoxon
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(H+'/../../../../..'); rng=np.random.default_rng(2024)
P=pd.read_csv(H+'/../../data/panel_all.csv'); PX=P.set_index(['run_date','ticker'])
FZ=json.load(open(ROOT+'/dashboard/data/scorebord-frozen.json')); MEM=['opus5','opus55','sonnet55','fable51']
J=lambda p: json.load(open(p)) if os.path.exists(p) else None
OUT={}
def say(k,v): OUT[k]=v; print(k,'=>',v)
rows=[];items=[];ndays=0;badidx=0;miss=[];vers={}
for v in sorted(glob.glob(ROOT+'/research/2026/1[12]/*/edge-panel-v3b')):
    day=v.split('/')[-2]; e=v[:-4]
    a,b=J(e+'/edge-scores-panel.json'),J(v+'/edge-scores-panel.json')
    if not a or not b: miss.append((day,bool(a),bool(b))); continue
    ndays+=1
    for s,r in(('ep',e),('v3b',v)):
        pv=J(r+'/provenance.json') or {}; k=(s,str(pv.get('prompt_version') or pv.get('version'))); vers[str(k)]=vers.get(str(k),0)+1
    A={r['ticker']:r for r in a['ranking']};B={r['ticker']:r for r in b['ranking']}
    packs={}
    for f in glob.glob(v+'/panel/packs*.json'):
        for p in J(f): packs[p['id'].split('/')[-1]]=p
    jf={}
    for m in MEM:
        for f in glob.glob(f'{v}/panel/{m}*.json'):
            for o in J(f): jf.setdefault(o['id'].split('/')[-1],{})[m]=o
    for t in sorted(set(A)&set(B)):
        if (day,t) not in PX.index or pd.isna(PX.loc[(day,t)].mv_close): miss.append((day,t)); continue
        q=PX.loc[(day,t)]; bl=J(f'{v}/baselines/{t}.json') or {}; em=bl.get('expected_move_pct')
        r=dict(day=day,t=t,ses=q.session,mv=q.mv_close,em=em,sc=q.mv_close/em if em else np.nan,st=(FZ.get(f'{day}|{t}') or {}).get('move',np.nan),
               stl=q.mv_strategy,ru=q.run_up_20d,ru5=q.run_up_5d,dv=q.dollar_vol,as_of=bl.get('as_of_utc'))
        for s,X in(('ep',A),('v3b',B)):
            x=X[t];pu=[m['p_up'] for m in x['members'].values() if m.get('p_up') is not None]
            r.update({s:x['panel_pct_signed'],s+'_a':x['panel_pct'],s+'_s':x['side'],s+'_n':x['n_members'],s+'_p':np.mean(pu),s+'_psd':np.std(pu)})
        ev=(packs.get(t) or {}).get('evidence') or []; w={}
        pt=[]
        for o in jf.get(t,{}).values():
            g=o.get('parts') or {}
            try: c=g['p_clears_real_bar']/100; pt.append(c*g['move_if_clears_pct']+(1-c)*g['move_if_misses_pct'])
            except Exception: pass
            for f in o.get('findings') or []:
                i=int(f['i'])
                if not 0<=i<len(ev): badidx+=1; continue
                if ev[i].get('i',i)!=i: badidx+=1
                w.setdefault(ev[i].get('evidence_type') or 'untagged',[]).append(f['expected_impact_pct']/len(jf[t]))
        r['parts']=np.mean(pt) if pt else np.nan
        for k,z in w.items(): r['T_'+k]=sum(z)
        r['absw']={k:sum(map(abs,z)) for k,z in w.items()}
        rows.append(r)
d=pd.DataFrame(rows); T=[c for c in d if c.startswith('T_')]; d[T]=d[T].fillna(0); d['sum']=d[T].sum(axis=1); days=sorted(d.day.unique())
say('days both ran / resolved / names / scaled',[ndays,len(days),len(d),int(d.sc.notna().sum())]); say('missing',miss); say('bad evidence index',badidx); say('versions',vers)
say('largest |scaled| moves',d.assign(a=d.sc.abs()).nlargest(6,'a')[['day','t','mv','em','sc']].values.tolist())
# ---- within-day rho
c=lambda x: rankdata(x)-(len(x)+1)/2
def S(k,y,D=d):
    o=[]
    for q in days:
        g=D.loc[D.day==q,[k,y]].dropna().astype(float)
        if len(g)<3: o.append((0,0,0)); continue
        a,b=c(g[k].values),c(g[y].values); o.append((a@b,a@a,b@b))
    return np.array(o,float)
R=lambda s: s[...,0]/np.sqrt(s[...,1]*s[...,2])
W=rng.multinomial(len(days),np.ones(len(days))/len(days),5000)
q=lambda x:[round(float(v),3) for v in(np.nanquantile(x,.05),np.nanquantile(x,.95),np.nanmean(np.asarray(x)>0))]
def perm(k,y,D=d,n=2000):
    """name-level null: shuffle outcome within day"""
    G=[(c(g[k].values),c(g[y].values)) for _,g in D[['day',k,y]].dropna().groupby('day') if len(g)>=3]
    f=lambda sh: sum(a@(rng.permutation(b) if sh else b) for a,b in G)
    o=f(0); return round(float((np.abs([f(1) for _ in range(n)])>=abs(o)-1e-9).mean()),4)
def one(k,y,D=d,p=True): s=S(k,y,D); return [round(float(R(s.sum(0))),3)]+q(R(W@s))+([f'perm p {perm(k,y,D)}'] if p else [])+[f'{int((D[[k,y]].dropna().shape[0]))} names']
def dl(a,b,y,D=d): X,Y=S(a,y,D),S(b,y,D); return [round(float(R(X.sum(0))-R(Y.sum(0))),3)]+q(R(W@X)-R(W@Y))
nov,dec=d[d.day<'2026-12-01'],d[d.day>='2026-12-01']
for k in('ep','v3b','parts'): say(f'1 rho {k} scaled',one(k,'sc'))
for l,D in(('all',d),('Nov',nov),('Dec',dec),('no XYF dup',d[~((d.t=='XYF')&(d.day=='2026-11-26'))])):
    for y in('sc','mv','st'): say(f'1 delta v3b-ep {y} {l}',dl('v3b','ep',y,D))
X,Y=S('v3b','sc'),S('ep','sc'); ok=X[:,1]>0; obs=R(X.sum(0))-R(Y.sum(0))
# day label swap (exact null) + name-level swap within day of the two rank vectors
sg=rng.integers(0,2,(20000,len(days))); say('1 day label swap p two-sided',float((np.abs(R(sg@X+(1-sg)@Y)-R((1-sg)@X+sg@Y))>=abs(obs)-1e-12).mean()))
G=[(c(g.v3b.values),c(g.ep.values),c(g.sc.values)) for _,g in d.dropna(subset=['sc']).groupby('day') if len(g)>=3]
def nd(sh):
    n1=n2=d1=d2=dy=0
    for a,b,y in G:
        if sh: m=rng.random(len(a))<.5; a,b=np.where(m,a,b),np.where(m,b,a); a=a-a.mean(); b=b-b.mean()
        n1+=a@y;n2+=b@y;d1+=a@a;d2+=b@b;dy+=y@y
    return n1/np.sqrt(d1*dy)-n2/np.sqrt(d2*dy)
nul=np.array([nd(1) for _ in range(5000)]); say('1 name label swap: obs, null sd, p two-sided',[round(nd(0),3),round(nul.std(),3),float((np.abs(nul)>=abs(nd(0))).mean())])
say('1 boot sd of delta',round(float((R(W@X)-R(W@Y)).std()),3))
pdl=R(X[ok])-R(Y[ok]); say('1 per-day delta: better/worse/level, mean, wilcoxon p',[int((pdl>1e-9).sum()),int((pdl<-1e-9).sum()),int((abs(pdl)<=1e-9).sum()),round(pdl.mean(),3),round(float(wilcoxon(pdl[abs(pdl)>1e-9]).pvalue),3)])
say('1 rank corr v3b vs ep',one('v3b','ep',p=False)); say('1 same side share',round(float((d.v3b_s==d.ep_s).mean()),3))
for l,D in(('amc',d[d.ses=='amc']),('bmo',d[d.ses=='bmo']),('dv>=5m',d[d.dv>=5e6]),('drop3',d.drop(d.sc.abs().nlargest(3).index))): say('1 delta '+l,dl('v3b','ep','sc',D))
# ---- 2 simulation, future 7 days, three truths
Xo,Yo=X,Y
def sim(psw,n=1200,k=7):
    r=[]
    for _ in range(n):
        i=rng.integers(0,len(days),k); s=(rng.random(k)<psw)[:,None]; XX=np.vstack([Xo,np.where(s,Yo[i],Xo[i])]);YY=np.vstack([Yo,np.where(s,Xo[i],Yo[i])]); w=rng.multinomial(23+k,np.ones(23+k)/(23+k),400); r.append((R(w@XX)>R(w@YY)).mean())
    r=np.array(r); return [round(float(z),3) for z in((r<=.1).mean(),((r>.1)&(r<.9)).mean(),(r>=.9).mean())]
say('2 P(worse,none,better) if equal from now',sim(.5)); say('2 if v3b truly better by the same 0.09 from now',sim(1.)); say('2 if as so far',sim(0.))
for m in(1.0,2.0,4.0): # a much larger true edge: replace v3b ranks' covariance on future days
    r=[]
    for _ in range(600):
        i=rng.integers(0,len(days),7); Z=Yo[i].copy(); Z[:,0]+=.1*m*np.sqrt(Z[:,1]*Z[:,2]); XX=np.vstack([Xo,Z]);YY=np.vstack([Yo,Yo[i]]);w=rng.multinomial(30,np.ones(30)/30,400);r.append((R(w@XX)>R(w@YY)).mean())
    r=np.array(r);say(f'2 if v3b is +{.1*m:.1f} rho better every future day',[round(float(z),3) for z in((r<=.1).mean(),((r>.1)&(r<.9)).mean(),(r>=.9).mean())])
# ---- 3 expectations
d['exp']=d.T_expectations; d['rest']=d['sum']-d.exp
nov,dec=d[d.day<'2026-12-01'],d[d.day>='2026-12-01']
z=d[(d.exp.abs()>1e-9)&(d.mv!=0)]; h=(np.sign(z.exp)==np.sign(z.mv)); say('3 direction right, n, binomial 90% range, binom p',[round(h.mean(),3),len(z),[round(h.mean()-1.645*np.sqrt(.25/len(z)),3),round(h.mean()+1.645*np.sqrt(.25/len(z)),3)],round(float(2*binom.cdf(h.sum(),len(z),.5)),3)])
for l,D in(('all',d),('Nov',nov),('Dec',dec),('drop3',d.drop(d.sc.abs().nlargest(3).index)),('amc',d[d.ses=='amc']),('bmo',d[d.ses=='bmo'])):
    for y in('sc','mv','st'):
        if y!='sc' and l in('drop3','amc','bmo'): continue
        say(f'3 exp alone {y} {l}',one('exp',y,D))
    say(f'3 sum without exp sc {l}',one('rest','sc',D)); say(f'3 full sum sc {l}',one('sum','sc',D)); say(f'3 without minus with, sc {l}',dl('rest','sum','sc',D)); say(f'3 without-exp minus E-P, sc {l}',dl('rest','ep','sc',D))
say('3 without exp, raw / traded',[one('rest','mv'),one('rest','st')])
loo={k:[round(float(R(S('x','sc',d.assign(x=d['sum']-d[k])).sum(0))),3)] for k in T}; say('3 leave one type out',{k:v[0] for k,v in sorted(loo.items(),key=lambda x:-x[1][0])}); say('3 n types',len(T))
al={k:one(k,'sc',p=False)[:4] for k in T}; say('3 each type alone',al)
sh=pd.DataFrame(list(d.absw)).fillna(0).sum(); say('3 weight share (item-level)',(sh/sh.sum()).round(3).sort_values(ascending=False).head(4).to_dict())
say('3 exp vs run-up',one('exp','ru',p=False)); say('3 run-up vs scaled',one('ru','sc')); say('3 run-up vs scaled Nov/Dec',[one('ru','sc',nov),one('ru','sc',dec)])
def part(D,y='sc'):
    M=[np.column_stack([c(g[k].values) for k in('exp',y,'ru')]) for _,g in D[['day','exp',y,'ru']].dropna().groupby('day') if len(g)>=3]
    def f(M,p=None):
        A=np.vstack(M); a,b=[A[:,i]-A[:,2]*(A[:,i]@A[:,2])/(A[:,2]@A[:,2]) for i in(0,1)]; return a@b/np.sqrt((a@a)*(b@b))
    b=[f([M[i] for i in rng.integers(0,len(M),len(M))]) for _ in range(2000)]; o=f(M); n=sum(map(len,M))-len(M)-1
    return [round(o,3)]+q(b)+[f'null sd {1/np.sqrt(n):.3f}, z {o*np.sqrt(n):.2f}']
say('3 exp vs scaled given run-up',part(d)); say('3 same, Nov / Dec',[part(nov),part(dec)])
# ---- 4 probabilities, books
g=d[d.mv!=0]; y=(g.mv>0)*1.; be,bv=(g.ep_p/100-y)**2,(g.v3b_p/100-y)**2; df=(bv-be); s=np.array([[df[g.day==u].sum(),(g.day==u).sum()] for u in days]); w=W@s
say('4 Brier ep,v3b,diff,ci,name-level t',[round(be.mean(),4),round(bv.mean(),4),round(df.mean(),4),[round(float(v),4) for v in np.quantile(w[:,0]/w[:,1],[.05,.95])],round(df.mean()/(df.std()/len(df)**.5),2)]); say('4 p_up sd ep,v3b',[round(g.ep_p.std(ddof=0),2),round(g.v3b_p.std(ddof=0),2)])
say('4 Brier diff Nov/Dec',[round(df[g.day<'2026-12-01'].mean(),4),round(df[g.day>='2026-12-01'].mean(),4)]); say('4 parts - ep',dl('parts','ep','sc')); say('4 parts - ep Nov/Dec',[dl('parts','ep','sc',nov),dl('parts','ep','sc',dec)])
def mean_ci(r,dd):
    s=np.array([[r[dd==u].sum(),(dd==u).sum()] for u in days]); 
    with np.errstate(all='ignore'): b=(W@s); return q(b[:,0]/b[:,1])
def bk(m,sd,y,D=d):
    k=m&D[y].notna(); r=(D[sd]*D[y])[k]; 
    if len(r)==0: return ['n 0']
    r3=r.drop(r.abs().nlargest(3).index); return [len(r),D.day[k].nunique(),round((r>0).mean(),3),round(r.mean(),2),round(r.median(),2),round(r3.mean(),2) if len(r3) else None,mean_ci(r,D.day[k])]
for s_ in('ep','v3b'):
    for y in('mv','st'):
        say(f'4 book80 {s_} {y} [n,days,hit,mean,median,drop3,ci]',bk((d[s_+'_a']>=80)&(d[s_+'_n']==4),s_+'_s',y)); say(f'4 book80 {s_} {y} Dec',bk((dec[s_+'_a']>=80)&(dec[s_+'_n']==4),s_+'_s',y,dec))
# ---- 5 type weights, closed-form empirical Bayes on a grid (own model)
def eb(clip,lo):
    D=d[(d.em>=lo)&d.sc.notna()]; Xm=D[T].values/D.em.values[:,None]; yy=np.clip(D.sc.values,-clip,clip); Z=(D.day.values[:,None]==np.array(days))[:,(D.day.values[:,None]==np.array(days)).any(0)]*1.
    Mz=np.eye(len(D))-Z@np.linalg.inv(Z.T@Z)@Z.T; Xm,yy=Mz@Xm,Mz@yy; K=len(T); acc=[];ll=[]
    for t2 in np.geomspace(.01,400,25):
        for s2 in np.var(yy)*np.linspace(.6,1.2,7):
            V=s2*np.eye(len(yy))+t2*Xm@Xm.T+4*(Xm.sum(1)[:,None]@Xm.sum(1)[None]); L=np.linalg.cholesky(V); a=np.linalg.solve(L,yy); ll.append(-np.log(np.diag(L)).sum()-a@a/2-np.log(np.sqrt(t2)))
            C0=t2*np.eye(K)+4; Kg=C0@Xm.T@np.linalg.inv(V); acc.append((Kg@yy,C0-Kg@Xm@C0))
    pr=np.exp(np.array(ll)-max(ll)); pr/=pr.sum(); dr=np.vstack([rng.multivariate_normal(acc[i][0],acc[i][1],n) for i,n in enumerate(rng.multinomial(8000,pr)) if n])
    return {t[2:]:round(float((dr[:,k]>dr.mean(1)).mean()),2) for k,t in enumerate(T)}
a,b=eb(1e9,0),eb(3,1.5); say('5 P(weight>avg): as measured / clipped',{k:(a[k],b[k]) for k in a})
for k in('counterparty','one_off','consensus_bar'): z=d[d['T_'+k].abs()>1e-9]; say(f'5 {k} right',[round((np.sign(z['T_'+k])==np.sign(z.mv)).mean(),3),len(z)])
# ---- 6 lead F
for s_ in('v3b','ep'):
    d[s_+'_sr']=d[s_+'_s']*d.sc; nov,dec=d[d.day<'2026-12-01'],d[d.day>='2026-12-01']
    for l,D in(('all',d),('Nov',nov),('Dec',dec)): say(f'6 {s_} psd vs side ret {l}',one(s_+'_psd',s_+'_sr',D))
    say(f'6 {s_} psd vs side ret, traded',one('k','r',d.assign(k=d[s_+'_psd'],r=d[s_+'_s']*d.st)))
    say(f'6 {s_} panel_pct vs side ret',one(s_+'_a',s_+'_sr')); say(f'6 {s_} psd vs side ret, |pct|>=30',one(s_+'_psd',s_+'_sr',d[d[s_+'_a']>=30]))
    r=d.groupby('day')[s_+'_psd'].rank(pct=True)
    for l,m in(('low',r<=1/3),('mid',(r>1/3)&(r<=2/3)),('high',r>2/3)):
        for y in('mv','st'): say(f'6 {s_} {l} third {y}',bk(m,s_+'_s',y))
D=d; say('6 v3b minus ep in F rho',round(R(S('v3b_psd','v3b_sr').sum(0))-R(S('ep_psd','ep_sr').sum(0)),3)); say('6 boot',q(R(W@S('v3b_psd','v3b_sr'))-R(W@S('ep_psd','ep_sr'))))
# ---- 7 agreement
def ag(D,th,y,fl=60):
    m=(D.ep_a>=fl)&D[y].notna(); cf=(D.v3b_a>=th)&(D.v3b_s==D.ep_s); r=D.ep_s*D[y]; a,b=m&cf,m&~cf
    s=np.array([[r[a&(D.day==u)].sum(),(a&(D.day==u)).sum(),r[b&(D.day==u)].sum(),(b&(D.day==u)).sum()] for u in days],float); w=W@s
    with np.errstate(all='ignore'): df=w[:,0]/w[:,1]-w[:,2]/w[:,3]
    # within-day name permutation of the confirmed flag
    ob=r[a].mean()-r[b].mean(); rr,cc,dd=r[m].values,cf[m].values,D.day[m].values; ix=[np.flatnonzero(dd==u) for u in set(dd)]; n=[]
    for _ in range(2000):
        k=cc.copy()
        for i in ix: k[i]=k[rng.permutation(i)]
        n.append(rr[k].mean()-rr[~k].mean())
    return dict(conf=bk(cf&m,'ep_s',y,D),rest=bk(~cf&m,'ep_s',y,D),diff=round(ob,2),ci=q(df),perm_p=float((np.abs(n)>=abs(ob)).mean()))
nov,dec=d[d.day<'2026-12-01'],d[d.day>='2026-12-01']
for th in(40,50,60,70,80): say(f'7 E-P>=60, v3b>={th} same side, traded',ag(d,th,'st'))
for l,D in(('Nov',nov),('Dec',dec)): say(f'7 v3b>=60 traded {l}',ag(D,60,'st'))
say('7 v3b>=60 close',ag(d,60,'mv')); say('7 v3b>=60 traded, drop 3 biggest of either arm',ag(d.drop((d[d.ep_a>=60].st.abs()).nlargest(3).index),60,'st'))
json.dump(OUT,open(H+'/verify.json','w'),indent=1,default=str)
