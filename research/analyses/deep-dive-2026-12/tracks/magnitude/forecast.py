"""1. Who forecasts |move| best? Ranks within the day, scaled walk-forward error, and incremental value over the implied move."""
from load import *; from stats import *; import statsmodels.api as sm
d=load(); S=['imp','hmed','rvd','searcher_abs','judge']+[f'ep_{m}_abs_move_pct' for m in MEM]
def block(x,preds,lab):
    print(f'\n## {lab}: {len(x)} names, {x.run_date.nunique()} days; median |move| {x.A.median():.2f}, mean {x.A.mean():.2f}')
    for p in preds:
        rho=rhoCI(x,p); rs=wdrho(x,p,'As')
        rat=bootsum(x.A,x[p],x.run_date)
        print(f'  {p:26s} within-day rho {fmt(rho)}  (traded window {rs:+.3f})  mean|move|/mean forecast {rat[0]:.2f} [{rat[1]:.2f},{rat[2]:.2f}]  share of moves > forecast {(x.A>x[p]).mean():.2f}')
c=d.dropna(subset=['imp','hmed','rvd'])
block(c,S,'names with a usable implied move and a history')
for s in ['v2','v3_dev','v3_nov']: block(c[c['sample']==s],['imp','hmed','searcher_abs','judge'],s)
n=d[d.imp.isna()].dropna(subset=['hmed','rvd']); block(n,['hmed','rvd','searcher_abs','judge'],'NO usable implied move (history exists)')
n0=d[d.imp.isna()&d.hmed.isna()&d.rvd.notna()]; block(n0,['rvd','searcher_abs','judge'],'neither implied nor history')
print('\n## judge minus implied, within-day rho'); print('  ',fmt(rhoCI(c,'judge',minus='imp')))
print('## judge minus hist, no options'); print('  ',fmt(rhoCI(n,'judge',minus='hmed')))
# how much of the judge is a copy of the anchor?
q=np.log(c.judge/c.imp); print(f'\njudge/implied: median ratio {np.exp(q.median()):.2f}, p10 {np.exp(q.quantile(.1)):.2f} p90 {np.exp(q.quantile(.9)):.2f}; corr of logs {np.corrcoef(np.log(c.judge),np.log(c.imp))[0,1]:.2f}; within 10% of implied {(q.abs()<np.log(1.1)).mean():.2f}')
# encompassing: gamma GLM, log link, day-clustered
def glm(x,cols,y='A'):
    X=sm.add_constant(np.log(x[cols])); g=x.run_date.astype('category').cat.codes
    m=sm.GLM(x[y].clip(lower=.05),X,family=sm.families.Gamma(sm.families.links.Log())).fit(cov_type='cluster',cov_kwds=dict(groups=g)); print('  ',{k:f'{m.params[k]:+.2f} (z {m.tvalues[k]:+.1f})' for k in cols})
print('\n## Gamma GLM, elasticities, day-clustered'); 
for y in('A','As'):
    print(' target',y)
    for cols in (['imp'],['judge'],['imp','judge'],['imp','searcher_abs'],['imp','hmed'],['imp','rvd'],['imp','hmed','rvd','judge']): glm(c,cols,y)
print(' no implied, history'); [glm(n,k) for k in (['hmed'],['judge'],['hmed','judge'],['hmed','rvd'],['hmed','rvd','judge'])]
