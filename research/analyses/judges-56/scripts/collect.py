#!/usr/bin/env python3
"""Copy the raw judgements and run records into the repo and build rows.json (one row per name:
every judge's impact_sum and p_up, the frozen move, the no-evidence control).
  python3 collect.py <workdir>"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(HERE); AN = os.path.dirname(D); W = sys.argv[1]; REC = os.path.join(os.path.dirname(W.rstrip('/')), 'recall')
load = lambda f: json.load(open(f))
key = {x.get('pid', x['id']): x for x in load(AN + '/rejudge-four-models/key.json')}
real = lambda i: key[i]['id'] if i in key else i
rows, runs = {}, []
def put(m, i, o): rows[real(i)].setdefault('judges', {})[m] = dict(s=float(o['impact_sum'] or 0), p=float(o['p_up']), a=float(o['abs_move_pct']))
for d in sorted(glob.glob(f'{W}/opus56/*')):
    n = os.path.basename(d)
    for p in load(d + '/packs.json'):
        r = real(p['id']); k = key.get(p['id'], {})
        rows[r] = dict(id=r, set=n[0], region=k.get('region', 'us') if n[0] == 'A' else 'us', day=r.split('/')[1], ticker=r.split('/')[2], anon=p['id'].startswith('anon/'), pid=p['id'], move=None)
for m in ('opus56', 'sonnet56'):
    os.makedirs(f'{D}/out/{m}', exist_ok=True)
    for d in sorted(glob.glob(f'{W}/{m}/*')):
        n = os.path.basename(d); o = load(d + '/out.json'); mt = load(d + '/meta.json')
        json.dump(o, open(f'{D}/out/{m}/{n}.json', 'w'), ensure_ascii=False, indent=0)
        # was every company's evidence actually returned by a Read? each id must show up in a tool result
        txt = ''.join(l for l in open(d + '/log.jsonl') if '"tool_result"' in l); ids = [p['id'] for p in load(d + '/packs.json')]
        mt['ids_not_seen_in_a_read'] = [i for i in ids if i not in txt]; mt['pack'] = n; runs.append(mt)
        for x in o: put(m, x['id'], x)
json.dump(runs, open(D + '/runs.json', 'w'), indent=0)
for f in glob.glob(REC + '/*.json'):
    m = os.path.basename(f).split('-')[0]
    for x in load(f): rows[x['id']].setdefault('bare', {})[m] = dict(s=(2 * x['p_up'] / 100 - 1) * x['abs_move_pct'], recall=x['recall'])
SUF = {'opus5': 'opus5', 'opus': 'opus55', 'sonnet': 'sonnet55', 'fable': 'fable51'}
for f in glob.glob(AN + '/rejudge-four-models/out-*-*.json'):
    for x in load(f):
        if real(x['id']) in rows: put(SUF[f.split('-')[-1][:-5]], x['id'], x)
for m in ('astra', 'sol61'):
    for f in glob.glob(f'{AN}/rejudge-codex/out/{m}/[AB]-*.json'):
        for x in load(f): put(m, x['id'], x)
for r in rows.values():
    if r['set'] == 'A': continue
    p = f"{D}/../../{r['day'][:4]}/{r['day'][5:7]}/{r['day']}/edge-panel/panel/"
    for m in SUF.values():
        c = r.setdefault('_c', {}); 
        for x in load(f'{p}{m}.json'):
            if x['id'] == r['id']: put(m, x['id'], x)
    del r['_c']
P = load(AN + '/panel-mean-pct/panel-mean-pct.json')['datasets']
for ds in ('backtest', 'oktober'):
    for x in P[ds]['US']['rows']:
        r = rows.get(f"us/{x['date']}/{x['ticker']}")
        if r: r['move'] = x['moves']['e1930']; r['move_close'] = x['moves']['e2200']
for r in rows.values():
    if r['region'] != 'us': r['move'] = key[r['pid']]['move']
for x in load(D + '/set-c-rows.json'):
    r = rows[x['id']]; r['move'] = x['move']; r['version'] = x['version']; r['judges']['fable52'] = dict(s=x['f52'], p=x['f52_p_up'], a=x['f52_abs'])
json.dump(list(rows.values()), open(D + '/rows.json', 'w'), indent=0)
import collections
print(len(rows), 'names; resolved', collections.Counter((r['set'], r['region']) for r in rows.values() if r['move'] is not None))
print('runs', len(runs), 'served', collections.Counter(tuple(x['served']) for x in runs), 'outside', sum(len(x['outside']) for x in runs), 'ids unseen', sum(len(x['ids_not_seen_in_a_read']) for x in runs), 'format notes', sum(len(x['problems']) for x in runs))
print('list cost $%.0f' % sum(x['list_cost_usd'] or 0 for x in runs))
