"""Evidence features, one row per stage E-P name. Discovery only by default (run days up to 2026-11-30).
build('discovery') is the only call used in the exploration; build('holdout') is for the verifier, once."""
import json,re,os,sys,glob
import numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'../../data'); R=os.path.abspath(os.path.join(H,'../../../../..'))
MEM=['opus5','opus55','sonnet55','fable51']
LINES=['reported_quarter','guidance','positioning','other','financing','capital_return','one_off']
PRIM=re.compile(r'sec\.gov|q4cdn|businesswire|globenewswire|prnewswire|newswire\.com|investorroom|//ir\.|//investors?\.|//news\.|newsroom|clinicaltrials\.gov|federalreserve\.gov|eia\.gov|stlouisfed|stats\.gov|\.gov/|webdisclosure')
AGG=re.compile(r'finviz|marketbeat|webull|equibles|stockanalysis|fintel|tradingkey|trefis|tikr|stocktwits|panabee|quiverquant|altindex|chartmill|gurufocus|barchart|allmind|itiger|tipranks|insidertrades')
HEDGE=re.compile(r'\b(may|might|could|likely|probabl\w+|plausibl\w+|suggest\w*|inference|proxy|unconfirmed|unclear|appears?|implies)\b',re.I)
PRICED=re.compile(r'largely priced|mostly priced|partly priced|fully priced|already priced|in the price|largely in the|public since|already public|is public|well known|widely',re.I)
UNPR=re.compile(r'if (the market|it were|this were|that were|consensus|investors|shorts)|not in (the )?consensus|no (analyst|estimate|coverage)|has not (moved|been)|not reflected|unmodell?ed',re.I)
CONF=re.compile(r'conflict\w*|contradict\w*|points? the other way|disagree\w*|disputed|against (it|this)|opposite',re.I)
SHARED=re.compile(r'share[sd]? (one|the|a) |same (document|filing|source|release|10-Q|transcript|call|page|note)|\bnone\b|not independent',re.I)
CF=re.compile(r'expected|consensus|whisper|run-up|priced|stretched|target',re.I)
NUM=re.compile(r'\d[\d,.]*')
def pdate(s,run):
    m=re.search(r'(20\d\d)-(\d\d)-(\d\d)',s or '')
    if m: t=m.group(0)
    else:
        m=re.search(r'(20\d\d)-(\d\d)',s or '')
        if not m: return np.nan
        t=m.group(0)+'-15'
    try: a=(pd.Timestamp(run)-pd.Timestamp(t)).days
    except Exception: return np.nan
    return max(a,0) if a>-5 else np.nan
def rows(which):
    """which='discovery' reads panel_discovery.csv. 'holdout' reads panel_all.csv and keeps December only."""
    if which=='discovery': p=pd.read_csv(f'{D}/panel_discovery.csv'); assert p.run_date.max()<='2026-11-30'
    elif which=='holdout': p=pd.read_csv(f'{D}/panel_all.csv'); p=p[p.run_date>='2026-12-01'].reset_index(drop=True)
    else: raise SystemExit(which)
    p=p[(~p.pending.astype(bool))&(~p.duplicate_event.astype(bool))&p.mv_strategy.notna()].reset_index(drop=True)
    return p
