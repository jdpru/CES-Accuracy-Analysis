import sys, os, re, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
W = "/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163/notes/2024-check-results/agent_outputs/w1_sources"
URL = "https://sos.oregon.gov/elections/Documents/results/2024-general-abstract.pdf (OR SoS Nov 5 2024 General Election Abstract of Votes, EPD/25/132); nominations: ORESTAR candidate filings"
b = Builder("OR", URL)
L = open(f"{TXT}/OR_abstract.txt", encoding="utf-8").read().splitlines()
# Misc. per district from the abstract
misc = {}; tots = {}; office = None; dist = None; block = []
def close():
    global block
    if office and dist and block:
        # Total line if present, else the single county row
        tl = [l for l in block if l.strip().startswith("Total")]
        rowl = tl[0] if tl else [l for l in block if re.search(r"\d", l) and not re.search(r"District", l)][-1]
        nums = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", rowl)]
        if not tl: print("no Total line (single county)", office, dist, rowl.strip())
        misc[(office, dist)] = nums[-1]; tots[(office, dist)] = nums[:-1]
    block = []
for ln in L:
    s = ln.strip()
    if s in ("State Senator", "State Representative"):
        close(); office = "State Senate" if s == "State Senator" else "State House"; dist = None; continue
    m = re.match(r"^(\d+)(?:st|nd|rd|th) District$", s)
    if m and office:
        close(); dist = m.group(1); continue
    if s.startswith("** Elected") or s.startswith("Key |") or ("Abstract of Votes" in s):
        close(); dist = None if s.startswith("** Elected") else dist; continue
    if re.match(r"^[A-Z][a-z].*", s) and office and not dist and s not in ("State Senator", "State Representative"):
        pass
    if office and dist: block.append(ln)
    if s and office and re.match(r"^(United States|Governor|Secretary|Attorney|Judge|Measure|Treasurer|Commissioner|Circuit)", s):
        close(); office = None
close()
cands = list(csv.DictReader(open(f"{W}/or_all_candidates.csv")))
PFULL = {"Democrat": "Democratic Party", "Republican": "Republican Party", "Independent": "Independent Party",
         "Working Families": "Working Families Party", "Libertarian": "Libertarian Party", "Constitution": "Constitution Party",
         "Pacific Green": "Pacific Green Party", "Progressive": "Progressive Party", "Nonaffiliated": "Nonaffiliated"}
LET = {"D": "Democrat", "R": "Republican", "L": "Libertarian", "I": "Independent Party Of Oregon", "PG": "Pacific Green", "": "Independent/Nonpartisan", "NAV": "Independent/Nonpartisan"}
dr = []
for c in cands:
    office = "State Senate" if c["chamber"] == "state_senate" else "State House"; dist = c["district"]
    noms = [x.strip() for x in c["nominating_parties"].split(",")]
    po = ", ".join(sorted(PFULL[x] for x in noms))
    ps = LET[c["abstract_party_letter"]]
    note = None
    if c["dem_and_rep"] == "True":
        note = f"D+R cross-nominee (ORESTAR); abstract prints ({c['abstract_party_letter']}); party_simplified = that letter's party"
        dr.append(("Oregon", 2024, office, office_district("OR", office, dist), c["candidate"], " | ".join(noms), float(c["abstract_votes"])))
    elif len(noms) > 1:
        note = f"multiple nominations (ORESTAR); abstract prints ({c['abstract_party_letter']})"
    b.add(office, dist, c["candidate"], po, ps, int(c["abstract_votes"]), note=note)
for (office, dist), v in misc.items():
    if (office, dist) not in b.contests: print("misc for unknown contest", office, dist); continue
    b.add(office, dist, "Miscellaneous", "Misc. (write-in)", "Write-In", v)
    b.set_total(office, dist, sum(tots[(office, dist)]) + v)
missing = [k for k in b.contests if k not in misc]
print("contests without Misc parsed:", missing)
rows, bad = b.write()
for o in ("State House", "State Senate"):
    print(o, "total incl misc", sum(r["votes"] for r in rows if r["office"] == o))
with open(f"{OUT}/or_dr_rows.csv", "w", newline="") as f:
    w = csv.writer(f); [w.writerow(x) for x in dr]
