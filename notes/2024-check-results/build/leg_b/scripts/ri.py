import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://elections.ri.gov/sites/g/files/xkgbur756/files/2024-12/Gen24SummaryReport.pdf"
b = Builder("RI", URL)
L = open(f"{TXT}/RI_legislature_district_sos.txt", encoding="utf-8").read().splitlines()
hdr = re.compile(r"^(Senator|Representative) in General Assembly District (\d+)\s*(.*)$")
anyhdr = re.compile(r"^[A-Z][a-z].*")
cand = re.compile(r"^([A-Z]{2,4}|Ind) (\S.*?)\s{2,}([\d,]+)\s+[\d.]+%")
nop = re.compile(r"^(?!Write-In|Total Votes)([A-Z][a-z].*?)\s{2,}([\d,]+)\s+[\d.]+%")
wi = re.compile(r"^Write-In Totals\s+([\d,]+)")
tvc = re.compile(r"^Total Votes Cast\s+([\d,]+)")
cur = None; labs = collections.Counter()
for ln in L:
    m = hdr.match(ln)
    if m:
        if m.group(3).strip(): print("HDR EXTRA", ln)
        cur = ("State Senate" if m.group(1) == "Senator" else "State House", m.group(2)); b.contest(*cur); continue
    if cur is None: continue
    if ln.startswith("Vote For") : continue
    m = cand.match(ln)
    if m:
        p = m.group(1); labs[p] += 1
        b.add(cur[0], cur[1], m.group(2), p, simp(p, {"IND": "Independent/Nonpartisan"}), int(m.group(3).replace(",", ""))); continue
    m = wi.match(ln)
    if m: b.add(cur[0], cur[1], "Write-In Totals", "Write-In", "Write-In", int(m.group(1).replace(",", ""))); continue
    m = tvc.match(ln)
    if m: b.set_total(cur[0], cur[1], int(m.group(1).replace(",", ""))); cur = None; continue
    m = nop.match(ln)
    if m and "Election" not in ln: print("NO-PARTY CAND?", cur, ln.strip()); continue
    if anyhdr.match(ln) and not ln.startswith(("Election", "Day")): print("HDR?", cur, ln.strip()[:80]); cur = None
print(labs)
rows, bad = b.write()
