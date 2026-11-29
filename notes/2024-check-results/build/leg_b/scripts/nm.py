import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://klvg4oyd4j.execute-api.us-west-2.amazonaws.com/prod/PublicFiles/ee3072ab0d43456cb15a51f7d82c77a2/c7e73a30-8a5e-4a1b-bb76-669da1347713/2024%20General%20Summary%20Results%20Report.pdf"
b = Builder("NM", URL)
L = open(f"{TXT}/NM_legislature_district_sos.txt", encoding="utf-8").read().splitlines()
hdr = re.compile(r"^(State Senator|State Representative) DISTRICT (\d+)\s*(.*)$", re.I)
anyhdr = re.compile(r"^[A-Za-z]")
cand = re.compile(r"^\s+(\S.*?)\s+\(([A-Z]{2,4})\)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$")
cand2 = re.compile(r"^\s+(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$")
cur = None; labs = collections.Counter(); nsum = 0
L2 = []
i = 0
while i < len(L):
    # re-join names wrapped as: NAME / numbers / (PARTY)
    if i + 2 < len(L) and re.match(r"^\s+[^\d()]+$", L[i]) and re.match(r"^\s+[\d\s]+$", L[i+1]) and re.match(r"^\s+\(([A-Z]{2,4})\)\s*$", L[i+2]):
        L2.append("   " + L[i].strip() + " " + L[i+2].strip() + "   " + L[i+1].strip()); print("joined", L2[-1].strip()); i += 3; continue
    L2.append(L[i]); i += 1
for ln in L2:
    m = hdr.match(ln)
    if m:
        if m.group(3).strip(): print("HDR EXTRA", ln.strip())
        cur = ("State Senate" if "senator" in m.group(1).lower() else "State House", m.group(2)); b.contest(*cur); continue
    if anyhdr.match(ln): cur = None; continue
    if cur is None: continue
    m = cand.match(ln)
    if m:
        p = m.group(2); labs[p] += 1
        parts = [int(m.group(k)) for k in (3, 4, 5, 6)]
        if sum(parts[:3]) != parts[3]: print("COMPONENT SUM", cur, ln.strip())
        else: nsum += 1
        b.add(cur[0], cur[1], m.group(1), p, simp(p), parts[3]); continue
    m = cand2.match(ln)
    if m and ln.strip():
        print("NO PARTY ROW", cur, ln.strip())
        parts = [int(m.group(k)) for k in (2, 3, 4, 5)]
        b.add(cur[0], cur[1], m.group(1), "(no party label)", "Write-In" if "WRITE" in m.group(1).upper() else "Independent/Nonpartisan", parts[3]); continue
    if ln.strip() and not re.search(r"of 18|Canvass of Returns|STATEWIDE|State Summary|Held on", ln):
        print("UNPARSED", cur, ln.strip()[:120])
print(labs, "rows with ED+early+absentee = total:", nsum)
rows, bad = b.write()
