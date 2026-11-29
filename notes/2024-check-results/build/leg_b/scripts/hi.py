import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from bbox import pages
URL = "https://files.hawaii.gov/elections/files/results/2024/General/histatewide.pdf"
b = Builder("HI", URL)
P = pages(f"{RAW}/HI/HI_legislature_district_sos.pdf")
lines = []
for ws in P:
    for lo, hi_ in ((0, 210), (210, 400), (400, 9999)):
        rows = collections.defaultdict(list)
        for w in ws:
            if lo <= w["x0"] < hi_: rows[round(w["y0"])].append(w)
        for y in sorted(rows):
            lines.append(" ".join(w["t"] for w in sorted(rows[y], key=lambda w: w["x0"])))
hdr = re.compile(r"^State (Senator|Representative), Dist (\d+)\s*$")
cand = re.compile(r"^\((\w+)\) (.+?) ([\d,]+) ([\d.]+)%$")
bo = re.compile(r"^(Blank|Over) Votes: ([\d,]+) ([\d.]+)%$")
PM = {"D": "Democrat", "R": "Republican", "G": "Green", "L": "Libertarian", "N": "Independent/Nonpartisan",
      "W": "We The People", "S": "Solidarity", "I": "Independent/Nonpartisan", "NL": "No Labels", "SL": "Party For Socialism And Liberation"}
cur = None; extra = {}; pct = {}; labs = collections.Counter()
for ln in lines:
    m = hdr.match(ln)
    if m:
        cur = ("State Senate" if m.group(1) == "Senator" else "State House", m.group(2)); b.contest(*cur); extra[cur] = 0; continue
    if cur is None: continue
    m = cand.match(ln)
    if m:
        p = m.group(1); labs[p] += 1
        nm = m.group(2); nm = (nm.split(", ", 1)[1] + " " + nm.split(", ", 1)[0]) if ", " in nm else nm
        b.add(cur[0], cur[1], nm, f"({p})", PM[p], int(m.group(3).replace(",", "")))
        pct.setdefault(cur, []).append(float(m.group(4))); continue
    m = bo.match(ln)
    if m:
        extra[cur] += int(m.group(2).replace(",", ""))
        if m.group(1) == "Over": cur = None
        continue
    if ln.startswith(("U.S.", "President", "For ", "Mayor", "Council", "OHA", "Prosecuting", "Constitutional", "Board")): cur = None
print(labs)
nbad = 0
for k, c in b.contests.items():
    den = sum(r["votes"] for r in c["rows"]) + extra[k]
    for r, p in zip(c["rows"], pct[k]):
        if abs(100 * r["votes"] / den - p) > 0.051: nbad += 1; print("PCT", k, r["candidate"], p)
print("percent checks failing:", nbad)
# Canceled contests (A-08): NA rows; no HD1 row (vacancy, Nakashima died)
BP = "https://ballotpedia.org/Hawaii_State_Senate_elections,_2024"
BPH = "https://ballotpedia.org/Hawaii_House_of_Representatives_elections,_2024"
canc = [("State Senate", "1", "Lorraine Inouye", "D"), ("State Senate", "4", "Tim Richards", "D"), ("State Senate", "19", "Henry Aquino", "D"),
        ("State Senate", "24", "Jarrett Keohokalole", "D"),
        ("State House", "2", "Sue Lee Loy", "D"), ("State House", "9", "Justin Woodson", "D"), ("State House", "10", "Tyson Miyake", "D"),
        ("State House", "18", "Gene Ward", "R"), ("State House", "19", "Mark Hashem", "D"), ("State House", "23", "Ikaika Olds", "D"),
        ("State House", "25", "Kim Coco Iwamoto", "D"), ("State House", "26", "Della Au Belatti", "D"), ("State House", "28", "Daniel Holt", "D"),
        ("State House", "33", "Sam Kong", "D"), ("State House", "35", "Cory Chun", "D"), ("State House", "36", "Rachele Fernandez Lamosao", "D"),
        ("State House", "43", "Kanani Souza", "R"), ("State House", "44", "Darius Kila", "D"), ("State House", "51", "Lisa Marten", "D")]
for o, d, n, p in canc:
    if (o, d) in b.contests: raise SystemExit(f"canceled contest present in report: {o} {d}")
    b.contest(o, d, source_url=BP if o == "State Senate" else BPH,
              note="general election canceled (won outright in the Aug 10 primary); not in the official general report; NA votes per A-08; candidate/party per Ballotpedia")
    b.add(o, d, n, f"({p})", PM[p], None)
rows, bad = b.write()
