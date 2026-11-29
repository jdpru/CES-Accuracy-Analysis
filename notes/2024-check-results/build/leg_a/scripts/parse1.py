"""leg_a parsers, part 1: machine-readable sources (AR CA DE FL GA IN MI MN ND NV OH OK PA SC TN WA WV).

Usage: python -I parse1.py   -> writes build/leg_a/work/part1_rows.csv, part1_checks.csv
"""
import sys, os, re, io, zipfile, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import warnings; warnings.filterwarnings("ignore")
import pandas as pd
from common import RAW, OUT, num, clean_ws, row, check

R, C = [], []
H, S = "State House", "State Senate"


def last_first(n):
    """'Last, First Middle Suffix' -> 'First Middle Last Suffix'."""
    n = clean_ws(n)
    if "," not in n:
        return n
    last, _, first = n.partition(",")
    first = first.strip(); last = last.strip()
    m = re.match(r"^(.*?)\s+(Jr\.?|Sr\.?|II|III|IV)$", last)
    suf = ""
    if m:
        last, suf = m.group(1), m.group(2)
    m = re.match(r"^(.*?)\s+(Jr\.?|Sr\.?|II|III|IV)$", first)
    if m:
        first, suf = m.group(1), m.group(2)
    return clean_ws(f"{first} {last} {suf}")


# ---------------------------------------------------------------- AR
def AR():
    f = "AR/AR_legislature_precinct_sos.xlsx"
    url = "https://www.sos.arkansas.gov/uploads/elections/2024_General_Election_and_Nonpartisan_Judicial_Runoff_Election_Precinct_Level_Results.xlsx"
    d = pd.read_excel(RAW + f, dtype=str)
    d = d[d.contest.str.match(r"^State (Senate|Representative) District \d+$", na=False)].copy()
    d["v"] = d["total votes"].map(num)
    # one ballot name per contest x party (decorated titles are part of the printed name)
    g = d.groupby(["contest", "party", "choice"], dropna=False).v.sum().reset_index()
    assert not g.duplicated(["contest", "party"]).any(), "AR: >1 name per contest-party"
    for _, r in g.iterrows():
        m = re.match(r"State (Senate|Representative) District (\d+)", r.contest)
        nm = re.sub(r"^(State Representative|State Senator|Representative|Senator)\s+", "", clean_ws(r.choice))
        R.append(row("AR", S if m.group(1) == "Senate" else H, int(m.group(2)), nm, r.party, r.v, url, f,
                     district=int(m.group(2)),
                     note=("Ballot title prefix removed from candidate name (source: '%s')" % clean_ws(r.choice)) if nm != clean_ws(r.choice) else None))
    # independent check: county-level PDF report totals per district
    txt = subprocess.run(["pdftotext", "-layout", RAW + "AR/AR_legislature_county_sos.pdf", "-"], capture_output=True, text=True).stdout
    L = txt.replace("\x0c", "").split("\n")
    cur = None
    for line in L:
        m = re.match(r"^State (Senate|Representative) District (\d+)\s*$", line.strip())
        if m:
            cur = (S if m.group(1) == "Senate" else H, int(m.group(2))); continue
        m = re.match(r"^Totals\s+([\d\s]+)$", line.strip())
        if m and cur:
            C.append(check("AR", cur[0], cur[1], float(m.group(1).split()[-1]), "AR county PDF (GE2024 report): 'Totals' row, Total column"))
            cur = None
        elif re.match(r"^(U\.S\.|State Treasurer|State Supreme|Issue|Justice)", line.strip()):
            cur = None


