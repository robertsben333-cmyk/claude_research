# Stage H evaluation

Generated 2026-12-24T19:19:37+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 89 names / 12 days; Brier 0.2405 (skill 0.038); direction 54/85 (p 0.016508822028535212); 1 recs, 0 right, mean -0.801% (t None, p None); leaning views: |p_up-50| >=5: 30/46 right, 4.404% on the lean's side (t 2.13, p 0.054); |p_up-50| >=7: 12/18 right, 4.566% on the lean's side (t 1.65, p 0.238); |p_up-50| >=10: 5/9 right, 0.19% on the lean's side (t 0.05, p 1.0); vs control on the same names: 89 pairs, Brier diff -0.01 (t -1.83)

- **control (frozen hp.v1)**: 243 names / 30 days; Brier 0.2441 (skill 0.024); direction 128/231 (p 0.1141216648097288); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 76/125 right, 3.726% on the lean's side (t 2.8, p 0.02); |p_up-50| >=7: 33/51 right, 3.24% on the lean's side (t 1.52, p 0.049); |p_up-50| >=10: 15/21 right, 2.471% on the lean's side (t 0.82, p 0.078)

- pairs with control design **all_names**: 223, Brier diff -0.002 (t -0.49)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

243 pairs, mean Brier difference -0.003 (t -0.82, p 0.415). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

48 selected calls, 36 right, mean 6.126% (t 2.27). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 33 names / 5 days; Brier 0.2319 (skill 0.072); direction 22/32 (p 0.050102459732443094); 1 recs, 0 right, mean -0.801% (t None, p None); leaning views: |p_up-50| >=5: 12/15 right, 9.676% on the lean's side (t 2.33, p 0.035); |p_up-50| >=7: 3/4 right, 6.981% on the lean's side (t 2.35, p 0.625); |p_up-50| >=10: 2/3 right, 6.523% on the lean's side (t 1.57, p 1.0)
- control: 33 names / 5 days; Brier 0.2461 (skill 0.016); direction 19/33 (p 0.48685024166479707); 0 recs; leaning views: |p_up-50| >=5: 11/19 right, 5.849% on the lean's side (t 1.56, p 0.648); |p_up-50| >=7: 5/9 right, 9.258% on the lean's side (t 1.25, p 1.0); |p_up-50| >=10: 2/4 right, 2.036% on the lean's side (t 0.6, p 1.0)

## Gate

Current version hp.v5: 89 resolved names over 12 run days (needs 30 over 3). Gate OPEN. Drift alarm: no (60 recent pairs, diff -0.01, t -1.6).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
