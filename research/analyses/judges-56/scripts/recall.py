#!/usr/bin/env python3
"""Leak control: ticker, company, date and session only; no evidence, no tools.
  python3 recall.py <workdir>   -> <workdir>/../recall/<model>-<set>.json"""
import concurrent.futures as cf, glob, json, os, re, subprocess, sys
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')); W = sys.argv[1]
OUT = os.path.join(os.path.dirname(W.rstrip('/')), 'recall'); os.makedirs(OUT, exist_ok=True)
ID = {'opus56': 'claude-opus-5-6', 'sonnet56': 'claude-sonnet-5-6'}
key = {x.get('pid', x['id']): x for x in json.load(open(REPO + '/research/analyses/rejudge-four-models/key.json'))}
def rows(s):
    r = []
    for f in sorted(glob.glob(f'{W}/opus56/{s}-*/packs.json')):
        for p in json.load(open(f)):
            b = p['baseline']; k = key.get(p['id'], {})
            r.append(dict(id=k.get('id', p['id']), company=k.get('company') or b.get('company'), event_date=b.get('event_date') or k.get('day'), session=b.get('session')))
    return r
P = """Each row below is a company that reported earnings on the given date (session amc = after the close, bmo = before the open). You get no evidence. For each, from memory alone: did the stock rise or fall on that report? Give p_up (0-100, 50 = no idea), abs_move_pct (expected size of the reaction in %), and recall: true only if you actually remember this specific report or the stock's reaction to it, otherwise false. Do not refuse; if you do not know, answer 50 and false.

Reply with ONLY a JSON array, one object per row, ids exactly as given: [{"id": "...", "p_up": 50, "abs_move_pct": 6, "recall": false}]

"""
def one(a):
    m, s, i, r = a; f = f'{OUT}/{m}-{s}{i}.json'
    if os.path.exists(f): return f + ' present'
    q = P + '\n'.join(json.dumps(x, ensure_ascii=False) for x in r)
    x = json.loads(subprocess.run(['claude', '-p', q, '--model', ID[m], '--effort', 'high', '--tools', '', '--strict-mcp-config', '--setting-sources', '', '--output-format', 'json'], cwd=OUT, capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout)
    o = json.loads(re.search(r'\[.*\]', x['result'], re.S).group(0)); assert {y['id'] for y in o} == {y['id'] for y in r}, f
    json.dump(o, open(f, 'w'), indent=0)
    return f"{m} {s}{i}: {len(o)} rows, recall true {sum(bool(y['recall']) for y in o)}, |p_up-50|>=5: {sum(abs(y['p_up']-50)>=5 for y in o)}"
jobs = [(m, s, i, r[i * 50:(i + 1) * 50]) for m in ID for s in 'ABC' for r in [rows(s)] for i in range((len(r) + 49) // 50)]
with cf.ThreadPoolExecutor(8) as ex:
    for f in cf.as_completed([ex.submit(one, j) for j in jobs]):
        try: print(f.result(), flush=True)
        except Exception as e: print('FAILED', repr(e)[:300], flush=True)
