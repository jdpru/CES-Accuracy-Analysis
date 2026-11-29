"""Scan the 2006-2023 BP state-leg file for D+R cross-filed candidates, per chamber-year,
reproducing make_bp_prop_table (PrimaryParty: any Democrat row -> D, else any Republican -> R).
Usage: python -I bp_dr_scan.py <bp.parquet> <mixed_in_special.xlsx> <skip.xlsx> <out.csv>"""
import sys, re, pandas as pd
bp = pd.read_parquet(sys.argv[1]); sp = pd.read_excel(sys.argv[2]); sk = pd.read_excel(sys.argv[3])
bp['year'] = pd.to_datetime(bp.election_date).dt.year
sp = sp[['office_district', 'candidate', 'year']].drop_duplicates()
m = bp.merge(sp.assign(_rm=1), on=['office_district', 'candidate', 'year'], how='left')
bp = m[m._rm.isna()].drop(columns='_rm')
bp = bp[bp.office.isin(['State House', 'State Senate'])].copy()
bp['PS'] = bp.party_simplified.where(bp.party_simplified.isin(['Democrat', 'Republican']), 'Other')
po = bp.party_original.fillna('').str.lower()
bp['lab_D'] = po.str.contains(r'democrat|\bdem\b')
bp['lab_R'] = po.str.contains(r'republican|\brep\b|\bgop\b|g\.o\.p')
key = ['year', 'state', 'office', 'office_district', 'district', 'candidate']
bp['district'] = bp.district.fillna(-1)
g = bp.groupby(key, dropna=False).agg(anyD=('PS', lambda x: (x == 'Democrat').any()),
                                      anyR=('PS', lambda x: (x == 'Republican').any()),
                                      labD=('lab_D', 'any'), labR=('lab_R', 'any'),
                                      nrows=('PS', 'size'), votes=('votes', 'sum'),
                                      labels=('party_original', lambda x: ' | '.join(sorted(set(x.dropna().astype(str))))),
                                      ps=('PS', lambda x: '/'.join(sorted(set(x))))).reset_index()
g['two_row_DR'] = g.anyD & g.anyR
g['combined_label_DR'] = g.labD & g.labR & ~g.two_row_DR
g['amb'] = g.two_row_DR | g.combined_label_DR
tot = bp.groupby(['year', 'state', 'office']).votes.sum().rename('chamber_votes')
a = g[g.amb].groupby(['year', 'state', 'office']).agg(n_amb=('candidate', 'size'), amb_votes=('votes', 'sum'),
        n_two_row=('two_row_DR', 'sum'), n_combined=('combined_label_DR', 'sum'),
        coded=('ps', lambda x: ';'.join(f'{k}:{v}' for k, v in x.value_counts().items())),
        labels=('labels', lambda x: ';'.join(sorted(set(x)))[:200])).reset_index()
a = a.merge(tot.reset_index(), on=['year', 'state', 'office'])
a['amb_pct'] = (100 * a.amb_votes / a.chamber_votes).round(3)
sk['Race'] = sk.Race.astype(str)
def skipped(r):
    pref = 'ST_REP' if r.office == 'State House' else 'ST_SENATOR'
    s = sk[(sk.State.str.upper() == r.state.upper()) & (sk.Year == r.year) & sk.Race.str.startswith(pref) & (sk['Skip?'] == True)]
    return '; '.join(sorted(set(s.Reason.astype(str).str[:40])))
a['skip_rows'] = a.apply(skipped, axis=1)
a.sort_values(['state', 'office', 'year']).to_csv(sys.argv[4], index=False)
pd.set_option('display.width', 250, 'display.max_colwidth', 60, 'display.max_rows', 300)
print(a.sort_values(['state', 'office', 'year'])[['year', 'state', 'office', 'n_amb', 'n_two_row', 'n_combined', 'amb_votes', 'chamber_votes', 'amb_pct', 'coded', 'skip_rows']].to_string())
g[g.amb].to_csv(sys.argv[4].replace('.csv', '_cands.csv'), index=False)
