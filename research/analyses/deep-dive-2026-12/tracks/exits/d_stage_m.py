"""D. Stage M (the morning review, 19 Oct to 11 Nov): against its static control, and whether the
frozen release_read knows anything the price at the open does not. Clustered by morning."""
from common import *; import glob
rows = []
for fn in sorted(glob.glob(R + '/research/2026/1[01]/*/morning/morning-resolved.json')):
    d = json.load(open(fn)); adv = {a['ticker']: a for a in json.load(open(os.path.dirname(fn) + '/morning-advice.json'))['rows']}
    for r in d['rows']:
        if not r.get('pending'): rows.append(dict(r, day=d['date'], side=1 if r['position'] == 'long' else -1, conf=adv.get(r['ticker'], {}).get('confidence'), thesis=adv.get(r['ticker'], {}).get('thesis')))
D = lambda q: [r['day'] for r in q]
print(len(rows), 'names', len(set(D(rows))), 'mornings; actions', {a: sum(r['action'] == a for r in rows) for a in ('exit_open', 'exit_1000', 'exit_limit', 'exit_close', 'none')})
print('--- review minus static, by group')
for lab, fn in [('all', lambda r: 1), ('amc', lambda r: r['session'] == 'amc'), ('bmo', lambda r: r['session'] == 'bmo'), ('departs from static', lambda r: r['scored_as'] != r['static_rule']),
                ('amc departs', lambda r: r['session'] == 'amc' and r['scored_as'] != r['static_rule']), ('bmo departs', lambda r: r['session'] == 'bmo' and r['scored_as'] != r['static_rule'])]:
    q = [r for r in rows if fn(r) and r['review_minus_static'] is not None]; show(lab, boot([r['review_minus_static'] for r in q], D(q)))
print('--- levels (panel side, from 13:30 entry)')
for s in ('amc', 'bmo'):
    for k in ('exit_open', 'exit_1000', 'exit_1300', 'exit_close'):
        q = [r for r in rows if r['session'] == s and r['returns'].get(k) is not None]; show(f'{s} always {k}', boot([r['returns'][k] for r in q], D(q)))
    for a, b in (('exit_open', 'exit_1300'), ('exit_close', 'exit_1300'), ('exit_close', 'exit_open')):
        q = [r for r in rows if r['session'] == s and r['returns'].get(a) is not None and r['returns'].get(b) is not None]; show(f'{s} {a} minus {b}', boot([r['returns'][a] - r['returns'][b] for r in q], D(q)))
print('--- limits:', [r['limit_fill'] for r in rows if r['action'] == 'exit_limit'].count('unfilled_out_at_close'), 'unfilled of', sum(r['action'] == 'exit_limit' for r in rows))

def rk(x): o = np.argsort(np.argsort(x)); return o.astype(float)
def wrho(a, b, day, B=4000):
    """Correlation of within-morning demeaned ranks, permutation p inside mornings."""
    a, b, day = map(np.array, (a, b, day)); A = np.zeros(len(a)); C = np.zeros(len(a)); keep = np.zeros(len(a), bool); I = []
    for d in np.unique(day):
        i = np.where(day == d)[0]
        if len(i) < 3: continue
        A[i] = (rk(a[i]) - (len(i) - 1) / 2) / len(i); C[i] = (rk(b[i]) - (len(i) - 1) / 2) / len(i); keep[i] = True; I.append(i)
    c = lambda x, y: (x @ y) / math.sqrt((x @ x) * (y @ y)); r0 = c(A[keep], C[keep]); rng = np.random.default_rng(3); cnt = 0
    for _ in range(B):
        P = C.copy()
        for i in I: P[i] = rng.permutation(C[i])
        cnt += abs(c(A[keep], P[keep])) >= abs(r0)
    return f'within-morning rho {r0:+.2f} p {(cnt+1)/(B+1):.3f} n {int(keep.sum())} mornings {len(I)}'
print('--- release_read')
for lab, fn in (('all reads', lambda r: True), ('blind only', lambda r: r.get('release_read_saw_price') is False)):
    q = [r for r in rows if f(r.get('release_read_move_pct')) is not None and fn(r)]
    rr = [r['release_read_move_pct'] for r in q]; op = [r['realised_open_pct'] for r in q]; cl = [r['realised_close_pct'] for r in q]; oc = [r['realised_open_to_close_pct'] for r in q]
    print(lab, 'vs open     ', wrho(rr, op, D(q))); print(lab, 'vs close    ', wrho(rr, cl, D(q)))
    print(lab, 'vs open->close', wrho(rr, oc, D(q))); print(lab, 'gap(read-open) vs open->close', wrho([a - b for a, b in zip(rr, op)], oc, D(q)))
    show(f'{lab}: open->close on the side of (read-open)', boot([c * np.sign(a - b) for a, b, c in zip(rr, op, oc) if a != b], [r['day'] for r, a, b in zip(q, rr, op) if a != b]))
    big = [(r, a - b, c) for r, a, b, c in zip(q, rr, op, oc) if abs(a - b) >= 5]
    show(f'{lab}: same, |read-open| >= 5', boot([c * np.sign(g) for r, g, c in big], [r['day'] for r, g, c in big]))
    # read agrees with the position but open is losing, etc.
    for nm, k in (('read supports position', 1), ('read against position', -1)):
        z = [(r, c) for r, a, c in zip(q, rr, oc) if a * r['side'] * k > 0]; show(f'{lab}: {nm}: position open->close', boot([c * r['side'] for r, c in z], [r['day'] for r, c in z]))
q = [r for r in rows if f(r.get('expected_open_to_close_pct')) is not None]
print('expected open->close vs realised', wrho([r['expected_open_to_close_pct'] for r in q], [r['realised_open_to_close_pct'] for r in q], D(q)))
q = [r for r in q if f(r.get('expected_1000_pct')) is not None and r.get('realised_1000_pct') is not None]
print('expected open->10:00 vs realised', wrho([r['expected_1000_pct'] - r['expected_open_pct'] for r in q], [r['realised_1000_pct'] - r['realised_open_pct'] for r in q], D(q)))
print('--- after-open fade signed by the gap, stage M prices, |gap|>=2')
for s in ('amc', 'bmo'):
    for k, lab in (('realised_1000_pct', '10:00'), ('realised_close_pct', 'close')):
        q = [r for r in rows if r['session'] == s and abs(r['realised_open_pct']) >= 2 and r.get(k) is not None]
        show(f'{s} open->{lab}', boot([((1 + r[k] / 100) / (1 + r['realised_open_pct'] / 100) - 1) * 100 * np.sign(r['realised_open_pct']) for r in q], D(q)))
