"""Runs PLAN.md. Every primary statistic on dev (v3 to 12 Nov), new (after 12 Nov) and v2, day bootstrap."""
import numpy as np,pandas as pd,json,glob,os,sys
from scipy.stats import rankdata
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../../..')
np.seterr(all="ignore");B=4000;rng=np.random.default_rng(7)
d=pd.read_csv(H+'/../../data/panel_all.csv');it=pd.read_csv(H+'/items.csv')
MEM=['opus5','opus55','sonnet55','fable51']
def prep(d,pre,items):
    d=d.copy()
    d['J']=d[[f'{pre}_{m}_impact_sum' for m in MEM]].mean(axis=1);d['pu']=d[[f'{pre}_{m}_p_up' for m in MEM]].mean(axis=1)
    d['pu_sd']=d[[f'{pre}_{m}_p_up' for m in MEM]].std(axis=1)
    if pre=='v3b': d['panel_pct']=d.v3b_pct_signed.abs();d['panel_side']=np.sign(d.v3b_pct_signed)
    d['em']=d.expected_move.fillna(d[[f'{pre}_{m}_abs_move_pct' for m in MEM]].mean(axis=1))
    p=items.pivot_table(index=['run_date','ticker'],columns='etype',values='judged',aggfunc='sum').fillna(0)
    q=items.merge(d[['run_date','ticker','panel_side']],on=['run_date','ticker']);q=q[q.judged*q.panel_side>0].assign(w=lambda z:z.judged.abs())
    s=q.pivot_table(index=['run_date','ticker'],columns='etype',values='w',aggfunc='sum').fillna(0);s=s.div(s.sum(axis=1),axis=0)
    top=q.sort_values('w').groupby(['run_date','ticker']).etype.last().rename('main')
    d=d.merge(p.add_prefix('x_').reset_index(),how='left',on=['run_date','ticker']).merge(s.add_prefix('s_').reset_index(),how='left',on=['run_date','ticker']).merge(top.reset_index(),how='left',on=['run_date','ticker'])
    c=[k for k in d if k.startswith(('x_','s_'))];d[c]=d[c].fillna(0);return d
def setmv(d,col,mode=''):
    d=d.copy();d['mv']=d[col]
    if mode=='drop3': d=d.drop(d.mv.abs().nlargest(3).index)
    d['y']=d.mv/d.em
    if mode=='clip': d['y']=d.y.clip(-3,3)
    n=d.groupby('run_date').ticker.transform('size');d['ok']=n>=3
    d['yr']=np.where(d.ok,d.y-d.groupby('run_date').y.transform('mean'),np.nan)
    d['ret']=d.mv*d.panel_side;d['sr']=d.yr*d.panel_side;return d
def dm(x,g): return x-x.groupby(g).transform('mean')
# each builder returns per-row arrays and a stat of a weight vector (day-resample counts), so the bootstrap is a weighted statistic
def wmean(y,w): return (y*w).sum(-1)/w.sum(-1)
def reg(X,y):  # weighted multivariate slope for last column
    def f(W):
        A=np.einsum('bi,ij,ik->bjk',W,X,X);b=np.einsum('bi,ij,i->bj',W,X,y)
        try: return np.linalg.solve(A+1e-9*np.eye(X.shape[1]),b[...,None])[:,-1,0]
        except Exception: return np.full(len(W),np.nan)
    return f
def grp(ret,g,mode):
    def f(W):
        a=wmean(ret*1.,W*g)
        if mode=='mean': return a
        return a-wmean(ret*1.,W*(~g))
    return f
def rho_days(z,a,b):
    z=z[z[a].notna()&z[b].notna()];o=[]
    for k,g in z.groupby('run_date'):
        if len(g)>=4 and g[a].nunique()>1: o.append((k,np.corrcoef(rankdata(g[a]),rankdata(g[b]))[0,1],len(g)))
    return pd.DataFrame(o,columns=['run_date','rho','n'])
def boot(z,f):
    days,ix=np.unique(z.run_date.values,return_inverse=True);n=len(days)
    C=np.vstack([np.ones(n),rng.multinomial(n,np.ones(n)/n,size=B)]);v=np.concatenate([f(C[i:i+500][:,ix]) for i in range(0,B+1,500)])
    b=v[1:];b=b[np.isfinite(b)];return v[0],b,len(z),n
def logit_slope(z):
    x=np.log(z.pu/(100-z.pu)).values;y=(z.mv>0).values*1.
    def f(W):
        k=np.zeros((len(W),2));X=np.c_[np.ones(len(x)),x]
        for _ in range(12):
            p=1/(1+np.exp(-np.clip(k@X.T,-20,20)));A=np.einsum('bi,ij,ik->bjk',W*p*(1-p),X,X)+1e-6*np.eye(2);k=k+np.linalg.solve(A,np.einsum('bi,ij->bj',W*(y-p),X)[...,None])[...,0]
        return k[:,1]
    return z,f
