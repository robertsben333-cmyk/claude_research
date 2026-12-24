"""One row per stage E-P name with outcome, sealed baseline, every judge, and the v3b / H views on the same name.
Reads only files in this repo. Outcomes come from dashboard/data/ledger.json (names_panel)."""
import json, glob, os, csv
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..')); O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data')
J=lambda p: json.load(open(p)) if os.path.exists(p) else None
led=J(R+'/dashboard/data/ledger.json')
hol=J(R+'/researcher_holistic/analysis/outcomes.json')['rows']
def panel(run,f='edge-scores-panel.json'):
    d=J(f'{run}/{f}') or {}; r=d.get('ranking') or []
    if isinstance(r,dict): r=list(r.values())
    return {x['ticker']:x for x in r if isinstance(x,dict)}
rows=[]; items=[]; cache={}
MEM=['opus5','opus55','sonnet55','fable51']
for n in led['names_panel']:
    run=f"{R}/{n['run']}"; t=n['ticker']; d=n['run_date']
    if run not in cache: cache[run]=(panel(run),panel(run+'-v3b'))
    ep,v3b=cache[run]; e=ep.get(t,{}); v=v3b.get(t,{})
    b=J(f'{run}/baselines/{t}.json') or {}; h=J(f'{run}/hunts/{t}.json') or {}
    tp=b.get('tape') or {}; op=b.get('options') or {}; hi=b.get('history') or {}
    w={k:n.get(k) for k in('run_date','ticker','session','event_date','prompt_version','sector','industry','pending','duplicate_event','traded','panel_pct','panel_side','panel_pct_sd','panel_selected','panel_n_members','mv_open','mv_close','mv_strategy','ret_open','ret_close','ret_strategy','entry_close','strategy_entry_px','trade_ret_pct','dollar_vol','realised_vol_20d','neg_runup','search_state')}
    for k in('market_cap_usd','churn_pct','retail_tilt','shortable','easy_to_borrow'): w[k]=n.get(k)
    s=n.get('panel_side') or 0
    w['panel_pct_signed']=(n['panel_pct'] or 0)*s if n.get('panel_pct') is not None else None
    w.update(run_up_5d=tp.get('run_up_5d_pct'),run_up_20d=tp.get('run_up_20d_pct'),from_52w_high=tp.get('pct_from_52w_high'),expected_move=b.get('expected_move_pct'),
      event_implied=op.get('event_implied_move_pct'),skew=op.get('skew_25d_vol_points'),pcr_oi=op.get('put_call_open_interest_ratio'),atm_iv=op.get('atm_iv_pct'),opt_status=op.get('status'),atm_spread=op.get('atm_spread_frac_of_mid'),
      hist_median_abs=hi.get('median_abs_move_pct'),hist_n=hi.get('n'),last_reaction=((hi.get('moves') or [{}])[0]).get('move_pct'),priced_lean=n.get('priced_lean_pct'),
      searcher_sum=n.get('searcher_impact_sum'),searcher_p_up=h.get('p_up'),searcher_abs=h.get('abs_move_pct'),print_vs_bar=h.get('print_vs_bar_pct'),n_findings=len(h.get('findings') or []),n_rejected=len(h.get('rejected_candidates') or []))
    for m in MEM:
        for pre,src in(('ep',e),('v3b',v)):
            x=((src.get('members') or {}).get(m) or {}) if isinstance(src.get('members'),dict) else {}
            for k in('pct_signed','impact_sum','p_up','abs_move_pct'): w[f'{pre}_{m}_{k}']=x.get(k)
    w['v3b_pct_signed']=v.get('panel_pct_signed')
    for arm in('evolving','control'):
        x=hol.get(f'{d}/{arm}/{t}') or {}; w[f'h_{arm}_p_up']=x.get('p_up'); w[f'h_{arm}_ver']=x.get('playbook_version'); w[f'h_move']=x.get('move_pct') if x else w.get('h_move')
    rows.append(w)
    for i,f in enumerate(h.get('findings') or []): items.append(dict(run_date=d,ticker=t,i=i,**{k:v2 for k,v2 in f.items()}))
os.makedirs(O,exist_ok=True)
with open(O+'/panel.csv','w',newline='') as f:
    c=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r))); c.writeheader(); c.writerows(rows)
with open(O+'/findings.jsonl','w') as f:
    for x in items: f.write(json.dumps(x)+'\n')
print(len(rows),len(items))
