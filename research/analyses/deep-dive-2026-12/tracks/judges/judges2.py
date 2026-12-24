"""Second pass: selection-corrected test of Opus 5, Aug-Sep replication, calibration, extremising, redundancy, disagreement, drift."""
from lib import *
import json
d=load(); v3=d[d.v3].reset_index(drop=True); v2=d[~d.v3].reset_index(drop=True)
rng=np.random.default_rng(3)
def top(s,r,q=.2):
    a=np.abs(s); m=(a>=np.quantile(a,1-q))&(s!=0); return (np.sign(s)*r)[m].mean(),m
print('== A Opus 5 top quintile: is it selection? shuffle moves within day, max over the 15 subsets (v3)')
def dm(x,o='mv_strategy'): return (x[o]-x.groupby('run_date')[o].transform('mean')).to_numpy()
for lab,out in(('raw',v3.mv_strategy.to_numpy()),('day-demeaned',dm(v3)),('move/expected',v3.mvs.to_numpy()),('close-to-close',v3.mv_close.to_numpy())):
    sc=[score(v3,s) for s in SUBS]; W=[]
    for s in sc:
        _,m=top(s,out); W.append(np.where(m,np.sign(s),0)/m.sum())
    W=np.array(W); obs=W@out; idx=v3.groupby('run_date').indices.values(); P=[]
    for _ in range(3000):
        o=out.copy()
        for i in idx: o[i]=out[rng.permutation(i)]
        P.append(W@o)
    P=np.array(P); z=lambda a:(a-P.mean(0))/P.std(0); i5=0; full=14
    dif=obs-obs[full]; Pd=P-P[:,[full]]; sd=Pd.std(0); sd[full]=1
    print(f"{lab:15s} O5 {obs[0]:+.2f} p1 {(P[:,0]>=obs[0]).mean():.4f} family p {(z(P).max(1)>=z(obs[None])[0,0]).mean():.4f} | all4 {obs[full]:+.2f} p {(P[:,full]>=obs[full]).mean():.3f} | O5-all4 {dif[0]:+.2f} p {(Pd[:,0]>=dif[0]).mean():.4f} family p {((Pd-Pd.mean(0))/sd).max(1).__ge__((dif[0]-Pd[:,0].mean())/sd[0]).mean():.4f}")
print(' by threshold on own live pct (v3 / v2), Opus5 vs 4-panel, mean ret on side, n:')
for t in(50,60,70,80,90):
    o=[]
    for x in(v3,v2):
        for s in(('opus5',),tuple(M)):
            sc=score(x,s); m=np.abs(sc)>=t; r=(np.sign(sc)*x.mv_strategy.to_numpy())[m]; dd=(np.sign(sc)*dm(x))[m]; o.append(f"{r.mean():+.2f} (n {m.sum()}, {(r>0).mean():.0%}, dm {dd.mean():+.2f})")
    print(f'  >={t}',' | '.join(o))
for k in('v3_dev','v3_nov','v2'):
    x=d[d['sample']==k].reset_index(drop=True); s=score(x,('opus5',)); r=top(s,x.mv_strategy.to_numpy())[0]; s4=top(score(x,M),x.mv_strategy.to_numpy())[0]; print('  top20',k,'O5',round(r,2),'all4',round(s4,2))
sc=score(v3,('opus5',)); s4=score(v3,M); r=v3.mv_strategy.to_numpy()
a=np.abs(sc)>=80; b=np.abs(s4)>=80; print('  O5>=80 & panel>=80',a.__and__(b).sum(),round((np.sign(sc)*r)[a&b].mean(),2),'| O5 only',(a&~b).sum(),round((np.sign(sc)*r)[a&~b].mean(),2),'| panel only',(b&~a).sum(),round((np.sign(s4)*r)[b&~a].mean(),2))
print('  sides of O5>=80: long',round((r)[a&(sc>0)].mean(),2),(a&(sc>0)).sum(),'short',round((-r)[a&(sc<0)].mean(),2),(a&(sc<0)).sum())

