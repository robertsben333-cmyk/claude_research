"""Were the sealed option prices fair, and would an option have carried the panel's view better than the stock?
Discovery days only (panel_discovery.csv). Entry = straddle mid sealed ~13:10 ET; exit = stock move over the named window,
remaining life valued with Black-Scholes at 20-day realised vol x VM (no post-event quotes exist in the repo, so this is a MODEL exit).
Costs: k x quoted ATM spread for the round trip, in entry-price dollars (k=1 crosses the full quote both ways, 0 = mid).
Verticals use a flat vol consistent with the straddle for the short leg (approximation). Run: python3 -B options_vol_checks.py"""
import csv, json, math, os, random, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(H + '/../../../..')
f = lambda x: float(x) if x not in ('', None) else None
N = lambda x: .5 * (1 + math.erf(x / 2 ** .5))
def bs(s, k, sd, call):
    if sd <= 1e-6: return max(0, s - k) if call else max(0, k - s)
    d = math.log(s / k) / sd + sd / 2; c = s * N(d) - k * N(d - sd)
    return c if call else c - s + k
D = []; miss = 0; tot = 0
for r in csv.DictReader(open(H + '/../data/panel_discovery.csv')):
    tot += 1; d = r['run_date']
    try: b = json.load(open(f"{R}/research/{d[:4]}/{d[5:7]}/{d}/edge-panel/baselines/{r['ticker']}.json"))
    except FileNotFoundError: miss += 1; continue
    o = b.get('options') or {}; s0 = (b.get('tape') or {}).get('spot'); imp = o.get('straddle_implied_move_pct')
    rv = f(r['realised_vol_20d']) or (b.get('tape') or {}).get('realised_vol_20d_annualised_pct')
    if not (imp and s0 and rv): continue
    x = dict(d=d, t=r['ticker'], g='v2' if r['sample'] == 'v2' else 'v3', ses=r['session'], imp=imp, ev=o.get('event_implied_move_pct'), k=o['atm_strike'] / s0, dte=o['days_to_expiry'],
             sp=o['atm_spread_frac_of_mid'], rv=rv, side=int(float(r['panel_side'] or 0)), pct=f(r['panel_pct']) or 0, hist=f(r['hist_median_abs']), hn=f(r['hist_n']) or 0, dv=f(r['dollar_vol']),
             mv={w: f(r['mv_' + w]) for w in ('open', 'close', 'strategy')})
    if any(v is None for v in x['mv'].values()): continue
    D.append(x)
def pnl(x, w, kind, k=0, vm=1):
    """P&L in % of spot; spot = 1, strike = x.k; call and put split by put-call parity (rate and dividend zero)."""
    S = x['imp'] / 100; K = x['k']; c = (S + 1 - K) / 2; p = S - c; e = 1 + x['mv'][w] / 100
    if min(c, p) <= 0: return None
    sd = vm * x['rv'] / 100 * (max(x['dte'] - 1, 0) / 365) ** .5; up = x['side'] > 0
    if kind == 'straddle': en = S; ex = bs(e, K, sd, 1) + bs(e, K, sd, 0); cost = k * x['sp'] * S
    else:
        en = c if up else p; ex = bs(e, K, sd, up); cost = k * x['sp'] * en
        if kind == 'vertical':
            tot = S / .7979; m = max(x['ev'] or 0, 1) / 100; K2 = 1 + m if up else 1 - m; q = bs(1, K2, tot, up)
            en -= q; ex -= bs(e, K2, sd, up); cost += k * x['sp'] * q
    return 100 * (ex - en - cost), 100 * en
def boot(rows, fn, n=2000):
    g = {}
    for a in rows: g.setdefault(a[0], []).append(a[1:])
    L = list(g.values()); rng = random.Random(7); o = []
    for _ in range(n):
        z = [y for v in rng.choices(L, k=len(L)) for y in v]
        o.append(fn(z))
    o.sort(); return [round(o[int(q * n)], 2) for q in (.025, .975)]
def show(nm, rows, scale=None):
    """rows of (day, value): mean, day-bootstrap 95%, median, mean without the 3 largest |values|, share > 0"""
    if len(rows) < 5: print(f'{nm:58s} n {len(rows)} too few'); return
    v = [a[1] for a in rows]; cut = sorted(v, key=abs)[:-3]
    print(f"{nm:58s} n {len(v):3d} days {len({a[0] for a in rows}):2d} mean {st.mean(v):+6.2f} {boot(rows, lambda z: st.mean([y[0] for y in z]))} median {st.median(v):+6.2f} drop3 {st.mean(cut):+6.2f} share>0 {sum(y > 0 for y in v) / len(v):.2f}")
