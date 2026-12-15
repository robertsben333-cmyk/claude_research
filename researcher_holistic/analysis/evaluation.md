# Stage H evaluation

Generated 2026-12-15T19:32:13+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 56 names / 7 days; Brier 0.2456 (skill 0.018); direction 32/53 (p 0.16897782228771874); 0 recs; leaning views: |p_up-50| >=5: 18/31 right, 1.853% on the lean's side (t 0.83, p 0.473); |p_up-50| >=7: 9/14 right, 3.876% on the lean's side (t 1.11, p 0.424); |p_up-50| >=10: 3/6 right, -2.976% on the lean's side (t -0.53, p 1.0); vs control on the same names: 56 pairs, Brier diff -0.007 (t -0.99)

- **control (frozen hp.v1)**: 210 names / 25 days; Brier 0.2438 (skill 0.025); direction 109/198 (p 0.1767796540480991); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 65/106 right, 3.346% on the lean's side (t 2.36, p 0.025); |p_up-50| >=7: 28/42 right, 1.951% on the lean's side (t 0.95, p 0.044); |p_up-50| >=10: 13/17 right, 2.573% on the lean's side (t 0.7, p 0.049)

- pairs with control design **all_names**: 190, Brier diff 0.001 (t 0.16)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

210 pairs, mean Brier difference -0.001 (t -0.21, p 0.837). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

46 selected calls, 34 right, mean 5.855% (t 2.1). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 43 names / 5 days; Brier 0.2422 (skill 0.031); direction 26/40 (p 0.0806904677519924); 0 recs; leaning views: |p_up-50| >=5: 13/21 right, 2.481% on the lean's side (t 0.8, p 0.383); |p_up-50| >=7: 8/11 right, 4.737% on the lean's side (t 1.07, p 0.227); |p_up-50| >=10: 3/6 right, -2.976% on the lean's side (t -0.53, p 1.0)
- control: 43 names / 5 days; Brier 0.2456 (skill 0.018); direction 21/40 (p 0.8746293123804207); 0 recs; leaning views: |p_up-50| >=5: 13/21 right, 4.182% on the lean's side (t 1.21, p 0.383); |p_up-50| >=7: 4/8 right, -3.175% on the lean's side (t -0.68, p 1.0); |p_up-50| >=10: 3/3 right, 4.155% on the lean's side (t 1.56, p 0.25)

## Gate

Current version hp.v5: 56 resolved names over 7 run days (needs 30 over 3). Gate OPEN. Drift alarm: no (60 recent pairs, diff -0.009, t -1.37).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