def build(which='discovery'):
    p=rows(which); keys=set(zip(p.run_date,p.ticker)); F={}
    for l in open(f'{D}/findings.jsonl'):
        x=json.loads(l); k=(x['run_date'],x['ticker'])
        if k in keys: F.setdefault(k,[]).append(x)
    J={}; notes={}; rej={}
    for d in p.run_date.unique():
        base=f"{R}/research/{d[:4]}/{d[5:7]}/{d}/edge-panel"
        for m in MEM:
            o=[]
            for f in sorted(glob.glob(f'{base}/panel/{m}.json')+glob.glob(f'{base}/panel/{m}[-_.]*.json')):  # a big day has split packs
                v=json.load(open(f)); o+=v if isinstance(v,list) else next(u for u in v.values() if isinstance(u,list))
            for r in o:
                t=r['id'].split('/')[-1]; notes.setdefault((d,t),{})[m]=r.get('note') or ''
                J.setdefault((d,t),{})[m]={int(q['i']):float(q.get('expected_impact_pct') or 0) for q in r.get('findings') or [] if q.get('i') is not None}
        for t in p[p.run_date==d].ticker:
            f=f'{base}/hunts/{t}.json'
            if os.path.exists(f):
                h=json.load(open(f)); rej[(d,t)]=(h.get('rejected_candidates') or [],h.get('outside_window') or [],h.get('searched_and_found_nothing') or [])
    # scale of a move: sealed expected move, else 1.6x the median past reaction, else 3 daily sds; floored at 2
    em=p.expected_move.fillna(1.6*p.hist_median_abs).fillna(3*p.realised_vol_20d/np.sqrt(252)).fillna(8).clip(lower=2)
    out=[]
    for r,s in zip(p.itertuples(),em):
        k=(r.run_date,r.ticker); fs=F.get(k,[]); js=J.get(k,{}); n=len(fs); w=dict(scale=s)
        A=np.array([[js[m].get(i,0.) for i in range(n)] for m in js]) if js and n else np.zeros((1,max(n,1)))
        z=A.mean(0); srch=np.array([float(x['expected_impact_pct'] or 0) for x in fs]) if n else np.zeros(1)
        if n==0: fs=[]; z=np.zeros(0); srch=np.zeros(0); A=np.zeros((1,0))
        a=np.abs(z); tot=a.sum()+1e-9
        T=[x['finding'] for x in fs]; W=[x['why_not_priced'] or '' for x in fs]; I=[x['independence'] or '' for x in fs]; HR=[x['reaction_history_on_this_line'] or '' for x in fs]
        ln=np.array([x['lands_on'] for x in fs]); src=[x['source'] or '' for x in fs]
        prim=np.array([bool(PRIM.search(q)) for q in src],bool); agg=np.array([bool(AGG.search(q)) for q in src],bool)
        age=np.array([pdate(x['source_date'],r.run_date) for x in fs],float)
        num=np.array([len(NUM.findall(q)) for q in T],float); L=np.array([len(q.split()) for q in T],float)
        hed=np.array([len(HEDGE.findall(q+' '+v)) for q,v in zip(T,W)],float)
        pri=np.array([bool(PRICED.search(q)) for q in W],bool); unp=np.array([bool(UNPR.search(q)) for q in W],bool)
        con=np.array([bool(CONF.search(q+' '+v)) for q,v in zip(I,W)],bool); sha=np.array([bool(SHARED.search(q)) or len(q)<25 for q in I],bool)
        exq=np.array([bool(CF.search(q)) for q in T],bool)
        wid=np.array([float(x['impact_high_pct'] or 0)-float(x['impact_low_pct'] or 0) for x in fs]); 
        skewr=np.array([(float(x['impact_high_pct'] or 0)+float(x['impact_low_pct'] or 0))/2-float(x['expected_impact_pct'] or 0) for x in fs])
        net=lambda m:float(z[m].sum()) if n else 0.
        side=r.panel_side or 1; mx=np.argmax(a) if n else None
        # signed features (S_): positive should mean up
        w['S_judge_net']=net(np.ones(n,bool))
        for q in LINES: w['S_line_'+q]=net(ln==q) if n else 0.
        w.update(S_primary=net(prim),S_secondary=net(~prim),S_aggregator=net(agg),S_fresh14=net(age<=14),S_mid=net((age>14)&(age<=60)),S_old60=net(age>60),
          S_numeric=net((num/np.maximum(L,1))>=.21),S_wordy=net((num/np.maximum(L,1))<.21),S_unpriced=net(unp),S_priced=net(pri),S_conflict=net(con),S_indep=net(~sha),S_shared=net(sha),
          S_count=float(np.sign(z)[a>.05].sum()) if n else 0.,S_countfrac=float((z>.05).sum()-(z<-.05).sum())/max(n,1),S_max=float(z[mx]) if n else 0.,S_exmax=float(z.sum()-z[mx]) if n else 0.,
          S_searcher_minus_judges=float(srch.sum()-z.sum()),S_tailskew=float(skewr.sum()),S_expect_words=net(exq),S_print_vs_bar=r.print_vs_bar if r.print_vs_bar==r.print_vs_bar else 0.)
        # quality features (Q_): do they tell when the panel's side is right
        on=(np.sign(z)==side)
        hv=lambda b:float((a*b).sum()/tot)
        w.update(Q_primary=hv(prim),Q_aggregator=hv(agg),Q_age=float(np.nansum(a*np.nan_to_num(age,nan=45))/tot),Q_fresh14=hv(age<=14),Q_numeric=float((a*num/np.maximum(L,1)).sum()/tot),Q_numcount=float(num.sum()),
          Q_onesided=float(abs(z.sum())/tot),Q_against=float((a*~on).sum()),Q_conflict=hv(con),Q_shared=hv(sha),Q_hedge=float(hed.sum()/max(L.sum(),1)),Q_priced=hv(pri),Q_unpriced=hv(unp),
          Q_nfind=float(n),Q_top_share=float(a.max()/tot) if n else 0.,Q_width=float((a*wid).sum()/tot),Q_item_disp=float(A.std(0).sum()/tot) if n else 0.,Q_words=float(L.sum()),
          Q_searcher_agrees=float(np.sign(srch.sum())==side),Q_history_known=hv(np.array([bool(re.search(r'[+-]\d',q)) for q in HR],bool)),
          Q_rejected=float(len(rej.get(k,([],[],[]))[0])),Q_nothing=float(len(rej.get(k,([],[],[]))[2])),Q_outside=float(len(rej.get(k,([],[],[]))[1])),
          Q_nsources=float(len(set(src))),Q_note_hedge=float(np.mean([len(re.findall(r'\b(but|against|offset|temper\w*|balanced|however|though|mixed|cap\w*|limits?)\b',q,re.I)) for q in notes.get(k,{}).values()] or [0])))
        for q in LINES[:5]: w['Q_sh_'+q]=hv(ln==q) if n else 0.
        w['text']=' \n '.join(T); w['wnp']=' \n '.join(W); w['notes']=' \n '.join(notes.get(k,{}).values())
        w['pos_text']=' \n '.join(q for q,v in zip(T,z) if v>0.05); w['neg_text']=' \n '.join(q for q,v in zip(T,z) if v<-0.05)
        out.append(w)
    q=pd.concat([p,pd.DataFrame(out)],axis=1)
    q['y']=(q.mv_strategy/q.scale).clip(-3,3); q['yc']=(q.mv_close/q.scale).clip(-3,3)
    q['yd']=q.y-q.groupby('run_date').y.transform('mean'); q['ycd']=q.yc-q.groupby('run_date').yc.transform('mean')
    q['P']=q.panel_pct_signed; q['ret_dm']=q.panel_side*q.yd; q['raw_dm']=q.panel_side*(q.mv_strategy-q.groupby('run_date').mv_strategy.transform('mean'))
    return q
if __name__=='__main__':
    q=build(); q.to_pickle(sys.argv[1] if len(sys.argv)>1 else '/tmp/evfeat.pkl')
    c=[x for x in q if x[:2] in('S_','Q_')]; pd.set_option('display.width',200); print(q[c].describe().T.round(2).to_string()); print(q[['S_judge_net','P']].corr('spearman'), len(q))
