import numpy as np
def wr(x,g):
    r=x.groupby(g).rank(); n=x.groupby(g).transform('size'); return ((r-(n+1)/2)/n).to_numpy()
def resid(a,B):
    B=np.column_stack(B); return a-B@np.linalg.lstsq(B,a,rcond=None)[0]
