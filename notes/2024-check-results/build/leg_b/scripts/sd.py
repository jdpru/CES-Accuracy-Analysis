import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from coltable import line_stream, read_table, text
URL = "https://sdsos.gov/elections-voting/assets/Archive/2024%20Assets/Post-Election-Audit-General/ElectionReturns2024.pdf"
b = Builder("SD", URL)
lines = line_stream(f"{RAW}/SD/SD_legislature_county_sos.pdf", page_filter=lambda t: "2024 GENERAL ELECTION" in t)
hdr = re.compile(r"^State (Senator|Senate|Representative) District (\d+[AB]?)$")
PM = {"REP": "Republican", "DEM": "Democrat", "LIB": "Libertarian", "IND": "Independent/Nonpartisan", "IN": "Independent/Nonpartisan"}
i = 0; nbad = 0; out = []
while i < len(lines):
    m = hdr.match(text(lines[i]))
    if not m: i += 1; continue
    office = "State Senate" if m.group(1).startswith("Senat") else "State House"
    dist = m.group(2).lstrip("0")
    names, tv, sums, i = read_table(lines, i)
    if tv != sums: print("COUNTY SUM DIFF", office, dist, tv, sums); nbad += 1
    b.contest(office, dist)
    for nm, v in zip(names, tv):
        mm = re.match(r"^(.*?)\s*-\s*([A-Z]{2,4})$", nm)
        if not mm:
            name = nm.rstrip(" -").strip()
            assert (dist, name) in {("6", "Garret M Campbell"), ("10", "Kameron Nelson"), ("16", "Matthew Carl Ness")}, nm
            b.add(office, dist, name, "(blank in official returns)", "Democrat", v,
                  note="party label left blank in the official SD returns booklet; Democratic nominee per Ballotpedia/SDPB candidate pages (manual)")
            out.append((office, dist, name, "blank->DEM", v)); continue
        name, party = mm.group(1), mm.group(2)
        b.add(office, dist, name, party, PM[party], v)
        out.append((office, dist, name, party, v))
print("county-sum mismatches:", nbad)
rows, bad = b.write()
for o in out: print(o)
