# Stage H evaluation

Generated 2026-12-01T19:37:22+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.374% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 13 names / 2 days; Brier 0.2635 (skill -0.054); direction 5/12 (p 0.7744140625); 0 recs; leaning views: |p_up-50| >=5: 5/12 right, 4.219% on the lean's side (t 0.63, p 0.774); |p_up-50| >=7: 5/11 right, 5.042% on the lean's side (t 0.69, p 1.0); |p_up-50| >=10: 3/5 right, 3.081% on the lean's side (t 1.1, p 1.0); vs control on the same names: 13 pairs, Brier diff 0.026 (t 1.5)

- **control (frozen hp.v1)**: 118 names / 15 days; Brier 0.2402 (skill 0.039); direction 62/110 (p 0.2149765377432969); 0 recs; leaning views: |p_up-50| >=5: 40/60 right, 5.047% on the lean's side (t 2.74, p 0.013); |p_up-50| >=7: 18/24 right, 5.724% on the lean's side (t 2.26, p 0.023); |p_up-50| >=10: 7/7 right, 11.438% on the lean's side (t 2.2, p 0.016)

- pairs with control design **all_names**: 98, Brier diff 0.005 (t 1.16)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

118 pairs, mean Brier difference 0.002 (t 0.57, p 0.568). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

28 selected calls, 21 right, mean 7.034% (t 1.73). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 39 names / 5 days; Brier 0.2546 (skill -0.018); direction 17/37 (p 0.7428293587290682); 0 recs; leaning views: |p_up-50| >=5: 14/27 right, 2.934% on the lean's side (t 0.85, p 1.0); |p_up-50| >=7: 10/18 right, 5.744% on the lean's side (t 1.19, p 0.815); |p_up-50| >=10: 3/5 right, 3.081% on the lean's side (t 1.1, p 1.0)
- control: 39 names / 5 days; Brier 0.2426 (skill 0.03); direction 19/36 (p 0.8679394004284404); 0 recs; leaning views: |p_up-50| >=5: 11/17 right, 3.761% on the lean's side (t 1.38, p 0.332); |p_up-50| >=7: 6/8 right, 5.725% on the lean's side (t 1.41, p 0.289); |p_up-50| >=10: 2/2 right, 7.034% on the lean's side (t 1.49, p 0.5)

## Gate

Current version hp.v4: 13 resolved names over 2 run days (needs 30 over 3). Gate closed. Drift alarm: no (60 recent pairs, diff 0.008, t 1.22).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
