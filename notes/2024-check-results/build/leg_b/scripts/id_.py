import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
URL = "https://archive.sos.idaho.gov/elections/data/results/2024/2024_general_canvass.pdf"
b = Builder("ID", URL)
L = open(f"{TXT}/ID_stateleg_district_sos.txt", encoding="utf-8").read().splitlines()
hdr = re.compile(r"^\s+(State Senator|State Representative) District (\d+)( Seat ([AB]))?\s*$")
namepat = re.compile(r"(\S[^()]*?) \((DEM|REP|LIB|CON|IND|Write-In)\)")
num = re.compile(r"\d[\d,]*")
i = 0; ncheck = 0
while i < len(L):
    m = hdr.match(L[i])
    if not m: i += 1; continue
    office = "State Senate" if m.group(1) == "State Senator" else "State House"
    dist = m.group(2) + (m.group(4) or "")
    # header name lines until 'County  Precinct'
    j = i + 1; names = []
    while "County" not in L[j] or "Precinct" not in L[j]:
        for nm in namepat.finditer(L[j]):
            names.append((nm.start(), nm.group(1).strip(), nm.group(2)))
        j += 1
    names.sort()
    k = len(names)
    # walk precinct rows (across continued pages) until Race Total
    sums = [0] * (k + 2); r = j + 1
    while "Race Total" not in L[r]:
        ln = L[r]
        if re.match(r"^\s+\S.*\s\d[\d,]*\s+\d[\d,]*\s*$", ln) and not hdr.match(ln) and "continued" not in ln and "Page" not in ln:
            toks = num.findall(ln[ln.find("  ", 30):] if False else ln)
            vals = [int(t.replace(",", "")) for t in re.findall(r"(?<=\s)\d[\d,]*(?=\s|$)", ln)]
            if len(vals) >= k + 2:
                vals = vals[-(k + 2):]
                sums = [a + v for a, v in zip(sums, vals)]
        r += 1
    tv = [int(t.replace(",", "")) for t in re.findall(r"(?<=\s)\d[\d,]*(?=\s|$)", L[r])]
    if len(tv) != k + 2:
        print("RACE TOTAL TOKENS", office, dist, names, L[r].strip())
    if tv != sums:
        print("PRECINCT SUM DIFF", office, dist, tv, sums)
    else: ncheck += 1
    b.contest(office, dist)
    for (pos, nm, p), v in zip(names, tv[:k]):
        ps = "Write-In" if p == "Write-In" else simp(p)
        b.add(office, dist, nm, p, ps, v)
    i = r + 1
print("contests where precinct sums == Race Total:", ncheck)
rows, bad = b.write()
print(collections.Counter(r["party_original"] for r in rows))
