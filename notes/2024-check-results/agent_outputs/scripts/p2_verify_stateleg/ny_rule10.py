"""Rule-10 test for NY chambers from ny_lines.csv (own parse).
Usage: python -I ny_rule10.py <ny_lines.csv>"""
import sys, pandas as pd
d = pd.read_csv(sys.argv[1])
d['party'] = d.party.fillna('')
d = d[d.office.isin(['State Senator', 'Member of Assembly'])]
# consistency per contest
bad = []
for (o, k), g in d.groupby(['office', 'district']):
    tot = g[g.label == 'Total Votes by County'].party_total
    s = g[g.label != 'Total Votes by County'].party_total.sum()
    if len(tot) != 1 or tot.iloc[0] != s:
        bad.append((o, k, list(tot), s))
print('contests', d.groupby('office').district.nunique().to_dict(), 'inconsistent', bad)
c = d[~d.label.isin(['Total Votes by County', 'Blank', 'Void'])].copy()
print('non-party labels kept:', sorted(set(c[c.party == ''].label)))
c['cand'] = c.candidate.str.replace(r'[^A-Za-z]', '', regex=True).str.lower()
for o, g in c.groupby('office'):
    tot = g.party_total.sum()
    agg = g.groupby(['district', 'cand']).agg(parties=('party', lambda x: '/'.join(sorted(set(x) - {''}))),
                                              votes=('party_total', 'sum'), name=('candidate', 'first')).reset_index()
    def prim(p):
        ps = set(p.split('/'))
        if 'DEM' in ps and 'REP' in ps: return 'AMB'
        if 'DEM' in ps: return 'D'
        if 'REP' in ps: return 'R'
        return 'O'
    agg['prim'] = agg.parties.map(prim)
    v = agg.groupby('prim').votes.sum()
    amb = agg[agg.prim == 'AMB']
    D, R, O, A = (v.get(x, 0) for x in 'DROA') if False else (v.get('D', 0), v.get('R', 0), v.get('O', 0), v.get('AMB', 0))
    print(f'\n== {o}: total cand votes {tot:,} D {D:,} R {R:,} O {O:,} AMB {A:,}')
    print(amb.to_string())
    print(f'D share amb->D {100*(D+A)/tot:.3f}  amb->R/O {100*D/tot:.3f}  move {100*A/tot:.3f}')
    print(f'R share amb->R {100*(R+A)/tot:.3f}  amb->D/O {100*R/tot:.3f}')
    # per-line split: DEM line to D, REP line to R, minor lines to candidate-largest major
    print('Other-only candidates top:', agg[agg.prim == 'O'].sort_values('votes', ascending=False).head(8)[['district', 'name', 'parties', 'votes']].to_string())
    # candidates on minor lines whose major line also exists under a slightly different name
    by = g.groupby(['district']).candidate.apply(lambda x: sorted(set(x)))
