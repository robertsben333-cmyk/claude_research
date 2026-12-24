"""FROZEN TESTS, for the verifier, to be run once: `python3 holdout.py december`.
Without the argument it rehearses on v3_nov (which was part of the exploration, so that output is not evidence).
F1 At panel_pct>=60: names with at most 7 filed searcher findings (hunts/<T>.json `findings`) minus names with 8 or more, mean ret_strategy.
   Predicted sign +. PASS = gap > 0 and the lower end of the two-sided 80% day-bootstrap interval > 0 (one-sided 10%).
F2 All names: searcher's own impact sum has the panel's sign, minus not, mean day-demeaned side return. Predicted +. Same PASS.
F3 Null: TF-IDF ridge (alpha 1, findings text -> panel right?), trained on discovery, within-day rho given panel_pct. Predicted inside +-0.15.
F4 Null: slope per judged point, primary minus secondary sources. Predicted interval contains 0."""
import sys,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from features import build
from analyse_lib import wr,resid
from sklearn.feature_extraction.text import TfidfVectorizer
rng=np.random.default_rng(12); q=build()
if sys.argv[1:]==['december']: tr,te=q,build('holdout')
else: tr,te=q[q['sample']!='v3_nov'],q[q['sample']=='v3_nov']; print('REHEARSAL on v3_nov, not evidence')
def gap(d,m,c):
    t=pd.DataFrame(dict(g=d.run_date,a=d[c]*m,na=m*1.,b=d[c]*~m,nb=(~m)*1.)).groupby('g').sum().to_numpy(); s=t[rng.integers(0,len(t),(10000,len(t)))].sum(1); f=lambda s:s[...,0]/s[...,1]-s[...,2]/s[...,3]
    return f(t.sum(0)),np.nanpercentile(f(s),[10,90]),np.nanpercentile(f(s),[2.5,97.5])
def show(n,d,m,c):
    g,l80,l95=gap(d,m,c); a,b=d[c][m],d[c][~m]; tr3=lambda x:x[x.abs().rank(ascending=False)>3].mean()
    print(f'{n}: yes n {len(a)} mean {a.mean():+.2f} median {a.median():+.2f} drop3 {tr3(a):+.2f} right {(a>0).mean():.0%} | no n {len(b)} mean {b.mean():+.2f} median {b.median():+.2f} drop3 {tr3(b):+.2f} right {(b>0).mean():.0%} | {d.run_date.nunique()} days | gap {g:+.2f} 80% [{l80[0]:+.2f},{l80[1]:+.2f}] 95% [{l95[0]:+.2f},{l95[1]:+.2f}] PASS {bool(g>0 and l80[0]>0)}')
h=te[te.panel_pct>=60]; show('F1',h,h.n_findings<=7,'ret_strategy'); show('F2',te,te.Q_searcher_agrees==1,'raw_dm')
v=TfidfVectorizer(token_pattern=r'(?u)\b[a-z]{3,}\b',ngram_range=(1,2),min_df=8,max_df=.6,sublinear_tf=True,stop_words='english'); A=v.fit_transform(tr.text); B=v.transform(te.text); y=tr.ret_dm.to_numpy()
p=(B@A.T).toarray()@np.linalg.solve((A@A.T).toarray()+np.eye(len(y)),y-y.mean()); g=te.run_date.reset_index(drop=True); C=[wr(te.panel_pct.reset_index(drop=True),g)]
a,b=resid(wr(pd.Series(p),g),C),resid(wr(te.ret_dm.reset_index(drop=True),g),C); ii=[np.where(g==k)[0] for k in g.unique()]; f=lambda i:(a[i]*b[i]).sum()/np.sqrt((a[i]**2).sum()*(b[i]**2).sum())
B_=[f(np.concatenate([ii[k] for k in rng.integers(0,len(ii),len(ii))])) for _ in range(2000)]; print(f'F3: rho {f(np.arange(len(a))):+.3f} 95% {np.percentile(B_,[2.5,97.5]).round(3)}')
X=np.column_stack([te.S_primary/te.scale,te.S_secondary/te.scale]); X=X-pd.DataFrame(X).groupby(te.run_date.to_numpy()).transform('mean').to_numpy(); y=te.yd.to_numpy(); f=lambda i:(lambda w:w[0]-w[1])(np.linalg.lstsq(X[i],y[i],rcond=None)[0])
B_=[f(np.concatenate([ii[k] for k in rng.integers(0,len(ii),len(ii))])) for _ in range(2000)]; print(f'F4: primary minus secondary slope {f(np.arange(len(y))):+.2f} 95% {np.percentile(B_,[2.5,97.5]).round(2)}')
