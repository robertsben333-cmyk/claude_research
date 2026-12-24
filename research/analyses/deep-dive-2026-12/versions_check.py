"""Is the panel above zero in every version? Return on the panel's side, traded window,
names Alpaca did not refuse to lend; day bootstrap, and the days as the unit."""
import numpy as np, pandas as pd
d = pd.read_csv("data/panel_all.csv")
d = d[(~d.pending.astype(bool)) & d.ret_strategy.notna()]
d = d[~((d.panel_side < 0) & (d.shortable.astype(str) == "False"))]
rng = np.random.default_rng(1)
def line(lab, x):
    if len(x) < 5: print(f"{lab:34s} n {len(x)}"); return
    g = [v.values for _, v in x.groupby("run_date").ret_strategy]
    B = [np.concatenate([g[i] for i in rng.integers(0, len(g), len(g))]).mean() for _ in range(4000)]
    dm = np.array([v.mean() for v in g]); t = dm.mean() / (dm.std(ddof=1) / len(dm) ** .5)
    r = x.ret_strategy
    print(f"{lab:34s} n {len(r):3d} days {len(g):2d} mean {r.mean():+.2f} [{np.percentile(B,2.5):+.2f},{np.percentile(B,97.5):+.2f}]"
          f" right {100*(r>0).mean():.0f}% day-t {t:+.2f} without best 3 {r.sort_values()[:-3].mean():+.2f}")
for lo in (0, 70, 80):
    s = d[d.panel_pct >= lo]
    line(f">= {lo} all versions", s)
    for v, x in s.groupby("prompt_version"): line(f"   {v}", x)
    line("   without run 2026-10-21", s[s.run_date != "2026-10-21"])
