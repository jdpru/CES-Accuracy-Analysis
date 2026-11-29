import sys; sys.path.insert(0,sys.argv[1]); from load import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",600); pd.set_option("display.max_columns",30); pd.set_option("display.max_colwidth",45)
p=pres()
cols=["_row","state_po","candidate","party_detailed","party_simplified","writein","candidatevotes","totalvotes"]
for st in ["DC","HI","ID","MA","ME","NH","NY","VT","WY","NV","PA"]:
    print(p[p.state_po==st][cols].to_string(index=False))
print(p[p.party_simplified.isna()][cols])
