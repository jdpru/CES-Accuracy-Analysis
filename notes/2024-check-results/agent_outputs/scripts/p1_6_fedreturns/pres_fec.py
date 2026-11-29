import sys; sys.path.insert(0,sys.argv[1]); from std import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",600)
d=std_all(); p=d[d.src=="MEDSL_PRES"].copy(); f=fec()
cols=[c for c in f.columns if c not in ("STATE","ELECTORAL VOTES","ELECTORAL VOTE: TRUMP (R)","ELECTORAL VOTE: HARRIS (D)","TOTAL VOTES","_row","WRITE-INS (SCATTERED)")]
def fcol(c):
    c=str(c).upper()
    for k in cols:
        if re.search(r"(^|[\s,])"+re.escape(k)+r"($|[\s,])",c): return k
    return "OTHER/WRITE-IN"
p["fec"]=p.candidate.map(fcol)
p["nonvote"]=p.candidate.str.contains(NONVOTE)
rows=[]
for _,r in f.iterrows():
    st=PO[r.STATE]; q=p[p.state==st]
    allsum=q.votes.sum(); nv=q[q.nonvote].votes.sum(); tv=q.total.iloc[0]
    rows.append(dict(st=r.STATE,fec_row=r._row,fec_total=r["TOTAL VOTES"],medsl_sum=allsum,medsl_totalvotes=tv,nonvote=nv,
        nonvote_rows=";".join(f"{a}={int(b)}(row {c})" for a,b,c in q[q.nonvote][["candidate","votes","row"]].values),
        diff_all=allsum-r["TOTAL VOTES"],pct_all=100*(allsum-r["TOTAL VOTES"])/r["TOTAL VOTES"],diff_clean=allsum-nv-r["TOTAL VOTES"]))
    # candidate level
    for k in ["HARRIS","TRUMP"]+[c for c in cols if c not in ("HARRIS","TRUMP")]:
        fv=r[k] if r[k] is not None else 0
        mv=q[q.fec==k].votes.sum()
        if (fv or mv) and abs(mv-fv)>0.005*max(fv,mv) and max(fv,mv)>=50:
            print("CANDDIFF",r.STATE,k,"medsl",mv,"fec",fv, q[q.fec==k][["candidate","row"]].values.tolist())
    # residual: write-ins
    fs=r["WRITE-INS (SCATTERED)"] or 0; ms=q[(q.fec=="OTHER/WRITE-IN")&~q.nonvote].votes.sum()
    if abs(fs-ms)>0: print("SCAT",r.STATE,"medsl_other",ms,"fec_scattered",fs, q[(q.fec=="OTHER/WRITE-IN")&~q.nonvote][["candidate","votes"]].values.tolist())
x=pd.DataFrame(rows); print(x.to_string())
x.to_csv(sys.argv[2],index=False)
