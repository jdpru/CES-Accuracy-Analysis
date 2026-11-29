import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://www.sos.mo.gov/CMSImages/ElectionResultsStatistics/2024GeneralElection.pdf"
b = Builder("MO", URL)
L = open(f"{TXT}/MO_legislature_state_sos.txt", encoding="utf-8").read().splitlines()
hdr = re.compile(r"^\s*(State Senator|State Representative) - District (\d+)\b(.*)$")
other = re.compile(r"^\s*\S.*\(\d+ of \d+ Precincts Reported\)")
cand = re.compile(r"^\s*(\S.*?)\s{2,}(\S.*?)\s{2,}([\d,]+)\s+[\d.]+%\s*$")
tot = re.compile(r"^\s*Total Votes\s+([\d,]+)")
cur = None; labs = collections.Counter()
EXTRA = {"DEMOCRATIC": "Democrat", "REPUBLICAN": "Republican", "LIBERTARIAN": "Libertarian", "GREEN": "Green",
         "CONSTITUTION": "Constitution", "WRITE-IN": "Write-In", "INDEPENDENT": "Independent/Nonpartisan"}
for ln in L:
    m = hdr.match(ln)
    if m:
        if "unexpired" in m.group(3).lower() or "special" in m.group(3).lower():
            print("SKIP", ln.strip()); cur = None; continue
        cur = ("State Senate" if m.group(1) == "State Senator" else "State House", m.group(2)); b.contest(*cur); continue
    if other.match(ln): cur = None; continue
    if cur is None: continue
    m = tot.match(ln)
    if m: b.set_total(cur[0], cur[1], int(m.group(1).replace(",", ""))); cur = None; continue
    m = cand.match(ln)
    if m:
        p = m.group(2).strip(); labs[p] += 1
        b.add(cur[0], cur[1], m.group(1), p, simp(p, EXTRA), int(m.group(3).replace(",", "")))
    elif ln.strip() and not re.search(r"Page \d|^\s*\d+\s*$", ln):
        print("UNPARSED", cur, ln.strip()[:100])
print(labs)
rows, bad = b.write()
