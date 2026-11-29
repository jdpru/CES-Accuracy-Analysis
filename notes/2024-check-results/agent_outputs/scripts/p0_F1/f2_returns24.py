import sys, pandas as pd, re
F = sys.argv[1]; SEN24 = sys.argv[2]; GOV24 = sys.argv[3]
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
rx = re.compile(r'BLANK|OVER ?VOTE|UNDER ?VOTE|VOID|EXHAUST|SPOIL|NONE OF|TOTAL|SCATTER', re.I)
p = pd.read_csv(F+'/US_president_state_medsl.csv', low_memory=False)
p24 = p[p.year==2024]
print('PRES 2024 rows', len(p24), 'columns', p.columns.tolist())
h = p24[p24.candidate.astype(str).str.contains(rx) | p24.candidate.isna()]
print(h[['state','candidate','party_detailed','party_simplified','writein','candidatevotes','totalvotes']].to_string())
print('MA/NY all 2024 rows:'); print(p24[p24.state.isin(['MASSACHUSETTS','NEW YORK'])][['state','candidate','party_detailed','party_simplified','candidatevotes']].to_string())
print('2008/2012 merged strings present in MEDSL:', p[(p.candidate.astype(str).str.contains('BLANK VOTE/'))][['year','state','candidate','candidatevotes']].to_string())
# what drop_president_nonvotes would do: exact-list drop then leftover regex stop
nonvote = ["OVER VOTE","OVERVOTE","OVERVOTES","OVER VOTES","BLANK VOTE","BLANK VOTES","UNDERVOTES","VOID","VOID VOTE"]
left = p24[~p24.candidate.isin(nonvote) & p24.candidate.astype(str).str.contains(r'BLANK VOTE|UNDER ?VOTE|OVER ?VOTE|VOID')]
print('2024 rows that would trip the leftover stop() in drop_president_nonvotes:', left[['state','candidate','candidatevotes']].to_string())
s = pd.read_csv(F+'/US_senate_us_state_medsl.csv', low_memory=False)
s24 = s[s.year==2024]
print('SEN 2024 rows', len(s24), s.columns.tolist())
print(s24[s24.candidate.astype(str).str.contains(rx) | s24.candidate.isna()][['state','special','candidate','party_simplified','candidatevotes']].to_string())
print('Senate states with >1 contest:', s24.groupby('state').special.nunique().loc[lambda x: x>1].to_dict())
x = pd.read_excel(SEN24); print('US_Senate_Returns_2024.xlsx', x.shape, x.columns.tolist())
print(x[x.candidate.astype(str).str.contains(rx)][['state','candidate','candidatevotes']].to_string() if 'candidate' in x else '')
for c in ['special','concurrent_special','stage']:
    if c in x: print(c, x[c].value_counts(dropna=False).to_dict())
if 'concurrent_special' in x: print(x[x.concurrent_special==True][['state','special','candidate','candidatevotes']].to_string())
print(x[x.state.isin(['MAINE','VERMONT','NEBRASKA','CALIFORNIA'])][['state','special','candidate','party_simplified','candidatevotes']].to_string())
g = pd.read_excel(GOV24); print('Governor_Returns_2024.xlsx', g.shape, g.columns.tolist())
print(g[g.candidate.astype(str).str.contains(rx)][['state','candidate']].to_string())
gt = g.sort_values('candidatevotes', ascending=False).groupby('state').head(1)
print('gov top non-major:', gt[~gt.party_simplified.isin(['DEM','REP'])][['state','candidate','party_simplified']].to_string())
print('gov party_simplified values', g.party_simplified.unique().tolist())
