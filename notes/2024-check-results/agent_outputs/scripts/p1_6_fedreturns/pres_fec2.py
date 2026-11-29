import sys; sys.path.insert(0,sys.argv[1]); from std import *
d=std_all(); p=d[d.src=="MEDSL_PRES"].copy(); f=fec()
cols=[c for c in f.columns if c not in ("STATE","ELECTORAL VOTES","ELECTORAL VOTE: TRUMP (R)","ELECTORAL VOTE: HARRIS (D)","TOTAL VOTES","_row")]
for st in sys.argv[2].split(","):
    r=f[f.STATE==st].iloc[0]; q=p[p.state==PO[st]]
    print("==",st, {c:r[c] for c in cols if r[c]})
    print(q[["candidate","party_d","party_s","writein","votes","row"]].to_string(index=False))