# ---------------------------------------------------------------- CA
def CA():
    for f, off, url in [("CA/CA_statesenate_district_sos.xlsx", S, "https://elections.cdn.sos.ca.gov/sov/2024-general/sov/37-state-senator.xlsx"),
                        ("CA/CA_statehouse_district_sos.xlsx", H, "https://elections.cdn.sos.ca.gov/sov/2024-general/sov/42-state-assembly.xlsx")]:
        d = pd.read_excel(RAW + f, header=None, dtype=str)
        i = 0
        while i < len(d):
            m = re.match(r"(\d+)\w\w (State Senate|Assembly) District", str(d.iat[i, 0]))
            if m:
                dist = int(m.group(1))
                names = d.iloc[i + 2, 1:].tolist(); parties = d.iloc[i + 3, 1:].tolist()
                j = i + 4; body = []
                while str(d.iat[j, 0]) != "District Totals":
                    body.append(d.iloc[j, 1:].map(num).tolist()); j += 1
                tot = d.iloc[j, 1:].map(num).tolist()
                for k, (n, p, v) in enumerate(zip(names, parties, tot)):
                    if isinstance(n, str) and n.strip():
                        cs = sum((b[k] or 0) for b in body)
                        assert cs == v, (f, dist, n, cs, v)
                        R.append(row("CA", off, dist, clean_ws(n).rstrip("*").strip(), p, v, url, f, district=dist,
                                     note=("Incumbent marker '*' removed from candidate name" if clean_ws(n).endswith("*") else None)))
                C.append(check("CA", off, dist, sum(t for t, n in zip(tot, names) if isinstance(n, str) and n.strip()),
                               "CA SOV 'District Totals' row (county rows re-added and equal)"))
                i = j
            i += 1


# ---------------------------------------------------------------- DE
def DE():
    f = "DE/DE_legislature_district_sos.csv"
    url = "https://elections.delaware.gov/reports/GE2024.csv"
    d = pd.read_csv(RAW + f, dtype=str)
    for _, r in d.iterrows():
        m = re.match(r"State (Senator|Representative) District (\d+)$", r.office)
        if m:
            off = S if m.group(1) == "Senator" else H
            R.append(row("DE", off, int(m.group(2)), clean_ws(r.candidatename), r.partyname, num(r.totalvotessum), url, f, district=int(m.group(2))))
            # machine+absentee+early == total
            assert num(r.machinevotessum) + num(r.absenteevotessum) + num(r.earlyvotessum) == num(r.totalvotessum), r
    # write-in supplement: SD16 Will McVay 181 (Kent County tally; no other legislative write-ins listed)
    R.append(row("DE", S, 16, "WILL MCVAY", "Write-In", 181.0,
                 "https://elections.delaware.gov/elections/resultsarchive/elect24/elect24_general/GE2024_Official_WriteInVotes_Statewide.pdf",
                 "DE/DE_legislature_writeins_sos.pdf", district=16,
                 note="Write-in votes from the official write-in tally sheet (Kent County: 117 absentee + 29 early + 35 machine = 181); no party printed"))


# ---------------------------------------------------------------- FL
FL_CANCELED = {
    H: [(21, "Yvonne Hayes Hinson"), (41, "Bruce Antone"), (44, "Jennifer Harris"), (88, "Jervonte Edmonds"),
        (92, "Kelly Skidmore"), (95, "Christine Hunschofsky"), (96, "Dan Daley"), (97, "Lisa Dunkley"),
        (98, "Mitch Rosenwald"), (99, "Daryl Campbell"), (101, "Hillary Cassel"), (104, "Felicia Simone Robinson"),
        (107, "Wallace Aristide"), (108, "Dotie Joseph"), (109, "Ashley Gantt")],
    S: [(15, "Geraldine Thompson"), (17, "Carlos Guillermo Smith")],
}