print(f'{tot} names, {miss} without a baseline file, {len(D)} with a usable straddle; median quoted ATM spread (worst leg, share of mid)', round(st.median(x['sp'] for x in D), 2))
liq = lambda x: x['sp'] <= .15
print('spread quartiles', [round(q, 3) for q in st.quantiles([x['sp'] for x in D], n=4)], '; share with spread <= 10% / 15%', round(sum(x['sp'] <= .1 for x in D) / len(D), 2), round(sum(map(liq, D)) / len(D), 2), '; median dte', st.median(x['dte'] for x in D))
print('\nA. REALISED |MOVE| / EVENT-IMPLIED MOVE (fair and normal: mean 1, median 0.85)')
for g in ('v2', 'v3'):
    for w in ('strategy', 'close'):
        for nm, c in (('all', lambda x: True), ('spread<=15%', liq)):
            show(f'{g} {w} {nm}', [(x['d'], abs(x['mv'][w]) / x['ev']) for x in D if x['g'] == g and c(x) and (x['ev'] or 0) >= 1])
print('\nB. LONG STRADDLE THROUGH THE PRINT, % of premium')
for g in ('v2', 'v3'):
    for w in ('strategy', 'close'):
        for nm, c in (('all', lambda x: True), ('spread<=15%', liq)):
            for k in (0, 1):
                q = [(x['d'], pnl(x, w, 'straddle', k)) for x in D if x['g'] == g and c(x)]
                show(f'{g} {w} {nm} cost k={k}', [(a, 100 * b[0] / b[1]) for a, b in q if b])
    q = [(x['d'], pnl(x, 'close', 'straddle', 0, 1.3)) for x in D if x['g'] == g and liq(x)]
    show(f'{g} close spread<=15% k=0, exit vol x1.3', [(a, 100 * b[0] / b[1]) for a, b in q if b])
print('\nC. SHORT STRADDLE, close exit, k=1, spread<=15%: % of SPOT, with the worst five')
for g in ('v2', 'v3'):
    q = [(x['d'], pnl(x, 'close', 'straddle', 0), x) for x in D if x['g'] == g and liq(x)]
    v = [(a, -b[0] - x['sp'] * b[1]) for a, b, x in q if b]; show(g, v); print('   worst', sorted(round(y, 1) for _, y in v)[:5])
print('\nD. DOES HISTORICAL MEDIAN MOVE / IMPLIED MOVE RANK STRADDLE RETURNS (Milian), mid, close exit; within-day rank correlation')
def rk(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v)
    for i, j in enumerate(s): r[j] = i
    return r
for g in ('v2', 'v3'):
    for nm, key in (('hist/implied', lambda x: x['hist'] / x['ev'] if x['hist'] and x['hn'] >= 4 and (x['ev'] or 0) >= 1 else None), ('implied event move', lambda x: x['ev']), ('quoted spread', lambda x: x['sp'])):
        days = {}
        for x in D:
            if x['g'] == g and key(x) is not None and pnl(x, 'close', 'straddle'): a = pnl(x, 'close', 'straddle'); days.setdefault(x['d'], []).append((key(x), a[0] / a[1]))
        z = []
        for d, v in days.items():
            if len(v) >= 4: a, b = rk([y[0] for y in v]), rk([y[1] for y in v]); n = len(v); z.append((d, 1 - 6 * sum((p - q) ** 2 for p, q in zip(a, b)) / (n * (n * n - 1)), n))
        w = lambda q: sum(y[0] * y[1] for y in q) / sum(y[1] for y in q)
        print(f'{g} {nm:20s} days {len(z)} names {sum(y[2] for y in z)} rho {w([y[1:] for y in z]):+.2f}', boot(z, w))
