"""Proposed exclusions for kept contests where the CES ballot list was wrong (ballot facts: ballot_facts.csv, web-checked).
Usage: python -I 08_district_exclusions.py <out_dir>"""
import sys,pandas as pd,numpy as np
O=sys.argv[1]; x=pd.read_csv(O+"/ces_list_vs_ballot.csv"); f=pd.read_csv(O+"/ballot_facts.csv")
for d in (x,f): d["dk"]=pd.to_numeric(d.district,errors="coerce").fillna(-1)
k=["year","state","office","dk"]
# HI-2 2006 and LA-4 2014 were classified apart in 06; JD asked for both to be checked (Nov 30)
for yy,ss,dd,cc in ((2006,"HAWAII",2,"wrong_name_for_a_party"),(2014,"LOUISIANA",4,"party_candidate_not_on_ballot")): x.loc[(x.year==yy)&(x.state==ss)&(x.dk==dd),"class_"]=cc
f["state"]=f.state.str.upper()
y=x[x.class_.isin(["party_candidate_not_on_ballot","wrong_name_for_a_party","omitted_major_party_candidate"])].merge(f.drop(columns="district"),on=k,how="left")
assert len(y)==41 and y.survey_list_wrong.notna().all()
w=y.survey_list_wrong.str.lower().str.split().str[0].str.strip(":;,.")
def dec(r,s):
    if r.state=="CONNECTICUT" and r.office=="US Senate": return "no","False alarm: v4014 offered Lieberman (code 6) and 'CT Republican' (code 9); 133 and 23 chose them. My list check did not read those two codes."
    if s=="no": return "no","Web check: the CES list matches the printed ballot."
    if s=="unclear": return "no","JD (Nov 30): leave in. LaFerla was a write-in endorsed by the state party after Rosen (printed, withdrawn) left; the CES listed LaFerla, not Rosen."
    return "yes",""
r=[dec(a,s) for a,s in zip(y.itertuples(),w)]; y["proposed_exclude"]=[a for a,_ in r]; y["note"]=[b for _,b in r]
RE={"party_candidate_not_on_ballot":"CES listed a major-party candidate who was not on the November ballot","wrong_name_for_a_party":"CES listed the wrong person as a major party's candidate","omitted_major_party_candidate":"CES left out a major-party candidate who was on the November ballot"}
y["proposed_reason"]=np.where(y.proposed_exclude=="yes",y.class_.map(RE)+"."+np.where(y.not_on_ballot.notna()," Listed: "+y.not_on_ballot.fillna("")+".",""),"")
y["n_respondents"]=y.scored_error_unweighted_committed_tables.str.extract(r"n=(\d+)")[0]; y["error_unweighted"]=y.scored_error_unweighted_committed_tables.str.extract(r"error ([+-][\d.]+)")[0].astype(float)
out=y[["year","state","office","district","class_","proposed_exclude","proposed_reason","note","ces_list","returns","dr_printed_on_ballot","listed_name_status","omitted_candidate_status","error_unweighted","n_respondents","returns_issue","source_url"]].sort_values(["proposed_exclude","year","state"],ascending=[False,True,True])
out.to_csv(O+"/proposed_contest_exclusions.csv",index=False)
print(out.proposed_exclude.value_counts()); e=out[out.proposed_exclude=="yes"]; print(pd.crosstab(e.class_,e.year)); print(e.error_unweighted.abs().describe())
m=pd.read_excel("tables_and_figures/input_tables/most_specific.xlsx"); m=m[(m.Class=="Candidate Choice")&(m.Validity_Scheme=="All")&m.Variable.astype(str).str.contains("House")&~m.Variable.astype(str).str.contains("State")]
m["dk"]=pd.to_numeric(m.District.astype(str).str.extract(r"(\d+)")[0],errors="coerce"); ek=set(zip(e.year,e.state,pd.to_numeric(e.district,errors="coerce")))
m["ex"]=[(a,b,c) in ek for a,b,c in zip(m.Year,m.State,m.dk)]
g=m.groupby("Weighting_Method"); print(pd.DataFrame({"n":g.size(),"excluded":g.ex.sum(),"mae_all":g.apply(lambda q:q.Error.abs().mean()),"mae_after":m[~m.ex].groupby("Weighting_Method").apply(lambda q:q.Error.abs().mean())}).round(3))
by=m[m.Weighting_Method=="CES-Provided Weights"]; print(pd.DataFrame({"n":by.groupby("Year").size(),"ex":by.groupby("Year").ex.sum(),"all":by.groupby("Year").Error.apply(lambda s:s.abs().mean()),"after":by[~by.ex].groupby("Year").Error.apply(lambda s:s.abs().mean())}).round(2))
