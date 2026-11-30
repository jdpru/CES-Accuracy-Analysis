"""Apply the approved 2024 corrections (JD, Nov 30, 2026: "Yes, apply them" plus decisions 1-5) to the 2024 returns files.

usage: python -I apply_changes.py <SCR/v24> [--write]
Without --write it only prints the cell-level diff. With --write it backs up each file to _backup_2026-11-30/
beside it (once), edits the cells with openpyxl (no formulas in these files), and writes the cell diff to
<audit>/applied_cell_diff.csv for the corrections log.
"""
import sys, pathlib, shutil
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common24 import *
import openpyxl

V = pathlib.Path(sys.argv[1]); WRITE = "--write" in sys.argv
DATE = "2026-11-30"; TAG = "Corrected Nov 30, 2026 (2024 returns audit, notes/agent_outputs/returns_audit_2024_2026-11-29)"
FN = {"sl24": FILES["sl24"], "gov24": FILES["gov24"], "senate24": FILES["senate24"], "house24": FILES["house24"]}
CH = pd.read_csv(AUDIT / "proposed_changes.csv"); CH = CH[CH.new.notna() & (CH.new != CH.old)]

def src(path, state, office, did):
    r = pd.read_csv(path, dtype=str, keep_default_na=False)
    if "line_type" not in r: return ""
    r = r[(r.state == state) & (r.office == office) & (r.district_id.str.lower() == str(did).lower())]
    u = [x for x in r.source_url.unique() if x]
    return u[0] if u else ""
SRCFILE = {("sl24", "South Dakota"): V / "verifier/SD/official_lines.csv", ("sl24", "Vermont"): V / "verifier/VT/official_lines.csv",
           ("sl24", "New York"): V / "verifier/NY/official_lines.csv", ("gov24", "North Carolina"): V / "verifier/statewide/official_lines.csv",
           ("senate24", "Connecticut"): V / "verifier/us_senate/official_lines.csv", ("senate24", "New York"): V / "verifier/us_senate/official_lines.csv",
           ("house24", "New York"): V / "verifier/us_house_NY_CT/official_lines.csv", ("house24", "Connecticut"): V / "verifier/us_house_NY_CT/official_lines.csv"}
FIXED_SRC = {("sl24", "South Carolina"): "https://results.enr.clarityelections.com/SC/122917/355190/reports/summary.zip",
             ("sl24", "New Mexico"): "https://electionresults.sos.nm.gov/resultsSW.aspx?type=LGX&map=CTY&eid=2886"}

edits = []   # (file key, excel row, column name, new value, reason)
for r in CH.itertuples():
    edits.append((r.file, int(r.xrow), "votes" if r.file == "sl24" else "candidatevotes", int(r.new), r.basis))
# decision 4 (JD: ok): Indiana Election Division certified results table for House 63 and AG
IN_BASIS = "Indiana Election Division historical results table (certified totals, updated Dec 31, 2024); the Dec 13 precinct archive is 1 vote lower per candidate (JD decision 4, Nov 30, 2026)"
for xr, v, u in [(1690, 21652, "https://indianavoters.in.gov/ENRHistorical/ExportElectionsToCSV?year=2024&electionType=General&office=State+Representative"),
                 (1691, 6710, "https://indianavoters.in.gov/ENRHistorical/ExportElectionsToCSV?year=2024&electionType=General&office=State+Representative"),
                 (1587, 1669587, "https://indianavoters.in.gov/ENRHistorical/ElectionResults?year=2024"),
                 (1586, 1168513, "https://indianavoters.in.gov/ENRHistorical/ElectionResults?year=2024")]:
    edits.append(("sl24", xr, "votes", v, IN_BASIS + "; " + u))
# decision 1: WA HD20-1 Apana "(Prefers Culture Republican Party)" counted as the party it names (hybrid-label rule, 0.12% < 1%)
edits.append(("sl24", 7558, "party_simplified", "Republican",
              'Hybrid label "(Prefers Culture Republican Party)" (certified canvass p.7) counted as the named party under the Nov 27-28 hybrid-label rule; 8,295 votes = 0.12% of the WA House vote, below 1% (JD decision 1, Nov 30, 2026)'))

diff = []
for fk, path in FN.items():
    E = [e for e in edits if e[0] == fk]
    if not E: continue
    wb = openpyxl.load_workbook(path); ws = wb.active
    hdr = {c.value: c.column for c in ws[1]}
    def cell(r, col): return ws.cell(row=r, column=hdr[col])
    touched = {}
    for _, xr, col, new, why in E:
        c = cell(xr, col); old = c.value
        if old != new:
            diff.append(dict(file=path.name, row=xr, column=col, old_value=old, new_value=new, basis=why)); c.value = new
        touched[xr] = why
    # recompute contest totals (sum of the contest's rows) where the file keeps one, and annotate the changed rows
    d = load(fk)
    if fk == "sl24":
        key = ["state", "office", "office_district"]; tcol, vcol, ncol = "total_votes", "votes", "notes"
    else:
        key = ["state", "district", "special"] if "special" in d else ["state", "district"]; tcol, vcol, ncol = "totalvotes", "candidatevotes", "notes" if "notes" in hdr else None
    cur = {r: ws.cell(row=r, column=hdr[vcol]).value for r in range(2, ws.max_row + 1)}
    d["v_new"] = d.xrow.map(cur)
    for k, g in d[d.xrow.isin(touched)].groupby(key, dropna=False):
        grp = d.merge(pd.DataFrame([k], columns=key), on=key)
        tot = int(pd.to_numeric(grp.v_new, errors="coerce").fillna(0).sum())
        for xr in grp.xrow:
            c = cell(int(xr), tcol); old = c.value
            if old is not None and old != tot:
                diff.append(dict(file=path.name, row=int(xr), column=tcol, old_value=old, new_value=tot, basis="contest total recomputed as the sum of its rows")); c.value = tot
    for xr, why in touched.items():
        st = ws.cell(row=xr, column=hdr["state"]).value
        if fk != "sl24" and "source" in hdr:
            u = src(SRCFILE[(fk, st.title() if fk != "sl24" else st)], st.title(), {"gov24": "Governor", "senate24": "US Senate", "house24": "US House"}[fk],
                    "statewide" if fk != "house24" else str(ws.cell(row=xr, column=hdr["district"]).value)) if (fk, st.title()) in SRCFILE else ""
            if u:
                c = cell(xr, "source"); old = c.value
                if old != u: diff.append(dict(file=path.name, row=xr, column="source", old_value=old, new_value=u, basis="official certified source of the corrected value")); c.value = u
        if ncol:
            c = cell(xr, ncol); old = c.value
            add = f"{TAG}: {why}"
            if fk == "sl24" and (fk, st) in FIXED_SRC: add += f" ({FIXED_SRC[(fk, st)]})"
            new = add if old in (None, "") else f"{old}; {add}"
            if old != new: diff.append(dict(file=path.name, row=xr, column=ncol, old_value=old, new_value=new, basis="note")); c.value = new
    if WRITE:
        b = path.parent / f"_backup_{DATE}"; b.mkdir(exist_ok=True)
        if not (b / path.name).exists(): shutil.copy2(path, b / path.name)
        wb.save(path)
D = pd.DataFrame(diff)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 60)
print(D[D.column.isin(["votes", "candidatevotes", "party_simplified", "total_votes", "totalvotes"])][["file", "row", "column", "old_value", "new_value"]].to_string())
print(D.groupby(["file", "column"]).size().to_string())
if WRITE: D.to_csv(AUDIT / "applied_cell_diff.csv", index=False); print("written")
