"""The one arm whose option payoff is exact: contracts expiring at the close of the reaction day."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from straddle import *
e=c[c['T']==1].copy(); e['pay']=(e.Sx-e.strike).abs()/e.spot*100; e['gross']=(e.strad-e.pay)/e.strad
i,o=cost(e); e['net']=e.gross-(i+o)/e.strad; e['net_in_only']=e.gross-i/e.strad
print(e[['run_date','ticker','session','strad','atm_spread','mv_close','pay','gross','net']].round(2).to_string(index=False))
print(e.groupby('run_date')[['gross','net']].agg(['mean','size']).round(2)); print('mean/median net',e.net.mean().round(3),e.net.median().round(3),'net>0',(e.net>0).sum(),len(e),'worst',e.net.min().round(2),'short gain % of spot',((e.net*e.strad).mean()).round(2))
w=c.copy(); w['wd']=pd.to_datetime(w.run_date).dt.dayofweek; w['net']=(-pnl(w)-sum(cost(w)))/w.strad; w['g']=-pnl(w)/w.strad
print('\nby sessions to expiry, short gross / net at k=1:'); 
for a,b in((1,1),(2,2),(3,3),(4,5),(6,15),(16,30)):
    y=w[w['T'].between(a,b)]; print(f'  T {a}-{b}: n {len(y)} days {y.day.nunique()} gross',[round(v,2) for v in bootsum(y.g*y.strad,y.strad,y.day)],'net',[round(v,2) for v in bootsum(y.net*y.strad,y.strad,y.day)])
t=c[c.atm_spread<=.2]; print('atm_spread<=.20 incl.: names per week with expiry within 1 session',(e.atm_spread<=.2).sum())
