"""Build the Dec 2026 write-in import for the state-legislative returns.

Compares, per state x year x chamber (regular November contests only), the
write-in votes already in the returns workbooks with the official write-in
lines collected in the full pass of state and county canvasses (Nov 29 to
Dec 4, 2026; release "V18", independently reviewed Dec 6, 2026, plus the
county lines JD accepted on Dec 6), and works out how many votes to add so
that every official write-in line is counted once. See README.md.

Rule (JD, Dec 6, 2026): count every write-in line printed in an official state
or county canvass, once, even when the state total omits it. A lower bound may
raise a figure, never lower it.

Netting:
  * Repo write-ins R_d per district = rows labelled write-in (party_simplified
    'Write-In' or a write-in/scattering candidate label) plus named write-in
    candidates the agent lists that the repo carries under a party or
    Independent label (matched by name within the district).
  * Full-pass write-ins A_d per district = components.csv (V18 plus the
    accepted county lines).
  * Where a county line includes named write-ins ("inclusive" lines), repo
    candidates in that district not already counted whose votes do not exceed
    the line are also treated as already counted (inclusive_line_netting.csv),
    as are the Cook County, Illinois 2012 named write-ins (ILADJ below).
  * New chamber total = max(R_total, sum_d max(R_d, A_d)) where every district
    label maps to the repo's and the repo has no chamber-wide write-in row;
    otherwise max(R_total, A_total).
  * Addition = new total - R_total (never negative).
Special contests are left out of both sides (the agent excluded them); their
write-ins are handled separately.

Inputs (this folder): components.csv, chamber_status.csv, special_contests.csv;
the returns workbooks and the special-election removal list as of commit 871c611,
the last commit before the import, read with `git show` so the script can be re-run
after the import has been applied.
Outputs (this folder): chamber_import.csv, district_detail.csv, named_matches.csv,
inclusive_line_netting.csv, flags.csv (empty when nothing needs attention).
"""
import io, os, re, subprocess, pandas as pd, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=HERE, capture_output=True,
                      text=True, check=True).stdout.strip()
BASE = '871c611'   # last commit before the import
FILES = ['State_Legislative_and_Constitutional_Offices_2006_2023.xlsx',
         'State_Legislative_and_Constitutional_Offices_2024.xlsx']

def at_base(path):
    return io.BytesIO(subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=ROOT,
                                     capture_output=True, check=True).stdout)

# ---------- repo returns, as the pipeline sees them ----------
d = pd.concat([pd.read_excel(at_base(f'data/Benchmarks/Election Returns/{f}')).assign(file=f)
               for f in FILES], ignore_index=True)
d['year'] = d.election_date.dt.year
rm = pd.read_excel(at_base('data/misc./mixed_in_special_election_candidates.xlsx'))
rm['year'] = rm.year.astype(int)
key = ['state', 'office_district', 'candidate', 'year']
d = d.merge(rm[key].drop_duplicates().assign(_rm=1), on=key, how='left')
d = d[d._rm.isna() & d.office.isin(['State House', 'State Senate'])].drop(columns='_rm')

# special contests: flagged in the workbook, or listed in special_contests.csv (special
# contests kept in or dropped from the returns, found in the Dec 6, 2026 review)
g = pd.read_csv(HERE + 'special_contests.csv')
gk = set(zip(g.state, g.year.astype(int), g.office_district))
d['special'] = (d.special_election == True) | [k in gk for k in zip(d.state, d.year, d.office_district)]

WI_RE = re.compile(r'(?i)write[- ]?in|scatter|all others|miscellaneous|unresolved|unassigned|not assigned')
d['wi'] = (d.party_simplified == 'Write-In') | d.candidate.astype(str).str.contains(WI_RE) \
          | d.party_original.astype(str).str.contains(r'(?i)write')
CHAMBER_ROW = 'All districts (write-in and scattering votes)'
d['chamber_row'] = d.office_district == CHAMBER_ROW

NUMSTRIP = {'Minnesota', 'Washington', 'Idaho', 'North Dakota'}   # both sides keyed by district number
NOMAP = {'New Hampshire', 'Vermont', 'Massachusetts', 'Alaska'}   # numbers collide across counties/letters

def dkey(state, x):
    if x is None or (isinstance(x, float) and np.isnan(x)) or str(x).strip() == '':
        return ''
    s = str(x).strip()
    if state in NOMAP:
        return 'X:' + s.lower()
    m = re.match(r'^0*(\d+)', s)
    if state in NUMSTRIP:
        return m.group(1) if m else 'X:' + s.lower()
    if re.fullmatch(r'0*\d+(\.0)?', s):
        return str(int(float(s)))
    return 'X:' + s.lower()

