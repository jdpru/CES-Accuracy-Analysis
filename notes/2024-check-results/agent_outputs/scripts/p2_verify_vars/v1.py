import pandas as pd, json, sys
S=sys.argv[1]
m24=json.load(open(f"{S}/out/ces24_meta.json")); m22=json.load(open(f"{S}/out/ces22_meta.json"))
V24={v['name']:v for v in m24['vars']}; V22={v['name']:v for v in m22['vars']}
def lab(m,V,n):
    v=V.get(n); 
    if not v: return None
    return v['label'], m['value_labels'].get(v['vallab'])
d=pd.read_parquet(f"{S}/out/ces24.parquet")
d22=pd.read_parquet(f"{S}/out/ces22.parquet",columns=['CC22_361','tookpost','commonpostweight','immstat'])
for n,m,V in [("CC24_368",m24,V24),("CC24_361b",m24,V24),("CC24_361",m24,V24),("CC22_361",m22,V22)]:
    print(n, lab(m,V,n))
print(d.CC24_368.value_counts(dropna=False).sort_index())
print(d.CC24_361b.value_counts(dropna=False).sort_index())
print("22:",d22.CC22_361.value_counts(dropna=False).sort_index())
print("post miss 368:", d.loc[d.tookpost==2,'CC24_368'].isna().sum())
# immstat
print("immstat", d.immstat.value_counts(dropna=False).sort_index().to_dict())
print("immstat==2 post", ((d.immstat==2)&(d.tookpost==2)).sum(), "NaN", d.immstat.isna().sum(), "NaN post", (d.immstat.isna()&(d.tookpost==2)).sum())
print(pd.crosstab(d.cit1.fillna(-9), d.immstat.fillna(-9)))
print(lab(m24,V24,'immstat'), lab(m24,V24,'cit1'))
# CC24_410
print(lab(m24,V24,'CC24_410'))
p=d[d.tookpost==2]
print("410 post", p.CC24_410.value_counts(dropna=False).sort_index().to_dict())
print("410 all", d.CC24_410.value_counts(dropna=False).sort_index().to_dict())
print("410 nonpost nonmiss", d.loc[d.tookpost==1,'CC24_410'].notna().sum())
print("Pres vars:", [n for n in V24 if 'pres' in n.lower()])
print("tookpost", d.tookpost.value_counts().to_dict())
