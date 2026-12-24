"""Rebuilds, per common name, everything the registered measures and leads need. Imported by the other scripts."""
import json, sys, statistics as st
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT/'researcher_us/scripts'))
import v3b_compare as V
MEM = ['opus5', 'opus55', 'sonnet55', 'fable51']
# traded window from scorebord-frozen.json (real New York clock): the ledger's mv_strategy is an hour off from 2026-11-02
FROZEN = json.loads((ROOT/'dashboard/data/scorebord-frozen.json').read_text())
cache = json.loads((HERE/'moves-cache.json').read_text())
panel = pd.read_csv(HERE.parents[1]/'data/panel_all.csv').set_index(['run_date', 'ticker'])
def load(common=True):
    """common=True: names both stages ranked. False: every name v3b ranked (the leads run on v3b's own runs)."""
    out, items = [], []
    for day, ep, v3 in V.day_runs():
        A, B, JJ = V.rows_of(ep), V.rows_of(v3), V.judge_files(v3)
        eps = {r['ticker']: r for r in (V.load(v3/'edge-scores-panel-epscale.json') or {}).get('ranking') or []}
        packs = {}
        for f in (v3/'panel').glob('packs*.json'):
            for p in json.loads(f.read_text()): packs[p['id'].split('/')[-1]] = p
        for t in sorted(set(A) & set(B) if common else B):
            b = V.load(v3/'baselines'/f'{t}.json') or {}; be = V.load(ep/'baselines'/f'{t}.json') or {}
            mv = cache.get(f"{b.get('event_date')}|{b.get('session')}|{t}"); em = b.get('expected_move_pct')
            if mv is None: continue
            q = panel.loc[(day, t)] if (day, t) in panel.index else {}
            r = dict(day=day, ticker=t, session=b.get('session'), event=b.get('event_date'), move=mv, em=em, em_ep=be.get('expected_move_pct'),
                     scaled=round(mv/em, 3) if em else None, strat=(FROZEN.get(f'{day}|{t}') or {}).get('move'), strat_ledger=q.get('mv_strategy') if len(q) else None,
                     dollar_vol=q.get('dollar_vol') if len(q) else None)
            for s, R in (('ep', A), ('v3b', B)):
                x = R.get(t) or {}; m = x.get('members') or {}
                pu = [m[k].get('p_up') for k in m if m[k].get('p_up') is not None]
                r.update({f'{s}_pct': x.get('panel_pct'), f'{s}_signed': x.get('panel_pct_signed'), f'{s}_side': x.get('side') or 0,
                          f'{s}_full': x.get('n_members') == 4, f'{s}_pup': st.fmean(pu) if pu else None,
                          f'{s}_pup_sd': st.pstdev(pu) if len(pu) > 1 else None})
                for k in MEM:
                    r[f'{s}_{k}'] = (m.get(k) or {}).get('pct_signed'); r[f'{s}_{k}_imp'] = (m.get(k) or {}).get('impact_sum'); r[f'{s}_{k}_pup'] = (m.get(k) or {}).get('p_up')
            r['v3b_epscale'] = (eps.get(t) or {}).get('panel_pct_signed')
            ev, pc = [], []
            for o in JJ.get(t, []):
                p = o.get('parts') or {}
                try:
                    a = float(p['p_clears_real_bar'])/100; ev.append(a*float(p['move_if_clears_pct'])+(1-a)*float(p['move_if_misses_pct'])); pc.append(a*100)
                except (KeyError, TypeError, ValueError): pass
            r['parts'] = st.fmean(ev) if ev else None; r['p_clears'] = st.fmean(pc) if pc else None
            E = (packs.get(t) or {}).get('evidence') or []; w = {}
            for o in JJ.get(t, []):
                for f in o.get('findings') or []:
                    try: w[int(f['i'])] = w.get(int(f['i']), 0)+float(f['expected_impact_pct'])/len(JJ[t])
                    except (KeyError, TypeError, ValueError): pass
            for i, x in w.items():
                e = E[i] if 0 <= i < len(E) else {}
                items.append(dict(day=day, ticker=t, i=i, w=x, type=e.get('evidence_type') or 'untagged', link=e.get('link'), kind=e.get('kind')))
            out.append(r)
    return pd.DataFrame(out), pd.DataFrame(items)
