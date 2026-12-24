"""Is the ledger's intraday clock right after the US left summer time (2026-11-01)? edge_exit.py line 52 hard-codes UTC-4.
Compares ledger prices with scorebord-frozen.json, which build_scorebord.py prices with the real New York time zone."""
import json,os,statistics as st
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../../..')
f=json.load(open(R+'/dashboard/data/scorebord-frozen.json')); L=json.load(open(R+'/dashboard/data/ledger.json'))
same=lambda a,b: a and b and abs(a/b-1)<2e-4
for lab,lo,hi in(('summer time, 10-14..10-29','2026-10-14','2026-10-29'),('winter time, 11-02..12-22','2026-11-02','2026-12-22')):
    N=[(r,f.get(r['run_date']+'|'+r['ticker'])) for r in L['names_panel'] if lo<=r['run_date']<=hi]; N=[(r,z) for r,z in N if z]
    print(lab,'names',len(N),'days',len({r['run_date'] for r,_ in N}))
    e=[(r['enpx'],z['entry']) for r,z in N if r.get('enpx')]
    print('  true 13:30 ET entry equals the ledger column labelled 13:30:',sum(bool(same(x.get('1330'),y)) for x,y in e),'| labelled 14:30:',sum(bool(same(x.get('1430'),y)) for x,y in e),'of',len(e))
    b=[(r,z) for r,z in N if r['session']=='bmo']
    g=lambda r,h: r['entry_close']*(1+r[h]/100) if r.get(h) is not None else None
    print('  true 13:00 ET bmo exit equals ledger hr_21 (13:00):',sum(bool(same(g(r,'hr_21'),z['exit'])) for r,z in b),'| hr_22 (14:00):',sum(bool(same(g(r,'hr_22'),z['exit'])) for r,z in b),'of',len(b))
    a=[(r,z,100*(r['px']['open']-z['exit'])/r['entry_close']) for r,z in N if r['session']=='amc' and r['px'].get('open')]
    d=sorted(abs(x[2]) for x in a); print('  amc opening price: mv_open error, points: mean',round(st.mean(d),2),'median',round(st.median(d),2),'share over 1 point',round(sum(x>1 for x in d)/len(d),2),'max',round(d[-1],1),'n',len(d))
import csv
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corrected_mv_open_amc.csv'),'w',newline='') as fh:
    c=csv.writer(fh); c.writerow(['run_date','ticker','mv_open_ledger','mv_open_corrected'])
    for r in L['names_panel']:
        z=f.get(r['run_date']+'|'+r['ticker'])
        if r['session']=='amc' and z and z.get('exit') and r['run_date']>='2026-11-02': c.writerow([r['run_date'],r['ticker'],r.get('mv_open'),round((z['exit']/r['entry_close']-1)*100,3)])
