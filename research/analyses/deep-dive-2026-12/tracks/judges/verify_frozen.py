"""The frozen rules, for one run on December by the verifier (NOT run on December by this track).
  python3 verify_frozen.py                                   -> discovery v3 (the numbers in report.md)
  python3 verify_frozen.py ../../data/panel_all.csv v3_dec   -> the holdout, once
Moves are mv_strategy, capped at +-25 for books. Day bootstrap, 4000 draws, seed 7."""
import sys
from lib import *
from judges_help import top
path=sys.argv[1] if len(sys.argv)>1 else D; smp=sys.argv[2].split(',') if len(sys.argv)>2 else ['v3_dev','v3_nov']
d=pd.read_csv(path); d=d[d['sample'].isin(smp)&d.mv_strategy.notna()&(d.pending.astype(str)!='True')&(d.duplicate_event.astype(str)!='True')].dropna(subset=cols('pct_signed',M)).reset_index(drop=True)
em=d.expected_move.fillna(d.hist_median_abs); d['em']=em.fillna(em.median()).clip(lower=2); d['mvs']=d.mv_strategy/d.em
r=d.mv_strategy.clip(-25,25).to_numpy(); day=d.run_date; A=tuple(M); O=('opus5',); y=(d.mv_strategy>0).astype(float).to_numpy()
print(smp,'names',len(d),'days',day.nunique())

def bk(m,s):
    q=daymean(np.sign(s)*r,day,m); u=dayw(len(q))@q
    return (np.sign(s)*r)[m].mean(),u[:,0]/np.maximum(u[:,1],1),int(m.sum()),int((q[:,1]>0).sum())
def rd(s1,s2):
    a,b=(rho_parts(s,d.mvs.to_numpy(),day) for s in(s1,s2)); w=dayw(len(a))
    return rho(a)[0]-rho(b)[0],ci(rho(a,w)-rho(b,w))
def gain(q0,q1):
    x=(q0-y)**2-(q1-y)**2; q=daymean(x,day); u=dayw(len(q))@q
    return x.mean()*1e3,(ci(u[:,0]/u[:,1])*1e3).round(2)

s=score(d,O); s4=score(d,A); m1=top(s,r)[1]; m4=top(s4,r)[1]
t,b,n,k=bk(np.abs(s)>=80,s)
print(f'J1 Opus 5 own pct >= 80: {t:+.2f}% n {n}/{k}d, 95% {ci(b).round(2)}, P(<=0) {(b<=0).mean():.3f}  PASS if mean > 0 and P(<=0) < 0.10')
t1,b1,*_=bk(m1,s); t4,b4,*_=bk(m4,s4)
print(f'J2 top 20% by |score|, Opus 5 minus panel: {t1-t4:+.2f} 95% {ci(b1-b4).round(2)}, P(<=0) {(b1-b4<=0).mean():.3f}  PASS if > 0 and P(<=0) < 0.10; REFUTED if < 0')
for lab,sub in(('J3 without Fable 5.1',('opus5','opus55','sonnet55')),('J4 Opus 5 + Opus 5.5 only',('opus5','opus55'))):
    z=score(d,sub); e,c=rd(z,s4); m=top(z,r)[1]
    print(f'{lab}: rho minus panel {e:+.3f} 95% {c.round(3)}, share of panel top 20% kept {(m&m4).sum()/m4.sum():.0%}, top-20% return minus panel {bk(m,z)[0]-t4:+.2f}  PASS if the lower rho bound > -0.05')
p=d[cols('p_up',M)].to_numpy(float).mean(1)/100
print('J5 extremise the mean p_up, a=2 against a=1, Brier gain x1000: %+.2f %s  PASS (ruled out) if <= 0'%gain(p,sig(2*logit(p))))
print('J6 mean p_up against a flat 0.5, Brier gain x1000: %+.2f %s  PASS (no usable skill) if the interval holds 0'%gain(np.full(len(y),.5),p))
e,c=rd(score(d,A,'raw'),s4)
print(f'J7 mean raw impact_sum against mean percentile, rho difference {e:+.3f} {c.round(3)}  PASS (no difference) if |difference| < 0.03')
a=np.abs(s4); sp=d[cols('p_up',M)].to_numpy(float).std(1); st=lambda v:(v-v.mean())/v.std()
X=np.c_[np.ones(len(a)),st(a),st(sp)]; Y=np.sign(s4)*d.mvs.to_numpy(); fit=lambda i:np.linalg.lstsq(X[i],Y[i],rcond=None)[0][2]
G=[np.where(day==k)[0] for k in day.unique()]; R=np.random.default_rng(7)
bs=np.array([fit(np.concatenate([G[j] for j in R.integers(0,len(G),len(G))])) for _ in range(2000)])
print(f'J8 spread of the four p_up, effect on side return in expected moves per sd at equal |panel_pct|: {fit(np.arange(len(a))):+.3f} {ci(bs).round(3)}  PASS (no penalty for disagreement) if >= 0')
