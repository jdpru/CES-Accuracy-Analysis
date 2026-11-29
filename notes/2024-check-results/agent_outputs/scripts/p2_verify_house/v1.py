"""Verify p1_4_house fusion, E1, ME/AK, WI-8, TX-18 claims. usage: v1.py <medsl.tab>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load import load
import pandas as pd, numpy as np
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
d = load(sys.argv[1])
NONVOTE = {'BLANK','BLANKS','BLANK VOTES','VOID','OVER VOTES','UNDER VOTES','EXHAUSTED BALLOTS'}
d['dist'] = d.district.astype(int).clip(lower=1)
def ps(p):
    return {'DEMOCRAT':'DEM','DEMOCRATIC-FARMER-LABOR':'DEM','DEMOCRATIC-NONPARTISAN LEAGUE':'DEM','REPUBLICAN':'REP'}.get(p,'OTHER')
d['ps'] = d.party.map(ps)

# --- A. fusion shares: pipeline replica (sum by name; total = sum of all rows in district)
def share(st, cd, name, extra=0, drop_nonvote=False):
    g = d[(d.state_po==st)&(d.dist==cd)]
    if drop_nonvote: g = g[~g.candidate.isin(NONVOTE)]
    tot = g.v.sum()
    num = g[g.candidate==name].v.sum() + extra
    return num, tot, 100*num/tot
for st, cd, name, line in [('CT',1,'JOHN B. LARSON',32663),('CT',5,'JAHANA HAYES',32680),('CT',3,'MICHAEL MASSEY',32668),('NY',5,'PAUL KING',33256)]:
    xv = d[d.line==line].v.iloc[0]
    a = share(st,cd,name); b = share(st,cd,name,extra=xv); c = share(st,cd,name,extra=xv,drop_nonvote=True); e=share(st,cd,name,drop_nonvote=True)
    print(st,cd,name,'line',line,d[d.line==line][['candidate','party','v']].values.tolist(),
          f'as-is {a[2]:.2f} (n={a[0]},T={a[1]}) credited {b[2]:.2f}; nonvote-dropped as-is {e[2]:.2f} credited {c[2]:.2f}')

# --- B. E1 effect on benchmark share, district + statewide party
print('\nE1 district effects')
rows=[]
for (st, cd), g in d.groupby(['state_po','dist']):
    nv = g[g.candidate.isin(NONVOTE)]
    if nv.empty: continue
    persons = g[~g.candidate.isin(NONVOTE)].groupby('candidate').v.sum().sort_values(ascending=False)
    top = persons.index[0]
    s_in = 100*persons.iloc[0]/g.v.sum(); s_out = 100*persons.iloc[0]/persons.sum()
    rows.append(dict(st=st, cd=cd, top=top, nonvote='; '.join(f'{c}={int(v)}' for c,v in zip(nv.candidate,nv.v)),
                     lines=nv.line.tolist(), share_with=round(s_in,2), share_without=round(s_out,2), delta=round(s_in-s_out,2)))
e1 = pd.DataFrame(rows); print(e1.to_string()); print(len(e1), e1.groupby('st').size().to_dict())
e1.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'e1_effects.csv'), index=False)
print('\nstatewide party shares (calculate_state_level_party_proportions replica) with vs without nonvote')
for st in sorted(e1.st.unique()):
    g = d[d.state_po==st].copy()
    # main_party by (state,candidate): any major line -> major
    mp = g.groupby('candidate').ps.agg(lambda s: 'DEM' if 'DEM' in set(s) else ('REP' if 'REP' in set(s) else 'OTHER'))
    g['mp'] = g.candidate.map(mp)
    w = g.groupby('mp').v.sum(); w2 = g[~g.candidate.isin(NONVOTE)].groupby('mp').v.sum()
    print(st, {k: (round(100*w.get(k,0)/w.sum(),2), round(100*w2.get(k,0)/w2.sum(),2)) for k in ['DEM','REP','OTHER']})

# --- C. ME / AK
c = ['line','state_po','district','candidate','party','writein','candidatevotes','totalvotes']
print(d[d.state_po.isin(['ME','AK'])][c].to_string())
full = pd.read_csv(sys.argv[1], keep_default_na=False, dtype=str); full['line']=full.index+2
print(full[(full.state_po=='ME')&(full.year.isin(['2018','2020','2022']))][['line','year','district','candidate','party','mode','candidatevotes','totalvotes','version']].to_string())
# --- D. WI-8, TX-18
print(d[(d.state_po=='WI')&(d.dist==8)][c].to_string())
print(d[(d.state_po=='TX')&(d.dist==18)][c].to_string())
print('dup keys', d.duplicated(['state_po','district','candidate','party']).sum(), 'per-district distinct totals>1:', (d.groupby(['state_po','district']).totalvotes.nunique()>1).sum())
print('districts', d.groupby(['state_po','district']).ngroups)
