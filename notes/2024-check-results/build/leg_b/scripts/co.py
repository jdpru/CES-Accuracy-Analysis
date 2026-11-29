import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from bbox import pages
URL = "https://www.sos.state.co.us/pubs/elections/Results/2024/2024BiennialAbstract.pdf"
b = Builder("CO", URL)
PG = pages(f"{RAW}/CO/CO_legislature_district_sos.pdf")
# stream of lines: group words per page by y
lines = []  # (page, y, [words])
for pi, ws in enumerate(PG):
    txt = " ".join(w["t"] for w in ws[:40])
    if "General Election Results - November 5, 2024" not in " ".join(w["t"] for w in ws) : continue
    rows = collections.defaultdict(list)
    for w in ws:
        rows[round(w["y0"] / 2.0)].append(w)
    for k in sorted(rows):
        lines.append((pi, k * 2.0, sorted(rows[k], key=lambda w: w["x0"])))
num = re.compile(r"^[\d,]+$")
PMAP = {"DEM": "Democrat", "REP": "Republican", "LIB": "Libertarian", "GRN": "Green", "UAF": "Independent/Nonpartisan",
        "UNI": "Unity", "AVP": "Approval Voting", "CEN": "Colorado Center", "ACN": "American Constitution",
        "FWD": "Forward", "ASP": "American Solidarity", "IND": "Independent/Nonpartisan", "NPA": "Independent/Nonpartisan",
        "SLB": "Party For Socialism And Liberation"}
HDRW = {"County", "Registered", "Voters", "Ballots", "Cast", "Total", "Turnout", "%"}

def is_data(ws):
    nums = [w for w in ws if num.match(w["t"]) or w["t"].endswith("%")]
    return len(nums) >= 1 and not num.match(ws[0]["t"]) and ws[0]["t"] not in HDRW and not ws[0]["t"].startswith("(") and len(nums) >= len(ws) - 3 and ws[0]["t"] != "Total" or (ws[0]["t"] == "Total" and len(ws) > 1 and num.match(ws[1]["t"]))

def parse_table(i, skip_first):
    """i = index of header line. Returns (cands, total_or_None, next_i)."""
    j = i + 1; hdr = []
    while not is_data(lines[j][2]):
        hdr += lines[j][2]; j += 1
    k = j
    while lines[k][2][0]["t"] != "Total": k += 1
    vals = lines[k][2][1:]
    vals = vals[skip_first:]
    tot = None
    if vals and vals[-1]["t"].endswith("%"):
        tot = int(vals[-2]["t"].replace(",", "")); cvals = vals[:-2]
    else:
        cvals = vals
    words = []
    for w in hdr:
        tt = w["t"]
        if tt.startswith("Cast") and len(tt) > 4:
            frac = 4 / len(tt); xs = w["x0"] + (w["x1"] - w["x0"]) * frac
            words.append(dict(w, t="Cast", x1=xs)); words.append(dict(w, t=tt[4:], x0=xs)); continue
        words.append(w)
    words = [w for w in words if w["t"] not in HDRW]
    cands = []
    if cvals:
        left = lines[k][2][skip_first]["x1"] if skip_first else 0
        bands = []; prev_r = left
        for w in cvals:
            bands.append((prev_r, w["x1"] + 4)); prev_r = w["x1"] + 4
        cent = [((w["x0"] + w["x1"]) / 2) for w in cvals]
        cols = [[] for _ in cvals]
        for w in words:
            cx = (w["x0"] + w["x1"]) / 2
            best = None
            for idx, (a_, bb) in enumerate(bands):
                if a_ - 2 <= cx <= bb: best = idx
            if best is None: best = min(range(len(cvals)), key=lambda q: abs(cent[q] - cx))
            cols[best].append(w)
        for idx, cw in enumerate(cols):
            cw.sort(key=lambda w: (round(w["y0"]), w["x0"]))
            s_ = " ".join(w["t"] for w in cw)
            pm = re.search(r"\((DEM|REP|LIB|GRN|UAF|UNI|AVP|CEN|ACN|FWD|ASP|IND|NPA|SLB|URP)\)", s_)
            party = pm.group(1) if pm else None
            wi = "(Write-In)" in s_
            name = re.sub(r"\s*\((?:[A-Z]+|Write-In)\)\s*", " ", s_).strip()
            name = re.sub(r"\s+", " ", name)
            cands.append((name, party, wi, int(cvals[idx]["t"].replace(",", ""))))
    elif words:
        print("WARN header words with no columns", [w["t"] for w in words])
    return cands, tot, k + 1

i = 0; found = []
while i < len(lines):
    pi, y, ws = lines[i]
    t = " ".join(w["t"] for w in ws)
    m = re.match(r"^(State Senator|State Representative) - District (\d+)\s*$", t)
    if not m: i += 1; continue
    office = "State Senate" if m.group(1) == "State Senator" else "State House"; dist = m.group(2)
    cands, tot, i = parse_table(i, 2)
    while tot is None:
        # find continuation header
        while not re.match(r"^(State Senator|State Representative) - District %s \(continued\)" % dist, " ".join(w["t"] for w in lines[i][2])): i += 1
        c2, tot, i = parse_table(i, 0)
        cands += c2
    b.contest(office, dist)
    for name, party, wi, v in cands:
        if party is None:
            print("NO PARTY", office, dist, name); party = "(none)"; ps = "Write-In" if wi else "Independent/Nonpartisan"
        else:
            ps = PMAP[party]
        b.add(office, dist, name, party + (" (Write-In)" if wi else ""), ps, v)
    b.set_total(office, dist, tot)
    found.append((office, dist, cands))
rows, bad = b.write()
for f in found: print(f[0][6:9], f[1], " | ".join(f"{n} ({p}{',WI' if w else ''}) {v}" for n, p, w, v in f[2]))
