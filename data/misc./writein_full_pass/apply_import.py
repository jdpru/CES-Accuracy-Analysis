"""Apply chamber_import.csv (from build_import.py) to the two state-legislative
returns workbooks, editing cells with openpyxl so formatting is kept. Run once,
on the workbooks as of commit 871c611; it stops if the import is already there.

For each chamber-year with an addition, the regular chamber-wide write-in row
("All districts (write-in and scattering votes)") is raised, or one is added
at the end of the sheet. Also corrects Arizona 2022 State Senate, whose
chamber-wide row counted Eric Perkins (SD20, 31 votes) twice. Every change is
written to applied_changes.csv.
"""
import datetime as dt, os, subprocess
from collections import Counter, defaultdict
import openpyxl, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=HERE, capture_output=True,
                      text=True, check=True).stdout.strip()
RET = f'{ROOT}/data/Benchmarks/Election Returns/'
F0623 = 'State_Legislative_and_Constitutional_Offices_2006_2023.xlsx'
F24 = 'State_Legislative_and_Constitutional_Offices_2024.xlsx'
CHAMBER_ROW = 'All districts (write-in and scattering votes)'
FOLDER = 'data/misc./writein_full_pass/'
TODAY = '2026-12-06'

C = pd.read_csv(HERE + 'chamber_import.csv')
C = C[C.added > 0.5]

def load(f):
    wb = openpyxl.load_workbook(RET + f)
    ws = wb.active
    return wb, ws, {c.value: i + 1 for i, c in enumerate(ws[1])}

books = {f: load(f) for f in (F0623, F24)}

# index the chamber-wide rows and the November election dates once
INDEX = {}
for f, (wb, ws, col) in books.items():
    cham, dates = {}, defaultdict(Counter)
    for r, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        st, d, od, off = (row[col[k] - 1] for k in ('state', 'election_date', 'office_district', 'office'))
        note = row[col['notes'] - 1]
        if isinstance(note, str) and FOLDER in note:
            raise SystemExit(f'{f} row {r} already carries the import; nothing done.')
        if not isinstance(d, (dt.date, dt.datetime)):
            continue
        if od == CHAMBER_ROW and row[col['special_election'] - 1] in (False, None, 'False'):
            cham[(st, d.year, off)] = r
        if d.month == 11:
            dates[(st, d.year, off)][d] += 1
    INDEX[f] = (cham, dates)

log = []
for r in C.itertuples():
    f = F24 if r.year == 2024 else F0623
    wb, ws, col = books[f]
    cham, dates = INDEX[f]
    add = int(round(r.added))
    basis = (f"official write-in lines from state and county canvasses (Dec 2026 full pass, reviewed Dec 6, 2026), "
             f"net of write-in votes already in this file, including named write-ins carried under party labels. "
             f"Full-pass total {int(r.agent_writeins)} ({r.agent_status}); already counted "
             f"{int(r.repo_writeins + r.netting_adj)}; method: {r.method}. Components, sources and netting: {FOLDER}")
    row = cham.get((r.state, r.year, r.office))
    if row:
        old = ws.cell(row, col['votes']).value or 0
        ws.cell(row, col['votes']).value = float(old) + add
        note = ws.cell(row, col['notes']).value or ''
        ws.cell(row, col['notes']).value = (note + f" Updated {TODAY}: +{add} " + basis).strip()
        log.append(dict(file=f, sheet_row=row, state=r.state, year=r.year, office=r.office,
                        action='votes increased', votes_before=old, votes_after=float(old) + add))
    else:
        n = ws.max_row + 1
        vals = dict(state=r.state, election_date=dates[(r.state, r.year, r.office)].most_common(1)[0][0],
                    office_district=CHAMBER_ROW, office=r.office, district=None,
                    candidate='Write-in and scattering votes', party_original='Write-in',
                    party_simplified='Write-In', votes=float(add), total_votes=None, special_election=False,
                    source_url=f'Official state and county canvasses; see {FOLDER}components.csv',
                    concurrent_special=(False if f == F24 else None),
                    notes=f"Added {TODAY}: {add} " + basis + " Counted as Other.")
        for k, x in vals.items():
            ws.cell(n, col[k]).value = x
        for k in col:   # copy number and date formats from the row above
            ws.cell(n, col[k]).number_format = ws.cell(n - 1, col[k]).number_format
        log.append(dict(file=f, sheet_row=n, state=r.state, year=r.year, office=r.office,
                        action='row added', votes_before=None, votes_after=float(add)))

# Arizona 2022 State Senate: Eric Perkins (SD20, 31 votes, a row of his own coded Democrat)
# is already inside R1's Pima write-in line, so the chamber row counted him twice.
wb, ws, col = books[F0623]
row = INDEX[F0623][0][('Arizona', 2022, 'State Senate')]
old = ws.cell(row, col['votes']).value
assert old == 18248, old
ws.cell(row, col['votes']).value = old - 31
ws.cell(row, col['notes']).value = (ws.cell(row, col['notes']).value + f" Corrected {TODAY}: -31, because Eric Perkins "
    "(SD20, 31 votes, a row of its own coded Democrat) is already inside R1's Pima write-in line; the "
    f"chamber now totals the published 34,309. See {FOLDER}README.md.")
log.append(dict(file=F0623, sheet_row=row, state='Arizona', year=2022, office='State Senate',
                action='votes decreased', votes_before=old, votes_after=old - 31))

for f, (wb, ws, col) in books.items():
    wb.save(RET + f)
L = pd.DataFrame(log)
L.to_csv(HERE + 'applied_changes.csv', index=False, lineterminator='\n')
print(L.groupby(['file', 'action']).size(), '\nnet votes:', (L.votes_after - L.votes_before.fillna(0)).sum())
