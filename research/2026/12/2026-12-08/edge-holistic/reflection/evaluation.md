# Stage H evaluation

Generated 2026-12-08T19:36:49+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 13 names / 2 days; Brier 0.2568 (skill -0.027); direction 6/13 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 5/10 right, 0.532% on the lean's side (t 0.2, p 1.0); |p_up-50| >=7: 1/3 right, 0.719% on the lean's side (t 0.36, p 1.0); vs control on the same names: 13 pairs, Brier diff -0.019 (t -0.93)

- **control (frozen hp.v1)**: 167 names / 20 days; Brier 0.2433 (skill 0.027); direction 88/158 (p 0.17604418967235932); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 52/85 right, 3.139% on the lean's side (t 2.01, p 0.05); |p_up-50| >=7: 24/34 right, 3.157% on the lean's side (t 1.39, p 0.024); |p_up-50| >=10: 10/14 right, 2.234% on the lean's side (t 0.5, p 0.18)

- pairs with control design **all_names**: 147, Brier diff 0.002 (t 0.41)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

167 pairs, mean Brier difference -0.0 (t -0.0, p 1.0). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

36 selected calls, 27 right, mean 6.033% (t 1.77). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 49 names / 5 days; Brier 0.2454 (skill 0.018); direction 22/40 (p 0.6358280026288412); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/37 right, 1.104% on the lean's side (t 0.48, p 0.511); |p_up-50| >=7: 16/26 right, 2.516% on the lean's side (t 0.9, p 0.327); |p_up-50| >=10: 5/7 right, 1.869% on the lean's side (t 0.28, p 0.453)
- control: 49 names / 5 days; Brier 0.251 (skill -0.004); direction 26/48 (p 0.6654658120766186); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 12/25 right, -1.439% on the lean's side (t -0.52, p 1.0); |p_up-50| >=7: 6/10 right, -3.004% on the lean's side (t -0.69, p 0.754); |p_up-50| >=10: 3/7 right, -6.97% on the lean's side (t -1.26, p 1.0)

## Gate

Current version hp.v5: 13 resolved names over 2 run days (needs 30 over 3). Gate closed. Drift alarm: no (60 recent pairs, diff -0.001, t -0.17).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
