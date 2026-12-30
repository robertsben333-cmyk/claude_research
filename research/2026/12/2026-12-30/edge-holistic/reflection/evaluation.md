# Stage H evaluation

Generated 2026-12-30T19:22:13+00:00. Window: entry run-day close; amc exit next open; bmo exit 13:00 ET report day.

Below about 30 names a version's numbers are noise; below 20 recommendations a hit rate tells almost nothing.

Read the leaning views first: the claim under test is that some events can be called with some certainty, so a version is judged on the views it leans on and on its recommendations, not on its average Brier alone.

## Per playbook version (evolving arm)

- **hp.v1**: 47 names / 4 days; Brier 0.2502 (skill -0.001); direction 21/43 (p 1.0); 0 recs; leaning views: |p_up-50| >=5: 13/24 right, 2.372% on the lean's side (t 0.72, p 0.839); |p_up-50| >=7: 7/9 right, 6.688% on the lean's side (t 1.92, p 0.18); |p_up-50| >=10: 1/3 right, -1.572% on the lean's side (t -0.72, p 1.0); vs control on the same names: 16 pairs, Brier diff -0.012 (t -1.53)
- **hp.v2**: 48 names / 4 days; Brier 0.236 (skill 0.056); direction 28/47 (p 0.24296021728332562); 1 recs, 1 right, mean 3.254% (t None, p None); leaning views: |p_up-50| >=5: 17/25 right, 4.989% on the lean's side (t 1.54, p 0.108); |p_up-50| >=7: 10/13 right, 10.024% on the lean's side (t 2.6, p 0.092); |p_up-50| >=10: 4/5 right, 13.588% on the lean's side (t 1.63, p 0.375); vs control on the same names: 40 pairs, Brier diff 0.001 (t 0.18)
- **hp.v3**: 49 names / 5 days; Brier 0.2439 (skill 0.024); direction 25/48 (p 0.8854334972865132); 0 recs; leaning views: |p_up-50| >=5: 18/28 right, 3.046% on the lean's side (t 1.54, p 0.185); |p_up-50| >=7: 9/12 right, 7.373% on the lean's side (t 2.12, p 0.146); |p_up-50| >=10: 3/3 right, 5.511% on the lean's side (t 5.49, p 0.25); vs control on the same names: 49 pairs, Brier diff 0.002 (t 0.26)
- **hp.v4**: 49 names / 5 days; Brier 0.2472 (skill 0.011); direction 21/39 (p 0.7492586247608415); 2 recs, 1 right, mean -12.023% (t -0.72, p 0.603); leaning views: |p_up-50| >=5: 21/39 right, 2.209% on the lean's side (t 0.76, p 0.749); |p_up-50| >=7: 20/34 right, 3.492% on the lean's side (t 1.12, p 0.392); |p_up-50| >=10: 8/12 right, 2.374% on the lean's side (t 0.6, p 0.388); vs control on the same names: 49 pairs, Brier diff 0.006 (t 0.78)
- **hp.v5**: 91 names / 13 days; Brier 0.2431 (skill 0.028); direction 54/87 (p 0.0314181102338461); 2 recs, 0 right, mean -5.12% (t -1.19, p 0.446); leaning views: |p_up-50| >=5: 30/47 right, 4.109% on the lean's side (t 2.01, p 0.079); |p_up-50| >=7: 12/19 right, 3.829% on the lean's side (t 1.41, p 0.359); |p_up-50| >=10: 5/10 right, -0.773% on the lean's side (t -0.2, p 1.0); vs control on the same names: 91 pairs, Brier diff -0.009 (t -1.67)

- **control (frozen hp.v1)**: 245 names / 31 days; Brier 0.2448 (skill 0.021); direction 128/233 (p 0.14935248220520594); 2 recs, 1 right, mean -10.842% (t -0.61, p 0.653); leaning views: |p_up-50| >=5: 76/127 right, 3.452% on the lean's side (t 2.61, p 0.033); |p_up-50| >=7: 33/52 right, 2.997% on the lean's side (t 1.42, p 0.07); |p_up-50| >=10: 15/22 right, 1.929% on the lean's side (t 0.66, p 0.134)

- pairs with control design **all_names**: 225, Brier diff -0.001 (t -0.41)
- pairs with control design **random_share_0.34**: 20, Brier diff -0.013 (t -1.79)

## The process: every evolving version against the frozen control, same names

245 pairs, mean Brier difference -0.002 (t -0.73, p 0.463). The lineage row pools every evolving version on purpose: it tests the PROCESS (does self-revision beat a frozen approach on the same names), not any one version. Judge a version only on its own row.

## Stage E-P on the same names

50 selected calls, 36 right, mean 5.333% (t 2.01). stage E-P's selected calls (panel_pct >= 80) on the names stage H also researched, priced on stage H's window.

## Last five run days

- evolving: 28 names / 5 days; Brier 0.2443 (skill 0.023); direction 17/27 (p 0.24778856337070465); 2 recs, 0 right, mean -5.12% (t -1.19, p 0.446); leaning views: |p_up-50| >=5: 9/13 right, 8.706% on the lean's side (t 1.74, p 0.267); |p_up-50| >=7: 2/4 right, 1.222% on the lean's side (t 0.3, p 1.0); |p_up-50| >=10: 1/3 right, -1.156% on the lean's side (t -0.25, p 1.0)
- control: 28 names / 5 days; Brier 0.2517 (skill -0.007); direction 15/28 (p 0.8505540192127228); 0 recs; leaning views: |p_up-50| >=5: 8/16 right, 4.857% on the lean's side (t 1.05, p 1.0); |p_up-50| >=7: 4/8 right, 9.491% on the lean's side (t 1.12, p 1.0); |p_up-50| >=10: 2/4 right, 1.222% on the lean's side (t 0.3, p 1.0)

## Gate

Current version hp.v5: 91 resolved names over 13 run days (needs 30 over 3). Gate OPEN. Drift alarm: no (60 recent pairs, diff -0.01, t -1.55).

revise only with >= 30 resolved names over >= 3 run days on the current version; at most 3 ops, each citing >= 3 resolved names; on a drift alarm only revert_to