def extra(z,t,j='J'):
    z=z[z.ok];xs=[c for c in z if c.startswith('x_')];tot=dm(z[xs].sum(axis=1)/z.em,z.run_date);x=dm(z['x_'+t]/z.em,z.run_date)
    return z,reg(np.c_[tot,x],z.yr.values)
def share(z,col,cut=0):
    z=z[z.ok&(z.panel_pct>=cut)];s=z[col];s=(s-s.mean())/s.std();return z,reg(np.c_[np.ones(len(z)),s],z.sr.values)
def g_(z,g,mode='diff',base=None):
    if base is not None: z=z[base];g=g[base]
    return z,grp(z.ret.values,g.values.astype(bool),mode)
def rho(z,a):
    q=rho_days(z,a,'mv');return q.assign(ticker=''),lambda W:wmean(q.rho.values,W*q.n.values)
def p1(z): z=z[z.ok];return z,reg(np.c_[dm(z.J/z.em,z.run_date).values],z.yr.values)
def mid(z): return z.market_cap_usd.between(3e8,1e10,inclusive='left')
T=[('P1 judged point slope',p1,1,.82),
('P2 A consensus extra slope',lambda z:extra(z,'consensus_bar'),-1,-.45),
('P3 B expectations share, all',lambda z:share(z,'s_expectations'),1,.13),
('P4 C mid-quarter share, >=50',lambda z:share(z,'s_mid_quarter_statement',50),1,.10),
('P5 D one-off share, >=50',lambda z:share(z,'s_one_off',50),-1,-.13),
('P6 D peer share, >=50',lambda z:share(z,'s_peer',50),-1,-.09),
('P7 E counterparty extra slope',lambda z:extra(z,'counterparty'),1,.5),
('P8 F judges p_up spread',lambda z:share(z,'pu_sd'),1,.12),
('P9 >=60: cap 0.3-10bn minus rest',lambda z:g_(z,mid(z),'diff',z.panel_pct>=60),1,4.8),
('P10 cap >10bn mean',lambda z:g_(z,z.market_cap_usd>=1e10,'mean'),-1,-2.1),
('P11 technology minus rest',lambda z:g_(z,z.sector=='Technology'),-1,-3.5),
('P12 within-day rho panel',lambda z:rho(z,'panel_pct_signed'),1,.08),
('P13 >=60 minus <60',lambda z:g_(z,z.panel_pct>=60),1,3.2),
('P14 >=80 mean',lambda z:g_(z,z.panel_pct>=80,'mean'),1,2.84),
('P15 p_up logit slope',logit_slope,1,.71),
('P16 last reaction on our side minus not',lambda z:g_(z,np.sign(z.last_reaction)==z.panel_side,'diff',z.last_reaction.notna()),1,np.nan),
('P17 rho minus 20d run-up',lambda z:rho(z.assign(nr=-z.run_up_20d),'nr'),1,np.nan)]
S=[('S2x >=60 mean',lambda z:g_(z,z.panel_pct>=60,'mean'),1,3.45),
('S1a >=60 & cap 0.3-10bn mean',lambda z:g_(z,(z.panel_pct>=60)&mid(z),'mean'),1,4.48),
('S1b all: cap 0.3-10bn minus rest',lambda z:g_(z,mid(z)),1,4.2),
('S1c >=60 & cap >10bn mean',lambda z:g_(z,(z.panel_pct>=60)&(z.market_cap_usd>=1e10),'mean'),-1,np.nan),
('S3 B expectations share, >=60',lambda z:share(z,'s_expectations',60),1,.08),
('S3 B expectations extra slope',lambda z:extra(z,'expectations'),1,np.nan),
('S3 C mid-quarter share, >=60',lambda z:share(z,'s_mid_quarter_statement',60),1,.09),
('S3 C main item mid-quarter, >=60, minus rest',lambda z:g_(z,z.main=='mid_quarter_statement','diff',z.panel_pct>=60),1,np.nan),
('S3 A consensus share, all',lambda z:share(z,'s_consensus_bar'),-1,-.08),
('S3 D one-off share, all',lambda z:share(z,'s_one_off'),-1,np.nan),
('S3 D peer share, all',lambda z:share(z,'s_peer'),-1,np.nan),
('S3 D peer extra slope',lambda z:extra(z,'peer'),-1,np.nan),
('S3 E counterparty share, all',lambda z:share(z,'s_counterparty'),1,np.nan),
('S3 F spread, >=50',lambda z:share(z,'pu_sd',50),1,np.nan),
('S4 H3 side with 5d move minus against',lambda z:g_(z,np.sign(z.run_up_5d)==z.panel_side,'diff',z.run_up_5d.notna()),1,2.2),
('S4 H4 shorts >=80 mean',lambda z:g_(z,(z.panel_pct>=80)&(z.panel_side<0),'mean'),-1,-.62),
('S4 H4 longs >=80 mean',lambda z:g_(z,(z.panel_pct>=80)&(z.panel_side>0),'mean'),1,6.3),
('S4 H5 usable chain minus none',lambda z:g_(z,z.opt_status=='ok'),1,2.8),
('S4 short everything',lambda z:(z,lambda W:wmean(-z.mv.values,W)),1,np.nan)]
def run(z0,tests,ref=True):
    out=[]
    for n,fn,sg,cl in tests:
        r=dict(test=n,claimed=cl,sign=sg)
        for lab,col,mode in(('main','mv_strategy',''),('clip','mv_strategy','clip'),('drop3','mv_strategy','drop3'),('close','mv_close','')):
            try: v,b,N,D=boot(*fn(setmv(z0,col,mode)))
            except Exception as e: r[lab]=np.nan;print('fail',n,lab,e);continue
            r[lab]=v
            if lab=='main': r.update(lo=np.quantile(b,.05),hi=np.quantile(b,.95),P=((b*sg)>0).mean(),n=N,days=D)
        out.append(r)
    return pd.DataFrame(out)
