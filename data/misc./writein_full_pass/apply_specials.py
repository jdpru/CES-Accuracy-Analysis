"""Special-election fixes of Dec 6, 2026 (run once, after apply_import.py).

Under JD's rule (Dec 6, 2026), state-legislative specials held on general-election
day in November are kept and every published write-in in them is counted once;
other specials are excluded. Researched contest by contest; the evidence for every
number is in specials_review.csv (source URL and page). Changes:

  P1  TN 2014 SD30 special: add the Shelby County write-in line (41).
  P2  TN 2018 SD2 (unexpired term): add the named write-in J. Nathan Higdon (402);
      the 2018 Senate chamber-wide row did not include him (note updated).
  P3  CT 2022 HD71: the two rows were the Feb 22, 2022 special. Restore the regular
      Nov 8 contest (Pizzuto unopposed, 5,346) and drop the special's Egan row.
  P4  MT 2022 SD39: November special with no regular race, like SD15. Take
      Vermeire off the removal list so the contest is complete again.
  S1-S4  Write-in lines in November specials in chamber-years that are skipped
      (no effect on results).
  X2-X5  Off-date specials still in the returns, added to the removal list
      (MN 2018 SD54, Feb 12; SC 2022 SD31, Mar 29; VA 2018 HD24, Dec 18;
      VA 2022 HD89, January). All are in skipped chamber-years.
"""
import datetime as dt, os, subprocess
import openpyxl, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=HERE, capture_output=True,
                      text=True, check=True).stdout.strip()
WB = f'{ROOT}/data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx'
RM = f'{ROOT}/data/misc./mixed_in_special_election_candidates.xlsx'
P = pd.read_csv(HERE + 'specials_review.csv', dtype=str).fillna('')
P = P.drop_duplicates('proposal_id').set_index('proposal_id')
TODAY = '2026-12-06'

wb = openpyxl.load_workbook(WB); ws = wb.active
col = {c.value: i + 1 for i, c in enumerate(ws[1])}
get = lambda r, k: ws.cell(r, col[k]).value
def put(r, k, x): ws.cell(r, col[k]).value = x

def find(state, office_district, candidate=None, year=None):
    out = []
    for r in range(2, ws.max_row + 1):
        if get(r, 'state') == state and get(r, 'office_district') == office_district \
                and (candidate is None or get(r, 'candidate') == candidate) \
                and (year is None or getattr(get(r, 'election_date'), 'year', None) == year):
            out.append(r)
    return out

if find('Tennessee', 'Tennessee State Senate District 2', 'J. Nathan Higdon', 2018):
    raise SystemExit('already applied; nothing done.')

log = []
def add_like(template_row, pid, **vals):
    n = ws.max_row + 1
    for k in col:
        ws.cell(n, col[k]).value = get(template_row, k)
        ws.cell(n, col[k]).number_format = ws.cell(template_row, col[k]).number_format
    base = dict(total_votes=None, source_url=P.loc[pid, 'source_url'], notes=P.loc[pid, 'notes'])
    base.update(vals)
    for k, x in base.items():
        put(n, k, x)
    log.append(dict(proposal_id=pid, file='State_Legislative_and_Constitutional_Offices_2006_2023.xlsx',
                    action='row added', state=get(n, 'state'), office_district=get(n, 'office_district'),
                    candidate=get(n, 'candidate'), old=None, new=get(n, 'votes')))

WI = dict(candidate='Write-in and scattering votes', party_original='Write-in', party_simplified='Write-In')

# P1: TN 2014 SD30 special
t = find('Tennessee', 'Tennessee Senate District 30', year=2014)
assert len(t) == 3, t
add_like(t[-1], 'P1', votes=41.0, **WI)

# P2: TN 2018 SD2 Higdon
sw = find('Tennessee', 'Tennessee State Senate District 2', 'Art Swann', 2018)
assert len(sw) == 1 and get(sw[0], 'votes') == 55595
add_like(sw[0], 'P2', candidate='J. Nathan Higdon', party_original='Write-in', party_simplified='Write-In',
         votes=402.0, total_votes=55997.0)
put(sw[0], 'total_votes', 55997.0)
log.append(dict(proposal_id='P2', file='State_Legislative_and_Constitutional_Offices_2006_2023.xlsx',
                action='total_votes changed', state='Tennessee', office_district=get(sw[0], 'office_district'),
                candidate='Art Swann', old=55595.0, new=55997.0))
