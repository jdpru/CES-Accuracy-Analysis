"""Round 3: Oklahoma 2024 numerator 1,575,000 (UF) -> 1,573,274 (OK State Election Board,
"Total Voters Who Voted on 11-5-24"). XML edited in place, as in build/lookups/scripts/vep_numerators.py."""
import re, shutil, sys, zipfile, csv
from xml.sax.saxutils import escape
TARGET = sys.argv[1]; OUT_CSV = sys.argv[2]
R = 39; OLD, NEW = 1575000, 1573274
SRC_OK = "state official count of voters who voted"
OK_SENT = ("Oklahoma 1,573,274 replaces UF's 1,575,000: Oklahoma State Election Board, Vote Oklahoma! "
           "booklet (2026 ed.), p. 14, \"Total Voters Who Voted on 11-5-24\", "
           "https://oklahoma.gov/content/dam/ok/en/elections/vote-oklahoma!/2026_vote-oklahoma-booklet.pdf. "
           "It is a count of voters, not ballots, and is the figure behind the Board's official 64.42% statewide "
           "turnout (1,573,274 / 2,442,211 registered); the same booklet gives 1,153,203 for 2022, against UF's "
           "1,153,284. ")
g15 = lambda x: "%.15g" % x
src = zipfile.ZipFile(TARGET); infos = src.infolist(); parts = {i.filename: src.read(i.filename) for i in infos}
s1 = parts["xl/worksheets/sheet1.xml"].decode(); s2 = parts["xl/worksheets/sheet2.xml"].decode()
sst = parts["xl/sharedStrings.xml"].decode()
sis = re.findall(r"<si>(.*?)</si>", sst, re.S); txt = lambda i: re.sub(r"<[^>]+>", "", sis[i])
def get_num(xml, ref):
    m = re.search(rf'<c r="{ref}"[^>]*t="n"[^>]*>(?:<f[^>]*>[^<]*</f>)?<v>([^<]*)</v></c>', xml); assert m, ref; return float(m.group(1))
def set_v(xml, ref, new):
    pat = re.compile(rf'(<c r="{ref}"[^>]*t="n"[^>]*>(?:<f[^>]*>[^<]*</f>)?<v>)([^<]*)(</v></c>)')
    assert len(pat.findall(xml)) == 1, ref; old = pat.search(xml).group(2)
    return pat.sub(lambda m: m.group(1) + new + m.group(3), xml), old
name = txt(int(re.search(rf'<c r="A{R}"[^>]*t="s"[^>]*><v>(\d+)</v></c>', s1).group(1)))
assert name == "Oklahoma", name
AE = {r: get_num(s1, f"AE{r}") for r in range(3, 54)}; AF = {r: get_num(s1, f"AF{r}") for r in range(3, 54)}
C11 = get_num(s2, "C11")
assert AE[R] == OLD and abs(get_num(s1, f"K{R}") - AE[R]/AF[R]) < 1e-14
assert abs(get_num(s2, "B11") - sum(AE.values())/sum(AF.values())) < 1e-14
assert abs(get_num(s2, "D11") - sum(AE.values())/(sum(AF.values())+C11)) < 1e-14
ch = []
s1, o = set_v(s1, f"AE{R}", str(NEW)); ch.append(("Statewide", f"AE{R}", o, str(NEW))); AE[R] = NEW
s1, o = set_v(s1, f"K{R}", g15(NEW/AF[R])); ch.append(("Statewide", f"K{R} (cached =AE{R}/AF{R})", o, g15(NEW/AF[R])))
b11 = sum(AE.values())/sum(AF.values()); d11 = sum(AE.values())/(sum(AF.values())+C11)
s2, o = set_v(s2, "B11", g15(b11)); ch.append(("National", "B11 (cached)", o, g15(b11)))
s2, o = set_v(s2, "D11", g15(d11)); ch.append(("National", "D11 (cached)", o, g15(d11)))
# AG39 -> new shared string
m = re.search(rf'<c r="AG{R}"([^>]*)t="s"><v>(\d+)</v></c>', s1); assert m
oldsrc = txt(int(m.group(2))); assert oldsrc == "UF Election Lab v0.4 estimate"
newidx = len(sis)
s1 = s1.replace(m.group(0), f'<c r="AG{R}"{m.group(1)}t="s"><v>{newidx}</v></c>', 1); ch.append(("Statewide", f"AG{R}", oldsrc, SRC_OK))
# A23 note: edit its shared string in place (used once)
s4 = parts["xl/worksheets/sheet4.xml"].decode()
ni = int(re.search(r'<c r="A23"[^>]*t="s"><v>(\d+)</v></c>', s4).group(1))
assert len(re.findall(rf't="s"><v>{ni}</v>', s4 + s1 + s2)) == 1
old_note = txt(ni); assert "MO, MS, OK, PA and TX" in old_note and old_note.count("MO, MS, OK, PA and TX") == 1
new_note = old_note.replace("MO, MS, OK, PA and TX", OK_SENT + "MO, MS, PA and TX")
new_note = new_note.replace("2024 numerators (Nov 28, 2026;", "2024 numerators (Nov 28, 2026, Oklahoma added the same day after JD's round-3 decision;", 1)
sis_full = re.findall(r"<si>.*?</si>", sst, re.S)
sst = sst.replace(sis_full[ni], f'<si><t xml:space="preserve">{escape(new_note)}</t></si>', 1)
ch.append(("Sources & Notes", "A23", old_note, new_note))
mc = re.search(r'count="(\d+)" uniqueCount="(\d+)"', sst)
sst = sst.replace(mc.group(0), f'count="{mc.group(1)}" uniqueCount="{int(mc.group(2))+1}"', 1)
sst = sst.replace("</sst>", f'<si><t xml:space="preserve">{escape(SRC_OK)}</t></si></sst>')
# UF count is still referenced elsewhere, so total ref count is unchanged
parts["xl/worksheets/sheet1.xml"] = s1.encode(); parts["xl/worksheets/sheet2.xml"] = s2.encode()
parts["xl/worksheets/sheet4.xml"] = s4.encode(); parts["xl/sharedStrings.xml"] = sst.encode()
tmp = TARGET + ".tmp"
with zipfile.ZipFile(tmp, "w") as z:
    for info in infos: z.writestr(info, parts[info.filename], compress_type=info.compress_type)
shutil.move(tmp, TARGET)
print("OK rate", OLD/AF[R], "->", NEW/AF[R]); print("B11", b11, "D11", d11)
with open(OUT_CSV, "w", newline="") as f: w = csv.writer(f); w.writerow(["sheet","cell","before","after"]); w.writerows(ch)
