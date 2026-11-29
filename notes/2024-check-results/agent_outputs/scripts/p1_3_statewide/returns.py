"""Assemble 2024 statewide returns in one table (pipeline-style names)."""
import sys, re, pandas as pd, numpy as np
S=sys.argv[1]; SEN=sys.argv[2]; GOV=sys.argv[3]; OUT=f'{S}/out/p1_3_statewide'
def fix_suffix(x):
    return re.sub(r'^([^,]+),\s*(.+?)\s+(JR\.?|II|III|IV|SR\.?)\s*$', r'\1 \3, \2', x)
def reverse(x):
    x=fix_suffix(x)
    parts=[p.strip() for p in x.split(',') if p.strip()]
    if len(parts)>=2: x=' '.join(parts[1:])+' '+parts[0]
    return re.sub(r'\s+',' ',x).strip()
rows=[]
# Senate (pipeline file); drop concurrent specials as AHQ does
s=pd.read_excel(SEN); s['xlrow']=s.index+2
s=s[~((s.concurrent_special==True)&(s.special==True))]
for _,r in s.iterrows():
    rows.append(dict(office='US Senate',state=r.state,cand_raw=r.candidate,party_detailed=r.party_detailed,party_simplified=r.party_simplified,votes=r.candidatevotes,writein=r.writein,cand_num=np.nan,src=f'US_Senate_Returns_2024.xlsx:row{r.xlrow}'))
# Governor
g=pd.read_excel(GOV); g['xlrow']=g.index+2
for _,r in g.iterrows():
    rows.append(dict(office='Governor',state=r.state,cand_raw=r.candidate,party_detailed=r.party_detailed,party_simplified=r.party_simplified,votes=r.candidatevotes,writein=r.writein,cand_num=r.cand_num,src=f'Governor_Returns_2024.xlsx:row{r.xlrow}'))
# President MEDSL
p=pd.read_csv(f'{S}/raw/2024_returns/federal/US_president_state_medsl.csv'); p['csvrow']=p.index+2
p=p[p.year==2024]
nonvote=re.compile(r'^(UNDERVOTES|OVERVOTES|VOID|SPOILED|BLANK)$')
p=p[~p.candidate.str.match(nonvote)]
for _,r in p.iterrows():
    ps={'DEMOCRAT':'DEM','REPUBLICAN':'REP'}.get(r.party_simplified,'OTHER')
    rows.append(dict(office='President',state=r.state,cand_raw=r.candidate.replace('\r\n',' '),party_detailed=r.party_detailed,party_simplified=ps,votes=r.candidatevotes,writein=r.writein,cand_num={'DEM':1,'REP':2}.get(ps,np.nan),src=f'US_president_state_medsl.csv:row{r.csvrow}'))
# AG/SoS parsed
a=pd.read_csv(f'{OUT}/ag_sos_2024_parsed.csv')
def simp(pty,state,name):
    pty='' if pd.isna(pty) else str(pty).upper()
    if re.search(r'\bDEM',pty) or pty=='D': return 'DEM'
    if re.search(r'\bREP',pty) or pty=='R': return 'REP'
    if state=='WEST VIRGINIA': return {'Teresa Toriseva':'DEM','Thornton Cooper':'DEM','Kris Warner':'REP'}.get(name,'REP' if 'McCuskey' in name else 'OTHER')
    return 'OTHER'
for i,r in a.iterrows():
    rows.append(dict(office=r.office,state=r.state,cand_raw=r.candidate,party_detailed=r.party,party_simplified=simp(r.party,r.state,r.candidate),votes=r.votes,writein=r.writein,cand_num=np.nan,src=f'ag_sos_2024_parsed.csv:row{i+2} ({r.source_file} {r.source_loc})'))
R=pd.DataFrame(rows)
R['candidate']=R.cand_raw.astype(str).map(reverse)
R['total']=R.groupby(['office','state']).votes.transform('sum')
R['pct']=R.votes/R.total*100
R.to_csv(f'{OUT}/returns_statewide_2024.csv',index=False)
print(R.groupby('office').state.nunique())
