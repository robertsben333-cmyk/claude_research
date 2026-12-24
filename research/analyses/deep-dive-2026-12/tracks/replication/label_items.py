"""Outcome-free: label stage E-P findings with v3b's evidence types; write items.csv (one row per judged item, both stages)."""
import warnings; warnings.filterwarnings("ignore")
import json,glob,os,re,numpy as np,pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline,make_union
from sklearn.model_selection import GroupKFold,cross_val_predict
from sklearn.metrics import classification_report
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../../..')
MEM=['opus5','opus55','sonnet55','fable51']
def load(st):
    out=[]
    for run in sorted(glob.glob(f'{R}/research/2026/1[012]/*/{st}')):
        d=run.split('/')[-2]; J={}
        for m in MEM:
            for p in glob.glob(f'{run}/panel/{m}*.json'):
                try: x=json.load(open(p))
                except Exception: continue
                for n in (x if isinstance(x,list) else x.get('names',x.get('verdicts',[]))):
                    t=n['id'].split('/')[-1]
                    for f in n.get('findings') or []: J[(t,f['i'],m)]=f.get('expected_impact_pct') or 0
        for p in glob.glob(run+'/hunts/*.json'):
            try: h=json.load(open(p))
            except Exception: continue
            t=os.path.basename(p)[:-5]
            for i,f in enumerate(h.get('findings') or []):
                v=[J.get((t,i,m),0) for m in MEM]
                out.append(dict(stage=st,run_date=d,ticker=t,i=i,etype=f.get('evidence_type'),lands_on=f.get('lands_on'),judged=float(np.mean(v)),searcher=f.get('expected_impact_pct'),
                  text=f"{f.get('finding','')} LANDS_{f.get('lands_on')} {f.get('why_not_priced','')} {f.get('reaction_history_on_this_line','')}"))
    return pd.DataFrame(out)
a=load('edge-panel-v3b');b=load('edge-panel');a=a[a.etype.notna()]
mk=lambda:make_pipeline(make_union(TfidfVectorizer(ngram_range=(1,2),min_df=3,sublinear_tf=True,max_features=40000)),LogisticRegression(C=8,max_iter=400,class_weight='balanced'))
g=a.ticker+a.run_date
cv=cross_val_predict(mk(),a.text,a.etype,groups=g,cv=GroupKFold(4),n_jobs=4)
print('v3b tagged items',len(a),'CV accuracy',round((cv==a.etype).mean(),3));print(classification_report(a.etype,cv,digits=2,zero_division=0))
b['etype']=mk().fit(a.text,a.etype).predict(b.text)
x=pd.concat([a,b]);x['sample_text']=x.text.str[:140];x.drop(columns='text').to_csv(H+'/items.csv',index=False)
print(b.etype.value_counts(normalize=True).round(3).to_string());print('judged weight zero in E-P items:',round((b.judged==0).mean(),3))
