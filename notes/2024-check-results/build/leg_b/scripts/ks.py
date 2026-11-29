import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://sos.ks.gov/elections/24elec/2024-General-Election-Official-Vote-Totals.pdf"
b = Builder("KS", URL)
L = open(f"{TXT}/KS_legislature_state_sos.txt", encoding="utf-8").read().splitlines()
hdr = re.compile(r"^(Kansas Senate|Kansas House of Representatives) (\d+)\s*$")
racehdr = re.compile(r"^\S")
cand = re.compile(r"^\s+([A-Z]{1,3})-(\S.*?)\s{2,}([\d,]+)\s+([\d.]+)%\s*$")
cur = None; pct = {}; labs = collections.Counter()
for ln in L:
    m = hdr.match(ln)
    if m:
        cur = ("State Senate" if "Senate" in m.group(1) else "State House", m.group(2)); b.contest(*cur); continue
    if racehdr.match(ln) and not ln.startswith("Race"): cur = None; continue
    if cur is None: continue
    m = cand.match(ln)
    if m:
        p = m.group(1); labs[p] += 1
        b.add(cur[0], cur[1], m.group(2), p, simp(p, {"UK": "United Kansas"}), int(m.group(3).replace(",", "")))
        pct.setdefault(cur, []).append(float(m.group(4)))
    elif ln.strip() and not re.search(r"Kansas Secretary|General Election|Official Vote|Race\s+Candidate|Page \d", ln):
        print("UNPARSED", cur, ln.strip())
print(labs)
# percent check
nbad = 0
for key, c in b.contests.items():
    tot = sum(r["votes"] for r in c["rows"])
    for r, p in zip(c["rows"], pct[key]):
        if abs(100 * r["votes"] / tot - p) > 0.006: nbad += 1; print("PCT", key, r, p)
print("percent check failures:", nbad, "of", sum(len(v) for v in pct.values()))
rows, bad = b.write()
