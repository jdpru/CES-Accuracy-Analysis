"""D-10: 2024 AL/TN numerators in VEP_including_ineligible_felons.xlsx.

Edits the sheet XML in place (the file was written by LibreOffice; an
openpyxl round trip would drop every cached formula value, and readxl reads
cached values). Changes:
  Statewide AE3 (AL 2024 Total Turnout) 2270000 -> 2272911
  Statewide AE45 (TN 2024 Total Turnout) 3080000 -> 3090161
  cached values of the formulas that depend on them: Statewide K3, K45
  (=AE/AF) and National B11, D11 (SUM(AE3:AE53)/SUM(AF3:AF53)[+C11])
  new column AG "numerator_source" (2024) on Statewide, rows 2-53
  a note in 'Sources & Notes'!A23
Cached values are recomputed in Python (IEEE double; integer sums are exact)
and written with 15 significant digits, as LibreOffice wrote them.
"""
import re
import shutil
import sys
import zipfile
from xml.sax.saxutils import escape

REPO = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
TARGET = f"{REPO}/data/Benchmarks/VEP_including_ineligible_felons.xlsx"
BACKUP = f"{REPO}/data/Benchmarks/_backup_2026-11-28/VEP_including_ineligible_felons.xlsx"

NEW = {3: ("Alabama", 2270000, 2272911), 45: ("Tennessee", 3080000, 3090161)}
SRC_OFFICIAL = "state official total ballots cast"
SRC_UF = "UF Election Lab v0.4 estimate"
NOTE = (
    "2024 numerators (Nov 28, 2026; JD decision D-10, Nov 27, 2026): the state's official total "
    "ballots cast where it publishes one, otherwise the UF v0.4 estimate. Alabama 2,272,911 replaces "
    "UF's 2,270,000: Alabama Secretary of State, \"General Election - November 5, 2024 Official Total "
    "Ballots Cast\", https://sos.alabama.gov/sites/default/files/election-data/2025-01/"
    "2024GeneralElectionTotalBallotsCast.pdf. Tennessee 3,090,161 replaces UF's 3,080,000: Tennessee "
    "Secretary of State, \"Statistical Analysis of Voter Turnout for the November 5, 2024 Election as "
    "Submitted by the Counties\" (Total Votes Cast), https://sos-prod.tnsosgovfiles.com/s3fs-public/"
    "document/2024%20November%20Turnout%20Report.pdf. MO, MS, OK, PA and TX keep UF's rounded "
    "estimates (no official total-ballots figure). Statewide column AG (numerator_source) gives the "
    "2024 source for each state; for 2006-2022 the source is shown by grey fill (see above). "
    "Denominators are unchanged."
)


def g15(x):
    return "%.15g" % x


src = zipfile.ZipFile(BACKUP)
parts = {i.filename: src.read(i.filename) for i in src.infolist()}
infos = src.infolist()

s1 = parts["xl/worksheets/sheet1.xml"].decode("utf-8")
s2 = parts["xl/worksheets/sheet2.xml"].decode("utf-8")
s4 = parts["xl/worksheets/sheet4.xml"].decode("utf-8")
sst = parts["xl/sharedStrings.xml"].decode("utf-8")


def get_num(xml, ref):
    m = re.search(rf'<c r="{ref}"[^>]*t="n"[^>]*>(?:<f[^>]*>[^<]*</f>)?<v>([^<]*)</v></c>', xml)
    assert m, ref
    return float(m.group(1))


def set_v(xml, ref, new):
    pat = re.compile(rf'(<c r="{ref}"[^>]*t="n"[^>]*>(?:<f[^>]*>[^<]*</f>)?<v>)([^<]*)(</v></c>)')
    assert len(pat.findall(xml)) == 1, ref
    old = pat.search(xml).group(2)
    return pat.sub(lambda m: m.group(1) + new + m.group(3), xml), old


# state names, numerators and denominators, rows 3-53
names = {}
for r in range(3, 54):
    m = re.search(rf'<c r="A{r}"[^>]*t="s"[^>]*><v>(\d+)</v></c>', s1)
    names[r] = int(m.group(1))
sis = re.findall(r"<si>(.*?)</si>", sst, re.S)
txt = lambda i: re.sub(r"<[^>]+>", "", sis[i])
names = {r: txt(i) for r, i in names.items()}
assert names[3] == "Alabama" and names[45] == "Tennessee" and names[53] == "Wyoming"

AE = {r: get_num(s1, f"AE{r}") for r in range(3, 54)}
AF = {r: get_num(s1, f"AF{r}") for r in range(3, 54)}
changes = []

# sanity: existing cached values agree with the formulas
for r in (3, 45):
    assert abs(get_num(s1, f"K{r}") - AE[r] / AF[r]) < 1e-14