print('\n== B replication on the Aug-Sep blind re-judge (other evidence, other brief; Opus-5-era and Sept hunts apart)')
R=os.path.join(H,'../../../rejudge-four-models'); key=pd.DataFrame(json.load(open(R+'/key.json')))
mm=dict(opus5='opus5',opus55='opus',sonnet55='sonnet',fable51='fable'); V={}
for m,fn in mm.items():
    for part in('us1','us2','us3','x1','x2','eu','apac'):
        for o in json.load(open(f'{R}/out-{part}-{fn}.json')): V[(o['id'],m)]=o
for m in M:
    key[f'ep_{m}_impact_sum']=[ (V.get((i,m)) or {}).get('impact_sum') for i in key.id]; key[f'ep_{m}_p_up']=[(V.get((i,m)) or {}).get('p_up') for i in key.id]
key=key[key.move.notna()&(key.leak.isna())].dropna(subset=cols('impact_sum',M)).reset_index(drop=True)
for m in M:
    v=key[f'ep_{m}_impact_sum'].astype(float); key[f'ep_{m}_pct_signed']=np.sign(v)*(v.abs().rank(pct=True,method='min')*100)
key['mv_strategy']=key.move.astype(float); key['run_date']=key.region+key.day
for lab,x in(('US to 09-22',key[key.region.eq('us')&(key.day<'2026-09-23')]),('US all',key[key.region.eq('us')]),('all regions',key)):
    x=x.reset_index(drop=True); g=x.run_date; o=[]
    for s in [(m,) for m in M]+[('opus5','opus55'),tuple(M)]:
        sc=score(x,s); t,m=top(sc,x.mv_strategy.to_numpy()); p=rho_parts(sc,x.mv_strategy.to_numpy(),g); o.append(f"{name(s)} rho {rho(p)[0]:+.2f} top20 {t:+.2f}% {(np.sign(sc)*x.mv_strategy>0)[m].mean():.0%} (n {m.sum()})")
    print(f'{lab} n {len(x)} days {g.nunique()}:','; '.join(o))

print('\n== C p_up: Brier / log loss vs 0.5, calibration slope, extremising')
def fit(L,y,icpt=True):
    X=np.c_[np.ones(len(L)),L] if icpt else L[:,None]; b=np.zeros(X.shape[1])
    for _ in range(30):
        p=sig(X@b); b+=np.linalg.solve(X.T@(X*(p*(1-p))[:,None])+1e-6*np.eye(len(b)),X.T@(y-p))
    return b
def ll(p,y): p=np.clip(p,1e-4,1-1e-4); return -(y*np.log(p)+(1-y)*np.log(1-p))
def slope(L,y,day,B=600):
    b=fit(L,y); g=[np.where(day==k)[0] for k in np.unique(day)]; r=np.random.default_rng(5); bs=[]
    for _ in range(B):
        i=np.concatenate([g[j] for j in r.integers(0,len(g),len(g))]); bs.append(fit(L[i],y[i]))
    bs=np.array(bs); return b,ci(bs[:,1]),bs[:,1]
