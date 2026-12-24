from lib import *
import sys,json
d=load(); P=d[d.pct.notna()&d.market.isin(['EU','JP'])].copy(); EU=P[P.market=='EU'].copy(); JP=P[P.market=='JP'].copy()
P['hs']=P.impact.fillna(0); EU['hs']=EU.impact
def diff(f,x1,x2,B=2000,minn=3):
    """paired day bootstrap of rho(x1)-rho(x2)"""
    f=f[['date',x1,x2,'scaled']].dropna(); f=f[f.groupby('date').scaled.transform('size')>=minn]; k=f.groupby('date'); m=k.scaled.transform('size'); c=k.ngroup().values; G=c.max()+1
    z={v:((k[v].rank()-(m+1)/2)/m).values for v in(x1,x2,'scaled')}
    S=lambda a,b: np.bincount(c,z[a]*z[b],G)
    I=RNG.integers(0,G,(B,G)); r=lambda x,J: S(x,'scaled')[J].sum(-1)/np.sqrt(S(x,x)[J].sum(-1)*S('scaled','scaled')[J].sum(-1))
    b=r(x1,I)-r(x2,I); a=np.arange(G); return dict(diff=round(r(x1,a)-r(x2,a),3),lo=round(np.percentile(b,2.5),3),hi=round(np.percentile(b,97.5),3),n=len(f))
print('A panel vs hunter own number EU',diff(EU,'pct','impact'),'| vs opus55 judge',diff(EU,'pct','opus55'))
print('  rank agreement panel~hunter (EU)',round(EU.pct.corr(EU.impact,method='spearman'),2),'same side',round((np.sign(EU.pct)==np.sign(EU.impact))[EU.impact!=0].mean(),2))
# same-size books: hunter's 122 largest |impact| vs panel's 122
for n in(76,122):
    a=EU.assign(a=EU.impact.abs()).nlargest(n,'a').assign(r=lambda x:np.sign(x.impact)*x.move,s=lambda x:np.sign(x.impact)*x.scaled); b=EU.nlargest(n,'apct')
    print(f'  top {n}: hunter',mean_day(a,'r'),'scaled',mean_day(a,'s')['mean'],'\n          panel ',mean_day(b,'ret'),'scaled',mean_day(b,'srt')['mean'])
dis=EU[(np.sign(EU.pct)!=np.sign(EU.impact))&(EU.impact!=0)]; print('  panel flips the hunter:',mean_day(dis,'ret'))
print('\nB anchor interaction (rho named minus not named), label permutation within market')
def dr(f,lab): 
    a=rho_day(f[lab],'pct','scaled',B=2); b=rho_day(f[~lab],'pct','scaled',B=2); return a['rho']-b['rho']
for nm,f in(('EU',EU),('EU disc',EU[EU.period=='disc']),('EU turnover>=1m',EU[EU.turnover>=1e6]),('EU <1m',EU[EU.turnover<1e6]),('JP',JP)):
    f=f[f.anchor.notna()]; lab=f.anchor.astype(str).eq('True').values
    try:
        o=dr(f,lab); pm=[]
        for _ in range(150):
            s=pd.Series(lab,index=f.index).groupby(f.date).transform(lambda x:RNG.permutation(x.values)).values.astype(bool); pm.append(dr(f,s))
        print(' ',nm,'named',int(lab.sum()),'not',int((~lab).sum()),'diff',round(o,3),'p',round(np.mean(np.abs(np.array(pm)-np.mean(pm))>=abs(o-np.mean(pm))),3))
    except TypeError: print(' ',nm,'too few')
print('  Dec only: named',rho_day(EU[(EU.period=='dec')&(EU.anchor.astype(str)=='True')],'pct','scaled',minn=2),'not',rho_day(EU[(EU.period=='dec')&(EU.anchor.astype(str)=='False')],'pct','scaled',minn=2))
print('\nC what the live account can trade (from sealed spot, ~20-40 min before the order, to close D)')
E=EU[(EU.spot>0)&EU.sell.notna()].copy(); E['mv_spot']=(E.sell/E.spot-1)*100
ratio=E.sell/E.spot; E=E[(ratio>.3)&(ratio<3)]   # pence/pound or split mismatches
E['pre']=np.sign(E.pct)*(E.buy/E.spot-1)*100; E['rs']=np.sign(E.pct)*E.mv_spot
for nm,f in(('>=70, turnover>=200k (live rule)',E[(E.apct>=70)&(E.turnover>=2e5)]),('>=80 same',E[(E.apct>=80)&(E.turnover>=2e5)])):
    print(' ',nm,'spot->close D',mean_day(f,'rs'),'\n     close->close',mean_day(f,'ret'),'\n     spot->close D-1 (last hour)',mean_day(f,'pre'))
    for c in(.5,1.0,1.5): g=f.assign(net=f.ret-f.stamp-c); print('     net of buy taxes and',c,'% round trip',{k:v for k,v in mean_day(g,'net').items() if k in('mean','lo','hi','med','drop3')})
    print('     mean buy tax',round(f.stamp.mean(),2),'long/short',(f.pct>0).sum(),(f.pct<0).sum())
print('\nD tail: worst losses of the >=70 book'); print(EU[EU.apct>=70].nsmallest(8,'ret')[['date','ticker','sub','pct','ret','exp','ru5','turnover']].to_string(index=False))
f=EU[(EU.apct>=70)&~((EU.ru5<-50))]; print('  without the one name that had fallen 95% in 5 days:',mean_day(f,'ret'))
print('\nE confirmation status by submarket (EU, rankable)'); EU['conf']=EU.event_occurred.astype(str); print(pd.crosstab([EU['sub'],EU.date.str[:7]],EU.conf).unstack(fill_value=0).to_string())
q=EU.assign(r=(EU.move.abs()/EU.exp)); print(q.groupby('conf').r.median().round(2).to_dict(),'median |move|/expected')
print('\nF names per run day by month'); print(d[d.date>='2026-10-12'].groupby(['market',d.date.str[:7]]).agg(names=('move','size'),days=('date','nunique')).to_string())
print('\nG expected move calibration: median |move|/exp by history basis'); d['ar']=d.move.abs()/d.exp; print(d.groupby(['market','hist_basis']).ar.agg(['median','size']).round(2).to_string())
print('\nH power: days needed for t=2 on the >=70 raw book (EU)'); x=EU[EU.apct>=70]; g=x.groupby('date').ret.mean(); print('  day mean',g.mean().round(2),'sd',g.std().round(2),'days for t=2 at +1%',int((2*g.std()/1)**2), 'without 3 largest: sd',g[g.abs()<g.abs().nlargest(3).min()].std().round(2))
