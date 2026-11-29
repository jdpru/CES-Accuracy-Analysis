"""Parse machine-readable 2024 state-legislative sources into one long table.

Usage: python -I parse_leg.py <raw_legislature_dir> <out_csv>
Output columns: state, chamber, district, vote_for, candidate, party, votes, special, src
District-level totals only (precinct/county rows are summed). Nothing in raw is modified.
"""
import sys, re, io, glob, os, zipfile, warnings
import pandas as pd

warnings.filterwarnings("ignore")
R = sys.argv[1].rstrip("/") + "/"
OUT = sys.argv[2]
rows = []
log = []


def add(state, chamber, district, candidate, party, votes, src, vote_for=1, special=False):
    rows.append(dict(state=state, chamber=chamber, district=str(district).strip(), vote_for=vote_for,
                     candidate=str(candidate).strip() if candidate is not None else None,
                     party=None if party is None or (isinstance(party, float) and pd.isna(party)) else str(party).strip(),
                     votes=votes, special=special, src=src))


def num(x):
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return None
    s = str(x).replace(",", "").strip()
    if s in ("", "-", "nan"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def guard(fn):
    def w():
        try:
            n0 = len(rows)
            fn()
            log.append((fn.__name__, "ok", len(rows) - n0))
        except Exception as e:  # keep going; report failure
            import traceback; log.append((fn.__name__, "ERROR " + repr(e)[:200] + traceback.format_exc()[-400:], 0))
    return w


@guard
def CA():
    for f, ch in [("CA/CA_statesenate_district_sos.xlsx", "state_senate"), ("CA/CA_statehouse_district_sos.xlsx", "state_house")]:
        d = pd.read_excel(R + f, header=None, dtype=str)
        i = 0
        while i < len(d):
            c0 = str(d.iat[i, 0])
            m = re.match(r"(\d+)\w\w (State Senate|Assembly) District", c0)
            if m:
                dist = m.group(1)
                names = d.iloc[i + 2, 1:].tolist(); parties = d.iloc[i + 3, 1:].tolist()
                j = i + 4
                while j < len(d) and str(d.iat[j, 0]) != "District Totals":
                    j += 1
                tot = d.iloc[j, 1:].tolist()
                for n, p, v in zip(names, parties, tot):
                    if isinstance(n, str) and n.strip():
                        add("CA", ch, dist, re.sub(r"\s+", " ", n), p, num(v), f)
                i = j
            i += 1


@guard
def DE():
    f = "DE/DE_legislature_district_sos.csv"
    d = pd.read_csv(R + f, dtype=str)
    for _, r in d.iterrows():
        m = re.match(r"State (Senator|Representative) District (\d+)", r.office)
        if m:
            add("DE", "state_senate" if m.group(1) == "Senator" else "state_house", m.group(2), r.candidatename, r.partyname, num(r.totalvotessum), f)


@guard
def FL():
    f = "FL/FL_legislature_county_sos.txt"
    d = pd.read_csv(R + f, sep="\t", dtype=str, encoding="latin-1")
    d = d[d.OfficeDesc.isin(["State Senator", "State Representative"])].copy()
    d["v"] = d.CanVotes.map(num)
    d["name"] = (d.CanNameFirst.fillna("") + " " + d.CanNameMiddle.fillna("") + " " + d.CanNameLast.fillna("")).str.replace(r"\s+", " ", regex=True).str.strip()
    g = d.groupby(["OfficeDesc", "Juris1num", "name", "PartyName"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        add("FL", "state_senate" if r.OfficeDesc == "State Senator" else "state_house", int(r.Juris1num), r["name"], r.PartyName, r.v, f)


@guard
def GA():
    f = "GA/GA_legislature_district_sos.xlsx"
    d = pd.read_excel(R + f, sheet_name="Total Votes", dtype=str)
    for _, r in d.iterrows():
        m = re.match(r"State (Senate|House)(?: of Representatives)? - District (\d+)", str(r["Office Name"]))
        if m and r["Ballot Name"] != "Total Votes":
            add("GA", "state_senate" if m.group(1) == "Senate" else "state_house", m.group(2), r["Ballot Name"], r.Party, num(r.Total), f)


@guard
def IN():
    f = "IN/IN_legislature_county_sos.csv"
    d = pd.read_csv(R + f, dtype=str, usecols=["DataEntryLevelName", "Office", "OfficeCategory", "NameonBallot", "PoliticalParty", "TotalVotes", "NumberofOfficeSeats"])
    d = d[d.OfficeCategory.isin(["State Senator", "State Representative"])].copy()
    lv = d.DataEntryLevelName.value_counts().to_dict()
    log.append(("IN_levels", str(lv), 0))
    d["v"] = d.TotalVotes.map(num)
    g = d.groupby(["OfficeCategory", "Office", "NameonBallot", "PoliticalParty"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        m = re.search(r"District (\d+)|, (\w+) District", r.Office)
        add("IN", "state_senate" if r.OfficeCategory == "State Senator" else "state_house", r.Office, r.NameonBallot, r.PoliticalParty, r.v, f)


@guard
def MA():
    for ch, sub in [("state_house", "house"), ("state_senate", "senate")]:
        for f in sorted(glob.glob(R + f"MA/{sub}/*.csv")):
            rel = f[len(R):]
            dist = re.sub(r"^MA_state(house|senate)_|_\d+_precinct_sos\.csv$", "", os.path.basename(f))
            d = pd.read_csv(f, header=None, dtype=str)
            names = d.iloc[0].tolist(); parties = d.iloc[1].tolist()
            tot = d[d[0].astype(str).str.upper().str.strip() == "TOTALS"]
            body = d.iloc[2:]
            body = body[body[0].astype(str).str.upper().str.strip() != "TOTALS"]
            for k in range(3, len(names)):
                n = names[k]
                if not isinstance(n, str) or n in ("Blanks", "Total Votes Cast"):
                    continue
                v = num(tot.iat[0, k]) if len(tot) else body[k].map(num).sum()
                add("MA", ch, dist, n, parties[k] if n != "All Others" else "Write-in", v, rel)


def mepr(d, i):
    for q in (i + 2, i + 1, i + 3):
        v = d.iat[q, 3] if q < len(d) else None
        if isinstance(v, str) and not re.match(r"^[\d,.]+$", v.strip()) and re.search(r"Republican|Democrat|Independ|Green|Libertarian|Unenrolled|Party|Candidate", v):
            return d.iloc[q].tolist()
    return [None] * d.shape[1]


@guard
def ME():
    for f, ch in [("ME/ME_statehouse_district_sos.xlsx", "state_house"), ("ME/ME_statesenate_district_sos.xlsx", "state_senate")]:
        d = pd.read_excel(R + f, header=None, dtype=str)
        hdr = None
        dist = None
        for i in range(len(d)):
            r = d.iloc[i]
            c3 = r[3]
            if pd.isna(r[0]) and pd.isna(r[1]) and pd.isna(r[2]) and isinstance(c3, str) and not re.match(r"^[\d,]+$", c3):
                # candidate name row starts a block; party row two below
                if i + 2 < len(d) and isinstance(d.iat[i + 2, 3], str) and d.iat[i + 2, 3] in ("Republican", "Democratic", "Independent", "Green Independent", "Libertarian", "Unenrolled", "Democrat"):
                    hdr = (i, r.tolist(), mepr(d, i)); dist = None
            elif str(r[0]).strip() == "DIST" and hdr is None:
                hdr = (i, r.tolist(), mepr(d, i))
            if isinstance(r[0], str) and re.match(r"^\d+$", r[0].strip()):
                dist = r[0].strip()
            if any(isinstance(r[q], str) and r[q].strip().upper() == "TOTAL" for q in (1, 2)) and hdr is not None:
                names, parties = hdr[1], hdr[2]
                for k in range(3, len(names)):
                    n = names[k]
                    if isinstance(n, str) and n not in ("Blank", "TBC", "Blanks"):
                        add("ME", ch, dist, n, parties[k], num(r[k]), f)
                hdr = None


@guard
def MI():
    f = "MI/MI_state_house_district_sos.txt"
    d = pd.read_csv(R + f, sep="\t", skiprows=1, dtype=str)
    d = d[d.OfficeDescription.str.contains("REPRESENTATIVE IN STATE LEGISLATURE", na=False)].copy()
    d["v"] = d.CandidateVotes.map(num)
    d["name"] = (d.CandidateFirstName.fillna("") + " " + d.CandidateMiddleName.fillna("") + " " + d.CandidateLastName.fillna("")).str.replace(r"\s+", " ", regex=True).str.strip()
    g = d.groupby(["DistrictCode(Text)", "name", "PartyDescription"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        add("MI", "state_house", int(r["DistrictCode(Text)"]), r["name"], r.PartyDescription, r.v, f)
    other = d.OfficeDescription.str.contains("SENATOR", na=False).sum()
    log.append(("MI_senate_rows", str(other), 0))


@guard
def MN():
    f = "MN/MN_statehouse_district_sos.txt"
    d = pd.read_csv(R + f, sep=";", header=None, dtype=str, encoding="latin-1")
    for _, r in d.iterrows():
        add("MN", "state_house", r[5], r[7], r[10], num(r[13]), f)


@guard
def ND():
    for f, ch in [("ND/ND_state_house_district_sos.csv", "state_house"), ("ND/ND_state_senate_district_sos.csv", "state_senate")]:
        d = pd.read_csv(R + f, dtype=str, index_col=False)
        d["v"] = d.CandidateVotes.map(num)
        d["spec"] = d.ContestName.str.contains("Unexpired", na=False)
        d["nm"] = d.CandidateName.str.replace(r"\s+", " ", regex=True).str.strip()
        g = d.groupby(["ContestName", "AreaNum", "nm", "PartyCode", "VoteFor", "spec"], dropna=False).v.sum().reset_index()
        for _, r in g.iterrows():
            add("ND", ch, r.AreaNum.replace("District ", ""), r.nm, r.PartyCode, r.v, f, vote_for=int(r.VoteFor), special=bool(r.spec))


@guard
def NH():
    f = "NH/NH_statesenate_district_sos.xls"
    for s, d in pd.read_excel(R + f, sheet_name=None, header=None, dtype=str).items():
        if d.shape[0] < 3 or d.shape[1] < 2:
            log.append(("NH_senate_empty_sheet", s + str(d.shape), 0)); continue
        heads = [(i, re.search(r"District\s*(\d+)", x).group(1)) for i, x in enumerate(d[0].astype(str)) if re.search(r"State Senate District\s*\d+", x)]
        for b, (i, dist) in enumerate(heads):
            end = heads[b + 1][0] if b + 1 < len(heads) else len(d)
            hdr = d.iloc[i + 1].tolist()
            body = d.iloc[i + 2:end]
            tot = body[body[0].astype(str).str.strip().str.upper().isin(["TOTALS", "TOTAL"])]
            for k in range(1, len(hdr)):
                n = hdr[k]
                if not isinstance(n, str) or n in ("Undervotes", "Overvotes"):
                    continue
                v = num(tot.iat[0, k]) if len(tot) else body[k].map(num).sum()
                nm, _, p = n.rpartition(",") if ("," in n and n != "Write-Ins") else (n, "", "write-in")
                add("NH", "state_senate", dist, nm.strip(), p.strip(), v, f)
    for f in sorted(glob.glob(R + "NH/house/*")):
        rel = f[len(R):]
        cty = re.search(r"statehouse_(\w+)_sos", f).group(1)
        for s, d in pd.read_excel(f, sheet_name=None, header=None, dtype=str).items():
            i = 0
            blocks = []
            for i in range(len(d)):
                m = re.match(r"\s*District\s*(No\.?)?\s*(\d+)\s*\((\d+)\)\s*(.*)", str(d.iat[i, 0]))
                if m:
                    blocks.append((i, m.group(2), int(m.group(3)), m.group(4)))
            for b, (i, dist, seats, extra) in enumerate(blocks):
                end = blocks[b + 1][0] if b + 1 < len(blocks) else len(d)
                hdr = d.iloc[i].tolist()
                body = d.iloc[i + 1:end]
                tot = body[body[0].astype(str).str.strip().str.upper().isin(["TOTALS", "TOTAL"])]
                prev_added = False
                for k in range(1, len(hdr)):
                    n = hdr[k]
                    if isinstance(n, str) and n.strip().upper() == "RECOUNT":
                        # interleaved recount column: replaces the preceding candidate/write-in column's count
                        if prev_added:
                            rows[-1]["votes"] = num(tot.iat[0, k]) if len(tot) else body[k].map(num).sum()
                            rows[-1]["src"] = rel + " (RECOUNT column used)"
                        prev_added = False
                        continue
                    if not isinstance(n, str) or not n.strip() or n in ("Undervotes", "Overvotes"):
                        prev_added = False
                        continue
                    prev_added = True
                    v = num(tot.iat[0, k]) if len(tot) else body[k].map(num).sum()
                    if "," in n and n != "Write-Ins":
                        nm, _, p = n.rpartition(",")
                    else:
                        nm, p = n, "write-in"
                    add("NH", "state_house", f"{cty} {dist}" + (" RECOUNT" if "RECOUNT" in extra.upper() else ""), nm.strip(), p.strip(), v, rel, vote_for=seats)


@guard
def NV():
    import xml.etree.ElementTree as ET
    f = "NV/NV_statesenate_district_sos.xml"
    root = ET.parse(R + f).getroot()
    for page in root.findall("UIPage"):
        t = page.get("Title")
        if t not in ("NVSenate", "NVAssembly"):
            continue
        for race in page.findall("Race"):
            dist = re.search(r"District\s+(\d+)", race.get("RaceTitle")).group(1)
            for c in race.findall("Candidate"):
                add("NV", "state_senate" if t == "NVSenate" else "state_house", dist, c.get("CandidateName"), c.get("Party"), num(c.get("Votes")), f, vote_for=int(race.get("VoteFor")))


@guard
def OH():
    f = "OH/OH_legislature_county_sos.xlsx"
    d = pd.read_excel(R + f, sheet_name="General Assembly", header=None, dtype=str)
    cur = None
    for k in range(6, d.shape[1]):
        h = d.iat[0, k]
        if isinstance(h, str) and h.strip():
            cur = h.strip()
        n = d.iat[1, k]
        if not isinstance(n, str) or cur is None:
            continue
        m = re.match(r"State (Senator|Representative) - District (\d+)", cur)
        if not m:
            continue
        pm = re.search(r"\((\w+)\)\s*$", n.strip())
        add("OH", "state_senate" if m.group(1) == "Senator" else "state_house", int(m.group(2)), re.sub(r"\s*\(\w+\)\s*$", "", n.strip()), pm.group(1) if pm else None, num(d.iat[2, k]), f, special="Unexpired" in cur)


@guard
def OK():
    f = "OK/OK_legislature_state_electionboard.csv"
    d = pd.read_csv(R + f, dtype=str, index_col=False)
    for _, r in d.iterrows():
        m = re.match(r"FOR STATE (SENATOR|REPRESENTATIVE) DISTRICT (\d+)", str(r.race_description))
        if m:
            add("OK", "state_senate" if m.group(1) == "SENATOR" else "state_house", int(m.group(2)), r.cand_name, r.cand_party, num(r.cand_tot_votes), f, special="UNEXPIRED" in r.race_description)


@guard
def PA():
    f = "PA/PA_legislature_district_sos.xlsx"
    d = pd.read_excel(R + f, dtype=str)
    d = d[d["Office Name"].isin(["Senator in the General Assembly", "Representative in the General Assembly"])].copy()
    d["v"] = d.Votes.map(num)
    g = d.groupby(["Office Name", "District Name", "Candidate Name", "Party Name"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        add("PA", "state_senate" if r["Office Name"].startswith("Senator") else "state_house", int(re.match(r"(\d+)", r["District Name"]).group(1)), r["Candidate Name"], r["Party Name"], r.v, f)


@guard
def SC():
    f = "SC/SC_legislature_district_sos.zip"
    d = pd.read_csv(io.BytesIO(zipfile.ZipFile(R + f).read("summary.csv")), dtype=str, encoding="latin-1")
    for _, r in d.iterrows():
        m = re.match(r"State\s+(Senate|House of Representatives),\s*District\s+(\d+)", re.sub(r"\s+", " ", r["contest name"]))
        if m:
            add("SC", "state_senate" if m.group(1) == "Senate" else "state_house", int(m.group(2)), r["choice name"], r["party name"], num(r["total votes"]), f)


@guard
def TN():
    f = "TN/TN_legislature_precinct_sos.xlsx"
    d = pd.read_excel(R + f, dtype=str)
    d = d[d.OFFICENAME.str.contains(r"^Tennessee (House of Representatives|Senate)", na=False)]
    acc = {}
    for _, r in d.iterrows():
        m = re.search(r"District (\d+)", r.OFFICENAME)
        ch = "state_senate" if "Senate" in r.OFFICENAME else "state_house"
        for k in range(1, 11):
            n = r.get(f"RNAME{k}")
            if isinstance(n, str) and n.strip():
                key = (ch, int(m.group(1)), n.strip(), r.get(f"PARTY{k}"))
                acc[key] = acc.get(key, 0) + (num(r.get(f"PVTALLY{k}")) or 0)
    for (ch, dist, n, p), v in acc.items():
        add("TN", ch, dist, n, p, v, f)


@guard
def VT():
    for ch, sub in [("state_house", "house"), ("state_senate", "senate")]:
        for f in sorted(glob.glob(R + f"VT/{sub}/*.csv")):
            rel = f[len(R):]
            dist = re.sub(r"^VT_state(house|senate)_|_sos\.csv$", "", os.path.basename(f))
            d = pd.read_csv(f, header=None, dtype=str)
            names = d.iloc[0].tolist(); parties = d.iloc[1].tolist()
            tot = d[d[0].astype(str).str.startswith("State ")].iloc[0]
            for k in range(2, len(names)):
                n = names[k]
                if not isinstance(n, str) or n.startswith("Total ") or n in ("Undervotes", "Overvotes"):
                    continue
                add("VT", ch, dist, n, parties[k] if n != "Write-Ins" else "Write-in", num(tot[k]), rel)


@guard
def WA():
    f = "WA/WA_stateleg_district_sos.csv"
    d = pd.read_csv(R + f, dtype=str)
    for _, r in d.iterrows():
        m = re.match(r"LEGISLATIVE DISTRICT (\d+) - State (Senator|Representative)( Pos\. (\d))?", r.Race, re.I)
        if m:
            dist = m.group(1) + ("-" + m.group(4) if m.group(4) else "")
            add("WA", "state_senate" if m.group(2).lower() == "senator" else "state_house", dist, r.Candidate, r.Party, num(r.Votes), f)


@guard
def WV():
    f = "WV/WV_legislature_state_sos.zip"
    d = pd.read_csv(io.BytesIO(zipfile.ZipFile(R + f).read("summary.csv")), dtype=str, encoding="latin-1")
    for _, r in d.iterrows():
        m = re.match(r"(STATE SENATOR, (\d+)\w\w Senatorial District|HOUSE OF DELEGATES, (\d+)\w\w District) \(Vote For (\d+)\)", r["contest name"])
        if m:
            sen = m.group(2) is not None
            add("WV", "state_senate" if sen else "state_house", int(m.group(2) or m.group(3)), r["choice name"], r["party name"], num(r["total votes"]), f, vote_for=int(m.group(4)))


@guard
def AR():
    f = "AR/AR_legislature_precinct_sos.xlsx"
    d = pd.read_excel(R + f, dtype=str)
    d = d[d.contest.str.match(r"^State (Senate|Representative) District", na=False)].copy()
    d["v"] = d["total votes"].map(num)
    g = d.groupby(["contest", "choice", "party"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        m = re.match(r"State (Senate|Representative) District (\d+)", r.contest)
        add("AR", "state_senate" if m.group(1) == "Senate" else "state_house", int(m.group(2)), r.choice, r.party, r.v, f)


@guard
def NC():
    f = "NC/NC_legislature_precinct_sos.zip"
    z = zipfile.ZipFile(R + f)
    d = pd.read_csv(io.BytesIO(z.read("results_pct_20241105.txt")), sep="\t", dtype=str, encoding="latin-1", usecols=["Contest Name", "Choice", "Choice Party", "Total Votes"])
    d = d[d["Contest Name"].str.match(r"^NC (STATE SENATE|HOUSE OF REPRESENTATIVES) DISTRICT", na=False)].copy()
    d["v"] = d["Total Votes"].map(num)
    g = d.groupby(["Contest Name", "Choice", "Choice Party"], dropna=False).v.sum().reset_index()
    for _, r in g.iterrows():
        m = re.match(r"NC (STATE SENATE|HOUSE OF REPRESENTATIVES) DISTRICT (\d+)", r["Contest Name"])
        add("NC", "state_senate" if m.group(1) == "STATE SENATE" else "state_house", int(m.group(2)), r.Choice, r["Choice Party"], r.v, f)


for fn in [CA, DE, FL, GA, IN, MA, ME, MI, MN, ND, NH, NV, OH, OK, PA, SC, TN, VT, WA, WV, AR, NC]:
    fn()
df = pd.DataFrame(rows)
df.to_csv(OUT, index=False)
for l in log:
    print(*l, sep=" | ")
print(df.groupby(["state", "chamber"]).district.nunique().to_string())
