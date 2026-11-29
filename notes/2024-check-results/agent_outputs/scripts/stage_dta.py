import sys, time, pandas as pd
src, out = sys.argv[1], sys.argv[2]
t=time.time()
df = pd.read_stata(src, convert_categoricals=False, convert_missing=False, preserve_dtypes=True)
print(df.shape, round(time.time()-t,1),'s read')
# object columns -> string for parquet
for c in df.columns:
    if df[c].dtype == object: df[c] = df[c].astype('string')
df.to_parquet(out, index=False)
print('written', round(time.time()-t,1),'s')
