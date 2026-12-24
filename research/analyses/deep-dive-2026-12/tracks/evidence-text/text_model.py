"""TF-IDF / structured ridge, walk-forward by run day: train on every earlier day, predict the day. Scored on v3 days only.
Placebo: training labels shuffled within day (200x), same kernels. Positive control: the same text predicting the panel score."""
import numpy as np,pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.preprocessing import normalize
from features import build
from analyse_lib import wr,resid
rng=np.random.default_rng(11); NP=200
q=build().sort_values('run_date',kind='stable').reset_index(drop=True); q['absm']=(q.mv_strategy.abs()/q.scale).clip(upper=3); q['absm']-=q.groupby('run_date').absm.transform('mean')
days=sorted(q.run_date.unique()); idx={d:np.where(q.run_date==d)[0] for d in days}; v3d=sorted(q[q['sample']!='v2'].run_date.unique())
S=[c for c in q if c.startswith('S_')]; Q=[c for c in q if c.startswith('Q_')]
CV={}
def counts(col):
    """Token counts once for all names; which words are kept and their idf use the training days only (tfidf below)."""
    if col not in CV:
        if 'voc' not in CV or col not in('pos_text','neg_text'):
            v=CountVectorizer(token_pattern=r'(?u)\b[a-z]{3,}\b',ngram_range=(1,2),min_df=8,stop_words='english'); v.fit(q['text' if col in('pos_text','neg_text') else col])
            if col in('pos_text','neg_text'): CV['voc']=v
        else: v=CV['voc']
        CV[col]=v.transform(q[col]).tocsr()
    return CV[col]
def tfidf(M,tr):
    df=np.asarray((M[tr]>0).sum(0)).ravel(); keep=np.where((df>=8)&(df<=.6*len(tr)))[0]; return keep,np.log((1+len(tr))/(1+df[keep]))+1
def weigh(M,i,keep,idf):
    X=M[i][:,keep].astype(float); X.data=1+np.log(X.data); return normalize(X.multiply(idf).tocsr())
def rep_text(col):
    def f(tr,te): M=counts(col); k,w=tfidf(M,tr); return weigh(M,tr,k,w),weigh(M,te,k,w)
    return f
def signed(tr,te):
    a,b,M=counts('pos_text'),counts('neg_text'),counts('text'); k,w=tfidf(M,tr); g=lambda i:weigh(a,i,k,w)-weigh(b,i,k,w); return g(tr),g(te)
def struct(cols):
    def f(tr,te):
        X=np.column_stack([wr(q[c].fillna(q[c].median()),q.run_date) for c in cols])*2/np.sqrt(len(cols)); return X[tr],X[te]
    return f
def kern(f,first=v3d[0]):
    out=[]
    for d in v3d:
        te=idx[d]; tr=np.concatenate([idx[e] for e in days if e<d]); a,b=f(tr,te); K=a@a.T; k=b@a.T
        out.append((tr,te,np.asarray(K.todense()) if hasattr(K,'todense') else K,np.asarray(k.todense()) if hasattr(k,'todense') else k))
    return out
def solve(ks,al): return [(tr,te,k@np.linalg.inv(K+al*np.eye(len(tr)))) for tr,te,K,k in ks]
def predict(H,y):
    p=np.full(len(q),np.nan)
    for tr,te,h in H: p[te]=h@(y[tr]-y[tr].mean())
    return p
def predict_many(H,Y):
    P=np.full(Y.shape,np.nan)
    for tr,te,h in H: P[te]=h@(Y[tr]-Y[tr].mean(0))
    return P
v3=np.where(q['sample']!='v2')[0]; g=q.run_date.iloc[v3].reset_index(drop=True)
def score(p,y,ctrl):
    a=wr(pd.Series(p[v3]),g); b=wr(pd.Series(y[v3]),g)
    C=[wr(q[ctrl].iloc[v3].reset_index(drop=True),g)] if ctrl else None
    if C: a,b=resid(a,C),resid(b,C)
    return float((a*b).sum()/np.sqrt((a**2).sum()*(b**2).sum())),a,b
def boot(a,b):
    ii=[np.where(g==d)[0] for d in g.unique()]; r=[]
    for _ in range(1000):
        i=np.concatenate([ii[k] for k in rng.integers(0,len(ii),len(ii))]); r.append((a[i]*b[i]).sum()/np.sqrt((a[i]**2).sum()*(b[i]**2).sum()))
    return np.percentile(r,[2.5,97.5]).round(3)
arms=[('findings text','yd','P',rep_text('text')),('signed text (up items minus down items)','yd','P',signed),('judge notes','yd','P',rep_text('notes')),
      ('structured S_ features + panel','yd','P',struct(S+['P'])),
      ('findings text','ret_dm','panel_pct',rep_text('text')),('why-not-priced text','ret_dm','panel_pct',rep_text('wnp')),('judge notes','ret_dm','panel_pct',rep_text('notes')),('structured Q_ features','ret_dm','panel_pct',struct(Q+['panel_pct'])),
      ('findings text','absm','panel_pct',rep_text('text')),('structured Q_ features','absm','panel_pct',struct(Q+['panel_pct']))]
print(f'{len(v3)} names, {len(v3d)} days scored; {len(arms)} arms x 2 penalties')
res=[]
for name,t,c,f in arms:
    ks=kern(f); y=q[t].to_numpy(float)
    for al in (1.,10.):
        H=solve(ks,al); p=predict(H,y); r0,_,_=score(p,y,None); r,a,b=score(p,y,c); lo,hi=boot(a,b)
        Y=np.repeat(y[:,None],NP,1)
        for i in idx.values():
            for n_ in range(NP): Y[i,n_]=y[rng.permutation(i)]
        A=pd.DataFrame(predict_many(H,Y)[v3]); rk=A.groupby(g).rank().to_numpy(); sz=g.map(g.value_counts()).to_numpy()[:,None]; A=(rk-(sz+1)/2)/sz
        C=wr(q[c].iloc[v3].reset_index(drop=True),g)[:,None]; A=A-C*((C*A).sum(0)/(C**2).sum()); N=(A*b[:,None]).sum(0)/np.sqrt((A**2).sum(0)*(b**2).sum())
        res.append(dict(input=name,target=t,alpha=al,rho=round(r0,3),rho_given_panel=round(r,3),lo=lo,hi=hi,placebo_mean=round(np.mean(N),3),placebo_sd=round(np.std(N),3),p_one_sided=round((np.sum(np.array(N)>=r)+1)/(NP+1),3)))
        if t=='yd' and al==1. and name=='findings text':
            s=np.sign(p[v3]); print('sign right (text model, day-demeaned move):',(s==np.sign(y[v3])).mean().round(3))
R=pd.DataFrame(res); pd.set_option('display.width',240); print(R.to_string(index=False)); print('best of',len(R),'p =',R.p_one_sided.min())
y=q.P.to_numpy(float); print('\npositive control, target = the panel score itself')
for n,f in(('findings text',rep_text('text')),('signed text',signed),('judge notes',rep_text('notes'))): print(n,'rho',round(score(predict(solve(kern(f),1.),y),y,None)[0],3))
