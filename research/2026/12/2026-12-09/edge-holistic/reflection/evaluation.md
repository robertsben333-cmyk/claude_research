# Stage H evaluation

Generated 2026-12-09T19:41:00+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 25 names / 3 days; Brier 0.2558 (skill -0.023); direction 13/24 (p 0.8388197422027588); 0 recs; leaning views: |p_up-50| >=5: 8/16 right, -1.251% on the lean's side (t -0.42, p 1.0); |p_up-50| >=7: 2/5 right, -3.371% on the lean's side (t -0.7, p 1.0); |p_up-50| >=10: 0/1 right, -22.096% on the lean's side (t None, p 1.0); vs control on the same names: 25 pairs, Brier diff -0.011 (t -0.88)

- **control (frozen hp.v1)**: 179 names / 21 days; Brier 0.2442 (skill 0.023); direction 93/169 (p 0.21829362198505015); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 56/93 right, 2.653% on the lean's side (t 1.77, p 0.061); |p_up-50| >=7: 25/38 right, 1.726% on the lean's side (t 0.77, p 0.073); |p_up-50| >=10: 11/15 right, 2.291% on the lean's side (t 0.55, p 0.118)

- pairs with control design **all_names**: 159, Brier diff 0.001 (t 0.36)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

179 pairs, mean Brier difference -0.0 (t -0.03, p 0.975). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

36 selected calls, 27 right, mean 6.033% (t 1.77). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 49 names / 5 days; Brier 0.2491 (skill 0.004); direction 24/43 (p 0.542384011856484); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 19/35 right, -0.625% on the lean's side (t -0.24, p 0.736); |p_up-50| >=7: 12/21 right, 0.11% on the lean's side (t 0.03, p 0.664); |p_up-50| >=10: 5/8 right, -1.127% on the lean's side (t -0.17, p 0.727)
- control: 49 names / 5 days; Brier 0.2557 (skill -0.023); direction 23/47 (p 1.0); 1 recs, 0 right, mean -28.744% (t None, p None); leaning views: |p_up-50| >=5: 14/29 right, -2.139% on the lean's side (t -0.79, p 1.0); |p_up-50| >=7: 6/12 right, -6.252% on the lean's side (t -1.52, p 1.0); |p_up-50| >=10: 3/6 right, -8.155% on the lean's side (t -1.3, p 1.0)

## Gate

Current version hp.v5: 25 resolved names over 3 run days (needs 30 over 3). Gate closed. Drift alarm: no (60 recent pairs, diff -0.005, t -0.73).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
