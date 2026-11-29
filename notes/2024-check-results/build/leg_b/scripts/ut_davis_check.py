import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from bbox import pages
F = f"{RAW}/UT/counties/UT_legislature_county_davis.pdf"
def sheet(first, last):
    ws = []
    for i, pg in enumerate(pages(F, first, last)):
        ws += [w for w in pg if re.fullmatch(r"\d[\d,]*", w["t"]) and w["y0"] > 300 or (re.fullmatch(r"\d[\d,]*", w["t"]) and i > 0)]
    # total row = last row on last page (max y on last page)
    lastpg = [w for w in pages(F, last, last)[0] if re.fullmatch(r"\d[\d,]*", w["t"])]
    ymax = max(w["y0"] for w in lastpg)
    tot = sorted([w for w in lastpg if abs(w["y0"] - ymax) < 2], key=lambda w: w["x1"])
    sums = [0] * len(tot)
    for w in ws:
        if w in tot or (w["y0"] == ymax): continue
        q = min(range(len(tot)), key=lambda k: abs(tot[k]["x1"] - w["x1"]))
        if abs(tot[q]["x1"] - w["x1"]) > 8: print("far", w); continue
        sums[q] += int(w["t"].replace(",", ""))
    return [int(w["t"].replace(",", "")) for w in tot], sums
for a, b_ in ((56, 64), (68, 76)):
    t, s = sheet(a, b_)
    print(a, b_, t); print("   sums", s, "match" if t == s else "DIFF")
