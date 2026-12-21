#!/usr/bin/env python3
"""Lay out one clean work directory per model and pack, outside the repo.
  python3 build.py <workdir>
Judge files are point in time: set A from the commit that carried the re-judge brief and its
packs (2a817d14c, the core the first four judges read); sets B and C from the commit that
first added that day's packs, which is what the live judges read."""
import glob, json, os, subprocess, sys
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')); os.chdir(REPO)
W = sys.argv[1]; MODELS = ('opus56', 'sonnet56'); A_COMMIT = '2a817d14c'
def show(c, p): return subprocess.run(['git', 'show', f'{c}:{p}'], capture_output=True, text=True, check=True).stdout
def lay(name, packs, commit, brief):
    files = {'config/hunter-core.md'}
    for p in packs:
        files |= {p.get('hunter_definition'), p.get('lessons_file')} - {None}
    for m in MODELS:
        d = f'{W}/{m}/{name}'; os.makedirs(d, exist_ok=True)
        json.dump(packs, open(d + '/packs.json', 'w'), ensure_ascii=False, indent=1)
        open(d + '/JUDGE.md', 'w').write(show(commit, brief))
        for f in files:
            os.makedirs(os.path.dirname(f'{d}/{f}'), exist_ok=True); open(f'{d}/{f}', 'w').write(show(commit, f))
    longest = max(len(l) for l in open(f'{W}/{MODELS[0]}/{name}/packs.json'))
    print(f'{name:22s} n {len(packs):3d}  {os.path.getsize(f"{W}/{MODELS[0]}/{name}/packs.json")//1000:4d} KB  longest line {longest}  {commit[:9]}  {sorted(files)}')
    return len(packs)
n = {'A': 0, 'B': 0, 'C': 0}
for f in sorted(glob.glob('research/analyses/rejudge-codex/out/sol61/A-backtest-*.json')):
    part = f.split('-')[-1][:-5]; keep = {x['id'] for x in json.load(open(f))}
    packs = [p for p in json.load(open(f'research/analyses/rejudge-four-models/packs-{part}.json')) if p['id'] in keep]
    assert len(packs) == len(keep), part
    n['A'] += lay(f'A-{part}', packs, A_COMMIT, 'research/analyses/rejudge-four-models/brief.md')
for d in sorted(glob.glob('research/2026/1[01]/*/edge-panel')):
    day = d.split('/')[3]
    s = 'B' if '2026-10-05' <= day <= '2026-10-13' else 'C' if '2026-10-26' <= day <= '2026-11-06' else None
    if not s: continue
    f = d + '/panel/packs.json'
    c = subprocess.run(['git', 'log', '--diff-filter=A', '--format=%H', '--', f], capture_output=True, text=True).stdout.split()[-1]
    n[s] += lay(f'{s}-{day}', json.load(open(f)), c, 'config/panel-judge.md')
print(n)
