from lib import *
d=load(); E=d[(d.market=='EU')&d.pct.notna()&(d.turnover>=2e5)]
for c in(70,80,90):
    f=E[E.apct>=c]
    for nm,g in(('all',f),('no name down >50% in 5 days',f[f.ru5>-50]),('selected 3 of 4',f[f.sel.astype(str)=='True']),('to 11-30',f[f.period=='disc']),('Dec',f[f.period=='dec'])):
        g=g.assign(net=g.ret-g.stamp-1.0); a=mean_day(g,'ret'); n=mean_day(g,'net')
        print(f">={c} {nm:28s} n {a['n']} days {a['days']} gross {a['mean']} [{a['lo']}, {a['hi']}] med {a['med']} drop3 {a['drop3']} hit {a['hit']} [{a['hlo']}, {a['hhi']}] | net of tax and 1%: {n['mean']} [{n['lo']}, {n['hi']}] med {n['med']}")
