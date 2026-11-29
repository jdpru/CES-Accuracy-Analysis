"""Utah 2024 State House / State Senate rows.

Multi-county contests: statewide canvass (Lt. Gov., certified Nov 25 2024), pp.12-17, read visually
(the pages are vector outlines with no text layer); every candidate total was checked against the sum
of its printed county cells and against the printed 'Total Votes Cast in Contest'.
Single-county contests: county canvass reports (statewide p.27 lists winners only and says county
results are certified at the county level).
SD12 is excluded: a same-day special for the unexpired term of Karen Mayne (resigned Jan 2023;
Kwan appointed Jan 17 2023; term ends Jan 1 2027); no regular SD12 seat was up in 2024 (A-10, N-08).
"""
import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

STATE_URL = "https://vote.utah.gov/wp-content/uploads/2025/02/2024-General-Election-Statewide-Canvass-2.pdf"
URL = {
    "SaltLake": "https://vote.utah.gov/wp-content/uploads/2024/11/G24_Canvass_Salt-Lake.pdf",
    "Cache": "https://vote.utah.gov/wp-content/uploads/2024/11/G24_Canvass_Cache.pdf",
    "Davis": "https://vote.utah.gov/wp-content/uploads/2024/11/G24_Canvass_Davis.pdf",
    "Iron": "https://vote.utah.gov/wp-content/uploads/2024/11/G24_Canvass_Iron.pdf",
    "Utah": "https://vote.utahcounty.gov/api/media/file/vote-results-2024-general-election-official-results.pdf",
    "Washington": "https://outpost.washco.utah.gov/apps/clerk/elections/2024/11/washco-election-20241105-results-summary.pdf",
    "Weber": "https://vote.utah.gov/wp-content/uploads/2024/11/G24_Canvass_Weber.pdf",
    "Tooele": "https://electionarchive.tooeleco.gov/contests/get_source_documentation/647/1",
}
b = Builder("UT", STATE_URL)
PM = {"REP": "Republican", "DEM": "Democrat", "LIB": "Libertarian", "CON": "Constitution", "UUP": "United Utah",
      "IAP": "Independent American", "FWD": "Forward", "UNA": "Independent/Nonpartisan", "GRN": "Green"}

def add(office, dist, name, party, votes, src, note=None):
    if (office, dist) == ("State House", "3") and name.upper() == "PATRICK BELMONT":
        party = "UNA"; note = "D-07: Unaffiliated per Lt. Gov. filings; coded not D/R (printed with no party in the Cache canvass)"
    if party is None:
        raise ValueError((office, dist, name))
    ps = "Write-In" if party == "Write-In" else PM[party]
    b.contest(office, dist, source_url=src)
    b.add(office, dist, name, party, ps, votes, note=note)

