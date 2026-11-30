"""Apply official-return corrections from the contest verification (Nov 29, 2026).
Source: notes/agent_outputs/contest_verification_2026-11-29/ (answers + results CSVs)."""
import openpyxl, copy, os, pandas as pd
os.chdir(os.path.expanduser("~/mnt/CES Accuracy Analysis"))
P = "data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx"
R = pd.read_csv("notes/agent_outputs/contest_verification_2026-11-29/contest_verification_results.csv")
NOTE = "Corrected 2026-11-29 from official returns: contest verification item {} (notes/agent_outputs/contest_verification_2026-11-29/)."

wb = openpyxl.load_workbook(P); ws = wb.active
H = {c.value: i for i, c in enumerate(ws[1])}
rows = [[[c.value, c._style] for c in r] for r in ws.iter_rows(min_row=2)]
def yr(r): d = r[H['election_date']][0]; return d.year if hasattr(d, 'year') else None
def match(r, s, y, o, od, cand):
    return (r[H['state']][0] == s and yr(r) == y and r[H['office']][0] == o
            and r[H['office_district']][0] == od and r[H['candidate']][0] == cand)
def find(s, y, o, od, cand):
    ix = [i for i, r in enumerate(rows) if match(r, s, y, o, od, cand)]
    assert len(ix) == 1, (s, y, o, od, cand, ix); return ix[0]
def src(item, cand):
    x = R[(R.item == item) & (R.candidate == cand)]
    return x.source_url.iloc[0] if len(x) else None

changes = []  # (item, description)
def setf(item, s, y, o, od, cand, **kw):
    i = find(s, y, o, od, cand)
    for k, v in kw.items(): rows[i][H[k]][0] = v
    old = rows[i][H['notes']][0]
    rows[i][H['notes']][0] = (str(old) + " " if old else "") + NOTE.format(item)
    changes.append((item, f"{s} {y} {o} {od} {cand}: {kw}"))
dele = set()
def delete(item, s, y, o, od, cand):
    dele.add(find(s, y, o, od, cand)); changes.append((item, f"delete {s} {y} {o} {od} {cand}"))
adds = []  # (after_index, values dict)
def add(item, s, y, o, od, district, cand, po, ps, votes, after=None):
    if after is None:  # after the last row of the same district, else of the chamber-year
        same = [i for i, r in enumerate(rows) if r[H['state']][0] == s and yr(r) == y and r[H['office']][0] == o and r[H['office_district']][0] == od]
        if not same: same = [i for i, r in enumerate(rows) if r[H['state']][0] == s and yr(r) == y and r[H['office']][0] == o and str(r[H['special_election']][0]).lower() not in ('true', '1')]
        after = max(same)
    adds.append((after, dict(office_district=od, district=float(district), candidate=cand, party_original=po,
                             party_simplified=ps, votes=float(votes), total_votes=None, special_election=False,
                             concurrent_special=None, source_url=src(item, cand), notes=NOTE.format(item))))
    changes.append((item, f"add {s} {y} {o} {od} {cand} {po} {votes}"))