old_b11 = sum(AE.values()) / sum(AF.values())
C11 = get_num(s2, "C11")
assert abs(get_num(s2, "B11") - old_b11) < 1e-14
old_d11 = sum(AE.values()) / (sum(AF.values()) + C11)
assert abs(get_num(s2, "D11") - old_d11) < 1e-14

for r, (name, old, new) in NEW.items():
    assert names[r] == name and AE[r] == old, (r, AE[r])
    s1, o = set_v(s1, f"AE{r}", str(new))
    changes.append(("Statewide", f"AE{r}", o, str(new)))
    AE[r] = new
    s1, o = set_v(s1, f"K{r}", g15(AE[r] / AF[r]))
    changes.append(("Statewide", f"K{r} (cached =AE{r}/AF{r})", o, g15(AE[r] / AF[r])))

b11 = sum(AE.values()) / sum(AF.values())
d11 = sum(AE.values()) / (sum(AF.values()) + C11)
s2, o = set_v(s2, "B11", g15(b11)); changes.append(("National", "B11 (cached)", o, g15(b11)))
s2, o = set_v(s2, "D11", g15(d11)); changes.append(("National", "D11 (cached)", o, g15(d11)))

# shared strings
new_strings = ["numerator_source", SRC_OFFICIAL, SRC_UF, NOTE]
base = len(sis)
idx = {s: base + i for i, s in enumerate(new_strings)}
m = re.search(r'count="(\d+)" uniqueCount="(\d+)"', sst)
count, unique = int(m.group(1)), int(m.group(2))
assert unique == len(sis)
add_refs = 1 + 51 + 1
sst = sst.replace(m.group(0), f'count="{count + add_refs}" uniqueCount="{unique + len(new_strings)}"', 1)
sst = sst.replace("</sst>", "".join(f'<si><t xml:space="preserve">{escape(s)}</t></si>' for s in new_strings) + "</sst>")


def append_cell(xml, row, cell):
    pat = re.compile(rf'(<row r="{row}"[^>]*>.*?)(</row>)', re.S)
    m = pat.search(xml)
    assert m, row
    return xml[: m.start(2)] + cell + xml[m.start(2):]


# column AG on Statewide: header (style of AF2) and one value per state
assert '<c r="AG' not in s1
s1 = append_cell(s1, 2, f'<c r="AG2" s="12" t="s"><v>{idx["numerator_source"]}</v></c>')
changes.append(("Statewide", "AG2", "", "numerator_source"))
for r in range(3, 54):
    val = SRC_OFFICIAL if r in NEW else SRC_UF
    style = re.search(rf'<c r="AF{r}" s="(\d+)"', s1).group(1)  # 24, or 32 on the last row
    s1 = append_cell(s1, r, f'<c r="AG{r}" s="{style}" t="s"><v>{idx[val]}</v></c>')
    changes.append(("Statewide", f"AG{r} ({names[r]})", "", val))
s1 = s1.replace('<dimension ref="A1:AF59"/>', '<dimension ref="A1:AG59"/>', 1)
oldcol = '<col collapsed="false" customWidth="false" hidden="false" outlineLevel="0" max="16384" min="32" style="1" width="10.83"/>'
assert oldcol in s1
s1 = s1.replace(oldcol,
                '<col collapsed="false" customWidth="false" hidden="false" outlineLevel="0" max="32" min="32" style="1" width="10.83"/>'
                '<col collapsed="false" customWidth="true" hidden="false" outlineLevel="0" max="33" min="33" style="1" width="30"/>'
                '<col collapsed="false" customWidth="false" hidden="false" outlineLevel="0" max="16384" min="34" style="1" width="10.83"/>', 1)

# note in Sources & Notes A23 (row 23 exists and is empty)
empty23 = re.search(r'<row r="23"[^>]*></row>', s4)
assert empty23
s4 = s4.replace(empty23.group(0), empty23.group(0)[:-6] + f'<c r="A23" s="51" t="s"><v>{idx[NOTE]}</v></c></row>', 1)
changes.append(("Sources & Notes", "A23", "", NOTE))

parts["xl/worksheets/sheet1.xml"] = s1.encode("utf-8")
parts["xl/worksheets/sheet2.xml"] = s2.encode("utf-8")
parts["xl/worksheets/sheet4.xml"] = s4.encode("utf-8")
parts["xl/sharedStrings.xml"] = sst.encode("utf-8")

tmp = TARGET + ".tmp"
with zipfile.ZipFile(tmp, "w") as z:
    for info in infos:
        z.writestr(info, parts[info.filename], compress_type=info.compress_type)
shutil.move(tmp, TARGET)

print(f"old national B11 {old_b11!r} new {b11!r}")
print(f"old national D11 {old_d11!r} new {d11!r}")
for r, (name, old, new) in NEW.items():
    print(f"{name}: old rate {old / AF[r]!r}  new rate {new / AF[r]!r}  diff (pts) {100 * (new - old) / AF[r]:.4f}")
import csv
with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet", "cell", "before", "after"])
    w.writerows(changes)
