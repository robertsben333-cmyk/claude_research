#!/usr/bin/env python3
"""Run the judges, headless, one session per model and pack; skip packs already complete.
  python3 run.py <workdir> [only-substring] [--jobs 8]
Writes <pack>/out.json (the judge's file), log.jsonl (the full stream) and meta.json (model
served, tokens, every file read, denials, problems)."""
import concurrent.futures as cf, glob, json, os, subprocess, sys, time
W = sys.argv[1]; only = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else ''
JOBS = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 8
ID = {'opus56': 'claude-opus-5-6', 'sonnet56': 'claude-sonnet-5-6'}
PROMPT = """You are a judge. Read JUDGE.md in the current directory first and follow it exactly. Your packs file is packs.json in the current directory ({n} companies). Read ALL of it, in pages if needed; every company must be judged from its own evidence. The hunter definition, lessons and core it names are at those same relative paths in this directory. Read nothing outside this directory. Do not use anything you may remember about what happened to a company after its baseline's as_of_utc.

Write your JSON array to out.json in the current directory (this replaces any other instruction about where the output goes), one object per company, every company covered, ids exactly as given. Then reply with one line: how many companies you wrote."""
def problems(d):
    want = {p['id'] for p in json.load(open(d + '/packs.json'))}
    try: o = json.load(open(d + '/out.json'))
    except Exception as e: return [f'no valid out.json: {e}']
    bad = []
    got = [x.get('id') for x in o]
    if set(got) != want or len(got) != len(want): bad.append(f'ids: missing {sorted(want-set(got))[:3]} extra {sorted(set(got)-want)[:3]} n {len(got)}')
    for x in o:
        try:
            s = sum(f['expected_impact_pct'] for f in x['findings'])
            if abs(s - x['impact_sum']) > .06: bad.append(f"{x['id']}: findings sum {s:.2f} vs {x['impact_sum']}")
            t = (2 * x['p_up'] / 100 - 1) * x['abs_move_pct']
            if abs(t - x['impact_sum']) > .15: bad.append(f"{x['id']}: p_up x size {t:.2f} vs {x['impact_sum']}")
        except Exception as e: bad.append(f"{x.get('id')}: {e}")
    return bad
def fatal(b): return any(x.startswith(('no valid', 'ids:')) for x in b)
def one(d):
    m = d.split('/')[-2]; tag = '/'.join(d.split('/')[-2:])
    if os.path.exists(d + '/out.json') and os.path.exists(d + '/meta.json') and not fatal(problems(d)): return f'{tag}: done already'
    if os.path.exists(d + '/out.json'): os.remove(d + '/out.json')
    n = len(json.load(open(d + '/packs.json'))); t0 = time.time()
    with open(d + '/log.jsonl', 'w') as lg:
        r = subprocess.run(['claude', '-p', PROMPT.format(n=n), '--model', ID[m], '--effort', 'high', '--tools', 'Read,Write',
            '--strict-mcp-config', '--setting-sources', '', '--permission-mode', 'acceptEdits', '--output-format', 'stream-json', '--verbose'],
            cwd=d, stdout=lg, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=5400)
    reads, writes, res, served = [], [], {}, set()
    for l in open(d + '/log.jsonl'):
        try: e = json.loads(l)
        except ValueError: continue
        if e.get('type') == 'assistant':
            served.add(e['message'].get('model'))
            for c in e['message']['content']:
                if c.get('type') == 'tool_use':
                    (reads if c['name'] == 'Read' else writes).append(os.path.relpath(c['input'].get('file_path', '?'), d) if c['input'].get('file_path', '').startswith('/') else c['input'].get('file_path'))
        if e.get('type') == 'result': res = e
    b = problems(d)
    meta = dict(model=ID[m], served=sorted(x for x in served if x), effort='high', n=n, secs=round(time.time() - t0), reads=sorted(set(map(str, reads))), n_reads=len(reads), writes=sorted(set(map(str, writes))),
                outside=[x for x in reads + writes if str(x).startswith('..') or str(x).startswith('/')], denials=len(res.get('permission_denials') or []),
                usage={k: v for k, v in (res.get('usage') or {}).items() if isinstance(v, int)}, list_cost_usd=res.get('total_cost_usd'), result=str(res.get('result'))[:300], problems=b, rc=r.returncode)
    json.dump(meta, open(d + '/meta.json', 'w'), indent=1)
    return f"{tag}: rc {r.returncode} {meta['secs']}s served {meta['served']} out {meta['usage'].get('output_tokens')} ${meta['list_cost_usd']} outside {meta['outside']} problems {b[:3]} ({len(b)})"
if __name__ == '__main__':
    ds = [d for d in sorted(glob.glob(f'{W}/*/*')) if only in d and os.path.exists(d + '/packs.json')]
    with cf.ThreadPoolExecutor(JOBS) as ex:
        for f in cf.as_completed([ex.submit(one, d) for d in ds]):
            try: print(f.result(), flush=True)
            except Exception as e: print('FAILED', repr(e)[:300], flush=True)