def gain(l0,l1,day): q=daymean(l0-l1,day); w=dayw(len(q)); t=w@q; return (l0-l1).mean(),*ci(t[:,0]/t[:,1])
for lab,x,o in(('v3 strat',v3,'mv_strategy'),('v3 close',v3,'mv_close'),('v2 strat',v2,'mv_strategy')):
    y=(x[o]>0).astype(float).to_numpy(); day=x.run_date.to_numpy(); print(lab,'n',len(y),'days',len(set(day)),'base',round(y.mean(),3))
    P=x[cols('p_up',M)].to_numpy(float)/100
    for nm,p in [(AB[m],P[:,i]) for i,m in enumerate(M)]+[('meanP',P.mean(1)),('mean logit',sig(logit(P).mean(1))),('searcher',x.searcher_p_up.to_numpy()/100)]:
        b,c,_=slope(logit(p),y,day); g=gain((np.full(len(y),.5)-y)**2,(p-y)**2,day); gl=gain(np.full(len(y),np.log(2)),ll(p,y),day)
        q=pd.qcut(p,4,duplicates='drop'); cal=' '.join(f'{p[q==k].mean():.2f}>{y[q==k].mean():.2f}' for k in q.categories)
        print(f"  {nm:10s} sd {p.std()*100:.1f} mean {p.mean():.3f} Brier {((p-y)**2).mean():.4f} gain*1e3 {g[0]*1e3:+.2f} [{g[1]*1e3:+.2f},{g[2]*1e3:+.2f}] logloss gain*1e3 {gl[0]*1e3:+.2f} [{gl[1]*1e3:+.2f},{gl[2]*1e3:+.2f}] slope {b[1]:+.2f} [{c[0]:+.2f},{c[1]:+.2f}] | {cal}")
    p=P.mean(1); L=logit(p); base=(p-y)**2; bl=ll(p,y)
    for a in(0,1.5,2,2.5,3): g=gain(base,(sig(a*L)-y)**2,day); gl=gain(bl,ll(sig(a*L),y),day); print(f'  extremise a={a}: Brier gain vs a=1 *1e3 {g[0]*1e3:+.2f} [{g[1]*1e3:+.2f},{g[2]*1e3:+.2f}] logloss {gl[0]*1e3:+.2f} [{gl[1]*1e3:+.2f},{gl[2]*1e3:+.2f}]')
    for icpt in(False,True):
        q=np.empty(len(y)); As=[]
        for k in np.unique(day):
            t=day!=k; b=fit(L[t],y[t],icpt); As.append(b[-1]); q[~t]=sig((np.c_[np.ones((~t).sum()),L[~t]] if icpt else L[~t][:,None])@b)
        g=gain(base,(q-y)**2,day); print(f'  leave-one-day-out fitted a (intercept {icpt}) a {min(As):.2f}..{max(As):.2f}: Brier gain vs mean p *1e3 {g[0]*1e3:+.2f} [{g[1]*1e3:+.2f},{g[2]*1e3:+.2f}]')
# frozen from v2 -> v3 : base shift of up-rate
print('\n== D redundancy (v3)')
for k in('impact_sum','p_up'):
    print(k,'spearman\n',v3[cols(k,M)].corr('spearman').round(2).to_string(header=[AB[m] for m in M]))
P=v3[cols('p_up',M)].to_numpy()/100; E=P-v3.y.to_numpy()[:,None]; print('error corr p-y (dominated by the outcome):',np.corrcoef(E.T)[np.triu_indices(4,1)].round(3))
Sg=np.sign(v3[cols('pct_signed',M)].to_numpy()); r=np.sign(v3.mv_strategy.to_numpy()); ok=(Sg*r[:,None]>0).astype(float); print('corr of being right/wrong on direction\n',pd.DataFrame(np.corrcoef(ok.T),M,M).round(2).to_string())
c=np.corrcoef(v3[cols('pct_signed',M)].T); rb=c[np.triu_indices(4,1)].mean(); print('mean corr pct',round(rb,3),'effective independent judges',round(4/(1+3*rb),2)); ev=np.linalg.eigvalsh(c); print('first component share',round(ev[-1]/4,2))
print('all four same sign',round((np.abs(Sg.sum(1))==4).mean(),2),'of names; hit then',round(ok[np.abs(Sg.sum(1))==4,0].mean(),3))
x=v3[v3.v3b_opus5_pct_signed.notna()].reset_index(drop=True); A=x[cols('pct_signed',M)].to_numpy(); B=x[cols('pct_signed',M,'v3b')].to_numpy(); C=np.corrcoef(np.c_[A,B].T)
print('v3b overlap n',len(x),'days',x.run_date.nunique(),'| within-stage across-model corr EP',C[:4,:4][np.triu_indices(4,1)].mean().round(2),'v3b',C[4:,4:][np.triu_indices(4,1)].mean().round(2),'| same model across stages',np.diag(C[:4,4:]).round(2),'| different model across stages',C[:4,4:][~np.eye(4,dtype=bool)].mean().round(2),'| panel mean across',round(np.corrcoef(A.mean(1),B.mean(1))[0,1],2))
for lab,s in(('EP 4',A.mean(1)),('v3b 4',B.mean(1)),('EP O5',A[:,0]),('v3b O5',B[:,0]),('8 judges',(A.mean(1)+B.mean(1))/2),('O5 x2',(A[:,0]+B[:,0])/2)):
    p=rho_parts(s,x.mvs.to_numpy(),x.run_date); w=dayw(len(p)); t,m=top(s,x.mv_strategy.to_numpy()); print(f'   {lab:9s} rho {rho(p)[0]:+.3f} {ci(rho(p,w)).round(2)} top20 {t:+.2f} n {m.sum()}')
