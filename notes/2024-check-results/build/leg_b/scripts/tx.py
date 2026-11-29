import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://results.texas-election.com/static/data/Reports/49664/OfficialCanvassReport.pdf?v=1738929456565"
b = Builder("TX", URL)
lines = open(f"{TXT}/TX_legislature_state_sos.txt", encoding="utf-8").read().splitlines()
hdr = re.compile(r"^(STATE SENATOR, DISTRICT|STATE REPRESENTATIVE DISTRICT)\s+(\d+)\b")
anyhdr = re.compile(r"^[A-Z0-9].*\s18,623,931\s")
cand = re.compile(r"^(\S.*?)\s{2,}([A-Z]{2,4})\s+([\d,]+)\s+[\d.]+\s*%")
tot = re.compile(r"^\s+Total Votes\s+([\d,]+)")
cur = None
for i, ln in enumerate(lines):
    m = hdr.match(ln)
    if m:
        office = "State Senate" if "SENATOR" in m.group(1) else "State House"
        nxt = lines[i+1].strip()
        if "UNEXPIRED" in nxt or "UNEXPIRED" in ln:
            print("SKIP unexpired", ln.strip(), nxt); cur = None; continue
        cur = (office, m.group(2)); b.contest(*cur); continue
    if anyhdr.match(ln):
        cur = None; continue
    if cur is None: continue
    m = cand.match(ln)
    if m:
        name = re.sub(r"\s*\(I\)\s*$", "", m.group(1)).strip()
        p = m.group(2)
        b.add(cur[0], cur[1], name, p, simp(p), int(m.group(3).replace(",", "")))
        continue
    m = tot.match(ln)
    if m:
        b.set_total(cur[0], cur[1], int(m.group(1).replace(",", ""))); cur = None
rows, bad = b.write()
