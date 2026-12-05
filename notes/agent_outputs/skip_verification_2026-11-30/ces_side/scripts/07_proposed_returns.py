"""Proposed rows and edits for State_Legislative_and_Constitutional_Offices_2006_2023.xlsx from JD's official_candidate_returns.csv.
Nothing is applied. Usage: python -I 07_proposed_returns.py <out_dir>"""
import sys,re,pandas as pd
O=sys.argv[1]; d=pd.read_csv(O+"/collected_returns/official_candidate_returns.csv")
SRC="Added (proposed) Nov 30, 2026: official returns, notes/agent_outputs/skip_verification_2026-11-30/ces_side/collected_returns/official_candidate_returns.csv"
MN={"Democratic-Farmer-Labor":("Democratic-Farmer-Labor Party","Democrat"),"Republican":("Republican Party","Republican"),"Independence":("Independence Party","Independence"),"Green":("Green Party","Green"),"Independent":("Independent","Independent/Nonpartisan"),"IVOTEMN.net":("IVOTEMN.net","Ivotemn.Net"),"Moderate Independent Party":("Moderate Independent Party","Moderate Independent")}
out=[]
m=d[d.state=="Minnesota"]; w=m[m.party_as_printed=="Write-In"]
for r in m[m.party_as_printed!="Write-In"].itertuples():
    po,ps=MN[r.party_as_printed]; n=int(re.match(r"\d+",r.district)[0])
    out.append(("Minnesota",f"STATE REPRESENTATIVE DISTRICT {r.district}","State House",n,r.candidate,po,ps,r.votes,False,r.source_url,SRC+"; "+r.source_page))
out.append(("Minnesota","All districts (write-in and scattering votes)","State House",None,"Write-in and scattering votes","Write-in","Write-In",int(w.votes.sum()),False,w.source_url.iloc[0],SRC+f"; {len(w)} write-in lines summed"))
for r in d[d.state=="Oklahoma"].itertuples():
    p={"DEM":"Democrat","REP":"Republican"}[r.party_as_printed]; nm=r.candidate.title().replace(" Iii"," III")
    out.append(("Oklahoma",f"State Senator District {r.district}","State Senate",int(r.district),nm,p,p,r.votes,False,r.source_url,SRC))
a=d[(d.state=="Arkansas")&(d.year==2010)&(d.candidate=="Write-In")].iloc[0]
cols="state office_district office district candidate party_original party_simplified votes special_election source_url notes".split()
x=pd.DataFrame(out,columns=cols); x.insert(1,"election_date","2008-11-04")
x.loc[len(x)]=["Arkansas","2010-11-02","All districts (write-in and scattering votes)","State Senate",None,"Write-in and scattering votes","Write-in","Write-In",int(a.votes),False,a.source_url,SRC+"; SD19 write-in line"]
x["total_votes"]=None; x["concurrent_special"]=None
x=x["state election_date office_district office district candidate party_original party_simplified votes total_votes special_election source_url concurrent_special notes".split()]
x.to_csv(O+"/proposed_return_rows.csv",index=False)
ours=pd.read_excel("data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx",guess_max=None) if False else pd.read_excel("data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx")
E=[]
q=ours[(ours.state=="Arkansas")&ours.election_date.dt.year.isin([2008,2010])&ours.office.isin(["State House","State Senate"])&ours.votes.notna()].copy(); q["dist"]=q.office_district.str.extract(r"(\d+)$")[0].astype(int); q["yr"]=q.election_date.dt.year
A=d[d.state=="Arkansas"].copy(); A["dist"]=A.district.astype(int)
for r in q.itertuples():
    g=A[(A.year==r.yr)&(A.office==r.office)&(A.dist==r.dist)]; h=g[g.votes==r.votes]
    if h.empty:   # match on surname
        h=g[g.candidate.str.contains(r.candidate.split()[-1],regex=False)]; E.append((r.Index+2,r.yr,r.office,r.office_district,r.candidate,"votes",r.votes,int(h.votes.iloc[0]),h.source_url.iloc[0]))
    E.append((r.Index+2,r.yr,r.office,r.office_district,r.candidate,"source_url",r.source_url,h.source_url.iloc[0],"same vote count on the certified page" if (h.votes.iloc[0]==r.votes) else "vote corrected"))
pd.DataFrame(E,columns=["xlsx_row","year","office","office_district","candidate","column","current","proposed","evidence"]).to_csv(O+"/proposed_return_edits.csv",index=False)
print(len(x),x.groupby(["state","election_date","office"]).agg(rows=("votes","size"),votes=("votes","sum"))); e=pd.DataFrame(E); print(e[5].value_counts()); print(e[e[5]=="votes"].to_string())