D, Rp = ('Democratic Party', 'Democrat'), ('Republican Party', 'Republican')
# E1 Colorado 2010 House
co = lambda n: f"STATE REPRESENTATIVE DISTRICT {n}"
setf('E1', 'Colorado', 2010, 'State House', co(7), 'Beth McCann', office_district=co(8), district=8.0)
setf('E1', 'Colorado', 2010, 'State House', co(8), 'Joe Miklosi', office_district=co(9), district=9.0)
delete('E1', 'Colorado', 2010, 'State House', co(9), 'Greg Brophy')
add('E1', 'Colorado', 2010, 'State House', co(7), 7, 'Angela Williams', *D, 18938)
# E2 Idaho 2008 House LD33 seat A
ida = "State Representative A / Legislative District 33"
delete('E2', 'Idaho', 2008, 'State House', ida, 'Bart M. Davis'); delete('E2', 'Idaho', 2008, 'State House', ida, 'Neil M. Williams')
add('E2', 'Idaho', 2008, 'State House', ida, 33, 'Jeffrey D. Thompson', *Rp, 7465)
add('E2', 'Idaho', 2008, 'State House', ida, 33, 'Jerry Shively', *D, 7195)
# E3 South Carolina 2014 House
sc = lambda n: f"State House of Representatives District {n}"
setf('E3', 'South Carolina', 2014, 'State House', sc(122), 'Bill Bowers', votes=8602.0)
setf('E3', 'South Carolina', 2014, 'State House', sc(123), 'Jeff Bradley', votes=9744.0)
setf('E3', 'South Carolina', 2014, 'State House', sc(124), 'Shannon S Erickson', votes=7340.0)
# E4, E5
setf('E4', 'Arizona', 2018, 'State House', 'Arizona House of Representatives District 27', 'Reginald Bolding', votes=28360.0)
setf('E5', 'North Carolina', 2022, 'State Senate', 'North Carolina State Senate District 14', 'Chris Baker', votes=18378.0)
# E6 Ohio 2008 House (unopposed; full district totals)
setf('E6', 'Ohio', 2008, 'State House', 'State Representative District 77', 'James Zehringer', votes=45695.0)
setf('E6', 'Ohio', 2008, 'State House', 'State Representative District 78', 'John Adams', votes=44838.0)
# E7 New York 2020 Assembly: replace the eight wrong districts with every official party line
ordn = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1:'st',2:'nd',3:'rd'}.get(n % 10, 'th')}"
ny = lambda n: f"Member of Assembly {ordn(n)} Assembly District"
NYP = {'DEM': D, 'REP': Rp, 'CON': ('Conservative Party', 'Conservative'), 'WOR': ('Working Families Party', 'Working Families'),
       'IND': ('Independence Party', 'Independence'), 'LBT': ('Libertarian Party', 'Libertarian'), 'SAM': ('SAM', 'Sam')}
for n in [64, 98, 110, 115, 116, 119, 124, 139]:
    od = ny(n)
    old = [i for i, r in enumerate(rows) if r[H['state']][0] == 'New York' and yr(r) == 2020 and r[H['office']][0] == 'State House' and r[H['office_district']][0] == od]
    assert old, od
    for i in old: dele.add(i)
    changes.append(('E7', f"delete {len(old)} rows in NY 2020 {od}"))
    x = R[(R.item == 'E7') & (R.district == n) & (R.candidate != 'Scattering')]  # chamber write-ins already in the added row
    for _, r in x.iterrows():
        add('E7', 'New York', 2020, 'State House', od, n, r.candidate, *NYP[r.party_as_printed], r.votes, after=max(old))
# E8 Minnesota 2006 Senate SD34 (missing contest; MN 2006 Senate has no chamber write-in row, so its write-in line is added)
mn = "STATE SENATOR DISTRICT 34"
add('E8', 'Minnesota', 2006, 'State Senate', mn, 34, 'JULIANNE E. ORTMAN', *Rp, 21712)
add('E8', 'Minnesota', 2006, 'State Senate', mn, 34, 'LAURA HELMER', 'Democratic-Farmer-Labor Party', 'Democrat', 14630)
add('E8', 'Minnesota', 2006, 'State Senate', mn, 34, 'WRITE-IN**', 'Write-in', 'Other', 33)
# E9 Kansas 2016 Senate SD13
add('E9', 'Kansas', 2016, 'State Senate', 'Kansas Senate 013', 13, 'Lynn D. Grant', *D, 12291)
add('E9', 'Kansas', 2016, 'State Senate', 'Kansas Senate 013', 13, 'Jake LaTurner', *Rp, 15737)
# E10 Iowa 2008 House (scattering already in the chamber write-in row)
ia = lambda n: f"State Representative District {n:03d}"
pet = ('Nominated by Petition', 'Other')
add('E10', 'Iowa', 2008, 'State House', ia(15), 15, 'DAN LENSING', *pet, 3336)
add('E10', 'Iowa', 2008, 'State House', ia(63), 63, 'NITA GARVIN', *D, 7251)
setf('E10', 'Iowa', 2008, 'State House', ia(63), 'SCOTT RAECKER', votes=11265.0)
setf('E10', 'Iowa', 2008, 'State House', ia(74), 'MARK DAVITT', party_original=D[0], party_simplified=D[1])
add('E10', 'Iowa', 2008, 'State House', ia(74), 74, 'KENT SORENSON', *Rp, 8846)
add('E10', 'Iowa', 2008, 'State House', ia(77), 77, 'CHRIS L BREWER', *pet, 2421)
add('E10', 'Iowa', 2008, 'State House', ia(93), 93, 'RICK MCCLURE', *pet, 2768)
# E11 Missouri 2014 House
mo = lambda n: f"State Representative - District {n}"
add('E11', 'Missouri', 2014, 'State House', mo(47), 47, 'Charles (Chuck) Basye', *Rp, 5007)
add('E11', 'Missouri', 2014, 'State House', mo(51), 51, 'Gary Grigsby', *D, 3107)
add('E11', 'Missouri', 2014, 'State House', mo(149), 149, 'Don Rone', *Rp, 3802)
add('E11', 'Missouri', 2014, 'State House', mo(163), 163, 'Michael Jarrett', *D, 1256)
add('E11', 'Missouri', 2014, 'State House', mo(163), 163, 'Tom Flanigan', *Rp, 5850)
# E12-E16 party labels; E17 swapped votes
for od, c, p in [('97TH REPRESENTATIVE', 'TOM CROSS', Rp), ('98TH REPRESENTATIVE', 'NATALIE A. MANLEY', D),
                 ('104TH REPRESENTATIVE', 'MICHAEL LANGENDORF', D), ('104TH REPRESENTATIVE', 'CHAD D. HAYS', Rp)]:
    setf('E12', 'Illinois', 2012, 'State House', od, c, party_original=p[0], party_simplified=p[1])
