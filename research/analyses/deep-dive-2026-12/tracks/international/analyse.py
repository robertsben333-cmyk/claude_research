from lib import *
import itertools
d=load(); P=d[d.pct.notna()&d.market.isin(['EU','JP'])].copy(); V=0
def show(t,rows):
    global V; V+=len(rows); print('\n##',t); print(pd.DataFrame([r for r in rows if r]).to_string(index=False))
R=lambda f,l,x='pct',y='scaled',**k:(lambda r: dict(cut=l,**r) if r else dict(cut=l,n=f[x].notna().sum()))(rho_day(f,x,y,**k))
M=lambda f,l,y:dict(cut=l,**mean_day(f,y))
EU=P[P.market=='EU']; JP=P[P.market=='JP']
show('1. panel rank (within day)',[R(P,'EU+JP'),R(EU,'EU'),R(JP,'JP'),R(EU[EU.period=='disc'],'EU to 11-30'),R(EU[EU.period=='dec'],'EU Dec',minn=2),R(EU[EU.event_occurred.astype(str)=='True'],'EU confirmed'),R(EU[EU.event_occurred.isna()],'EU unconfirmed')])
show('2. other rankers EU',[R(EU,x,x) for x in('impact','opus5','opus55','sonnet55','fable51','lean','ru5','ru20','ru60','h_pup','pvb')])
show('2b. other rankers JP',[R(JP,x,x) for x in('impact','opus5','opus55','sonnet55','fable51','lean','ru5','ru20')])
A=d[~d.version.str.contains('v1 |onbekend')]
show('2c. hunter key on every hunted name incl. AU, CA',[R(d[d.market==m],m,'impact') for m in('EU','JP','AU','CA')]+[R(d,'all','impact'),R(d,'lean all','lean'),R(d,'-ru20 all','ru20')])
for m,f in(('EU',EU),('JP',JP)):
    rows=[]
    for lo,hi in((0,20),(20,40),(40,60),(60,70),(70,80),(80,90),(90,101)): rows.append(M(f[(f.apct>=lo)&(f.apct<hi)],f'{lo}-{hi}','ret'))
    show(m+' 3. raw return on the side by band',rows)
    rows=[]
    for c in(70,80):
        h=f[f.apct>=c]
        for y in('ret','srt','retdm'): rows.append(M(h,f'>={c} {y}',y))
        rows+= [M(h[h.pct>0],f'>={c} long','ret'),M(h[h.pct<0],f'>={c} short','ret'),M(h[h.pct>0],f'>={c} long dm','retdm'),M(h[h.pct<0],f'>={c} short dm','retdm'),M(h[h.period=='disc'],f'>={c} to 11-30','ret'),M(h[h.period=='dec'],f'>={c} Dec','ret')]
    rows+=[M(f,'all names','ret'),M(f,'all names srt','srt'),M(f[f.sel.astype(str)=='True'],'selected 3 of 4','ret')]
    show(m+' 4. books',rows)
f=EU.assign(sh=-EU.move); show('EU short everything',[M(f,'all','sh'),M(f[f.period=='disc'],'to 11-30','sh')]); f=JP.assign(sh=-JP.move); show('JP short everything',[M(f,'all','sh')])
E70=EU[EU.apct>=70]
EU=EU.assign(tb=pd.cut(EU.turnover,[0,1e6,5e6,25e6,1e12],labels=['<1m','1-5m','5-25m','>25m']).astype(str),month=EU.date.str[:7],hb=EU.hist_basis.str[:8],anc=EU.anchor.astype(str),reg=EU['sub'].map(lambda s:'nordic' if s in('se','dk','no','fi') else 'uk' if s=='uk' else 'cont'),es=np.where(EU.event_occurred.isna(),'unconf','conf'))
for c in('reg','sub','anc','hb','tb','month','session','es'):
    rows=[]
    for v,g in EU.groupby(c):
        a=R(g,f'{c}={v}'); b=mean_day(g[g.apct>=70],'ret'); s=mean_day(g[g.apct>=70],'srt')
        a.update(n70=b['n'],ret70=b.get('mean'),lo70=b.get('lo'),hi70=b.get('hi'),med70=b.get('med'),hit70=b.get('hit'),srt70=s.get('mean')); rows.append(a)
    show('5. EU by '+c,rows)
rows=[]
for v,g in JP.groupby(JP.anchor.astype(str)):
    a=R(g,f'JP short register names it={v}'); b=mean_day(g[g.apct>=70],'ret'); a.update(n70=b['n'],ret70=b.get('mean'),hit70=b.get('hit')); rows.append(a)
for v,g in JP.groupby('entry_basis'): rows.append(R(g,'JP '+v))
show('6. JP cuts',rows)
print('\nlargest |move| in the EU >=70 book'); print(E70.loc[E70.move.abs().sort_values(ascending=False).index[:12],['date','ticker','sub','pct','move','exp','event_occurred','turnover','ru5']].to_string(index=False))
print('variants printed',V)
