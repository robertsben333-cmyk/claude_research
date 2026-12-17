# Stage H evaluation

Generated 2026-12-17T19:36:40+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 75 names / 9 days; Brier 0.2397 (skill 0.041); direction 46/71 (p 0.016994652573436377); 0 recs; leaning views: |p_up-50| >=5: 26/40 right, 4.653% on the lean's side (t 1.97, p 0.081); |p_up-50| >=7: 10/15 right, 4.524% on the lean's side (t 1.37, p 0.302); |p_up-50| >=10: 4/7 right, -0.609% on the lean's side (t -0.11, p 1.0); vs control on the same names: 75 pairs, Brier diff -0.01 (t -1.65)

- **control (frozen hp.v1)**: 229 names / 27 days; Brier 0.2435 (skill 0.026); direction 121/217 (p 0.10304600517656198); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 73/118 right, 3.805% on the lean's side (t 2.72, p 0.013); |p_up-50| >=7: 31/48 right, 3.144% on the lean's side (t 1.39, p 0.059); |p_up-50| >=10: 13/18 right, 2.086% on the lean's side (t 0.6, p 0.096)

- pairs with control design **all_names**: 209, Brier diff -0.001 (t -0.32)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

229 pairs, mean Brier difference -0.002 (t -0.66, p 0.51). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

47 selected calls, 35 right, mean 5.793% (t 2.12). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 38 names / 5 days; Brier 0.2337 (skill 0.065); direction 26/36 (p 0.011330984183587134); 0 recs; leaning views: |p_up-50| >=5: 14/19 right, 8.362% on the lean's side (t 2.16, p 0.064); |p_up-50| >=7: 4/6 right, 5.921% on the lean's side (t 1.07, p 0.688); |p_up-50| >=10: 1/3 right, -1.856% on the lean's side (t -0.23, p 1.0)
- control: 38 names / 5 days; Brier 0.2472 (skill 0.011); direction 19/36 (p 0.8679394004284404); 0 recs; leaning views: |p_up-50| >=5: 11/18 right, 6.026% on the lean's side (t 1.45, p 0.481); |p_up-50| >=7: 4/8 right, 8.865% on the lean's side (t 1.03, p 1.0); |p_up-50| >=10: 1/2 right, 1.51% on the lean's side (t 0.2, p 1.0)

## Gate

Current version hp.v5: 75 resolved names over 9 run days (needs 30 over 3). Gate OPEN. Drift alarm: no (60 recent pairs, diff -0.009, t -1.62).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
