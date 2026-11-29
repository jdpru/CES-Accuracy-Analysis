import sys, openpyxl, pandas as pd, numpy as np
vep, fec, medsl, presx = sys.argv[1:5]
wb = openpyxl.load_workbook(vep, data_only=True)
ws = wb['Statewide']
rec = []
for r in range(3, 56):
    st = ws.cell(r,1).value
    if not st: continue
    d = {'state': st, 'row': r}
    for i,y in enumerate(range(2006,2026,2)):
        d[f'n{y}'] = ws.cell(r, 13+2*i).value; d[f'd{y}'] = ws.cell(r, 14+2*i).value
    rec.append(d)
V = pd.DataFrame(rec); V = V[V.state!="Source"].copy()
print(len(V), V.state.tolist()[:5])
abbr = {'Alabama':'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA','Colorado':'CO','Connecticut':'CT','Delaware':'DE','District of Columbia':'DC','Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL','Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA','Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI','Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE','Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY','North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR','Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD','Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA','Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY'}
V['ab'] = V.state.map(abbr)
assert V.ab.notna().all(), V[V.ab.isna()]
f = pd.read_excel(fec); f = f[f.STATE.astype(str).str.len()==2].set_index('STATE')['TOTAL VOTES']
m = pd.read_csv(medsl)
print(m.columns.tolist()); print(m[m.year==2024].candidate.str.upper().value_counts().head(3))
m24 = m[m.year==2024]
nonv = m24.candidate.astype(str).str.upper().str.contains('BLANK|OVER|UNDER|VOID|SPOIL|NONE OF THESE|TOTAL', regex=True)
print('medsl nonvote-like candidates:', m24[nonv].candidate.unique())
mt = m24[~m24.candidate.astype(str).str.upper().str.contains('BLANK|OVER VOTE|UNDER VOTE|OVERVOTE|UNDERVOTE|VOID|SPOIL',regex=True)].groupby('state_po').candidatevotes.sum()
V['fec'] = V.ab.map(f); V['medsl'] = V.ab.map(mt)
V['rounded'] = V.n2024 % 1000 == 0
V['uf_vs_fec'] = V.n2024/V.fec - 1
V['rate_uf'] = V.n2024/V.d2024; V['rate_fec'] = V.fec/V.d2024
V['dpts'] = (V.rate_uf - V.rate_fec)*100
pd.set_option('display.width',250)
print(V[V.rounded][['state','row','n2024','fec','medsl','uf_vs_fec','rate_uf','rate_fec','dpts','d2024']].to_string())
un = V[~V.rounded]
print('unrounded uf_vs_fec min/median/max', un.uf_vs_fec.min(), un.uf_vs_fec.median(), un.uf_vs_fec.max())
print('ballots < pres:', V[V.n2024 < V.fec][['state','n2024','fec']])
print('medsl vs fec gaps:', (V.medsl - V.fec)[(V.medsl - V.fec)!=0].to_dict() , V.set_index('ab').eval('medsl-fec')[lambda s: s!=0].to_dict())
nat_uf = V.n2024.sum()/V.d2024.sum()
V2 = V.copy(); V2.loc[V2.rounded,'n2024'] = V2.loc[V2.rounded,'fec']
nat_rep = V2.n2024.sum()/V2.d2024.sum()
print('national', nat_uf, nat_rep, (nat_uf-nat_rep)*100)
nat = wb['National']
for row in nat.iter_rows(min_row=1, max_row=15, values_only=True): print(row)
# history
P = pd.read_excel(presx)
P = P[~P.candidate.astype(str).str.upper().str.contains('BLANK|OVER|UNDER|VOID|SPOIL',regex=True)]
pt = P.groupby(['year','state']).candidatevotes.sum()
for y in (2008,2012,2016,2020):
    ex = []; 
    for _,r in V.iterrows():
        pv = pt.get((y, r.state.upper()))
        if pv is not None and abs(r[f'n{y}']-pv) < 0.5: ex.append(r.ab)
    print(y, 'numerator == pres votes:', ex)
for y in range(2006,2024,2):
    rr = V[V[f'n{y}'] % 1000 == 0]
    print(y, 'rounded1000:', dict(zip(rr.ab, rr[f'n{y}'])))
for y in (2012,2016,2020):
    print(y, {r.ab: round(r[f'n{y}']/pt.get((y,r.state.upper()))-1,4) for _,r in V[V.ab.isin(['AL','MS','MO','OK','PA','TN','TX'])].iterrows()})
V.to_csv(sys.argv[5], index=False)
