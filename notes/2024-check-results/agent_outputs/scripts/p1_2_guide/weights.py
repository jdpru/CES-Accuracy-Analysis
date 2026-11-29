import sys, json
import pandas as pd, numpy as np
f24, f22, meta24 = sys.argv[1], sys.argv[2], sys.argv[3]
W = ['commonweight','commonpostweight','vvweight','vvweight_post']
cols = W + ['tookpost','inputstate','inputstate_post','TS_voterstatus','TS_g2024','starttime','endtime','starttime_post','endtime_post','citizen' ]
import pyarrow.parquet as pq
sch = pq.read_schema(f24).names
d = pd.read_parquet(f24, columns=[c for c in cols if c in sch])
print("N rows", len(d)); print("missing cols", [c for c in cols if c not in sch])
print("tookpost", d.tookpost.value_counts(dropna=False).to_dict())
for w in W:
    x = d[w]
    nn = x.notna()
    print(f"{w}: n_nonmiss={nn.sum()} mean={x.mean():.6f} sd={x.std():.6f} min={x.min():.6g} max={x.max():.6f} sum={x.sum():.2f} n>15={(x>15).sum()} n==max={(x==x.max()).sum()} zero={(x==0).sum()}")
    print("   nonmiss by tookpost", d.loc[nn,'tookpost'].value_counts(dropna=False).to_dict(), " missing among tookpost==1:", (d.tookpost.eq(1) & ~nn).sum())
    print("   quantiles", x.quantile([.5,.9,.99,.999]).round(4).to_dict())
# vv weights vs TS_voterstatus
for w in ['vvweight','vvweight_post']:
    print(w, 'nonmiss x TS_voterstatus notna:', pd.crosstab(d[w].notna(), d.TS_voterstatus.notna()).to_dict())
print('TS_voterstatus', d.TS_voterstatus.value_counts(dropna=False).to_dict())
print('TS_g2024', d.TS_g2024.value_counts(dropna=False).sort_index().to_dict())
# post weight among tookpost
# times
for c in ['starttime','endtime','starttime_post','endtime_post']:
    if c in d:
        x = d[c]
        print(c, x.dtype, x.min(), x.max())
