import sys, os, re, subprocess, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
txt = subprocess.run(["pdftotext", "-layout", f"{DL}/IA/IA_canvsummary_2024_wayback20241211.pdf", "-"], capture_output=True, text=True).stdout.splitlines()
can = {}; cur = None; seen_TOTAL = False
for ln in txt:
    m = re.match(r"^\s+State (Senator|Representative) District (\d+)\s*$", ln)
    if m: cur = ("State Senate" if m.group(1) == "Senator" else "State House", m.group(2)); seen_TOTAL = False; continue
    if cur is None: continue
    if ln.startswith("TOTAL"): seen_TOTAL = True; continue
    if seen_TOTAL and re.match(r"^\s+Total\s", ln):
        nums = [int(x.replace(",", "")) for x in ln.split()[1:]]
        can[cur] = nums; cur = None
rows = list(csv.DictReader(open(f"{PARTS}/IA.csv")))
mine = {}
for r in rows:
    k = (r["office"], str(int(float(r["district"]))))
    mine.setdefault(k, []).append(int(float(r["votes"])))
nok = 0
for k, v in mine.items():
    c = can.get(k)
    if c is None: print("not in canvass", k); continue
    cand_wi = c[:-3]  # drop under, over, total
    if sorted(cand_wi) == sorted(v) and sum(cand_wi) == c[-1] - c[-3] - c[-2]: nok += 1
    else: print("DIFF", k, "mine", v, "canvass", c)
print("canvass contests", len(can), "matching", nok)
