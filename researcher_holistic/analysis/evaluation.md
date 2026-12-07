# Stage H evaluation

Generated 2026-12-07T19:35:34+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 1 names / 1 days; Brier 0.3364 (skill -0.346); direction 0/1 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 0/1 right, -0.127% on the lean's side (t None, p 1.0); |p_up-50| >=7: 0/1 right, -0.127% on the lean's side (t None, p 1.0); vs control on the same names: 1 pairs, Brier diff 0.034 (t None)

- **control (frozen hp.v1)**: 155 names / 19 days; Brier 0.241 (skill 0.036); direction 83/146 (p 0.11553971025192666); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 49/76 right, 4.034% on the lean's side (t 2.41, p 0.015); |p_up-50| >=7: 22/30 right, 4.524% on the lean's side (t 1.92, p 0.016); |p_up-50| >=10: 10/12 right, 5.542% on the lean's side (t 1.24, p 0.039)

- pairs with control design **all_names**: 135, Brier diff 0.004 (t 0.96)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

155 pairs, mean Brier difference 0.002 (t 0.49, p 0.626). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

36 selected calls, 27 right, mean 6.033% (t 1.77). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 47 names / 5 days; Brier 0.2465 (skill 0.014); direction 20/37 (p 0.7428293587290682); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 20/37 right, 2.793% on the lean's side (t 0.92, p 0.743); |p_up-50| >=7: 19/32 right, 4.248% on the lean's side (t 1.3, p 0.377); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388)
- control: 47 names / 5 days; Brier 0.2415 (skill 0.034); direction 27/45 (p 0.23269319190831084); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 13/22 right, 1.335% on the lean's side (t 0.46, p 0.523); |p_up-50| >=7: 6/9 right, 0.519% on the lean's side (t 0.13, p 0.508); |p_up-50| >=10: 4/6 right, -1.873% on the lean's side (t -0.33, p 0.688)

## Gate

Current version hp.v5: 1 resolved names over 1 run days (needs 30 over 3). Gate closed. Drift alarm: no (60 recent pairs, diff 0.007, t 0.97).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