def verdict(r):
    if not r.main*r.sign>0: v='FAILED'
    elif r.P>=.95 and r['clip']*r.sign>0 and r.drop3*r.sign>0: v='REPLICATED'
    else: v='same sign, not shown'
    if np.isfinite(r.claimed) and not(r.lo<=r.claimed<=r.hi) and (r.claimed-r.main)*r.sign>0: v+=' / claimed size excluded'
    return v
if __name__=='__main__':
    pd.set_option('display.width',250,'display.max_columns',30,'display.max_rows',99)
    E=prep(d,'ep',it[it.stage=='edge-panel']);samp={'new':E[E.run_date>'2026-11-12'],'dev':E[E['sample']=='v3_dev'],'v2':E[E['sample']=='v2']}
    print({k:(len(v),v.run_date.nunique()) for k,v in samp.items()});res={}
    for k,z in samp.items():
        r=run(z,T+S);res[k]=r
        if k=='new': r['verdict']=r.apply(verdict,axis=1)
        print(f'\n=== {k}');print(r.round(3).to_string(index=False))
    p=res['new'][:len(T)][['test','P']].copy();p['p']=1-p.P;p=p.sort_values('p');m=len(p);p['holm']=np.maximum.accumulate(np.minimum(1,p.p.values*(m-np.arange(m))));print('\nHolm, one-sided\n',p.round(3).to_string(index=False))
    print('\nNov / Dec split of the primary tests')
    for k in('v3_nov','v3_dec'): print(k,E[E['sample']==k].shape[0]);print(run(E[E['sample']==k],T)[['test','main','lo','hi','P','n','days']].round(3).to_string(index=False))
    V=prep(d[d.v3b_pct_signed.notna()],'v3b',it[it.stage=='edge-panel-v3b']);print('\n=== S7 v3b own items and judges',len(V),V.run_date.nunique())
    print(run(V,[t for t in T+S if any(q in t[0] for q in('P2','P3','P4','P5','P6','P7','P8','S3'))])[['test','sign','main','clip','drop3','close','lo','hi','P','n','days']].round(3).to_string(index=False))
    res['new'].to_csv(H+'/results-new.csv',index=False)
    for k,z in samp.items():
        z=setmv(z,'mv_strategy');b=pd.cut(z.panel_pct,[-1,30,50,60,70,80,90,101],right=False,labels=['0-29','30-49','50-59','60-69','70-79','80-89','90-100'])
        print('\nS5 bands',k);print(z.groupby(b,observed=True).agg(n=('ret','size'),days=('run_date','nunique'),mean=('ret','mean'),median=('ret','median'),right=('ret',lambda s:(s>0).mean()),day_removed_scaled=('sr','mean'),close=('ret_close','mean')).round(2).to_string());print('p_up sd',z.pu.std().round(2),'share up',(z.mv>0).mean().round(3),'mean p_up',z.pu.mean().round(1))
        c=pd.cut(z.market_cap_usd,[0,3e8,2e9,1e10,1e13],labels=['<0.3','0.3-2','2-10','>10']);print(z.groupby([z.panel_pct>=60,c],observed=True).ret.agg(['size','mean','median']).round(2).to_string())