def FL():
    f = "FL/FL_legislature_county_sos.txt"
    url = "https://results.elections.myflorida.com/downloadresults.asp?ElectionDate=11/5/2024&DATAMODE="
    d = pd.read_csv(RAW + f, sep="\t", dtype=str, encoding="latin-1")
    d = d[d.OfficeDesc.isin(["State Senator", "State Representative"])].copy()
    d["v"] = d.CanVotes.map(num)
    d["name"] = (d.CanNameFirst.fillna("") + " " + d.CanNameMiddle.fillna("") + " " + d.CanNameLast.fillna("")).map(clean_ws)
    g = d.groupby(["OfficeDesc", "Juris1num", "name", "PartyName"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        off = S if r.OfficeDesc == "State Senator" else H
        dist = int(r.Juris1num)
        R.append(row("FL", off, dist, r["name"], r.PartyName, r.v, url, f, district=dist))
    for off, lst in FL_CANCELED.items():
        bp = "https://ballotpedia.org/Florida_House_of_Representatives_elections,_2024" if off == H else "https://ballotpedia.org/Florida_State_Senate_elections,_2024"
        for dist, nm in lst:
            assert not ((g.OfficeDesc == ("State Representative" if off == H else "State Senator")) & (g.Juris1num.astype(int) == dist)).any()
            R.append(row("FL", off, dist, nm, "Democrat", None, bp, "NOTES.md (Ballotpedia list)", district=dist,
                         note="General election canceled (unopposed); no votes reported by FL DOS. Candidate and party from Ballotpedia."))


# ---------------------------------------------------------------- GA
def GA():
    f = "GA/GA_legislature_district_sos.xlsx"
    url = "https://results.sos.ga.gov/cdn/results/09378a07-e6cf-4f66-be7c-ca4aa534f99a/Total%20Votes%20Results_3675bf50-5eeb-4407-b538-c04b909ccd08.xlsx"
    d = pd.read_excel(RAW + f, sheet_name="Total Votes", dtype=str)
    for (off_name, cid), g in d.groupby(["Office Name", "Contest ID"], sort=False):
        m = re.match(r"State (Senate|House)(?: of Representatives)? - District (\d+)$", str(off_name))
        if not m:
            continue
        off = S if m.group(1) == "Senate" else H
        dist = int(m.group(2))
        tot = g[g["Ballot Name"] == "Total Votes"].Total.map(num)
        cands = g[g["Ballot Name"] != "Total Votes"]
        for _, r in cands.iterrows():
            raw = clean_ws(r["Ballot Name"])
            nm = clean_ws(re.sub(r"\((I|Rep|Dem|Lib|Ind)\)", "", raw))
            R.append(row("GA", off, dist, nm, r.Party, num(r.Total), url, f, district=dist))
        C.append(check("GA", off, dist, float(tot.iloc[0]), "GA 'Total Votes' row"))


# ---------------------------------------------------------------- IN
def IN():
    f = "IN/IN_legislature_county_sos.csv"
    url = "https://enr.indianavoters.in.gov/archive/2024General/download/AllOfficeResults.csv"
    d = pd.read_csv(RAW + f, dtype=str)
    d = d[d.OfficeCategory.isin(["State Senator", "State Representative"])].copy()
    assert set(d.DataEntryLevelName) == {"Precinct", "Locality"}
    assert d.groupby(["ReportingCountyName", "Office"]).DataEntryLevelName.nunique().max() == 1  # no county reports both levels
    d["v"] = d.TotalVotes.map(num)
    g = d.groupby(["OfficeCategory", "Office", "NameonBallot", "PoliticalParty"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        dist = int(re.search(r"District (\d+)", r.Office).group(1))
        R.append(row("IN", S if r.OfficeCategory == "State Senator" else H, dist, clean_ws(r.NameonBallot), r.PoliticalParty, r.v, url, f, district=dist,
                     note=None))


# ---------------------------------------------------------------- MI
def MI():
    f = "MI/MI_state_house_district_sos.txt"
    url = "https://mvic.sos.state.mi.us/VoteHistory/GetElectionResultFile?electionId=699"
    d = pd.read_csv(RAW + f, sep="\t", skiprows=1, dtype=str)
    d = d[d.OfficeDescription.str.contains("REPRESENTATIVE IN STATE LEGISLATURE", na=False)].copy()
    assert not d.OfficeDescription.str.contains("PARTIAL|UNEXPIRED|SPECIAL", na=False).any()
    d["v"] = d.CandidateVotes.map(num)
    d["name"] = (d.CandidateFirstName.fillna("") + " " + d.CandidateMiddleName.fillna("") + " " + d.CandidateLastName.fillna("")).map(clean_ws)
    g = d.groupby(["DistrictCode(Text)", "name", "PartyDescription", "WriteIn(W)/Uncommitted(Z)"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        dist = int(r["DistrictCode(Text)"])
        p = r.PartyDescription
        R.append(row("MI", H, dist, r["name"], p, r.v, url, f, district=dist))


# ---------------------------------------------------------------- MN (House only; SD45 special excluded)
def MN():
    f = "MN/MN_statehouse_district_sos.txt"
    url = "https://electionresultsfiles.sos.mn.gov/20241105/LegislativeByDistrict.txt"
    d = pd.read_csv(RAW + f, sep=";", header=None, dtype=str, encoding="latin-1")
    assert d[4].str.match(r"State Representative District \d+[AB]$").all()
    for _, r in d.iterrows():
        nm = clean_ws(r[7])
        R.append(row("MN", H, r[5], "Write-ins" if nm == "WRITE-IN" else nm, r[10], num(r[13]), url, f,
                     district=int(re.match(r"\d+", r[5]).group(0)),
                     note="Candidate-level results from the SoS LegislativeByDistrict.txt (page labelled unofficial); R, DFL and write-in totals checked against the certified precinct workbook (Nov 21, 2024; 54A recount Dec 2)"))
    # certified workbook: R, DFL, WI and contest totals by district
    w = pd.read_excel(RAW + "MN/MN_statehouse_precinct_sos.xlsx", "Precinct-Results")
    for c in ["MNLEGR", "MNLEGDFL", "MNLEGWI", "MNLEGTOTAL"]:
        w[c] = pd.to_numeric(w[c], errors="coerce").fillna(0)
    g = w.groupby("MNLEGDIST")[["MNLEGR", "MNLEGDFL", "MNLEGWI", "MNLEGTOTAL"]].sum()
    for dist, r in g.iterrows():
        C.append(check("MN", H, str(dist), r.MNLEGTOTAL, "MN certified precinct workbook MNLEGTOTAL"))
        C.append(dict(st="MN", office=H, dkey=str(dist), official_total=r.MNLEGR, what="MN certified MNLEGR", party="R"))
        C.append(dict(st="MN", office=H, dkey=str(dist), official_total=r.MNLEGDFL, what="MN certified MNLEGDFL", party="DFL"))
        C.append(dict(st="MN", office=H, dkey=str(dist), official_total=r.MNLEGWI, what="MN certified MNLEGWI", party="WI"))


# ---------------------------------------------------------------- ND (regular contests only)
def ND():
    for f, off in [("ND/ND_state_house_district_sos.csv", H), ("ND/ND_state_senate_district_sos.csv", S)]:
        url = "https://results.sos.nd.gov/ResultsExport.aspx"
        d = pd.read_csv(RAW + f, dtype=str, header=None, skiprows=1)
        d.columns = ["ContestName", "PartyCode", "AreaNum", "CandidateName", "VoteFor", "CandidateVotes", "pct", "prec", "county", "x"][:d.shape[1]]
        d = d[~d.ContestName.str.contains("Unexpired", na=False)].copy()   # same-day unexpired-term specials (A-10)
        d["v"] = d.CandidateVotes.map(num)
        d["nm"] = d.CandidateName.map(clean_ws)
        g = d.groupby(["AreaNum", "nm", "PartyCode"], dropna=False).v.sum().reset_index()
        for _, r in g.iterrows():
            dk = r.AreaNum.replace("District ", "").lstrip("0").upper()
            nm = "Write-ins" if r.nm.lower() == "write-in" else r.nm
            R.append(row("ND", off, dk, nm, r.PartyCode, r.v, url, f, district=int(re.match(r"\d+", dk).group(0))))


# ---------------------------------------------------------------- NV
def NV():
    import xml.etree.ElementTree as ET
    f = "NV/NV_statesenate_district_sos.xml"
    url = "https://www.nvsos.gov/silverstate2024Gen/_xml/USandNV.xml"
    root = ET.parse(RAW + f).getroot()
    for page in root.findall("UIPage"):
        t = page.get("Title")
        if t not in ("NVSenate", "NVAssembly"):
            continue
        off = S if t == "NVSenate" else H
        for race in page.findall("Race"):     # RaceTopTwo elements are ignored (B-28)
            dist = int(re.search(r"District\s+(\d+)", race.get("RaceTitle")).group(1))
            for c in race.findall("Candidate"):
                v = num(c.get("Votes"))
                cty = sum(num(c.get(k)) or 0 for k in c.keys() if k.endswith("Votes") and k != "Votes")
                assert cty == v, (dist, c.get("CandidateName"))
                R.append(row("NV", off, dist, last_first(c.get("CandidateName")), c.get("Party"), v, url, f, district=dist))


# ---------------------------------------------------------------- OH
def OH():
    f = "OH/OH_legislature_county_sos.xlsx"
    url = "https://data.ohiosos.gov/portal/past-election-results"
    d = pd.read_excel(RAW + f, sheet_name="General Assembly", header=None, dtype=str)
    assert d.iat[2, 0] == "Total"
    body = d.iloc[4:]
    cur = None
    for k in range(6, d.shape[1]):
        h = d.iat[0, k]
        if isinstance(h, str) and h.strip():
            cur = clean_ws(h)
        n = d.iat[1, k]
        if not isinstance(n, str) or cur is None:
            continue
        m = re.match(r"State (Senator|Representative) - District (\d+)", cur)
        assert m, cur
        if "Unexpired" in cur:      # SD33 unexpired-term special (A-10)
            continue
        off = S if m.group(1) == "Senator" else H
        dist = int(m.group(2))
        tot = num(d.iat[2, k])
        assert body[k].map(num).fillna(0).sum() == tot, (cur, n)
        raw = clean_ws(n)
        pm = re.search(r"\((D|R|L|G|WI)\)\*?$", raw)
        nm = clean_ws(re.sub(r"\s*\((D|R|L|G|WI)\)\*?$", "", raw))
        party = {"D": "D", "R": "R", "L": "L", "G": "G", "WI": "Write-In"}[pm.group(1)] if pm else None
        note = None
        if party is None:
            note = "No party printed in the official canvass; coded Other (D-07; Independent is unconfirmed)"
        R.append(row("OH", off, dist, nm, party, tot, url, f, district=dist, note=note))


# ---------------------------------------------------------------- OK (regular contests; SD46 unexpired excluded; canceled -> NA rows)
OK_CANCELED_H = """2 Jim Olsen R;3 Rick West R;5 Josh West R;6 Rusty Cornwell R;7 Steve Bashore R;8 Tom Gann R;9 Mark Lepak R;10 Judd Strom R;11 John Kane R;13 Neil Hays R;14 Chris Sneed R;15 Tim Turner R;17 Jim Grego R;18 David Smith R;19 Justin Humphrey R;21 Cody Maynard R;22 Ryan Eaves R;23 Derrick Hildebrant R;24 Chris Banning R;25 Ronny Johns R;27 Danny Sterling R;28 Danny Williams R;29 Kyle Hilbert R;30 Mark Lawson R;31 Collin Duel R;32 Jim Shaw R;33 Molly Jenkins R;35 Ty Burns R;36 John George R;40 Chad Caldwell R;42 Cynthia Roe R;44 Jared Deck D;47 Brian Hill R;48 Tammy Townley R;49 Josh Cantrell R;50 Stacy Adams R;51 Brad Boles R;52 Gerrid Kendrix R;53 Jason Blair R;54 Kevin West R;55 Nick Archer R;56 Dick Lowe R;57 Anthony Moore R;58 Carl Newton R;59 Mike Dobrinski R;60 Mike Kelley R;61 Kenton Patzkowsky R;65 Toni Hasenbeck R;67 Rob Hall R;68 Mike Lay R;69 Mark Tedford R;71 Amanda Swope D;72 Michelle McCane D;73 Ron Stewart D;75 T. Marti R;76 Ross Ford R;77 John Waldron D;78 Meloyde Blancett D;80 Stan May R;81 Mike Osburn R;82 Nicole Miller R;89 Arturo Alonso-Sandoval D;91 Chris Kannady R;92 Forrest Bennett D;93 Mickey Dollens D;96 Preston Stinson R;97 Jason Lowe D;99 Ajay Pittman D;101 Robert Manger R"""
OK_CANCELED_S = """1 Micheal Bergstrom R;5 George Burns R;9 Avery Carl Frix R;11 Regina Goodwin D;13 Jonathan Wingard R;17 Shane Jett R;19 Roland Pederson R;23 Lonnie Paxton R;27 Casey Murdock R;29 Julie Daniels R;31 Spencer Kern R;41 Adam Pugh R;45 Paul Rosino R"""


def OK():
    f = "OK/OK_legislature_state_electionboard.csv"
    url = "https://results.okelections.gov/OKER/?elecDate=20241105"
    d = pd.read_csv(RAW + f, dtype=str, index_col=False)
    seen = {H: set(), S: set()}
    for _, r in d.iterrows():
        m = re.match(r"FOR STATE (SENATOR|REPRESENTATIVE) DISTRICT (\d+)(.*)$", str(r.race_description))
        if not m:
            continue
        if "UNEXPIRED" in m.group(3).upper():
            continue  # SD46 unexpired-term special (A-10)
        assert m.group(3).strip() == "", r.race_description
        off = S if m.group(1) == "SENATOR" else H
        dist = int(m.group(2)); seen[off].add(dist)
        v = num(r.cand_tot_votes)
        assert (num(r.cand_absmail_votes) or 0) + (num(r.cand_early_votes) or 0) + (num(r.cand_elecday_votes) or 0) == v
        R.append(row("OK", off, dist, clean_ws(r.cand_name), r.cand_party, v, url, f, district=dist))
    for off, blob, bp in [(H, OK_CANCELED_H, "https://ballotpedia.org/Oklahoma_House_of_Representatives_elections,_2024"),
                          (S, OK_CANCELED_S, "https://ballotpedia.org/Oklahoma_State_Senate_elections,_2024")]:
        for it in blob.split(";"):
            p = it.split()
            dist, party, nm = int(p[0]), p[-1], " ".join(p[1:-1])
            assert dist not in seen[off], (off, dist)
            R.append(row("OK", off, dist, nm, {"R": "REP", "D": "DEM"}[party], None, bp, "NOTES.md (Ballotpedia list)", district=dist,
                         note="General election canceled (unopposed); no votes reported by the OK State Election Board. Candidate and party from Ballotpedia."))


# ---------------------------------------------------------------- PA
def PA():
    f = "PA/PA_legislature_district_sos.xlsx"
    url = "https://www.electionreturns.pa.gov/ReportCenter/Reports"
    d = pd.read_excel(RAW + f, dtype=str)
    d = d[d["Office Name"].isin(["Senator in the General Assembly", "Representative in the General Assembly"])].copy()
    d["v"] = d.Votes.map(num)
    chk = d[["Election Day Votes", "Mail Votes", "Provisional Votes"]].map(num).fillna(0).sum(axis=1)
    assert (chk == d.v).all()
    g = d.groupby(["Office Name", "District Name", "Candidate Name", "Party Name"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        dist = int(re.match(r"(\d+)", r["District Name"]).group(1))
        off = S if r["Office Name"].startswith("Senator") else H
        note = None
        if r["Party Name"] == "Democratic / Republican":
            note = ("D+R cross-nominee: one combined 'Democratic / Republican' line, no separate line counts. Coded Democrat "
                    "(own party: won the D primary, R nomination by write-in, caucuses Democratic; D-02, party_source manual). "
                    "Chamber kept under the 1% rule (0.49% of the PA House vote).")
        R.append(row("PA", off, dist, clean_ws(r["Candidate Name"]), r["Party Name"], r.v, url, f, district=dist, note=note))


# ---------------------------------------------------------------- SC
def SC():
    f = "SC/SC_legislature_district_sos.zip"
    url = "https://www.enr-scvotes.org//SC//122436/359624/reports/summary.zip"
    d = pd.read_csv(io.BytesIO(zipfile.ZipFile(RAW + f).read("summary.csv")), dtype=str, encoding="latin-1")
    for _, r in d.iterrows():
        cn = clean_ws(r["contest name"])
        m = re.match(r"State (Senate|House of Representatives),? District (\d+) \(Vote For 1\)$", cn)
        if not m:
            assert not re.search(r"State (Senate|House of Rep)", cn), cn
            continue
        off = S if m.group(1) == "Senate" else H
        dist = int(m.group(2))
        raw = clean_ws(r["choice name"]); p = r["party name"]
        nm = re.sub(r"^(REP|DEM|LIB|ALN|WRK|CON|UNC|GRN|IND)\s+", "", raw)
        if raw.startswith(("REP ", "DEM ", "LIB ", "ALN ", "WRK ", "CON ", "UNC ")):
            assert raw.split()[0] == p, (raw, p)
        if nm == "Write-In":
            nm = "Write-ins"; p = "Write-In" if p == "NON" else p
        R.append(row("SC", off, dist, nm, p, num(r["total votes"]), url, f, district=dist))


# ---------------------------------------------------------------- TN
def TN():
    f = "TN/TN_legislature_precinct_sos.xlsx"
    url = "https://sos-prod.tnsosgovfiles.com/s3fs-public/document/20241105AllbyPrecinct.xlsx"
    d = pd.read_excel(RAW + f, dtype=str)
    d = d[d.OFFICENAME.str.match(r"^Tennessee (House of Representatives|Senate) District \d+$", na=False)]
    acc = {}
    for _, r in d.iterrows():
        dist = int(re.search(r"District (\d+)", r.OFFICENAME).group(1))
        off = S if "Senate" in r.OFFICENAME else H
        for k in range(1, 11):
            n = r.get(f"RNAME{k}")
            if isinstance(n, str) and n.strip():
                key = (off, dist, clean_ws(n), r.get(f"PARTY{k}") if isinstance(r.get(f"PARTY{k}"), str) else None)
                acc[key] = acc.get(key, 0) + (num(r.get(f"PVTALLY{k}")) or 0)
    for (off, dist, n, p), v in acc.items():
        wi = n.startswith("Write-In - ")
        R.append(row("TN", off, dist, n.replace("Write-In - ", "") if wi else n, "Write-In" if wi else p, v, url, f, district=dist,
                     note=("Write-in candidate ('Write-In - ' prefix removed)" if wi else None)))
    # independent check: by-office PDF 'Total Votes' per district
    txt = subprocess.run(["pdftotext", "-layout", RAW + "TN/TN_legislature_district_sos.pdf", "-"], capture_output=True, text=True).stdout
    cur = None
    for line in txt.split("\n"):
        m = re.match(r"^\s*Tennessee (House of Representatives|Senate) District (\d+)\s*$", line)
        if m:
            cur = (S if m.group(1) == "Senate" else H, int(m.group(2))); continue
        m = re.match(r"^\s*Total Votes\s+([\d,]+)\s*$", line)
        if m and cur:
            C.append(check("TN", cur[0], cur[1], num(m.group(1)), "TN by-office totals PDF 'Total Votes'"))
            cur = None


# ---------------------------------------------------------------- WA
def WA():
    f = "WA/WA_stateleg_district_sos.csv"
    url = "https://results.vote.wa.gov/results/20241105/export/20241105_Legislative.csv"
    d = pd.read_csv(RAW + f, dtype=str, keep_default_na=False)
    for _, r in d.iterrows():
        m = re.match(r"LEGISLATIVE DISTRICT (\d+) - State (Senator|Representative)( Pos\. (\d))?$", r.Race, re.I)
        assert m, r.Race
        dist = int(m.group(1))
        off = S if m.group(2) == "Senator" else H
        dk = f"{dist}-Position {m.group(4)}" if off == H else dist
        nm = clean_ws(r.Candidate)
        p = clean_ws(r.Party)
        if nm == "WRITE-IN":
            nm, p = "Write-ins", "Write-In"
        R.append(row("WA", off, dk, nm, p if p else None, num(r.Votes), url, f, district=dist))


# ---------------------------------------------------------------- WV
def WV():
    f = "WV/WV_legislature_state_sos.zip"
    url = "https://results.enr.clarityelections.com//WV//122766/356048/reports/summary.zip"
    d = pd.read_csv(io.BytesIO(zipfile.ZipFile(RAW + f).read("summary.csv")), dtype=str, encoding="cp1252")
    for _, r in d.iterrows():
        cn = r["contest name"]
        m = re.match(r"(STATE SENATOR, (\d+)\w\w Senatorial District|HOUSE OF DELEGATES, (\d+)\w\w District) \(Vote For (\d+)\)$", cn)
        if not m:
            assert not re.search(r"STATE SENATOR|HOUSE OF DELEGATES", cn), cn
            continue
        sen = m.group(2) is not None
        dist = int(m.group(2) or m.group(3))
        assert m.group(4) == "1"
        p = r["party name"] if isinstance(r["party name"], str) else None
        note = None
        if p is None:
            note = "Party blank in the official summary; 'No Affiliation' per WV SoS candidate filing; coded Other (D-07, party_source manual)"
            p = "No Affiliation"
        R.append(row("WV", S if sen else H, dist, clean_ws(r["choice name"]), p, num(r["total votes"]), url, f, district=dist, note=note))
    wurl = "https://sos.wv.gov/media/462/download?inline"
    R.append(row("WV", S, 10, "Lee Forbes", "Write-In", 20.0, wurl, "WV/WV_writeins_state_sos.pdf", district=10, note="Write-in candidate (official write-in results PDF)"))
    R.append(row("WV", H, 28, "Brooke Smith", "Write-In", 115.0, wurl, "WV/WV_writeins_state_sos.pdf", district=28, note="Write-in candidate (official write-in results PDF)"))


if __name__ == "__main__":
    for fn in [AR, CA, DE, FL, GA, IN, MI, MN, ND, NV, OH, OK, PA, SC, TN, WA, WV]:
        n0 = len(R)
        fn()
        print(fn.__name__, len(R) - n0)
    os.makedirs(OUT + "work", exist_ok=True)
    pd.DataFrame(R).to_csv(OUT + "work/part1_rows.csv", index=False)
    pd.DataFrame(C).to_csv(OUT + "work/part1_checks.csv", index=False)
