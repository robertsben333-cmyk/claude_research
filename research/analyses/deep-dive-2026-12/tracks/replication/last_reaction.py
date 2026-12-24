"""Post hoc: follow the last reaction with no panel at all, on every US name with a sealed history. Stage E names (before 14 Oct) are outside every other sample."""
from followup import *
print('\n=====LAST REACTION')
rows=[];led=json.load(open(R+'/dashboard/data/ledger.json'))
for n in led['names']:
    p=f"{R}/{n['run']}/baselines/{n['ticker']}.json"
    if n['run_date']>='2026-10-14' or n.get('pending') or n.get('duplicate_event') or n.get('mv_strategy') is None or not os.path.exists(p): continue
    m=(json.load(open(p)).get('history') or {}).get('moves') or []
    if m and m[0].get('move_pct') is not None: rows.append(dict(run_date=n['run_date'],ticker=n['ticker'],event_date=n.get('event_date'),last_reaction=m[0]['move_pct'],mv_strategy=n['mv_strategy'],mv_close=n['mv_close'],per='stage E (Sep to 13 Oct)'))
F=pd.concat([pd.DataFrame(rows),d.assign(per=d['sample'])[['run_date','ticker','event_date','last_reaction','mv_strategy','mv_close','per']]])
F=F[F.last_reaction.notna()].drop_duplicates(['ticker','event_date']).reset_index(drop=True)
for col in('mv_strategy','mv_close'):
    for k,z in [*F.groupby('per'),('all',F)]:
        z=z.assign(mv=z[col]);y=np.sign(z.last_reaction)*z.mv
        show(f'{col} {k}: mean',z,lambda W,y=y:wmean(y.values,W));show(f'{col} {k}: rho',*rho(z,'last_reaction'))
        print(f'      median {y.median():+.2f} right {(y>0).mean():.3f} drop3 {y.drop(y.abs().nlargest(3).index).mean():+.2f}')