ch = [r for r in find('Tennessee', 'All districts (write-in and scattering votes)', year=2018)
      if get(r, 'office') == 'State Senate']
assert len(ch) == 1
put(ch[0], 'notes', get(ch[0], 'notes') + f" Note {TODAY}: J. Nathan Higdon's 402 write-ins in the SD2 unexpired-term "
    "contest now have their own row and are not in this row.")
log.append(dict(proposal_id='P2', file='State_Legislative_and_Constitutional_Offices_2006_2023.xlsx',
                action='notes changed', state='Tennessee', office_district='All districts (State Senate 2018)',
                candidate='', old=None, new=None))

# S1-S4: write-in lines in November specials in skipped chamber-years
for pid in ['S1', 'S2', 'S3', 'S4']:
    p = P.loc[pid]
    rows = find(p.state, p.office_district, year=int(p.election_date[:4]))
    assert rows, pid
    add_like(rows[-1], pid, votes=float(p.votes), **WI)

# P3: CT 2022 HD71, restore the regular contest (delete last, so row numbers above stay valid)
ct = find('Connecticut', 'Connecticut House of Representatives District 71', year=2022)
assert [get(r, 'candidate') for r in ct] == ['John M. Egan', 'William Pizzuto'], ct
pz = ct[1]
log.append(dict(proposal_id='P3', file='State_Legislative_and_Constitutional_Offices_2006_2023.xlsx',
                action='votes changed', state='Connecticut', office_district=get(pz, 'office_district'),
                candidate='William Pizzuto', old=get(pz, 'votes'), new=5346.0))
put(pz, 'votes', 5346.0); put(pz, 'total_votes', 5346.0)
put(pz, 'source_url', P.loc['P3b', 'source_url']); put(pz, 'notes', P.loc['P3b', 'notes'])
log.append(dict(proposal_id='P3', file='State_Legislative_and_Constitutional_Offices_2006_2023.xlsx',
                action='row deleted', state='Connecticut', office_district=get(ct[0], 'office_district'),
                candidate='John M. Egan', old=get(ct[0], 'votes'), new=None))
ws.delete_rows(ct[0])
wb.save(WB)

# removal list: P4 delete, X2-X5 add
rb = openpyxl.load_workbook(RM); rs = rb.active
rc = {c.value: i + 1 for i, c in enumerate(rs[1])}
vr = [r for r in range(2, rs.max_row + 1) if rs.cell(r, rc['state']).value == 'Montana'
      and rs.cell(r, rc['candidate']).value == 'Terry Vermeire' and rs.cell(r, rc['year']).value == 2022]
assert len(vr) == 1
log.append(dict(proposal_id='P4', file='mixed_in_special_election_candidates.xlsx', action='row deleted',
                state='Montana', office_district='Montana State Senate District 39', candidate='Terry Vermeire',
                old=4491.0, new=None))
rs.delete_rows(vr[0])
X = pd.read_csv(HERE + 'specials_review.csv', dtype=str).fillna('')
for _, p in X[X.proposal_id.isin(['X2', 'X3', 'X4', 'X5'])].iterrows():
    src = [r for r in find(p.state, p.office_district, p.candidate, int(p.election_date[:4]) if p.election_date else None)]
    assert len(src) == 1, (p.state, p.candidate, src)
    n = rs.max_row + 1
    vals = dict(state=p.state, year=int(get(src[0], 'election_date').year), office_district=p.office_district,
                candidate=p.candidate, party_original=get(src[0], 'party_original'), votes=get(src[0], 'votes'),
                special_election='Special', stage='General')
    for k, x in vals.items():
        rs.cell(n, rc[k]).value = x
        rs.cell(n, rc[k]).number_format = rs.cell(n - 1, rc[k]).number_format
    log.append(dict(proposal_id=p.proposal_id, file='mixed_in_special_election_candidates.xlsx', action='row added',
                    state=p.state, office_district=p.office_district, candidate=p.candidate, old=None, new=vals['votes']))
rb.save(RM)
pd.DataFrame(log).to_csv(HERE + 'specials_applied.csv', index=False, lineterminator='\n')
print(pd.DataFrame(log).to_string())