d['dk'] = [dkey(s, x) for s, x in zip(d.state, d.district)]

# ---------- full-pass components ----------
# origin V18: the full pass's component file, unaltered. origin accepted_2026-12-06: county
# lines found in the review and accepted by JD on Dec 6, 2026 (sources in each row).
v = pd.read_csv(HERE + 'components.csv', dtype=str).fillna('')
v['votes'] = pd.to_numeric(v.votes, errors='coerce').fillna(0)
v['year'] = v.year.astype(int)
v['dk'] = [dkey(s, x) for s, x in zip(v.state, v.district)]

# ---------- named write-in matching ----------
SUF = {'jr', 'sr', 'ii', 'iii', 'iv'}
def toks(name):
    n = re.sub(r'\(.*?\)|\[.*?\]|\*', ' ', str(name)).replace('"', ' ')
    n = re.sub(r'(?i)write[- ]?in:?|\bwi\b|\bw/i\b', ' ', n)
    if ',' in n:                                   # "Last, First" -> "First Last"
        a, b = n.split(',', 1)
        if b.strip() and b.strip().lower().strip('. ') not in SUF:
            n = b + ' ' + a
    t = [x.strip(' ,.').lower() for x in re.split(r'[\s,]+', n) if x.strip(' ,.')]
    return [x for x in t if x not in SUF and re.search('[a-z]', x)]

# Same people under different spellings, found by reviewing unmatched named write-ins
# against the repo's non-D/R candidates.
MANUAL = {('Tad Saunders (WI)*', 'William Saunders'), ('Melissa Van Dyke (WI)*', 'Melissa VanDyke')}

def same_person(a, b):
    if (str(a), str(b)) in MANUAL:
        return True
    ta, tb = toks(a), toks(b)
    if not ta or not tb:
        return False
    if ta[-1] != tb[-1] and ''.join(ta[1:]) != ''.join(tb[1:]):
        return False
    return ta[0][0] == tb[0][0] or len(ta) == 1 or len(tb) == 1

reg = d[~d.special]
matches = []
vn = v[v.kind == 'certified_named']
for (st, yr, off, dk, comp), grp in vn.groupby(['state', 'year', 'office', 'dk', 'component']):
    pool = reg[(reg.state == st) & (reg.year == yr) & (reg.office == off)]
    if dk and not dk.startswith('X:'):
        pool = pool[pool.dk == dk]
    hit = pool[[same_person(comp, c) for c in pool.candidate]]
    for i, r in hit.iterrows():
        if grp.votes.sum() == 0 and r.votes > 50:   # a ballot candidate who also had an empty write-in line
            continue
        matches.append(dict(state=st, year=yr, office=off, dk=dk, agent_component=comp,
                            agent_votes=grp.votes.sum(), repo_row=i, repo_candidate=r.candidate,
                            repo_party=r.party_simplified, repo_wi_label=bool(r.wi), repo_votes=r.votes,
                            repo_district=r.dk))
M = pd.DataFrame(matches)
M.to_csv(HERE + 'named_matches.csv', index=False, lineterminator='\n')
named_rows = set(M.loc[~M.repo_wi_label, 'repo_row']) if len(M) else set()

# Illinois 2012 Cook: Cook's generic "Write-In" line contains named write-ins the
# repo carries under party labels (found in the Dec 6, 2026 review of V18; votes per district). Treat them as already in the repo.
ILADJ = {('State Senate', '1'): 8, ('State Senate', '2'): 6, ('State Senate', '5'): 19, ('State Senate', '6'): 79,
         ('State Senate', '8'): 172, ('State House', '14'): 18, ('State House', '25'): 4, ('State House', '34'): 129,
         ('State House', '43'): 2, ('State House', '78'): 39}

# ---------- per chamber-year ----------
reg = reg.assign(counted=reg.wi | reg.index.isin(named_rows))
rows, drows, flags = [], [], []
status = pd.read_csv(HERE + 'chamber_status.csv', dtype=str)
status['year'] = status.year.astype(int)
st_map = {(r.state, r.year, r.office): r.complete_or_lower_bound for r in status.itertuples()}

