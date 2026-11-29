import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from coltable import line_stream, read_table, text
SRC = {"State Senate": ("WY/WY_statesenate_district_sos.pdf", "https://sos.wyo.gov/Elections/Docs/2024/Results/General/2024_General_Statewide_Senate_Candidates_Summary.pdf", "Senate"),
       "State House": ("WY/WY_statehouse_district_sos.pdf", "https://sos.wyo.gov/Elections/Docs/2024/Results/General/2024_General_Statewide_House_Candidates_Summary.pdf", "House")}
b = Builder("WY", None)
PM = {"R": "Republican", "D": "Democrat", "L": "Libertarian", "C": "Constitution", "I": "Independent/Nonpartisan", "N": "Independent/Nonpartisan"}
nbad = 0; labs = collections.Counter()
for office, (f, url, word) in SRC.items():
    lines = line_stream(f"{RAW}/{f}", ygrid=3.0)
    for l in lines:
        for w in l[2]:
            if w["t"] == "-": w["t"] = "0"
    i = 0
    while i < len(lines):
        m = re.match(rf"^{word} District (\d+)$", text(lines[i]))
        if not m: i += 1; continue
        dist = m.group(1)
        names, tv, sums, i = read_table(lines, i)
        if tv != sums: print("COUNTY SUM DIFF", office, dist, names, tv, sums); nbad += 1
        assert names[-2:] == ["Overvotes", "Undervotes"], names
        b.contest(office, dist, source_url=url)
        for nm, v in zip(names[:-2], tv[:-2]):
            if nm == "Write-Ins":
                b.add(office, dist, "Write-Ins", "Write-In", "Write-In", v); continue
            mm = re.match(r"^(.*?) \( ?([A-Z]+) ?\)$", nm)
            if not mm: print("NAME?", office, dist, nm); continue
            labs[mm.group(2)] += 1
            b.add(office, dist, mm.group(1), mm.group(2), PM[mm.group(2)], v)
print("county sum mismatches:", nbad, labs)
rows, bad = b.write()
