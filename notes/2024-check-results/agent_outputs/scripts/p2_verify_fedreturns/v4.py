import pandas as pd, sys, re
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
F=sys.argv[1]
p=pd.read_csv(F+"US_president_state_medsl.csv",dtype=str,keep_default_na=False)
p=p[p.year=='2024'].copy(); p['v']=p.candidatevotes.astype(float)
fec=pd.read_excel(F+"US_president_state_fec.xlsx",sheet_name=0)
fec=fec[fec.STATE.astype(str).str.len()==2].set_index('STATE')
NV={'OVERVOTES','UNDERVOTES','VOID','SPOILED','BLANK','BLANKS','OVER VOTES','UNDER VOTES'}
p['nv']=p.candidate.str.upper().isin(NV)
rows=[]
for st,g in p.groupby('state_po'):
    allv=g.v.sum(); nv=g.loc[g.nv,'v'].sum(); tv=g.totalvotes.astype(float).iloc[0]
    ft=fec.loc[st,'TOTAL VOTES'] if st in fec.index else None
    rows.append(dict(st=st,medsl_all=allv,medsl_tv=tv,nonvote=nv,fec=ft,excess_all=allv-ft,excess_tv=tv-ft,resid=allv-nv-ft))
r=pd.DataFrame(rows)
print(r[(r.excess_all.abs()>0)|(r.excess_tv.abs()>0)].to_string())
print('pct', ((r.excess_tv)/r.fec*100).round(3)[r.excess_tv.abs()>1000].to_string())
for st in ['NY','RI','PA','AZ','MT']:
    print('---',st); print(p[p.state_po==st][['candidate','party_detailed','party_simplified','v','writein']].to_string())
    print(fec.loc[st].dropna().to_dict())
