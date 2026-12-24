"""Family-wise p for the 'strong H lean' lead: joint shuffle of the H views within day-blind |E-P| halves, max |gap|/se over 27 cells
(E-P >= 60/70/80 x evolving/control/mean x lean >= 3/5/7). Run: python3 familywise.py > familywise.txt"""
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); RNG=np.random.default_rng(5)
d=pd.read_csv(H+'/../../data/panel_discovery.csv'); d=d[(d['sample']!='v2')&(d.panel_pct>=60)&d.h_evolving_p_up.notna()].reset_index(drop=True); s=np.sign(d.panel_pct_signed)
V=np.column_stack([s*(d.h_evolving_p_up-50),s*(d.h_control_p_up-50)]); V=np.column_stack([V,np.nanmean(V,axis=1)]); r=(s*d.mv_strategy).to_numpy(); p=d.panel_pct.to_numpy(); hc=~np.isnan(V[:,1])
st=(p>np.median(p))*2+hc
def mx(V):
    o=[]
    for lo in(60,70,80):
        for k in range(3):
            for t in(3,5,7):
                ok=(p>=lo)&~np.isnan(V[:,k]); a=r[ok&(V[:,k]>=t)]; b=r[ok&~(V[:,k]>=t)]
                if min(len(a),len(b))>=5: o.append((a.mean()-b.mean())/np.sqrt(a.var(ddof=1)/len(a)+b.var(ddof=1)/len(b)))
    return np.array(o)
o=mx(V); n=[]
for _ in range(3000):
    i=np.arange(len(r))
    for q in np.unique(st): j=np.where(st==q)[0]; i[j]=RNG.permutation(j)
    n.append(np.max(np.abs(mx(V[i]))))
print(len(d),'calls; cells',len(o),'positive',int((o>0).sum()),'max t',o.max().round(2),'family-wise p',np.mean(np.array(n)>=np.abs(o).max()).round(3))
