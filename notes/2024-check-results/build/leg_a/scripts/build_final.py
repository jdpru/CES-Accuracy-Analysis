"""leg_a: assemble the part-A 2024 rows in the State_Legislative_and_Constitutional_Offices schema and run the checks.

Usage: python -I build_final.py
Writes build/leg_a/state_leg_2024_part_a.csv and build/leg_a/checks/*.csv
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from common import OUT, STATE_NAMES

H, S, AG, SOS = "State House", "State Senate", "Attorney General", "Secretary of State"
rows = pd.concat([pd.read_csv(OUT + f"work/{f}.csv", dtype={"dkey": str}) for f in ("part1_rows", "part2_rows", "statewide_rows")], ignore_index=True)
rows["dkey"] = rows.dkey.fillna("")
checks = pd.concat([pd.read_csv(OUT + f"work/{f}.csv", dtype={"dkey": str}) for f in ("part1_checks", "part2_checks", "statewide_checks")], ignore_index=True)
checks["dkey"] = checks.dkey.fillna("")
os.makedirs(OUT + "checks", exist_ok=True)

# ------------------------------------------------------------------ names
SMALL_UP = {"II", "III", "IV", "JB", "MD", "DC", "JD"}


def tc_word(w):
    if w.strip('"').upper() in SMALL_UP:
        return w.upper()
    q = ""
    if w.startswith('"'):
        q, w = '"', w[1:]
    out = []
    for part in re.split(r"(-|')", w):
        if part in ("-", "'"):
            out.append(part); continue
        p = part.capitalize()
        if re.match(r"^Mc[a-z]", p):
            p = "Mc" + p[2:].capitalize()
        out.append(p)
    s = "".join(out)
    s = re.sub(r"^O'([a-z])", lambda m: "O'" + m.group(1).upper(), s)
    return q + s


def fix_name(n):
    if not isinstance(n, str):
        return n
    n = n.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'")
    letters = re.sub(r"\bMc|\bMac", "", n)
    if re.search(r"[a-z]", letters):      # mixed case: keep as printed
        return n
    if n in ("WRITE-IN",):
        return n
    return " ".join(tc_word(w) for w in n.split(" "))


rows["candidate_src"] = rows.candidate
rows["candidate"] = rows.candidate.map(fix_name)
# WV AG: source prints 'JOHN JB McCUSKEY' (mixed case) -> title case like the rest of WV

# ------------------------------------------------------------------ party map (raw label -> party_simplified)
D, R_ = "Democrat", "Republican"
GEN = {
    "DEM": D, "Dem": D, "D": D, "d": D, "Democratic": D, "Democrat": D, "Democratic Party": D, "DEMOCRATIC": D, "DFL": D,
    "(Prefers Democratic Party)": D,
    "REP": R_, "Rep": R_, "R": R_, "r": R_, "Republican": R_, "Republican Party": R_, "REPUBLICAN": R_,
    "(Prefers Republican Party)": R_, "(Prefers GOP Party)": R_,
    "LIB": "Libertarian", "Libertarian": "Libertarian", "LIBERTARIAN": "Libertarian", "L": "Libertarian", "LPN": "Libertarian",
    "Libertarian Party of Florida": "Libertarian", "LBN": "Libertarian", "(Prefers Libertarian Party)": "Libertarian",
    "G": "Green", "GRE": "Green", "GREEN": "Green", "Green": "Green", "Green Party": "Green",
    "IND": "Independent/Nonpartisan", "Independent": "Independent/Nonpartisan", "i": "Independent/Nonpartisan",
    "Unenrolled": "Unenrolled", "NPP": "Independent/Nonpartisan", "UNA": "Independent/Nonpartisan",
    "No Party Affiliation": "No Party Affiliation", "NO PARTY AFFILIATION": "No Party Affiliation",
    "(States No Party Preference)": "Independent/Nonpartisan", "No Affiliation": "Other", "Non Party Candidate": "Independent/Nonpartisan",
    "Petitioning Candidate": "Petitioning Candidate",
    "Write-In": "Write-In", "Write In": "Write-In", "WI": "Write-In", "WRITE-IN": "Write-In",
    "Constitution Party": "Constitution", "CST": "Constitution",
    "WTP": "We The People", "We the People Party": "We The People",
    "Working Families Party": "Working Families", "WOR": "Working Families", "WRK": "Working Families",
    "Conservative Party": "Conservative", "(Prefers Conservative Party)": "Conservative",
}
STATE_MAP = {
    "NY": {"CON": "Conservative", "CSP": "Common Sense", "CSS": "Css", "ER": "Er", "LOC": "Loc", "MVF": "Mvf", "PFP": "Pfp",
           "POP": "Pop", "RF": "Rf", "TRU": "Tru"},
    "SC": {"CON": "Constitution", "ALN": "Alliance", "UNC": "Independent/Nonpartisan"},
    "ND": {"NON": "Write-In"},
    "NV": {"IAP": "Independent American"},
    "CA": {"AI": "American Independent"},
    "MN": {"AF": "Americans First", "FPI": "Forward", "IA": "Independence Alliance Party Of Minnesota"},
    "MI": {"WORKING CLASS PARTY": "Working Class"},
    "MA": {"Pirate": "Pirate", "Workers Party": "Workers"},
    "WV": {"MTN": "Mountain"},
    "WA": {"(Prefers Culture Republican Party)": "Culture Republican"},
    "CT": {"Independent Party": "Independent Party", "New Movement Party": "New Movement", "United Community Party": "United Community"},
    "DE": {},
    "ME": {"A True Independent": "A True Independent", "Common Sense Independent": "Common Sense Independent",
           "Independent For Maine": "Independent For Maine", "Maine Independent": "Maine Independent",
           "Wicked Thrifty Independent": "Wicked Thrifty Independent"},
    "VT": {"COMMON SENSE": "Common Sense", "Progressive": "Vermont Progressive",
           "Democratic/Progressive": D, "Progressive/Democratic": D, "Republican/Libertarian": R_,
           "Republican/Democratic": R_, "PEACE AND JUSTICE": "Peace And Justice"},
    "NH": {"i&d": D, "i&r": R_},
    "PA": {"Democratic / Republican": D, "Forward Party": "Forward"},
    "OR": {"PG": "Pacific Green"},
    "UT": {"UUP": "United Utah"},
}


def simp(r):
    p = r.party
    if not isinstance(p, str):
        return "Other"          # OH HD97 Wilson (D-07)
    m = STATE_MAP.get(r.st, {})
    if p in m:
        return m[p]
    if p in GEN:
        return GEN[p]
    raise KeyError((r.st, p))


rows["party_simplified"] = rows.apply(simp, axis=1)
rows["party_original"] = rows.party
# no-party candidates (D-07)
rows.loc[(rows.st == "OH") & rows.party.isna(), "party_original"] = None

# ------------------------------------------------------------------ office_district / district
ORDS = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def office_district(r):
    st, o, k = r.st, r.office, r.dkey
    name = STATE_NAMES[st]
    if o == AG:
        return f"Attorney General of {name}"
    if o == SOS:
        return f"{name} Secretary of State"
    if st == "NY":
        n = int(k)
        return f"Member of Assembly {ORDS(n)} Assembly District" if o == H else f"State Senator {ORDS(n)} Senate District"
    if st == "MA":
        return f"Massachusetts House of Representatives {k} District" if o == H else f"Massachusetts State Senate {k} District"
    if st == "VT":
        return f"Vermont House of Representatives {k} District" if o == H else f"Vermont State Senate {k} District"
    if st == "NH" and o == H:
        return f"New Hampshire House of Representatives {k}"
    if st == "WA" and o == H:
        return f"Washington House of Representatives District {k}"
    if o == H:
        lower = {"CA": "California State Assembly", "NV": "Nevada State Assembly", "WV": "West Virginia House of Delegates"}.get(st, f"{name} House of Representatives")
        return f"{lower} District {k}"
    return f"{name} State Senate District {k}"


rows["office_district"] = rows.apply(office_district, axis=1)


def dnum(r):
    if r.office in (AG, SOS):
        return None
    m = re.search(r"(\d+)", r.dkey)
    return float(m.group(1)) if m else None


rows["district_n"] = rows.apply(dnum, axis=1)

# ------------------------------------------------------------------ checks on candidate sums vs source totals
csum = rows.groupby(["st", "office", "dkey"]).votes.sum(min_count=1).reset_index()
cc = checks[checks["party"].isna()]
m = cc.merge(csum, on=["st", "office", "dkey"], how="left")
m["diff"] = m.votes - m.official_total
m.to_csv(OUT + "checks/district_totals_vs_source.csv", index=False)
bad = m[(m["diff"].abs() > 0.5) | m.votes.isna()]
print("district total checks:", len(m), "mismatches:", len(bad))
print(m.groupby(["st", "office", "what"]).agg(n=("dkey", "size"), mismatches=("diff", lambda x: int((x.abs() > 0.5).sum()))).to_string())
if len(bad):
    print(bad.to_string())
# MN party-level checks (R, DFL, WI vs certified workbook)
mp = checks[checks["party"].notna()]
pv = rows[rows.st == "MN"].groupby(["dkey", "party"]).votes.sum().reset_index()
mpm = mp.merge(pv, on=["dkey", "party"], how="left")
mpm["diff"] = mpm.votes.fillna(0) - mpm.official_total
print("MN party checks:", len(mpm), "mismatches:", int((mpm["diff"].abs() > 0.5).sum()))
mpm.to_csv(OUT + "checks/mn_party_vs_certified.csv", index=False)

# ------------------------------------------------------------------ assemble output
out = pd.DataFrame({
    "state": rows.st.map(STATE_NAMES),
    "election_date": pd.Timestamp("2024-11-05"),
    "office_district": rows.office_district,
    "office": rows.office,
    "district": rows.district_n,
    "candidate": rows.candidate,
    "party_original": rows.party_original,
    "party_simplified": rows.party_simplified,
    "votes": rows.votes,
    "total_votes": None,
    "special_election": False,
    "source_url": rows.source_url,
    "concurrent_special": False,
    "notes": rows.note,
})
for od in ["North Carolina House of Representatives District 85", "North Carolina State Senate District 47"]:
    k = out.office_district == od
    out.loc[k, "notes"] = ("Votes from the Nov 26, 2024 state certification; the NCSBE precinct results file (Dec 3, 2024) "
                           "has 2 fewer votes for each candidate (4 in all)")
# total_votes = sum of candidate votes in the contest (NA for canceled contests)
out["total_votes"] = out.groupby(["state", "office", "office_district"]).votes.transform(lambda x: x.sum(min_count=1))
# notes for rows whose candidate string was recased from an all-caps source
recased = rows.candidate != rows.candidate_src
out.loc[recased & out.notes.isna(), "notes"] = None   # recasing is cosmetic; recorded in REPORT, not per row
# D-07 no-party notes are already on the rows; add the no-party list to the WV/OH rows (done in parsers)

# ---------------------------------------------------------------- assertions
assert out.office.isin([H, S, AG, SOS]).all()
assert out.special_election.eq(False).all() and out.concurrent_special.eq(False).all()
assert out.source_url.notna().all()
assert not out.duplicated(["state", "office", "office_district", "candidate", "party_original"]).any(), \
    out[out.duplicated(["state", "office", "office_district", "candidate", "party_original"], keep=False)]
moj = re.compile("Ã|â€|Â|�|√|¬|[\x80-\x9f]|[“”]|\t|\\s{2,}|^\\s|\\s$")
# self-test of the assertion pattern on known-bad strings
assert all(moj.search(x) for x in ["Ra√ºl", "JOHN \x93JB\x94", "CafÃ©", "a  b", " a"])
assert not any(moj.search(x) for x in ["José Acuña", "Sherae'A \"Rae\" Moore"])
for c in ["candidate", "party_original", "office_district", "notes"]:
    s = out[c].dropna().astype(str)
    hit = s[s.str.contains(moj)]
    assert hit.empty, (c, hit.head())
    assert s.map(lambda x: x.isascii() or all(ord(ch) < 0x250 or ch in "ʻ’" for ch in x)).all()
print("mojibake assert passed (candidate, party_original, office_district, notes)")
# every contest with votes has a numeric total and votes are non-negative integers
v = out.votes.dropna()
assert (v >= 0).all() and (v == v.round()).all()
# party_simplified D/R only from explicit map
assert set(out.party_simplified) >= {"Democrat", "Republican"}

# put a row with notes first (sparse-column guess_max issue: total_votes/concurrent_special/notes typed near the top)
out["_o"] = out.notes.isna().astype(int)
out = out.sort_values(["_o", "state", "office", "office_district", "candidate"], kind="stable").drop(columns="_o")
# Sort: notes row first is enough; then natural state/office order
first = out.iloc[[0]]
rest = out.iloc[1:].sort_values(["state", "office", "office_district", "candidate", "party_original"], kind="stable")
out = pd.concat([first, rest], ignore_index=True)
out.to_csv(OUT + "state_leg_2024_part_a.csv", index=False)
print("rows written:", len(out))

# ---------------------------------------------------------------- statewide shares per chamber / office (fusion lines to candidate's major party)
def prim(g):
    sp = set(g.party_simplified)
    if "Democrat" in sp and "Republican" in sp:
        return "Cross-nominated"
    if "Democrat" in sp:
        return "Democrat"
    if "Republican" in sp:
        return "Republican"
    return "Other"


out["dr_label"] = out.party_original.fillna("").str.lower().str.contains("dem") & out.party_original.fillna("").str.lower().str.contains("rep")
g = out.groupby(["state", "office", "office_district", "candidate"])
pp = g.apply(lambda x: "Cross-nominated" if (x.dr_label.any() or prim(x) == "Cross-nominated") else prim(x)).rename("primary").reset_index()
out2 = out.merge(pp, on=["state", "office", "office_district", "candidate"])
sh = out2.groupby(["state", "office", "primary"]).votes.sum().unstack(fill_value=0)
sh["total"] = sh.sum(axis=1)
for c in ["Democrat", "Republican", "Other", "Cross-nominated"]:
    if c not in sh:
        sh[c] = 0
    sh[c + "_pct"] = (100 * sh[c] / sh.total).round(2)
cnt = out2.groupby(["state", "office"]).agg(contests=("office_district", "nunique"), rows=("candidate", "size"),
                                            na_contests=("total_votes", lambda x: 0))
na_c = out2[out2.votes.isna()].groupby(["state", "office"]).office_district.nunique()
cnt["na_contests"] = na_c.reindex(cnt.index).fillna(0).astype(int)
sh = cnt.join(sh)
sh.to_csv(OUT + "checks/statewide_shares.csv")
print(sh[["contests", "rows", "na_contests", "total", "Democrat_pct", "Republican_pct", "Other_pct", "Cross-nominated_pct"]].to_string())

# ---------------------------------------------------------------- cross-nominee detection (same rule the R code uses)
xn = out2[out2.primary == "Cross-nominated"]
xn.to_csv(OUT + "checks/cross_nominees_detected.csv", index=False)
print(xn.groupby(["state", "office"]).candidate.nunique())