ky = "State Representative, 72nd Representative District"
setf('E13', 'Kentucky', 2010, 'State House', ky, 'Sannie OVERLY', party_original=D[0], party_simplified=D[1])
setf('E13', 'Kentucky', 2010, 'State House', ky, 'Stephen WEST', party_original=Rp[0], party_simplified=Rp[1])
ut8 = "State House of Representatives District 34"
setf('E14', 'Utah', 2008, 'State House', ut8, 'Kathie A Davies', party_original=D[0], party_simplified=D[1])
setf('E14', 'Utah', 2008, 'State House', ut8, 'Kory Holdaway', party_original=Rp[0], party_simplified=Rp[1])
setf('E14', 'Utah', 2008, 'State House', ut8, 'Barbara Benton', party_original='Constitution Party', party_simplified='Constitution')
ut10 = "State House of Representatives District 33"
setf('E15', 'Utah', 2010, 'State House', ut10, 'John Huntinghouse', party_original=Rp[0], party_simplified=Rp[1])
setf('E15', 'Utah', 2010, 'State House', ut10, 'Neal B Hendrickson', party_original=D[0], party_simplified=D[1])
setf('E16', 'Iowa', 2016, 'State House', 'State Rep. Dist. 047', 'Chip Baltimore,', party_original=Rp[0], party_simplified=Rp[1])
setf('E16', 'Iowa', 2016, 'State House', 'State Rep. Dist. 047', 'Deb Duncan,', party_original=D[0], party_simplified=D[1])
setf('E17', 'Maine', 2006, 'State Senate', 'SS 35', 'MARTIN, CATHY A.', votes=4891.0)
setf('E17', 'Maine', 2006, 'State Senate', 'SS 35', 'MARTIN, JOHN L.', votes=8449.0)
# S3 Hawaii 2020: Tashima was not a certified November candidate (row had no votes); S5 Utah 2012 name
delete('S3', 'Hawaii', 2020, 'State Senate', 'Hawaii State Senate District 16', 'Lance Tashima')
setf('S5', 'Utah', 2012, 'State Senate', 'State Senator District 28', 'Geoffrey L Chestfun', candidate='Geoffrey L. Chesnut')

# rebuild
byafter = {}
for a, v in adds: byafter.setdefault(a, []).append(v)
out = []
for i, r in enumerate(rows):
    if i not in dele: out.append(r)
    for v in byafter.get(i, []):
        t = rows[i]; new = [[c[0], c[1]] for c in t]
        for k, val in v.items(): new[H[k]][0] = val
        out.append(new)
for i, row in enumerate(out, start=2):
    for j, (v, s) in enumerate(row, start=1):
        c = ws.cell(row=i, column=j); c.value = v; c._style = copy.copy(s)
for i in range(len(out) + 2, ws.max_row + 1):
    for j in range(1, ws.max_column + 1): ws.cell(row=i, column=j).value = None
ws.delete_rows(len(out) + 2, ws.max_row - len(out) - 1) if ws.max_row > len(out) + 1 else None
wb.save(P)
print(f"rows {len(rows)} -> {len(out)} (deleted {len(dele)}, added {len(adds)})")
for c in changes: print(*c)
