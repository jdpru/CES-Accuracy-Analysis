import pandas as pd,numpy as np
import sys; S=sys.argv[1]+'/'
O="notes/agent_outputs/skip_verification_2026-11-30/ces_side/"
pd.set_option('display.width',260,'display.max_colwidth',300,'display.max_rows',400)
b=pd.read_csv(S+"blind_lists/mismatches.csv",low_memory=False);print(b.columns.tolist(),len(b));print(b.district.unique()[:20],b.office.unique())
b["dk"]=pd.to_numeric(b.district,errors="coerce").fillna(-1).replace(0,1); b["state"]=b.state.str.upper()
p=pd.read_csv(O+"proposed_contest_exclusions.csv");p["dk"]=pd.to_numeric(p.district,errors="coerce").fillna(-1)
l=pd.read_csv(O+"ces_list_vs_ballot.csv");l["dk"]=pd.to_numeric(l.district,errors="coerce").fillna(-1)
for d in(b,):
    d["office"]=d.office.replace({"HOUSE":"US House","SENATE":"US Senate","GOVERNOR":"Governor","AG":"Attorney General","SOS":"Secretary of State"})
b.loc[b.office!="US House","dk"]=-1
k=["year","state","office","dk"]
m=p[k+["class_","proposed_exclude"]].merge(b[k+["mismatch_type"]],on=k,how="left");print(pd.crosstab([m.proposed_exclude,m.class_],m.mismatch_type.fillna("NOT FOUND")))
ms=pd.read_excel("tables_and_figures/input_tables/most_specific.xlsx");ms=ms[(ms.Class=="Candidate Choice")&(ms.Weighting_Method=="CES-Unweighted")&(ms.Validity_Scheme=="All")]
T={"US House":"House","US Senate":"Senat","Governor":"Govern","Attorney General":"Attorney","Secretary of State":"Secretary"}
def sc(r):
    g=ms[(ms.Year==r.year)&(ms.State.str.upper()==r.state)&ms.Variable.astype(str).str.contains(T[r.office])&~ms.Variable.astype(str).str.contains("State House|State Senat")]
    if r.office=="US House":g=g[g.District.astype(str).str.fullmatch(rf"District 0*{int(r.dk)}")]
    return "; ".join(f"{c}: b{x:.1f} e{e:+.1f} n{n}" for c,x,e,n in zip(g.CES_Candidate,g.Benchmark,g.Error,g.n_respondents))
z=b.merge(p[k+["class_"]],on=k,how="left");z=z[z.class_.isna()].merge(l[k+["class_"]].rename(columns={"class_":"mine06"}),on=k,how="left")
z["scored"]=[sc(r) for r in z.itertuples()]
print(len(z),"blind mismatches not in my 41; scored:",(z.scored!="").sum());
for r in z[z.scored!=""].sort_values(["mismatch_type","year"]).itertuples(): print(r.mismatch_type,"|",r.year,r.state,r.office,int(r.dk),"| mine06:",r.mine06,"|",r.scored,"|| CES",str(r.ces_list)[:200],"|| RET",str(r.returns_list)[:220])
q=pd.read_csv(S+"blind_lists/nonmajor_candidates_8pct_plus_not_offered.csv");print(q.columns.tolist());q["state"]=q.state.str.upper();q["dk"]=pd.to_numeric(q.district,errors="coerce").fillna(-1).replace(0,1);q["office"]=q.office.replace({"HOUSE":"US House","SENATE":"US Senate","GOVERNOR":"Governor","AG":"Attorney General","SOS":"Secretary of State"});q.loc[q.office!="US House","dk"]=-1
q["scored"]=[sc(r) for r in q.itertuples()];print(len(q),(q.scored!="").sum());q.to_pickle(S+"q.pkl");print(q[q.scored!=""].drop(columns=[c for c in q.columns if c in("explanation","ces_list")]).to_string()[:24000])
