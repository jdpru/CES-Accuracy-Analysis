"""Blind web-check list: the 41 reviewed contests plus matched decoys (no listed-name difference), shuffled.
Usage: python -I 09_web_check_sample.py <work_dir> <ces_side_dir> <web_dir>"""
import sys,pandas as pd,numpy as np
S,O,W=sys.argv[1:4]; rng=np.random.default_rng(20261201)
p=pd.read_csv(O+"/proposed_contest_exclusions.csv"); p["cdn"]=pd.to_numeric(p.district,errors="coerce")
bad=pd.read_csv(O+"/ces_list_vs_ballot.csv"); bad=set(zip(bad.year,bad.state,bad.office,pd.to_numeric(bad.district,errors="coerce").fillna(-1)))
nm=pd.read_csv(S+"/name_matches.csv"); h=pd.read_csv(S+"/returns_house.csv",low_memory=False); h["state"]=h.state.str.upper(); h["cdn"]=pd.to_numeric(h.district,errors="coerce").replace(0,1)
c=nm[nm.office=="US House"].groupby(["year","state","cdn"]).agg(allmatch=("where",lambda s:(s=="regular").all()),n=("name","nunique")).reset_index()
c=c[c.allmatch&[(y,s,"US House",d) not in bad for y,s,d in zip(c.year,c.state,c.cdn)]]
maj=h[h.party_simplified.isin(["DEM","REP"])&h.candidatevotes.gt(0)].groupby(["year","state","cdn"]).party_simplified.nunique().rename("parties").reset_index()
c=c.merge(maj,on=["year","state","cdn"]); pick=[]
need=p[p.office=="US House"].year.value_counts().sort_index()
for y,k in need.items():
    q=c[c.year==y]; k=max(1,round(.8*k)); n1=min(int(round(k/2)),(q.parties==1).sum())   # half one-party contests, so "unopposed" says nothing
    for sub,m in ((q[q.parties==1],n1),(q[q.parties==2],k-n1)): pick.append(sub.loc[rng.choice(sub.index,m,replace=False)])
D=pd.concat(pick)[["year","state","cdn"]].assign(office="US House",role="decoy")
g=nm[nm.office.isin(["Governor","US Senate"])].groupby(["year","state","office"])["where"].apply(lambda s:(s=="regular").all()).reset_index(name="ok"); g=g[g.ok&[(a,b,o,-1) not in bad for a,b,o in zip(g.year,g.state,g.office)]]
D2=pd.concat([g[(g.office==o)&(g.year==2006)].sample(2,random_state=7) for o in("Governor","US Senate")])[["year","state","office"]].assign(cdn=np.nan,role="decoy")
A=p[["year","state","office","cdn"]].assign(role="reviewed_"+p.proposed_exclude)
x=pd.concat([A,D,D2]).sample(frac=1,random_state=11).reset_index(drop=True); x=x.sort_values(["year"],kind="stable").reset_index(drop=True)
x.insert(0,"contest_id",[f"C{i+1:02d}" for i in range(len(x))]); x["district"]=x.cdn.map(lambda d:"" if pd.isna(d) else str(int(d))); x["state"]=x.state.str.title()
assert not x.duplicated(["year","state","office","district"]).any()
x[["contest_id","year","state","office","district"]].to_csv(W+"/contests_to_check.csv",index=False); x.drop(columns="cdn").to_csv(O+"/web_check_key.csv",index=False)
print(x.role.value_counts()); print(x.groupby(["year","role"]).size().unstack(fill_value=0)); print(x[x.state.isin(["District Of Columbia"])])
