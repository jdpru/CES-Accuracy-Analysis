import sys; sys.path.insert(0,sys.argv[1]); from load import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",600); pd.set_option("display.max_columns",30); pd.set_option("display.max_colwidth",34)
s=sen(); x=senx()
for st in sorted(set(s.state)|set(x.state)):
    print("=====",st)
    print(s[s.state==st][["_row","special","candidate","party_detailed","party_simplified","writein","candidatevotes","totalvotes","unofficial","version"]].to_string(index=False))
    print(x[x.state==st][["_row","special","concurrent_special","candidate","party_detailed","party_simplified","writein","candidatevotes","totalvotes","source"]].to_string(index=False))
