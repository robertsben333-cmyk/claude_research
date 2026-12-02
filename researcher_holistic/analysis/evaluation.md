# Stage H evaluation

Generated 2026-12-02T19:46:39+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.374% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 25 names / 3 days; Brier 0.2519 (skill -0.008); direction 10/20 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 10/20 right, 4.401% on the lean's side (t 1.05, p 1.0); |p_up-50| >=7: 10/18 right, 5.531% on the lean's side (t 1.2, p 0.815); |p_up-50| >=10: 3/5 right, 3.081% on the lean's side (t 1.1, p 1.0); vs control on the same names: 25 pairs, Brier diff 0.014 (t 1.36)

- **control (frozen hp.v1)**: 130 names / 16 days; Brier 0.2399 (skill 0.04); direction 70/122 (p 0.12342708698379852); 1 recs, 1 right, mean 7.06% (t None, p None); leaning views: |p_up-50| >=5: 42/64 right, 4.825% on the lean's side (t 2.77, p 0.017); |p_up-50| >=7: 19/26 right, 5.408% on the lean's side (t 2.28, p 0.029); |p_up-50| >=10: 8/9 right, 9.255% on the lean's side (t 2.14, p 0.039)

- pairs with control design **all_names**: 110, Brier diff 0.005 (t 1.17)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

130 pairs, mean Brier difference 0.002 (t 0.6, p 0.548). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

29 selected calls, 22 right, mean 6.842% (t 1.74). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 48 names / 5 days; Brier 0.2507 (skill -0.003); direction 21/42 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 18/34 right, 3.39% on the lean's side (t 1.2, p 0.864); |p_up-50| >=7: 15/25 right, 5.9% on the lean's side (t 1.65, p 0.424); |p_up-50| >=10: 3/5 right, 3.081% on the lean's side (t 1.1, p 1.0)
- control: 48 names / 5 days; Brier 0.2404 (skill 0.038); direction 26/45 (p 0.3712980344710104); 1 recs, 1 right, mean 7.06% (t None, p None); leaning views: |p_up-50| >=5: 12/19 right, 4.563% on the lean's side (t 2.07, p 0.359); |p_up-50| >=7: 6/9 right, 5.297% on the lean's side (t 1.42, p 0.508); |p_up-50| >=10: 3/4 right, 4.324% on the lean's side (t 1.3, p 0.625)

## Gate

Current version hp.v4: 25 resolved names over 3 run days (needs 30 over 3). Gate closed. Drift alarm: no (60 recent pairs, diff 0.009, t 1.54).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
