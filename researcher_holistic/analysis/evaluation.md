# Stage H evaluation

Generated 2026-12-23T19:17:38+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 87 names / 11 days; Brier 0.2388 (skill 0.045); direction 53/83 (p 0.015232201861994659); 0 recs; leaning views: |p_up-50| >=5: 30/45 right, 4.519% on the lean's side (t 2.14, p 0.036); |p_up-50| >=7: 12/17 right, 4.882% on the lean's side (t 1.67, p 0.143); |p_up-50| >=10: 5/8 right, 0.314% on the lean's side (t 0.07, p 0.727); vs control on the same names: 87 pairs, Brier diff -0.011 (t -1.96)

- **control (frozen hp.v1)**: 241 names / 29 days; Brier 0.2437 (skill 0.025); direction 127/229 (p 0.11254893359839849); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 75/123 right, 3.688% on the lean's side (t 2.74, p 0.019); |p_up-50| >=7: 33/50 right, 3.321% on the lean's side (t 1.52, p 0.033); |p_up-50| >=10: 15/20 right, 2.634% on the lean's side (t 0.83, p 0.041)

- pairs with control design **all_names**: 221, Brier diff -0.002 (t -0.57)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

241 pairs, mean Brier difference -0.003 (t -0.89, p 0.373). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

48 selected calls, 36 right, mean 6.126% (t 2.27). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 42 names / 5 days; Brier 0.229 (skill 0.084); direction 29/41 (p 0.011507789735333063); 0 recs; leaning views: |p_up-50| >=5: 16/20 right, 7.456% on the lean's side (t 2.16, p 0.012); |p_up-50| >=7: 5/6 right, 5.439% on the lean's side (t 1.3, p 0.219); |p_up-50| >=10: 2/3 right, 2.001% on the lean's side (t 0.24, p 1.0)
- control: 42 names / 5 days; Brier 0.2434 (skill 0.026); direction 23/41 (p 0.5327092552361137); 0 recs; leaning views: |p_up-50| >=5: 12/20 right, 5.122% on the lean's side (t 1.41, p 0.503); |p_up-50| >=7: 6/9 right, 10.37% on the lean's side (t 1.42, p 0.508); |p_up-50| >=10: 3/4 right, 4.537% on the lean's side (t 1.26, p 0.625)

## Gate

Current version hp.v5: 87 resolved names over 11 run days (needs 30 over 3). Gate OPEN. Drift alarm: no (60 recent pairs, diff -0.011, t -1.84).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
