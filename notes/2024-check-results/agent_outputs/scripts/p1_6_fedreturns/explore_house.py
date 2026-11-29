import sys; sys.path.insert(0,sys.argv[1]); from std import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",800); pd.set_option("display.max_colwidth",40)
d=std_all(); h=d[d.src=="MEDSL_HOUSE"].copy()
c=["state","district","candidate","party_d","writein","fusion","votes","total","row"]
print("NONVOTE"); print(h[h.candidate.str.contains(NONVOTE)][c].to_string())
print("NA party / writein"); print(h[h.writein==True].party_d.value_counts().to_dict())
print(h[(h.writein==True)&h.party_d.isin(["DEMOCRAT","REPUBLICAN"])][c].to_string())
print("FUSION"); print(h[h.fusion==True][c].to_string())
for st,dist in [("TEXAS","18"),("WISCONSIN","8"),("ALASKA","0"),("MAINE","1"),("MAINE","2"),("LOUISIANA",None)]:
    q=h[(h.state==st)&((h.district==dist) if dist else True)]; print(q[c].to_string())
odd=h[~h.party_d.isin(["DEMOCRAT","REPUBLICAN","NA"])&h.party_d.str.contains("DEM|REP|GOP|NPL|DFL|FARMER",na=False)]
print("ODD"); print(odd[c].to_string())
print("weird names"); print(h[h.candidate.str.contains(r"Ã|â€|Â|\?|\t|#|\*|\s{2,}|^\s|\s$",regex=True)][c].to_string())
print(h[h.votes<=1][c].to_string())
