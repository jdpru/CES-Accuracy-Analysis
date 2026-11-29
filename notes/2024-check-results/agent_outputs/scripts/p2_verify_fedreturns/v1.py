import pandas as pd, re, sys
pd.set_option('display.width',250); pd.set_option('display.max_rows',500); pd.set_option('display.max_columns',50)
F=sys.argv[1]
s=pd.read_csv(F+"US_senate_us_state_medsl.csv",dtype=str,keep_default_na=False)
s['_rec']=s.index+2
print(s.columns.tolist()); s24=s[s.year=='2024']; print(len(s24))
pat=re.compile(r'BLANK|OVER ?VOTE|UNDER ?VOTE|VOID|EXHAUST|SPOIL|NONE OF|TOTAL|SCATTER',re.I)
print(s24[s24.candidate.str.contains(pat)][['_rec','state','special','candidate','party_detailed','party_simplified','candidatevotes','totalvotes','writein','unofficial','version']])
# totalvotes vs sum
for st,g in s24.groupby(['state','special']):
    sm=g.candidatevotes.astype(float).sum(); tv=g.totalvotes.astype(float).unique()
    if len(tv)>1 or sm!=tv[0]: print('SUM!=TOT',st,sm,tv)
print(s24.party_simplified.value_counts(dropna=False)); print(s24.special.value_counts(), s24.writein.value_counts(), s24.unofficial.value_counts(), s24.version.value_counts())
p=pd.read_csv(F+"US_president_state_medsl.csv",dtype=str,keep_default_na=False)
p['_rec']=p.index+2; p24=p[p.year=='2024']; print(p.columns.tolist(), len(p24))
print(p24[p24.candidate.str.contains(pat)|p24.candidate.str.contains('WRITE|OTHER',regex=True)][['_rec','state','candidate','party_detailed','party_simplified','candidatevotes','totalvotes','writein']].to_string())
print(p24.party_simplified.value_counts(dropna=False))
