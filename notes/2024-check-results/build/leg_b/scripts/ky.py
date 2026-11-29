import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from bbox import pages
from ordinals import ordinal_to_int
URL = "https://elect.ky.gov/results/2020-2029/Documents/2024%20General%20Election%20Certification%20as%20Amended%20on%20December%209th%202024.pdf"
b = Builder("KY", URL)
PG = pages(f"{RAW}/KY/KY_legislature_county_sos.pdf")
lines = []
for pi, ws in enumerate(PG):
    rows = collections.defaultdict(list)
    for w in ws: rows[round(w["y0"] / 2.0)].append(w)
    for k in sorted(rows): lines.append((pi, k * 2.0, sorted(rows[k], key=lambda w: w["x0"])))
num = re.compile(r"^[\d,]+$")
def text(l): return " ".join(w["t"] for w in l[2])
PM = {"Republican Party": ("Republican"), "Democratic Party": "Democrat", "Libertarian Party": "Libertarian",
      "Independent": "Independent/Nonpartisan", "Write-In": "Write-In", "Kentucky Party": "Kentucky",
      "Constitution Party": "Constitution", "Green Party": "Green", "Socialist Workers Party": "Socialist Workers"}
# SD29 was an all-write-in contest; names read visually from page 26 (rotated headers garble the text layer)
SD29 = ["Scott MADON", "Willie CRASE", "James Tyler WARD II", "James Richard Tanner HESTERBERG", "Justin Wade NOBLE",
        "Leonard HENDRICKSON", "Valerie Ison HORN", "Craig E. BLACKBURN", "John CLEM", "Paul WILLIAMS", "Andrew Thomas SAYLOR"]
i = 0; out = []
while i < len(lines):
    t = text(lines[i])
    if t not in ("State Senator", "State Representative"): i += 1; continue
    office = "State Senate" if t == "State Senator" else "State House"
    dl = text(lines[i + 1])
    m = re.match(r"^(\d+)(?:st|nd|rd|th) (Senatorial|Representative) District(.*)$", dl)
    if not m: print("??", t, dl); i += 1; continue
    if m.group(3).strip(): print("NOTE extra", dl)
    dist = m.group(1)
    j = i + 2; hdr = []
    while not (len(lines[j][2]) >= 2 and num.match(lines[j][2][-1]["t"])):
        hdr += lines[j][2]; j += 1
    k = j
    while not text(lines[k]).startswith("Total Votes"): k += 1
    tv = [w for w in lines[k][2] if num.match(w["t"])]
    cent = [(w["x0"] + w["x1"]) / 2 for w in tv]
    cols = [[] for _ in tv]
    for w in hdr:
        cx = (w["x0"] + w["x1"]) / 2
        cols[min(range(len(tv)), key=lambda q: abs(cent[q] - cx))].append(w)
    # sum county rows for check
    sums = [0] * len(tv)
    for r in lines[j:k]:
        nums = [w for w in r[2] if num.match(w["t"])]
        for w in nums:
            q = min(range(len(tv)), key=lambda q: abs(tv[q]["x1"] - w["x1"]))
            sums[q] += int(w["t"].replace(",", ""))
    b.contest(office, dist)
    for q, cw in enumerate(cols):
        ys = sorted({round(w["y0"]) for w in cw})
        byline = [" ".join(w["t"] for w in sorted([w for w in cw if round(w["y0"]) == y], key=lambda w: w["x0"])) for y in ys]
        party = byline[0]; name = " ".join(byline[1:])
        if party not in PM: print("PARTY?", office, dist, byline)
        v = int(tv[q]["t"].replace(",", ""))
        if sums[q] != v: print("COUNTY SUM MISMATCH", office, dist, name, v, sums[q])
        if office == "State Senate" and dist == "29":
            name = SD29[q]
        ps = PM.get(party, "Other")
        out.append((office, dist, party, name, v))
        b.add(office, dist, name, party, ps, v, note=("all-write-in contest (no candidate on the ballot); every candidate coded Write-In" if (office, dist) == ("State Senate", "29") else None))
    i = k + 1
rows, bad = b.write()
for o in out: print(o)
