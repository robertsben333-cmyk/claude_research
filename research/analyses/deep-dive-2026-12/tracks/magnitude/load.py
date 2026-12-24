"""Discovery rows + the option fields build_dataset.py leaves out. Reads run folders dated <= 2026-11-30 ONLY."""
import json,os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'../../data'); R=os.path.abspath(os.path.join(H,'../../../../..'))
MEM=['opus5','opus55','sonnet55','fable51']
def load(csv='panel_discovery.csv',last='2026-11-30'):
    d=pd.read_csv(f'{D}/{csv}'); d=d[d.run_date<=last].copy(); ex=[]
    for r in d.itertuples():
        y,m,_=r.run_date.split('-'); p=f'{R}/research/{y}/{m}/{r.run_date}/edge-panel/baselines/{r.ticker}.json'
        b=json.load(open(p)) if os.path.exists(p) else {}
        o=b.get('options') or {}; t=b.get('tape') or {}
        ex.append(dict(spot=t.get('spot'),strike=o.get('atm_strike'),expiry=o.get('expiry'),dte=o.get('days_to_expiry'),straddle=o.get('straddle_implied_move_pct'),toi=o.get('total_open_interest'),em_basis=b.get('expected_move_basis'),as_of=b.get('as_of_utc'),oval=b.get('options_as_of_valid')))
    d=pd.concat([d.reset_index(drop=True),pd.DataFrame(ex)],axis=1)
    d['A']=d.mv_close.abs(); d['As']=d.mv_strategy.abs()
    d['judge']=np.exp(np.log(d[[f'ep_{m}_abs_move_pct' for m in MEM]]).mean(axis=1))
    d['rvd']=d.realised_vol_20d/np.sqrt(252)
    d['imp']=d.event_implied.where(d.event_implied>0); d['strad']=d.straddle.where(d.straddle>0)
    d['hmed']=d.hist_median_abs.where(d.hist_median_abs>0)
    return d