# ---------------- multi-county contests: statewide canvass (visual read) ----------------
MULTI = {  # (office, dist): [(name, party, votes)], printed contest total
 ("State Senate", "2"): ([("CHRIS WILSON", "REP", 32995), ("NANCY HUNTLY", "DEM", 14262)], 47257),
 ("State Senate", "3"): ([("STACY BERNAL", "DEM", 20824), ("JOHN D. JOHNSON", "REP", 28213)], 49037),
 ("State Senate", "4"): ([("CALVIN RAY MUSSELMAN", "REP", 38687)], 38687),
 ("State Senate", "8"): ([("TODD WEILER", "REP", 24142), ("AARON WILEY", "DEM", 16555), ("LAREN C LIVINGSTON", "CON", 1736), ("ALISA COX VAN LANGEVELD", "UNA", 8807)], 51240),
 ("State Senate", "22"): ([("HEIDI BALDERREE", "REP", 43951)], 43951),
 ("State Senate", "24"): ([("KEVEN J STRATTON", "REP", 23807), ("LORI ANDERSEN SPRUANCE", "UNA", 12186)], 35993),
 ("State Senate", "26"): ([("ORAN STAINBROOK", "UNA", 3112), ("CORBIN DAVID FROST", "DEM", 12932), ("DAVID HINKINS", "REP", 37182)], 53226),
 ("State Senate", "27"): ([("DERRIN R OWENS", "REP", 51664)], 51664),
 ("State House", "1"): ([("CLAUDIA BIGLER", "DEM", 3707), ("THOMAS PETERSON", "REP", 17308)], 21015),
 ("State House", "4"): ([("KERA YATES BIRKELAND", "REP", 14799), ("KRIS CAMPBELL", "DEM", 10055)], 24854),
 ("State House", "6"): ([("MATTHEW H. GWYNN", "REP", 16376), ("AMBER HARDY", "DEM", 4111)], 20487),
 ("State House", "8"): ([("JASON B KYLE", "REP", 13292)], 13292),
 ("State House", "11"): ([("KATY HALL", "REP", 11945)], 11945),
 ("State House", "12"): ([("MIKE SCHULTZ", "REP", 14126), ("SHARON HILTON", "DEM", 5260)], 19386),
 ("State House", "23"): ([("M. SCOTT ROMNEY", "REP", 6566), ("CABOT WM. NELSON", "UUP", 481), ("HOANG NGUYEN", "DEM", 17821)], 24868),
 ("State House", "29"): ([("BRIDGER BOLLINDER", "REP", 15955), ("RON DRAPER", "DEM", 5201)], 21156),
 ("State House", "59"): ([("JULIE A. MONAHAN", "DEM", 9798), ("MIKE KOHLER", "REP", 14241)], 24039),
 ("State House", "66"): ([("TROY SHELLEY", "REP", 17111)], 17111),
 ("State House", "67"): ([("JOE CHRISTMAN", "DEM", 4611), ("CHRISTINE FACER WATKINS", "REP", 14175)], 18786),
 ("State House", "68"): ([("SCOTT H CHEW", "REP", 17491)], 17491),
 ("State House", "69"): ([("LOGAN JAMES MONSON", "REP", 13246), ("DAVINA SMITH", "DEM", 7963)], 21209),
 ("State House", "70"): ([("CARL R. ALBRECHT", "REP", 19523), ("ZENO B. PARRY", "UUP", 1399)], 20922),
}
for (office, dist), (cands, tot) in MULTI.items():
    for n, p, v in cands:
        add(office, dist, n, p, v, STATE_URL + " (multi-county table, pp.12-17)")
    b.set_total(office, dist, tot)

# ---------------- single-county contests ----------------
CVAL = r"(?:REP|DEM|LIB|CON|UUP|IAP|FWD|UNA|GRN)"
def summary_report(path, county, hdr_re, wanted, first_only=True):
    """Parse ES&S 'Summary Results' style text. wanted: set of (office, dist) to take."""
    L = open(path, encoding="utf-8").read().splitlines()
    cur = None; done = set(); got = collections.defaultdict(list); tots = {}
    for ln in L:
        m = re.match(hdr_re, ln.strip())
        if (m or (ln.strip() and not re.search(r"\d", ln) and not ln.strip().startswith(("Write-In", "Vote For", "TOTAL", "Overvotes", "Undervotes")))) and cur is not None and got[cur]:
            done.add(cur); cur = None
        if m:
            key = ("State Senate" if m.group(1).lower().endswith(("senate", "senator")) else "State House", m.group(2))
            if "multi-county" in ln.lower(): cur = None; continue
            cur = key if (key in wanted and key not in done) else None
            continue
        if cur is None: continue
        s = ln.strip()
        if not s: continue
        m = re.match(r"^Total Votes Cast\s+([\d,]+)", s)
        if m:
            tots[cur] = int(m.group(1).replace(",", "")); done.add(cur); cur = None; continue
        if re.match(r"^(Overvotes|Undervotes|Contest Totals|Vote For|TOTAL|Election Summary|Summary Results|Official Summary)", s): continue
        m = re.match(rf"^(Write-In:\s*)?(?:({CVAL})\s+)?(\S.*?)\s{{2,}}([\d,]+)(?:\s+[\d.]+%)?$", s)
        if m:
            wi, p, n, v = m.groups()
            if wi or n.upper().startswith("WRITE-IN"):
                if re.search(r"invalid|uncertified", n, re.I): continue
                p = "Write-In"
            got[cur].append((n, p, int(v.replace(",", ""))))
        elif not re.match(r"^(Precinct|Registered|Ballots|Voter Turnout|[A-Z][a-z]+ County|November|General|2024)", s):
            print("UNPARSED", county, cur, s)
    for k in wanted:
        if k not in done: print("MISSING", county, k)
    return got, tots

