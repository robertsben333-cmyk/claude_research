"""One row per rankable non-US name with an outcome -> intl.csv. Reads repo files only."""
import json, os, csv, glob
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../../..')
J=lambda p: json.load(open(p)) if os.path.exists(p) else {}
mk=J(R+'/dashboard/data/markets.json')['markets']; sb=J(R+'/dashboard/data/scorebord.json')
pan={}   # scorebord: signed panel percentile (computed point in time for runs before 10-15) and prices
for a in sb['agents']:
    if a['stage'].endswith('panel') and 'US' not in a['stage']:
        for c in a['calls']: pan[(a['stage'].split()[0],c['run_date'],c['ticker'])]=c
NAME={'EU':'Europa','JP':'Japan','AU':'Australië','CA':'Canada'}
MEM=['opus5','opus55','sonnet55','fable51']; out=[]; cache={}
for m,v in mk.items():
    for n in v['names']:
        run=f"{R}/{n['run']}"; t=n['ticker']
        if run not in cache:
            d=J(run+'/edge-scores-panel.json'); rs={}
            for p in glob.glob(run+'/*-resolved.json'):
                if 'panel' not in p: rs={x['ticker']:x for x in J(p).get('rows',[])}
            cache[run]=({x['ticker']:x for x in d.get('ranking',[])},rs)
        e=cache[run][0].get(t,{}); r=cache[run][1].get(t,{})
        b=J(f'{run}/baselines/{t}.json'); h=J(f'{run}/hunts/{t}.json'); c=pan.get((NAME[m],n['run_date'],t),{})
        if not n['rankable'] or n['event_occurred'] is False or n['realised_move_pct'] is None: continue
        w=dict(market=m,sub=n['submarket'],date=n['run_date'],ticker=t,session=n['session'],session_unresolved=n['session_unresolved'],version=n['prov_key'],event_occurred=n['event_occurred'],
          move=n['realised_move_pct'],impact=n['impact_sum'],n_findings=n['n_findings'],lean=n['priced_lean_pct'],ru5=n['run_up_5d_pct'],ru20=n['run_up_20d_pct'],
          ru60=(b.get('tape') or {}).get('run_up_60d_pct'),vol20=n['realised_vol_20d_pct'],turnover=n['turnover_usd'],analysts=n['analyst_count'],
          anchor=n['anchor_covered'] if m!='JP' else (n['short_ratio_pct'] or 0)>0,short=n['short_ratio_pct'],
          hist_basis=(b.get('history') or {}).get('basis'),hist_med=(b.get('history') or {}).get('median_abs_move_pct'),exp=(b.get('expected_move') or {}).get('event_move_proxy_pct'),
          industry=n['industry'],spot=n['spot'],buy=c.get('buy'),sell=c.get('sell'),
          h_abs=h.get('abs_move_pct'),h_pup=h.get('p_up'),pvb=h.get('print_vs_bar_pct'),
          pct=(c['score']*c['side'] if c else None),n_members=e.get('n_members'),k=n['panel_consensus_k'],sel=n['panel_selected'],pscore=n['panel_score'],pct_sd=e.get('panel_pct_sd'),
          release=r.get('release_time_jst'),entry_basis=n.get('entry_basis'))
        for q in MEM:
            x=(e.get('members') or {}).get(q) or {}
            w[q]=x.get('impact_sum'); w[q+'_pup']=x.get('p_up'); w[q+'_abs']=x.get('abs_move_pct')
        out.append(w)
with open(H+'/intl.csv','w',newline='') as f:
    c=csv.DictWriter(f,fieldnames=list(out[0])); c.writeheader(); c.writerows(out)
print(len(out))