print('\nE. THE PANEL VIEW: STOCK AT THE OPTION\'S DELTA (half size) vs ATM OPTION vs VERTICAL to the implied move; % of spot, traded window, same names')
for g in ('v2', 'v3'):
    for nm, c in (('pct>=60', lambda x: x['pct'] >= 60), ('pct>=80', lambda x: x['pct'] >= 80), ('pct>=60 spread<=15%', lambda x: x['pct'] >= 60 and liq(x))):
        B = [x for x in D if x['g'] == g and x['side'] and c(x) and pnl(x, 'strategy', 'option')]
        show(f'{g} {nm} stock, half size, gross', [(x['d'], .5 * x['side'] * x['mv']['strategy']) for x in B])
        for kind in ('option', 'vertical'):
            for k in (0, 1): show(f'{g} {nm} {kind} k={k}', [(x['d'], pnl(x, 'strategy', kind, k)[0]) for x in B])
        for kind in ('option', 'vertical'): show(f'{g} {nm} {kind} k=0 MINUS half stock', [(x['d'], pnl(x, 'strategy', kind)[0] - .5 * x['side'] * x['mv']['strategy']) for x in B])
        if B: print('   median premium % of spot', round(st.median(pnl(x, 'strategy', 'option')[1] for x in B), 2), '; median full-quote cost % of spot', round(st.median(x['sp'] * pnl(x, 'strategy', 'option')[1] for x in B), 2), '; worst: stock full size', round(min(x['side'] * x['mv']['strategy'] for x in B), 1), 'option', round(min(pnl(x, 'strategy', 'option')[0] for x in B), 1))
print('\nF. FOLLOW-UPS DECIDED AFTER A-E')
for g in ('v2', 'v3'):
    B = [x for x in D if x['g'] == g and liq(x)]
    m = lambda vm: st.mean(100 * a[0] / a[1] for a in (pnl(x, 'close', 'straddle', 0, vm) for x in B) if a)
    print(g, 'spread<=15%: exit vol (multiple of 20-day realised) at which the long straddle breaks even at mid:', next((v / 10 for v in range(5, 60) if m(v / 10) >= 0), None))
allr = list(csv.DictReader(open(H + '/../data/panel_discovery.csv'))); idx = {(x['d'], x['t']): x for x in D}
for nm, c in (('all', lambda r: True), ('pct>=80', lambda r: (f(r['panel_pct']) or 0) >= 80), ('pct>=80 short', lambda r: (f(r['panel_pct']) or 0) >= 80 and f(r['panel_side'] or 0) == -1), ('pct>=80 short, not shortable', lambda r: (f(r['panel_pct']) or 0) >= 80 and f(r['panel_side'] or 0) == -1 and r['shortable'] == 'False')):
    q = [r for r in allr if r['sample'] != 'v2' and c(r)]; z = [idx.get((r['run_date'], r['ticker'])) for r in q]
    print('v3 coverage', nm, 'names', len(q), 'usable straddle', sum(x is not None for x in z), 'spread<=15%', sum(x is not None and liq(x) for x in z))
print('\nG. DELTA-MATCHED: structure P&L minus (its model delta x stock move), % of spot, traded window. credit = sell the ATM option AGAINST the view, buy one at the implied move')
def struct(x, kind, k):
    b = pnl(x, 'strategy', 'option')
    if not b: return None
    S = x['imp'] / 100; K = x['k']; c = (S + 1 - K) / 2; p = S - c; u = x['side'] > 0; t = S / .7979; m = max(x['ev'] or 0, 1) / 100
    e = 1 + x['mv']['strategy'] / 100; sd = x['rv'] / 100 * (max(x['dte'] - 1, 0) / 365) ** .5
    L = {'option': [(1, u, K, c if u else p)], 'debit': [(1, u, K, c if u else p), (-1, u, 1 + m if u else 1 - m, None)], 'credit': [(-1, not u, K, p if u else c), (1, not u, 1 - m if u else 1 + m, None)]}[kind]
    y = dl = cost = 0
    for q, call, k2, px in L:
        px = bs(1, k2, t, call) if px is None else px
        y += q * (bs(e, k2, sd, call) - px); dl += q * (bs(1.001, k2, t, call) - bs(.999, k2, t, call)) / .002; cost += k * x['sp'] * px
    return 100 * (y - cost), 100 * (y - cost) - dl * x['mv']['strategy'], abs(dl)
for g in ('v2', 'v3'):
    for nm, c in (('pct>=60', lambda x: x['pct'] >= 60), ('pct>=80', lambda x: x['pct'] >= 80)):
        B = [x for x in D if x['g'] == g and x['side'] and c(x) and struct(x, 'option', 0)]
        for kind in ('option', 'debit', 'credit'):
            for k in (0, 1): show(f'{g} {nm} {kind} k={k} minus same-delta stock', [(x['d'], struct(x, kind, k)[1]) for x in B])
            print('   median delta', round(st.median(struct(x, kind, 0)[2] for x in B), 2), 'mean own P&L k=0', round(st.mean(struct(x, kind, 0)[0] for x in B), 2), 'k=1', round(st.mean(struct(x, kind, 1)[0] for x in B), 2), 'worst k=0', round(min(struct(x, kind, 0)[0] for x in B), 1))
