import sys; sys.path.insert(0,sys.argv[1]); from load import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",600); pd.set_option("display.max_columns",30)
p=pres()
for c in p.columns:
    if c not in ("candidatevotes","totalvotes","_row"): print(c, p[c].value_counts(dropna=False).head(40).to_dict())
