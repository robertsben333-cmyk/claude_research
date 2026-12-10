# Stage H evaluation

Generated 2026-12-10T19:30:47+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 37 names / 4 days; Brier 0.2459 (skill 0.016); direction 20/35 (p 0.49955983320251107); 0 recs; leaning views: |p_up-50| >=5: 12/21 right, 1.297% on the lean's side (t 0.48, p 0.664); |p_up-50| >=7: 6/9 right, 3.592% on the lean's side (t 0.83, p 0.508); |p_up-50| >=10: 3/4 right, 0.327% on the lean's side (t 0.04, p 0.625); vs control on the same names: 37 pairs, Brier diff -0.006 (t -0.66)

- **control (frozen hp.v1)**: 191 names / 22 days; Brier 0.2428 (skill 0.029); direction 102/181 (p 0.1017329832180777); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 62/100 right, 3.405% on the lean's side (t 2.3, p 0.021); |p_up-50| >=7: 27/40 right, 2.0% on the lean's side (t 0.93, p 0.038); |p_up-50| >=10: 12/16 right, 2.158% on the lean's side (t 0.56, p 0.077)

- pairs with control design **all_names**: 171, Brier diff 0.002 (t 0.44)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

191 pairs, mean Brier difference 0.0 (t 0.05, p 0.962). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

41 selected calls, 31 right, mean 6.521% (t 2.13). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 49 names / 5 days; Brier 0.2396 (skill 0.042); direction 27/46 (p 0.3019956131896606); 1 recs, 1 right, mean 4.699% (t None, p None); leaning views: |p_up-50| >=5: 19/32 right, 1.469% on the lean's side (t 0.62, p 0.377); |p_up-50| >=7: 13/18 right, 4.898% on the lean's side (t 1.71, p 0.096); |p_up-50| >=10: 8/10 right, 4.313% on the lean's side (t 1.0, p 0.109)
- control: 49 names / 5 days; Brier 0.2463 (skill 0.015); direction 27/48 (p 0.4708790136217118); 0 recs; leaning views: |p_up-50| >=5: 18/32 right, 2.45% on the lean's side (t 0.94, p 0.597); |p_up-50| >=7: 7/12 right, -3.646% on the lean's side (t -1.0, p 0.774); |p_up-50| >=10: 4/6 right, -3.335% on the lean's side (t -0.7, p 0.688)

## Gate

Current version hp.v5: 37 resolved names over 4 run days (needs 30 over 3). Gate OPEN. Drift alarm: no (60 recent pairs, diff -0.004, t -0.52).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
