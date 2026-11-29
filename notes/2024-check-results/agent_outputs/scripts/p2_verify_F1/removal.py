import pandas as pd, sys
repo=sys.argv[1]
rem=pd.read_excel(repo+'/data/misc./mixed_in_special_election_candidates.xlsx')
print(rem.shape, list(rem.columns))
sl=pd.read_excel(repo+'/data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx')
print(sl.shape, list(sl.columns))
sl['year']=pd.to_datetime(sl.election_date).dt.year
sl.to_pickle(sys.argv[2])
rem['xlsx_row']=rem.index+2
m=rem.merge(sl[['office_district','candidate','year']].assign(hit=1),on=['office_district','candidate','year'],how='left')
g=m.groupby('xlsx_row').hit.sum()
dead=rem[rem.xlsx_row.isin(g[g==0].index)]
pd.set_option('display.width',250,'display.max_colwidth',100)
print('dead rows:',len(dead)); print(dead)
for _,r in dead.iterrows():
    c=sl[(sl.candidate==r.candidate)]
    print('--',r.xlsx_row,r.candidate,'| same-candidate rows:',len(c))
    print(c[['state','office','office_district','candidate','year','votes','party_simplified' if 'party_simplified' in sl else 'party','special_election']].head(5) if len(c) else '')