# Inclusive county lines ("Write-in" totals that already contain the named write-ins, e.g.
# Maricopa) can hold declared write-ins the repo carries as party candidates and the agent
# did not list separately (AZ 2020 HD12 Kristin Clark, D, 7,577). In each district with an
# inclusive line, treat any repo candidate not already counted whose votes do not exceed
# the line as possibly inside it. This can only lower an addition (conservative).
INC_RE = r'(?i)inclusive|includes? (the )?named|named .*included'
inc = v[v.overlap_note.str.contains(INC_RE, na=False) & (v.kind == 'other_writein')]
INCADJ, inc_rows = {}, []
for (st, yr, off, dk), gi in inc.groupby(['state', 'year', 'office', 'dk']):
    if (st, yr) == ('Illinois', 2012):
        continue                                   # handled by ILADJ
    pool = reg[(reg.state == st) & (reg.year == yr) & (reg.office == off) & (reg.dk == dk)
               & ~(reg.wi | reg.index.isin(named_rows))]
    small = pool[pool.votes <= gi.votes.sum()]
    if len(small):
        INCADJ[(st, yr, off, dk)] = small.votes.sum()
        inc_rows += [dict(state=st, year=yr, office=off, district=dk, inclusive_line=gi.votes.sum(),
                          repo_candidate=c, party=p, votes=x)
                     for c, p, x in zip(small.candidate, small.party_simplified, small.votes)]
pd.DataFrame(inc_rows).to_csv(HERE + 'inclusive_line_netting.csv', index=False, lineterminator='\n')

for (st, yr, off), gv in v.groupby(['state', 'year', 'office']):
    R = reg[(reg.state == st) & (reg.year == yr) & (reg.office == off)]
    if len(R) == 0:
        flags.append(dict(state=st, year=yr, office=off, flag='no regular repo rows for chamber-year; skipped',
                          agent_total=gv.votes.sum()))
        continue
    Rc = R[R.counted]
    R_total = Rc.votes.sum()
    A_total = gv.votes.sum()
    adj = {dk: amt for (o, dk), amt in ILADJ.items() if o == off} if (st, yr) == ('Illinois', 2012) else {}
    for (s2, y2, o2, dk), amt in INCADJ.items():
        if (s2, y2, o2) == (st, yr, off):
            adj[dk] = adj.get(dk, 0) + amt
    R_total_adj = R_total + sum(adj.values())
    agent_dks = set(gv.dk)
    repo_dks = set(R.dk) - {''}
    unassigned = Rc[Rc.dk == ''].votes.sum()      # chamber-wide rows: their district is unknown
    mappable = unassigned == 0 and all(k and not k.startswith('X:') and k in repo_dks for k in agent_dks)
    if mappable:
        Rd = Rc[Rc.dk != ''].groupby('dk').votes.sum()
        Ad = gv.groupby('dk').votes.sum()
        S = 0.0
        for k in sorted(set(Rd.index) | set(Ad.index), key=lambda x: (len(x), x)):
            r_ = Rd.get(k, 0.0) + adj.get(k, 0)
            a_ = Ad.get(k, 0.0)
            S += max(r_, a_)
            drows.append(dict(state=st, year=yr, office=off, district=k, repo_writeins=r_, agent_writeins=a_,
                              added=max(0.0, a_ - r_)))
        # chamber-wide repo rows have no district, so compare the district union with the repo total
        new_total = max(R_total_adj, S)
        method = 'district max'
    else:
        new_total = max(R_total_adj, A_total)
        method = 'chamber max (chamber-wide repo row or unmappable districts)'
    add = new_total - R_total_adj
    stat = st_map.get((st, yr, off), '')
    if stat == 'complete' and A_total + 0.5 < R_total_adj:
        flags.append(dict(state=st, year=yr, office=off,
                          flag=f'agent complete total {A_total:.0f} below repo {R_total_adj:.0f}; repo kept',
                          agent_total=A_total))
    rows.append(dict(state=st, year=yr, office=off, agent_status=stat, method=method,
                     repo_total_votes=R.votes.sum(), repo_writeins=R_total, netting_adj=sum(adj.values()),
                     agent_writeins=A_total, new_writeins=new_total, added=add,
                     has_chamber_row=bool(R.chamber_row.any()),
                     added_pct_of_total=100 * add / R.votes.sum()))

C = pd.DataFrame(rows)
C.to_csv(HERE + 'chamber_import.csv', index=False, lineterminator='\n')
pd.DataFrame(drows).to_csv(HERE + 'district_detail.csv', index=False, lineterminator='\n')
pd.DataFrame(flags, columns=['state', 'year', 'office', 'flag', 'agent_total']).to_csv(HERE + 'flags.csv', index=False, lineterminator='\n')
if __name__ == '__main__':
    print('chamber-years:', len(C), ' with additions:', (C.added > 0).sum(), ' votes added:', round(C.added.sum()))
    print(C.groupby('method').added.agg(['count', 'sum']))
    print('named matches:', len(M), ' non-write-in-labelled:', len(named_rows))
    print('flags:', len(flags))
    print(C.sort_values('added', ascending=False).head(25)[['state', 'year', 'office', 'agent_status', 'method',
          'repo_writeins', 'agent_writeins', 'added', 'added_pct_of_total']].to_string())
