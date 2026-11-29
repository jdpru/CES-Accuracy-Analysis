import sys; sys.path.insert(0,sys.argv[1]); from load import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",600); pd.set_option("display.max_columns",30); pd.set_option("display.max_colwidth",40)
h=house(); h=h[h.year=="2024"]
for c in h.columns:
    if c not in ("candidatevotes","totalvotes","_row","candidate"): print(c, h[c].value_counts(dropna=False).head(80).to_dict())
print(h[h.special=="TRUE"][["_row","state_po","district","stage","special","candidate","party","candidatevotes","totalvotes"]].to_string())
print(h[(h.stage!="GEN")|(h.runoff!="FALSE")][["_row","state_po","district","stage","runoff","special","candidate","party","candidatevotes","totalvotes"]].to_string())
print(h[h.state_po=="DC"].to_string())
