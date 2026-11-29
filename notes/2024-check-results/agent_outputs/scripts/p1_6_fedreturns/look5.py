import sys; sys.path.insert(0,sys.argv[1]); from load import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",600); pd.set_option("display.max_columns",30); pd.set_option("display.max_colwidth",40)
s=sen()
for c in s.columns:
    if c not in ("candidatevotes","totalvotes","_row","candidate"): print(c, s[c].value_counts(dropna=False).head(60).to_dict())
x=senx()
print(x.dtypes)
for c in x.columns:
    if c not in ("candidatevotes","totalvotes","_row","candidate"): print(c, x[c].value_counts(dropna=False).head(60).to_dict())
