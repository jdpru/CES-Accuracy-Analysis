import pandas as pd, sys
S, W = sys.argv[1:]
R = W + '/data/Benchmarks/Election Returns/'
old = pd.read_excel(R + 'State_Legislative_and_Constitutional_Offices_2006_2023.xlsx')
a = pd.read_csv(S + '/build/leg_a/state_leg_2024_part_a.csv')
b = pd.read_csv(S + '/build/leg_b/state_leg_2024_part_b.csv')
assert list(a.columns) == list(old.columns) == list(b.columns)
# no state built twice
both = set(zip(a.state, a.office)) & set(zip(b.state, b.office))
assert not both, both
x = pd.concat([a, b], ignore_index=True)
x['election_date'] = pd.to_datetime(x.election_date)
assert (x.election_date == '2024-11-05').all()
for c in ['special_election', 'concurrent_special']:
    x[c] = x[c].map({True: True, False: False, 'True': True, 'False': False, 'TRUE': True, 'FALSE': False}).astype(bool).map({True: "TRUE", False: "FALSE"})  # old file stores the flags as text
assert x.duplicated().sum() == 0
# sparse columns must be filled in the first rows (read with guess_max = 20000)
first = x.iloc[:1]
for c in ['total_votes', 'notes', 'concurrent_special']:
    assert first[c].notna().all(), c
x.to_excel(R + 'State_Legislative_and_Constitutional_Offices_2024.xlsx', index=False)
print(x.shape, x.state.nunique(), 'states')
print(x.groupby('office').size())
