# Stage H evaluation

Generated 2026-12-03T19:35:21+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.374% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 37 names / 4 days; Brier 0.2559 (skill -0.024); direction 14/28 (p 1.0); 1 recs, 0 right, mean -28.744% (t None, p None); leaning views: |p_up-50| >=5: 14/28 right, 2.37% on the lean's side (t 0.65, p 1.0); |p_up-50| >=7: 13/25 right, 2.516% on the lean's side (t 0.62, p 1.0); |p_up-50| >=10: 3/6 right, -2.223% on the lean's side (t -0.39, p 1.0); vs control on the same names: 37 pairs, Brier diff 0.011 (t 1.34)

- **control (frozen hp.v1)**: 142 names / 17 days; Brier 0.2415 (skill 0.034); direction 75/133 (p 0.16508338915578702); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 44/68 right, 3.854% on the lean's side (t 2.13, p 0.021); |p_up-50| >=7: 20/28 right, 4.42% on the lean's side (t 1.75, p 0.036); |p_up-50| >=10: 8/10 right, 5.455% on the lean's side (t 1.01, p 0.109)

- pairs with control design **all_names**: 122, Brier diff 0.005 (t 1.22)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

142 pairs, mean Brier difference 0.003 (t 0.69, p 0.494). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

31 selected calls, 23 right, mean 5.858% (t 1.52). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 48 names / 5 days; Brier 0.2565 (skill -0.026); direction 19/39 (p 1.0); 1 recs, 0 right, mean -28.744% (t None, p None); leaning views: |p_up-50| >=5: 17/34 right, 2.471% on the lean's side (t 0.79, p 1.0); |p_up-50| >=7: 14/28 right, 2.279% on the lean's side (t 0.61, p 1.0); |p_up-50| >=10: 3/6 right, -2.223% on the lean's side (t -0.39, p 1.0)
- control: 48 names / 5 days; Brier 0.2466 (skill 0.014); direction 24/44 (p 0.651587827208914); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 10/18 right, 0.279% on the lean's side (t 0.08, p 0.815); |p_up-50| >=7: 5/8 right, 2.129% on the lean's side (t 0.39, p 0.727); |p_up-50| >=10: 2/4 right, -5.8% on the lean's side (t -0.73, p 1.0)

## Gate

Current version hp.v4: 37 resolved names over 4 run days (needs 30 over 3). Gate OPEN. Drift alarm: no (60 recent pairs, diff 0.009, t 1.6).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
