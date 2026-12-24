"""Shared loader for the exits track.

Reads the ledger's price grid for the rows in panel_discovery.csv only; December rows are
dropped on load, before anything is computed.

CLOCK REPAIR. researcher_us/scripts/edge_exit.py line 52 hard-codes ET = UTC-4, so every bar
time in the ledger is one hour too late from 2026-11-02 (a bar labelled 10:00 traded at 09:00
New York). `mv_open` on those reaction days is therefore an 08:30 pre-market print whenever the
stock traded then. This loader shifts the grid back by one hour. The scorebord's frozen entry and
exit (the static window, `mv_strategy`) use a real New York clock and are right.
True open: amc = the frozen exit. bmo from 2026-11-02 = proxy, the 09:25 five-minute bar's close
(ledger `mv_m60`); `open_basis` says which."""
import csv, json, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, '../../../../..'))
# The verifier can point the same code at the holdout: EXITS_CSV, EXITS_START, EXITS_END.
CSV = os.environ.get('EXITS_CSV', HERE + '/../../data/panel_discovery.csv')
START, END, EST = os.environ.get('EXITS_START', '2026-10-14'), os.environ.get('EXITS_END', '2026-11-30'), '2026-11-02'
OFF = {'08:00': 16, '09:00': 17, '10:00': 18, '11:00': 19, '12:00': 20, '13:00': 21, '14:00': 22, '15:00': 23}
AH = {'17:00': 1, '18:00': 2, '19:00': 3, '20:00': 4}
TIMES = ['17:00', '18:00', '19:00', '20:00', '08:00', '09:00', 'open', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00', 'close']

def f(x):
    try: v = float(x); return v if math.isfinite(v) else None
    except (TypeError, ValueError): return None

def load(verbose=False):
    disc = {(r['run_date'], r['ticker']): r for r in csv.DictReader(open(CSV))}
    led = json.load(open(R + '/dashboard/data/ledger.json'))['names_panel']
    out, drop, fixed = [], [], 0
    for n in led:
        k = (n['run_date'], n['ticker'])
        if not START <= n['run_date'] <= END or k not in disc or n.get('duplicate_event'): continue
        d = disc[k]; e = f(n['strategy_entry_px']); c = f(n['entry_close']); s = n['panel_side']
        if not e or not c or not s: continue
        if abs(e / c - 1) > .3: drop.append(k); continue          # split applied after the freeze
        est_e, est_r = n['run_date'] >= EST, n['reaction_date'] >= EST
        H = {float(a): b for a, b in (n.get('hourly_move') or {}).items()}
        en = n.get('enpx') or {}
        early = bool(est_e and en.get('1330') and en.get('1430') and abs(e / en['1330'] - 1) < 1e-5 and abs(e / en['1430'] - 1) > 1e-5)
        if early: e = en['1430']; fixed += 1                       # frozen from the ledger's shifted clock
        m = lambda mv: None if mv is None else (c * (1 + mv / 100) / e - 1) * 100
        p = {t: m(H.get(o + (1 if est_r else 0))) for t, o in OFF.items()}
        p.update({t: m(H.get(o + (1 if est_e else 0))) if o + est_e <= 4 else None for t, o in AH.items()})
        p['close'] = m(n.get('mv_close')); x = f((n.get('px') or {}).get('strategy'))
        basis = 'true'
        if n['session'] == 'amc': p['open'] = (x / e - 1) * 100 if x else None; p['static'] = p['open']
        else:
            p['open'] = m(n.get('mv_open'))
            if est_r: p['open'] = m(n.get('mv_m60')); basis = 'proxy_0925'
            p['static'] = p['13:00'] if early or not x else (x / e - 1) * 100
        op = p['open']; gap = None if op is None else ((1 + op / 100) * e / c - 1) * 100
        out.append(dict(day=n['run_date'], react=n['reaction_date'], t=n['ticker'], ses=n['session'], side=s, pct=n['panel_pct'],
            sample=d['sample'], v='v2' if d['sample'] == 'v2' else 'v3', p=p, entry=e, entry_close=c, open_basis=basis, est=est_r,
            gap=gap, dv=f(d['dollar_vol']), cap=f(d['market_cap_usd']), em=f(d['expected_move']), raw_mv_open=f(d['mv_open']),
            pm25=m(n.get('mv_m60')) if est_r else m(n.get('mv_pre_open')), vol=f(d['realised_vol_20d'])))
    if verbose: print('dropped (split):', drop, '| entries re-timed 12:30 -> 13:30:', fixed)
    return out

def boot(vals, days, B=4000, seed=7):
    """Mean over names, with a bootstrap that resamples whole run days, and robust checks."""
    v = np.array(vals, float); d = np.array(days)
    if len(v) == 0: return dict(n=0, days=0)
    u, inv = np.unique(d, return_inverse=True)
    S = np.bincount(inv, v); N = np.bincount(inv).astype(float)
    rng = np.random.default_rng(seed); ix = rng.integers(0, len(u), (B, len(u)))
    m = S[ix].sum(1) / N[ix].sum(1)
    o = np.argsort(-np.abs(v)); drop = v[o[3:]] if len(v) > 6 else v
    mu = v.mean(); g = len(u); se = math.sqrt(((S - N * mu) ** 2).sum() * g / max(g - 1, 1)) / N.sum() if g > 1 else float('nan')
    return dict(n=len(v), days=g, mean=mu, lo=np.percentile(m, 2.5), hi=np.percentile(m, 97.5), t=mu / se if se else float('nan'),
                med=float(np.median(v)), drop3=float(drop.mean()), pos=float((v > 0).mean()), sd=float(v.std(ddof=1)) if len(v) > 1 else float('nan'))

def show(tag, b):
    if b['n'] < 3: print(f"{tag:<50} n={b['n']}"); return
    print(f"{tag:<50} n={b['n']:>3} d={b['days']:>2} mean {b['mean']:+6.2f} [{b['lo']:+6.2f},{b['hi']:+6.2f}] t {b['t']:+5.2f} med {b['med']:+6.2f} drop3 {b['drop3']:+6.2f} >0 {b['pos']*100:3.0f}% sd {b['sd']:5.1f}")
