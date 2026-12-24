from lib import *
def top(s,r,q=.2):
    a=np.abs(s); m=(a>=np.quantile(a,1-q))&(s!=0); return (np.sign(s)*r)[m].mean(),m
def dm(x,o='mv_strategy'): return (x[o]-x.groupby('run_date')[o].transform('mean')).to_numpy()
