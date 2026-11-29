"""Round 3 (JD, Nov 28, 2026): add the 2024 same-day unexpired-term specials in seats with no regular 2024 race.
Values are re-read from the raw official files the leg_a/leg_b builds used; every contest is checked against its printed total."""
import re, sys, datetime, copy
import pandas as pd, openpyxl
SCR = sys.argv[1]; TARGET = sys.argv[2]; OUT = sys.argv[3]
RAW = SCR + "/raw/2024_returns/legislature/"
H, S = "State House", "State Senate"
DEC = "included per JD's Nov 27, 2026 rule (include November specials in seats with no regular race that day), applied to 2024 on Nov 28, 2026"
rows = []
def add(st, off, dist, cand, po, ps, v, url, note):
    name = {"ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "IL": "Illinois", "UT": "Utah"}[st]
    od = f"{name} House of Representatives District {dist}" if off == H else f"{name} State Senate District {dist}"
    rows.append(dict(state=name, election_date=datetime.datetime(2024, 11, 5), office_district=od, office=off, district=dist,
                     candidate=cand, party_original=po, party_simplified=ps, votes=int(v), total_votes=None,
                     special_election="TRUE", source_url=url, concurrent_special="FALSE", notes=note))
PS = {"DEM": "Democrat", "REP": "Republican", "IND": "Independent/Nonpartisan", "NON": "Write-In", "D": "Democrat", "R": "Republican"}
# ND
for f, off in [("ND/ND_state_house_district_sos.csv", H), ("ND/ND_state_senate_district_sos.csv", S)]:
    d = pd.read_csv(RAW + f, dtype=str, header=None, skiprows=1)
    d.columns = ["ContestName", "PartyCode", "AreaNum", "CandidateName", "VoteFor", "CandidateVotes", "pct", "prec", "county", "x"][:d.shape[1]]
    d = d[d.ContestName.str.contains("Unexpired", na=False)].copy()
    d["v"] = d.CandidateVotes.astype(int); d["nm"] = d.CandidateName.map(lambda s: re.sub(r"\s+", " ", s).strip())
    for (area, nm, pc), v in d.groupby(["AreaNum", "nm", "PartyCode"]).v.sum().items():
        dist = int(area.replace("District ", ""))
        nm = "Write-ins" if nm.lower() == "write-in" else nm
        add("ND", off, dist, nm, pc, PS[pc], v, "https://results.sos.nd.gov/ResultsExport.aspx",
            f"Unexpired 2-year term (ND SoS contest \"{d.ContestName.iloc[0]}\"); seat not otherwise up in 2024; {DEC}")
# OH
x = pd.read_excel(RAW + "OH/OH_legislature_county_sos.xlsx", sheet_name="General Assembly", header=None, dtype=str)
cur = None
for k in range(6, x.shape[1]):
    h = x.iat[0, k]
    if isinstance(h, str) and h.strip(): cur = re.sub(r"\s+", " ", h).strip()
    n = x.iat[1, k]
    if not (cur and "Unexpired" in cur and isinstance(n, str)): continue
    assert cur == "State Senator - District 33 Unexpired Term Ending 12/31/2026", cur
    tot = int(x.iat[2, k]); assert pd.to_numeric(x.iloc[4:, k], errors="coerce").fillna(0).sum() == tot
    m = re.match(r"(.*?)\s*\((D|R)\)\*?$", n.strip())
    add("OH", S, 33, m.group(1), m.group(2), PS[m.group(2)], tot, "https://data.ohiosos.gov/portal/past-election-results",
        f"Unexpired term ending 12/31/2026 (OH SoS contest \"{cur}\"); seat not otherwise up in 2024; {DEC}")
# OK
d = pd.read_csv(RAW + "OK/OK_legislature_state_electionboard.csv", dtype=str, index_col=False)
d = d[d.race_description.str.match(r"FOR STATE (SENATOR|REPRESENTATIVE) DISTRICT \d+ \(UNEXPIRED TERM\)$", na=False)]
assert set(d.race_description) == {"FOR STATE SENATOR DISTRICT 46 (UNEXPIRED TERM)"}
for _, r in d.iterrows():
    v = int(r.cand_tot_votes); assert int(r.cand_absmail_votes) + int(r.cand_early_votes) + int(r.cand_elecday_votes) == v
    add("OK", S, 46, " ".join(w.capitalize() for w in r.cand_name.split()), r.cand_party, PS[r.cand_party], v,
        "https://results.okelections.gov/OKER/?elecDate=20241105",
        f"Unexpired term (OK State Election Board contest \"{r.race_description}\"); seat not otherwise up in 2024; {DEC}")
# IL (official canvass text; county columns re-added)
L = open(SCR + "/build/leg_b/text/IL_legislature_county_sbe.txt", encoding="utf-8").read().splitlines()
IL_URL = "https://www.elections.il.gov/DocDisplay.aspx?doc=Downloads/ElectionOperations/VoteTotals/2024/ByCandidate/2024GEOfficialVote.pdf"
ORD = {"FIFTH": 5, "TWENTIETH": 20, "TWENTY-SEVENTH": 27, "FIFTY-THIRD": 53}
cand = re.compile(r"^\s+(?:\(Won\))?\s*(\S.*?)\s{2,}([A-Z]{2,4})\s+([\d,]+)\s+(?:[\d.]+|< \.01)%\s*(W-I)?\s*$")
found = []
for i, l in enumerate(L):
    if "(For an unexpired 2-year term)" not in l or L[i - 2].strip() != "STATE SENATOR": continue
    dist = ORD[L[i - 1].strip().replace(" LEGISLATIVE DISTRICT", "")]; found.append(dist)
    cs, csum, j = [], None, i + 1
    while True:
        s = L[j]
        if s.strip() in ("STATE SENATOR", "REPRESENTATIVE IN THE GENERAL ASSEMBLY") : break
        m = cand.match(s)
        if m and csum is None: cs.append((m.group(1), m.group(2), int(m.group(3).replace(",", "")))); assert not m.group(4)
        if s.strip().startswith("COUNTY") and "PLURALITY" in s: csum = [0] * len(cs)
        elif csum is not None:
            m2 = re.match(r"^([A-Za-z][A-Za-z .'\-]*?)\s{2,}(?:[\d,]+\((?:DEM|REP)\)|0)\s+(.*)$", s.strip())
            if m2: csum = [a + int(b.replace(",", "")) for a, b in zip(csum, m2.group(2).split())]
        j += 1
    assert csum == [c[2] for c in cs], (dist, cs, csum)
    for nm, p, v in cs:
        add("IL", S, dist, nm, p, PS[p], v, IL_URL, f"Unexpired 2-year term (IL SBE official canvass, \"(For an unexpired 2-year term)\"); seat not otherwise up in 2024; {DEC}")
assert sorted(found) == [5, 20, 27, 53], found
# UT (Salt Lake County canvass p.5; SD12 lies wholly in Salt Lake County per the Notice of Election)
UT_URL = "https://vote.utah.gov/wp-content/uploads/2024/11/G24_Canvass_Salt-Lake.pdf"
T = open(SCR + "/build/leg_b/text/UT_legislature_SaltLake_county.txt", encoding="utf-8").read()
blk = T.split("STATE SENATE DISTRICT 12 (Vote for 1)")[1].split("STATE SENATE DISTRICT 15")[0]
ut = re.findall(r"^([A-Z][A-Z .'\-]+?)\s{2,}\((DEM|REP)\)\s+([\d,]+)", blk, re.M)
assert int(re.search(r"Total Votes\s+([\d,]+)", blk).group(1).replace(",", "")) == sum(int(v.replace(",", "")) for _, _, v in ut)
for nm, p, v in ut:
    add("UT", S, 12, nm.strip(), p, PS[p], v.replace(",", ""), UT_URL,
        "Vacancy election for the unexpired 2-year term ending Dec 31, 2026 (2024 Notice of Election p. 3, F(vii): \"District Twelve (12) is located in a portion of Salt Lake County for a two (2) year term\"; 2025 Senate Journal Day 1 pp. 3-4); Salt Lake County canvass p. 5; " + DEC)
df = pd.DataFrame(rows)
df["total_votes"] = df.groupby("office_district").votes.transform("sum")
# append to the workbook, styled like the last data row
wb = openpyxl.load_workbook(TARGET); ws = wb.worksheets[0]; hdr = [c.value for c in ws[1]]
existing = {ws.cell(r, hdr.index("office_district") + 1).value for r in range(2, ws.max_row + 1)}
assert not (set(df.office_district) & existing), set(df.office_district) & existing
last = ws.max_row
for rec in df.to_dict("records"):
    r = ws.max_row + 1
    for j, h in enumerate(hdr, 1):
        v = rec[h]; v = None if (isinstance(v, float) and pd.isna(v)) else v
        c = ws.cell(r, j, v)
        if ws.cell(last, j).has_style: c._style = copy.copy(ws.cell(last, j)._style)
wb.save(TARGET)
df.to_csv(OUT, index=False)
print(df[["state", "office_district", "candidate", "party_original", "votes", "total_votes"]].to_string())
