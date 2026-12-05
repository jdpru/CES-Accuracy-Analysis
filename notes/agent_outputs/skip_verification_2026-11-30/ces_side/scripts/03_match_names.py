"""Match every candidate name the CES showed (all years, all named offices) to the returns.
Usage: python -I 03_match_names.py <work_dir>.  Writes <work>/name_matches.csv"""
import sys, pandas as pd, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from matching import best, score
S = sys.argv[1]
sh = pd.read_csv(S+"/ces_shown.csv"); sh = sh[sh.name_var.notna() & sh.name.notna()].copy()
key = ["year","office","state","cdn","name","party","code","name_var","var"]
sh = sh.groupby(key,dropna=False)[["n_rows","n_shown","n_asked","n_chose","n_chose_all","n_chose0"]].sum().reset_index()
st = pd.read_csv(S+"/returns_state.csv",low_memory=False); st["state"]=st.state.str.upper(); st["rm"]=st.removed_by_special_list.astype(str).str.lower().eq("true")
gov = pd.read_csv(S+"/returns_gov.csv"); sen = pd.read_csv(S+"/returns_sen_raw.csv"); hou = pd.read_csv(S+"/returns_house.csv",low_memory=False)
R = []
t = st[st.office.isin(["Attorney General","Secretary of State"])&~st.rm]
R.append(pd.DataFrame(dict(year=t.year,state=t.state,office=t.office,cdn=np.nan,cand=t.candidate,votes=t.votes,special=t.special_election.astype(str).str.lower().eq("true"),dropped=False,party=t.party_original)))
for d,o in ((gov,"Governor"),(sen,"US Senate"),(hou,"US House")):
    cs = d.concurrent_special.astype(str).str.lower().eq("true") if "concurrent_special" in d else False
    sp = d.special.astype(str).str.lower().eq("true")
    stage = d.stage.astype(str).str.lower() if "stage" in d else "gen"
    R.append(pd.DataFrame(dict(year=d.year,state=d.state.str.upper(),office=o,cdn=pd.to_numeric(d.district,errors="coerce").replace(0,1) if o=="US House" else np.nan,
        cand=d.candidate,votes=d.candidatevotes,special=sp,dropped=(cs & sp) if o=="US Senate" else False,party=d.party_detailed,stage=stage)))
R = pd.concat(R); R = R[R.cand.notna()]; R["cand"]=R.cand.astype(str)
g = R.groupby(["year","state","office","cdn","cand","special","dropped"],dropna=False).agg(votes=("votes","sum"),rparty=("party","first")).reset_index()
idx = {k:list(zip(v.cand, v.to_dict("records"))) for k,v in g.groupby(["year","office"])}
out = []
for r in sh.to_dict("records"):
    pool = idx.get((r["year"],r["office"]),[])
    here = [(c,p) for c,p in pool if p["state"]==r["state"] and (r["office"]!="US House" or p["cdn"]==r["cdn"])]
    same = [(c,p) for c,p in pool if p["state"]==r["state"]]
    s,c,p = best(r["name"],here)
    r.update(score=round(s,3)); r["where"]="none"
    if s>=.8:
        r["where"] = "special_contest" if p["special"] else "regular"
        if p["special"] and r["office"] in("US Senate",) and not p["dropped"]: r["where"]="special_only_contest"
        # same person could be on both a regular and a special row
    else:
        s2,c2,p2 = best(r["name"],same)
        if s2>=.9: s,c,p = s2,c2,p2; r["where"]="other_district"
        else:
            s3,c3,p3 = best(r["name"],[(c0,p0) for c0,p0 in pool if p0["state"]!=r["state"]])
            if s3>=.97: s,c,p = s3,c3,p3; r["where"]="other_state"
    r["score2"]=round(s,3); r["ret_cand"]=c; r["ret_state"]=p["state"] if p else None; r["ret_cd"]=p["cdn"] if p else None
    r["ret_votes"]=p["votes"] if p else None; r["ret_party"]=p["rparty"] if p else None; r["n_here"]=len(here)
    out.append(r)
o = pd.DataFrame(out); o.to_csv(S+"/name_matches.csv",index=False)
print(o.groupby(["office","where"]).size().unstack(fill_value=0)); 
