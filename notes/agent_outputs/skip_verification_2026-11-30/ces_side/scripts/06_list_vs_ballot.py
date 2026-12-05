"""Kept named contests where the CES list and the November ballot (our returns) differ on who could be voted for.
A = CES listed a D/R person our returns do not have; B = a returns candidate with >=5% of the vote was not listed.
Usage: python -I 06_list_vs_ballot.py <work_dir> <out_dir>"""
import sys, pandas as pd, numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); from matching import score, toks
S,O=sys.argv[1:3]
nm=pd.read_csv(S+"/name_matches.csv"); inp=pd.read_csv("notes/agent_outputs/skip_verification_2026-11-30/skip_rows_to_verify.csv"); sk=set(zip(inp.state,inp.year,inp.office))
R=[]
st=pd.read_csv(S+"/returns_state.csv",low_memory=False); st=st[st.removed_by_special_list.astype(str).str.lower().ne("true")&st.office.isin(["Attorney General","Secretary of State"])]
R.append(pd.DataFrame(dict(year=st.year,state=st.state.str.upper(),office=st.office,cdn=-1.0,cand=st.candidate.astype(str),party=st.party_simplified.map({"Democrat":"D","Republican":"R"}).fillna("O"),votes=st.votes)))
for f,o in (("gov","Governor"),("sen_used","US Senate"),("house","US House")):
    d=pd.read_csv(f"{S}/returns_{f}.csv",low_memory=False)
    R.append(pd.DataFrame(dict(year=d.year,state=d.state.str.upper(),office=o,cdn=pd.to_numeric(d.district,errors="coerce").replace(0,1) if o=="US House" else -1.0,cand=d.candidate.astype(str),party=d.party_simplified.map({"DEM":"D","REP":"R"}).fillna("O"),votes=d.candidatevotes)))
R=pd.concat(R); k=["year","state","office","cdn"]
R=R.groupby(k+["cand"]).agg(votes=("votes","sum"),party=("party",lambda s:"D" if "D" in set(s) else "R" if "R" in set(s) else "O")).reset_index()
R=R[~R.cand.str.contains(r"scatter|write.?in|all others|\bblank\b|\bvoid\b|^other|none of these|over ?vote|under ?vote|total",case=False,regex=True)]
R["share"]=100*R.votes/R.groupby(k).votes.transform("sum")
nm["cdn"]=nm.cdn.fillna(-1.0); nm["p"]=nm.party.astype(str).map(lambda p:"D" if p.startswith("Democrat") or p=="1.0" else "R" if p.startswith("Republican") or p=="2.0" else "O")
def same(a,b):
    s=score(a,b); 
    if s>=.8: return True
    ta,tb=set(toks(a)),set(toks(b)); return len(ta&tb)>=2
rows=[]
nick=lambda c:[c]+([c.split('"')[1]] if c.count('"')==2 else [])
for key,g in nm.groupby(k):
    if (key[1],key[0],key[2]) in sk: continue
    r=R[(R.year==key[0])&(R.state==key[1])&(R.office==key[2])&(R.cdn==key[3])]
    if r.empty: continue
    names=g.groupby(["name","p"]).agg(n=("n_chose","sum"),shown=("n_shown","max")).reset_index()
    def hit(n): return any(same(n,x) for c in r.cand for x in nick(c)) 
    ph=names[np.array([not hit(n) for n in names.name],dtype=bool)]
    ab=r[(r.share>=5)&np.array([not any(same(n,x) for n in names.name for x in nick(c)) for c in r.cand],dtype=bool)]
    if ph.empty and ab.empty: continue
    tot=names.n.sum()
    mp=ph[ph.p.isin(["D","R"])]; 
    typ=[]
    for p in mp.itertuples():
        typ.append(f"CES {p.p} not on ballot; returns have "+(f"a different {p.p}" if (r.party==p.p).any() else f"no {p.p}"))
    for p in ab.itertuples(): typ.append(f"returns {p.party} with {p.share:.1f}% not listed by CES")
    if mp.empty and not ab.party.isin(['D','R']).any(): continue      # third-party-only differences are left out
    rows.append(dict(year=key[0],state=key[1],office=key[2],district="" if key[3]<0 else int(key[3]),issue="; ".join(dict.fromkeys(typ)),
        n_major=len(mp),ces_list="; ".join(f"{a} ({p}) n={n}" for a,p,n in zip(names.name,names.p,names.n)),returns="; ".join(f"{a} ({p}) {s:.1f}%" for a,p,s in zip(r.cand,r.party,r.share)),
        not_on_ballot="; ".join(ph.name),respondents_choosing_unmatched_name=int(ph.n.sum()),respondents_choosing_a_name=int(tot)))
x=pd.DataFrame(rows); x["pct_choosing_unmatched"]=(100*x.respondents_choosing_unmatched_name/x.respondents_choosing_a_name.replace(0,np.nan)).round(1)
m=pd.read_excel("tables_and_figures/input_tables/most_specific.xlsx"); m=m[(m.Class=="Candidate Choice")&(m.Weighting_Method=="CES-Unweighted")&(m.Validity_Scheme=="All")]
m["v"]=m.Variable.astype(str); 
def err(r):
    t={"US House":"House","US Senate":"Senat","Governor":"Govern","Attorney General":"Attorney","Secretary of State":"Secretary"}[r.office]
    g=m[(m.Year==r.year)&(m.State==r.state)&m.v.str.contains(t)&~m.v.str.contains("State House|State Senat")]
    if r.office=="US House": g=g[g.District.astype(str).str.fullmatch(rf"District 0*{r.district}")]
    return "; ".join(f"{c}: benchmark {b:.1f}, error {e:+.1f} (n={n})" for c,b,e,n in zip(g.CES_Candidate,g.Benchmark,g.Error,g.n_respondents)) if len(g) else "not scored at candidate level"
x["scored_error_unweighted_committed_tables"]=[err(r) for r in x.itertuples()]
VAR={(2014,"NEW YORK",7),(2014,"NEW YORK",23),(2014,"MICHIGAN",14)}   # same person under a misspelled or changed name (checked by eye)
OPEN={("LOUISIANA","US House"),("LOUISIANA","US Senate")}
def cls(r):
    if (r.year,r.state,r.district) in VAR: return "name_variant_same_person"
    if (r.state,r.office) in OPEN or (r.state=="TEXAS" and r.year==2006): return "open_ballot_partial_list"     # several same-party candidates on one ballot
    if "different" in r.issue: return "wrong_name_for_a_party" if not (r.state,r.year)in{("CONNECTICUT",2022),("HAWAII",2006)} else "extra_name_beside_the_nominee"
    if r.n_major: return "party_candidate_not_on_ballot"
    return "omitted_major_party_candidate"
x["class_"]=[cls(r) for r in x.itertuples()]
x["already_in_build_flags"]=[(r.year,r.state) in {(2022,"CONNECTICUT"),(2006,"HAWAII")} for r in x.itertuples()]
x=x.sort_values(["pct_choosing_unmatched"],ascending=False); x.to_csv(O+"/ces_list_vs_ballot.csv",index=False)
pd.set_option("display.width",300,"display.max_colwidth",230,"display.max_rows",300)
print(len(x),(x.n_major>0).sum())
for r in x.sort_values(["class_","year"]).itertuples(): print(r.class_,"|",r.year,r.state,r.office,r.district,'|',r.issue[:70],'|',r.pct_choosing_unmatched,'|',r.scored_error_unweighted_committed_tables[:90],'|| CES',r.ces_list[:150],'|| RET',r.returns[:150])
