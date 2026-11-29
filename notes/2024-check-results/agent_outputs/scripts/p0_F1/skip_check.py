import sys, pandas as pd
R, OUT = sys.argv[1], sys.argv[2]
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',70)
sk = pd.read_excel(R+'/data/misc./skip_conditions_final.xlsx')
sk['xlsx_row'] = sk.index + 2
cb = pd.read_excel(R+'/code/CODEBOOK.xlsm', sheet_name=None, header=1)
cbvars = {int('20'+k): set(v.iloc[:,7].dropna().astype(str)) for k,v in cb.items() if k.isdigit()}
race_party = {"HOUSE_PARTY_rc","SENATOR_PARTY_rc","PRES_PARTY_rc","GOV_PARTY_rc","SECSTATE_PARTY_rc","AG_PARTY_rc","ST_REP_PARTY_rc","ST_SENATOR_PARTY_rc"}
race_cand = {"PRES_CANDIDATE_rc","SENATOR_CANDIDATE_rc","HOUSE_CANDIDATE_rc","GOV_CANDIDATE_rc","SECSTATE_CANDIDATE_rc","AG_CANDIDATE_rc"}
sk['in_race_maps'] = sk.Race.isin(race_party|race_cand)
sk['in_codebook_year'] = [r in cbvars.get(y,set()) for r,y in zip(sk.Race, sk.Year)]
# returns presence
sl = pd.read_csv(OUT+'/sl_office_state_year.csv')
sen = pd.read_pickle(OUT+'/cache/US_Senate_Returns_2006_2022.pkl')
sen = sen[~((sen.concurrent_special==True)&(sen.special==True))]
gov = pd.read_pickle(OUT+'/cache/Governor_Returns_2006_2022.pkl')
hou = pd.read_pickle(OUT+'/cache/US_House_Returns_2006_2022.pkl')
pres = pd.read_pickle(OUT+'/cache/President_Returns_2008_2020.pkl')
have = set()
for o,lab in [('Attorney General','AG'),('Secretary of State','SECSTATE'),('State Senate','ST_SENATOR'),('State House','ST_REP')]:
    for s,y in sl[sl.office==o][['state','year']].itertuples(index=False): have.add((s,int(y),lab))
for df,lab in [(sen,'SENATOR'),(gov,'GOV'),(hou,'HOUSE'),(pres,'PRES')]:
    for s,y in df[['state','year']].drop_duplicates().itertuples(index=False): have.add((str(s).upper(),int(y),lab))
sk['office_key'] = sk.Race.str.replace(r'_(PARTY|CANDIDATE)_rc$','',regex=True)
sk['returns_exist'] = [(s,y,o) in have for s,y,o in zip(sk.State, sk.Year, sk.office_key)]
nooc = sk.Reason.str.startswith(('Election did not occur','Not elected','Unicameral, no election'))
sk['contradiction'] = nooc & sk.returns_exist & ~sk.Reason.str.contains('only (a )?special', case=False)
# pair check: every statewide skip has both PARTY and CANDIDATE rows where both variables exist
grp = sk.groupby(['State','Year','office_key']).Race.apply(set).reset_index()
def missing_pair(r):
    out=[]
    for kind in ['PARTY','CANDIDATE']:
        v=f"{r.office_key}_{kind}_rc"
        if v in cbvars.get(r.Year,set()) and v not in r.Race: out.append(v)
    return ','.join(out)
grp['missing_pair'] = grp.apply(missing_pair, axis=1)
sk.to_csv(OUT+'/skip_conditions_checked.csv', index=False)
print('rows', len(sk), 'not in race_maps', (~sk.in_race_maps).sum(), 'race not in that year codebook', (~sk.in_codebook_year).sum())
print(sk[~sk.in_codebook_year].groupby(['Race','Year']).size().to_string())
print('contradictions (skip says no election, returns have the office):', sk.contradiction.sum())
print(sk[sk.contradiction][['xlsx_row','State','Year','Race','Reason']].to_string())
mp = grp[grp.missing_pair!='']
print('pairs missing', len(mp)); print(mp.to_string())
print('years', sorted(sk.Year.unique()), 'any 2024', (sk.Year==2024).sum())