single = {
 "Cache": (f"{TXT}/UT_legislature_county_cache.txt", r"^State (House|Senate) District (\d+)\b.*$", [("State House", d) for d in ("2", "3", "5")]),
 "Weber": (f"{TXT}/UT_legislature_county_weber.txt", r"^UTAH (HOUSE|SENATE) DISTRICT (\d+)\b.*$", [("State House", d) for d in ("7", "9", "10")]),
 "Utah": (f"{TXT}/UT_legislature_county_utah.txt", r"^State (House|Senate) (\d+)\b.*$", [("State House", str(d)) for d in list(range(50, 59)) + list(range(60, 66))] + [("State Senate", "25")]),
 "Washington": (f"{TXT}/UT_legislature_county_washington.txt", r"^State (House|Senate) District (\d+)\b.*$", [("State House", str(d)) for d in (72, 73, 74, 75)] + [("State Senate", "29")]),
 "Tooele": (f"{TXT}/UT_state_house_county_tooele.txt", r"^State (House|Senate) District (\d+)\b.*$", [("State House", "28")]),
}
for county, (path, hre, wanted) in single.items():
    got, tots = summary_report(path, county, hre, set(wanted))
    for k in wanted:
        for n, p, v in got[k]:
            if p is None and not (k == ("State House", "3") and n == "PATRICK BELMONT"):
                print("NO PARTY", county, k, n)
            add(k[0], k[1], n, p, v, URL[county])
        if k in tots: b.set_total(k[0], k[1], tots[k])
        else: print("no printed total", county, k)

# Salt Lake: '(PARTY)' column, wrapped names
L = open(f"{TXT}/UT_legislature_SaltLake_county.txt", encoding="utf-8").read().splitlines()
SL_WANT = {("State Senate", d) for d in ("10", "15", "16", "17")} | {("State House", str(d)) for d in [21, 22, 24, 25, 26, 27] + list(range(30, 50))}
cur = None; pending = None; seen = set()
for i, ln in enumerate(L):
    m = re.match(r"^STATE (HOUSE|SENATE) DISTRICT (\d+) \(Vote for 1\)", ln)
    if m:
        k = ("State House" if m.group(1) == "HOUSE" else "State Senate", m.group(2))
        cur = k if k in SL_WANT and k not in seen else None
        if m.group(2) == "12" and m.group(1) == "SENATE": print("EXCLUDED SD12 special (SL canvass):", L[i+5].strip(), "|", L[i+6].strip())
        continue
    if cur is None: continue
    s = ln.strip()
    m = re.match(r"^Total Votes\s+([\d,]+)$", s)
    if m: b.set_total(cur[0], cur[1], int(m.group(1).replace(",", ""))); seen.add(cur); cur = None; continue
    m = re.match(rf"^(.*?)\s*\(({CVAL})\)\s+([\d,]+)\s+[\d.]+%$", s)
    if m:
        n = m.group(1).strip()
        if not n:  # wrapped: name on previous line, maybe continued on next
            n = L[i-1].strip()
            nxt = L[i+1].strip()
            if nxt and not re.search(r"\d", nxt): n = n + nxt if n.endswith("-") else n + " " + nxt
        add(cur[0], cur[1], n, m.group(2), int(m.group(3).replace(",", "")), URL["SaltLake"])
        continue
    if re.search(r"WRITE", s, re.I): print("SL write-in line?", cur, s)