print('unique information: regress moves/expected (day-demeaned) on 4 z-scored pct')
Y=dm(v3,'mvs'); X=v3[cols('pct_signed',M)].to_numpy(); X=(X-X.mean(0))/X.std(0); day=v3.run_date.to_numpy(); g=[np.where(day==k)[0] for k in np.unique(day)]
b=np.linalg.lstsq(X,Y,rcond=None)[0]; bs=[]
for _ in range(2000): i=np.concatenate([g[j] for j in rng.integers(0,len(g),len(g))]); bs.append(np.linalg.lstsq(X[i],Y[i],rcond=None)[0])
for m,bb,c in zip(M,b,np.array(bs).T): print('  ',AB[m],round(bb,3),ci(c).round(2))

print('\n== E disagreement')
for lab,x in(('v3',v3),('v2',v2)):
    s=score(x,M); r=np.sign(s)*x.mv_strategy.to_numpy(); G=x[cols('pct_signed',M)].to_numpy(); sd=G.std(1); sp=x[cols('p_up',M)].to_numpy().std(1); a=np.abs(s); day=x.run_date
    rs=np.sign(s)*x.mvs.to_numpy(); rs=rs
    for nm,v in(('sd pct',sd),('sd p_up',sp)):
        X=np.c_[np.ones(len(a)),(a-a.mean())/a.std(),(v-v.mean())/v.std()]; b=np.linalg.lstsq(X,rs,rcond=None)[0]; dy=day.to_numpy(); g=[np.where(dy==k)[0] for k in np.unique(dy)]
        bs=np.array([np.linalg.lstsq(X[i],rs[i],rcond=None)[0] for i in (np.concatenate([g[j] for j in rng.integers(0,len(g),len(g))]) for _ in range(2000))])
        pa=rho_parts(v,x.mvs.abs().to_numpy(),day); w=dayw(len(pa)); print(lab,nm,'effect on side return/expected per sd, given |score|:',b[2].round(3),ci(bs[:,2]).round(3),'| rho with |move|/expected',rho(pa)[0].round(3),ci(rho(pa,w)).round(2))
    same=(np.sign(G)==np.sign(s)[:,None]).sum(1)
    for lo,hi in((50,80),(80,101)):
        m=(a>=lo)&(a<hi); med=np.median(sd[m]); print(f'   {lab} band {lo}-{hi}: low sd {r[m&(sd<=med)].mean():+.2f} ({(m&(sd<=med)).sum()}) high sd {r[m&(sd>med)].mean():+.2f} ({(m&(sd>med)).sum()})')
    for k in(2,3,4): m=same==k; print(f'   {lab} judges on the side {k}: n {m.sum()} hit {(r[m]>0).mean():.0%} mean {r[m].mean():+.2f}')

print('\n== F drift')
d['wk']=pd.to_datetime(d.run_date).dt.isocalendar().week
for m in M:
    print(AB[m],'week: median |impact|, share own pct>=80, share long, mean p_up'); g=d.groupby('wk'); i=d[f'ep_{m}_impact_sum'].abs(); q=d[f'ep_{m}_pct_signed']
    print('  ',' '.join(f"{w}:{i[k].median():.2f}/{(q[k].abs()>=80).mean():.0%}/{(q[k]>0).mean():.0%}/{d[f'ep_{m}_p_up'][k].mean():.1f}" for w,k in g.groups.items()))
print('up share by week',d.groupby('wk').y.mean().round(2).to_dict(),'n',d.groupby('wk').size().to_dict())
t=pd.to_datetime(d.run_date); t=(t-t.min()).dt.days.to_numpy(float); t=t/t.max()
for m in [*[(k,) for k in M],tuple(M)]:
    s=score(d,m); a,b=wr(s,d.run_date),wr(d.mvs.to_numpy(),d.run_date); z=pd.DataFrame(dict(t=t,ab=a*b)).groupby(d.run_date).agg(t=('t','first'),ab=('ab','sum'),n=('ab','size')); r=z.ab/((z.n**3-z.n)/12); ok=z.n>=5
    from scipy.stats import spearmanr; print('  daily rho vs time',name(m),spearmanr(z.t[ok],r[ok]),int(ok.sum()),'days')