for k in SL_WANT - seen: print("SL MISSING", k)

# Davis: precinct sheets; county TOTAL row read from the last page of each sheet; columns identified
# visually from the sheet headers (p.56: Auditor x3, Treasurer x3, SD4, SD8 x4, HD11, HD12 x2, HD13 x2, HD14;
# p.68: HD15 x2, HD16 x2, HD17 x2, HD18 x2, HD19 x3, HD20 x2, SBOE3 x2, Commissioner x2, Assessor, Recorder).
# The SD4, SD8, HD11 and HD12 Davis cells equal the statewide canvass Davis cells, confirming the mapping.
DAVIS = {
 "13": [("LORRI ROGERS", "DEM", 4854), ("KAREN M. PETERSON", "REP", 12391)],
 "14": [("KARIANNE LISONBEE", "REP", 12947)],
 "15": [("JOSH SMITH", "UFP", 4783), ("ARIEL DEFAY", "REP", 14904)],
 "16": [("TREVOR LEE", "REP", 11510), ("ZEAID HASAN", "DEM", 6123)],
 "17": [("STEWART E. BARLOW", "REP", 14694), ("ADAM FELLER", "LIB", 3926)],
 "18": [("PAUL A. CUTLER", "REP", 14816), ("STEVE HARTWICK", "DEM", 5607)],
 "19": [("RAYMOND P. WARD", "REP", 13620), ("NICK K WADSWORTH", "DEM", 5232), ("CAMERON A DRANSFIELD", "CON", 1560)],
 "20": [("MELISSA GARFF BALLARD", "REP", 11381), ("LEW E JEPPSON", "DEM", 5848)],
}
PM["UFP"] = "Forward"  # Utah Forward Party (Forward Party affiliate)
for d, cands in DAVIS.items():
    for n, p, v in cands:
        add("State House", d, n, p, v, URL["Davis"] + " (precinct sheets pp.56-64, 68-76; county TOTAL row)")

# Iron: precinct report; sum HD71 (and HD70 as a check against the statewide Iron cell)
L = open(f"{TXT}/UT_legislature_county_iron.txt", encoding="utf-8").read().splitlines()
acc = {"70": collections.Counter(), "71": collections.Counter()}; cur = None; nprec = collections.Counter()
for ln in L:
    s = ln.strip()
    m = re.match(r"^State House District (\d+)$", s)
    if m: cur = m.group(1) if m.group(1) in acc else None; nprec[cur] += 1; continue
    if cur is None: continue
    if s.startswith("Overvotes") or s.startswith("Contest Totals") or s.startswith("Undervotes"):
        if s.startswith("Contest Totals"): cur = None
        continue
    m = re.match(rf"^({CVAL})\s+(\S.*?)\s{{2,}}([\d,]+)$", s)
    if m: acc[cur][(m.group(2), m.group(1))] += int(m.group(3).replace(",", ""))
    elif s and not s.startswith(("Vote For", "TOTAL")): print("IRON?", cur, s)
print("Iron precinct blocks:", dict(nprec), "HD70 Iron sum:", dict(acc["70"]), "(statewide Iron cell: ALBRECHT 6,041 / PARRY 606)")
for (n, p), v in acc["71"].items():
    add("State House", "71", n, p, v, URL["Iron"] + " (sum of precinct results)")

rows, bad = b.write()
# coverage
have = {(r["office"], int(r["district"])) for r in rows}
print("House districts:", len({d for o, d in have if o == "State House"}), "missing", sorted(set(range(1, 76)) - {d for o, d in have if o == "State House"}))
print("Senate districts:", sorted(d for o, d in have if o == "State Senate"))
for o in ("State House", "State Senate"):
    t = collections.Counter()
    for r in rows:
        if r["office"] == o: t[r["party_simplified"] if r["party_simplified"] in ("Democrat", "Republican") else "Other"] += r["votes"]
    T = sum(t.values()); print(o, {k: f"{100*v/T:.2f}%" for k, v in t.items()}, int(T))
