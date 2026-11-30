"""Shared helpers for the 2024 structural audit (adapted from returns_audit_2026-11-29/scripts/common.py).

Paths are relative to the repo root, found from this file's location; set AUDIT_REPO to override.
Run any script from anywhere with the neuro env:  python -I scripts/<name>.py
"""
import os, re, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent
REPO = Path(os.environ.get("AUDIT_REPO", HERE.parents[3]))
ER = REPO / "data/Benchmarks/Election Returns"
MISC = REPO / "data/misc."
OUT = AUDIT / "out"; OUT.mkdir(exist_ok=True)
CACHE = Path(os.environ.get("AUDIT_CACHE", AUDIT / "cache")); CACHE.mkdir(exist_ok=True)

FILES = {
    "sl24": ER / "State_Legislative_and_Constitutional_Offices_2024.xlsx",
    "sl": ER / "State_Legislative_and_Constitutional_Offices_2006_2023.xlsx",
    "house24": ER / "US_House_Returns_2024.xlsx",
    "senate24": ER / "US_Senate_Returns_2024.xlsx",
    "gov24": ER / "Governor_Returns_2024.xlsx",
    "pres24": ER / "President_Returns_2024.xlsx",
}

def load(k):
    """Read a returns file once; xrow = the Excel row number (header = row 1)."""
    p = CACHE / f"{k}.pkl"
    src = FILES[k]
    if p.exists() and p.stat().st_mtime > src.stat().st_mtime:
        return pd.read_pickle(p)
    df = pd.read_excel(src)
    df.insert(0, "xrow", range(2, len(df) + 2))
    df.to_pickle(p)
    return df

WI_RE = re.compile(r"write|scatter|all others|^others?$|miscellaneous|w/i|unassigned|not assigned|^misc", re.I)
NV_RE = re.compile(r"\bblank|under ?votes?|over ?votes?|spoil|\bvoid\b|none of th|over/under|exhaust|reject|^total|total votes|ballots cast|"
                   r"times (counted|cast)|registered|turnout|precinct|^votes$|invalid|\bnull\b|^empty|no candidate|no vote|^nota$|"
                   r"not qualified|defective|cancel|uncounted|provisional|absentee|early vot|election day", re.I)
RACE = {"State House": "ST_REP_PARTY_rc", "State Senate": "ST_SENATOR_PARTY_rc",
        "Attorney General": "AG_PARTY_rc", "Secretary of State": "SECSTATE_PARTY_rc"}
VAR = {"State House": "State Representative", "State Senate": "State Senator",
       "Attorney General": "Attorney General", "Secretary of State": "Secretary of State"}

def prep(k="sl24"):
    d = load(k).copy()
    d["year"] = pd.to_datetime(d.election_date).dt.year
    d["cand"] = d.candidate.astype(str)
    d["po"] = d.party_original.astype(str)
    d["wi"] = d.cand.str.contains(WI_RE) | d.po.str.contains(WI_RE) | d.party_simplified.astype(str).eq("Write-In")
    return d

def mixed():
    return pd.read_excel(MISC / "mixed_in_special_election_candidates.xlsx")

def skips():
    s = pd.read_excel(MISC / "skip_conditions_final.xlsx"); s = s[s["Skip?"] == True]
    return set(zip(s.State.str.upper(), s.Year.astype(int), s.Race))

def analysis_rows(d):
    """Rows the analysis uses: analysisHQ.Rmd anti-joins the mixed-in list on (state, office_district, candidate, year)
    (state added to the key on Nov 29, 2026, commit a3a8693)."""
    m = mixed(); key = set(zip(m.state, m.office_district, m.candidate, m.year.astype(int)))
    flag = np.array([(s, a, b, c) in key for s, a, b, c in zip(d.state, d.office_district, d.candidate, d.year)])
    return d[~flag]

_USED = None
def used_map():
    """(state, 2024, office) -> True when the paper reports a 2024 party benchmark for it
    (most_specific.xlsx has a non-missing Benchmark for the unweighted party row)."""
    global _USED
    if _USED is None:
        m = pd.read_excel(REPO / "tables_and_figures/input_tables/most_specific.xlsx")
        m = m[(m.Year == 2024) & (m.Specificity == "Party") & (m.Weighting_Method == "CES-Unweighted") & m.Benchmark.notna()]
        inv = {v: k for k, v in VAR.items()}
        _USED = {(s.title(), 2024, inv[v]): True for s, v in zip(m.State, m.Variable) if v in inv}
    return _USED

def used(s, y, o):
    return bool(used_map().get((s, y, o), False))

def party3(ps):
    return np.where(ps == "Democrat", "D", np.where(ps == "Republican", "R", "O"))

def primary_party(d):
    """Fusion rule as in make_bp_prop_table: a candidate (exact string, within contest) with any D line is D, any R line is R;
    D+R cross-nominees take the party set in cross_nominee_party.xlsx, else Other."""
    d = d.copy(); d["P"] = party3(d.party_simplified.astype(str).values)
    pol = d.po.str.lower(); d["drl"] = pol.str.contains("dem") & pol.str.contains("rep") & d.party_original.notna()
    g = d.groupby(["year", "state", "office_district", "district", "candidate"], dropna=False)
    anyD = g.P.transform(lambda s: (s == "D").any()); anyR = g.P.transform(lambda s: (s == "R").any()); anyX = g.drl.transform("any")
    cross = (anyD & anyR) | anyX
    d["PP"] = np.where(cross, "X", np.where(anyD, "D", np.where(anyR, "R", "O")))
    x = pd.read_excel(MISC / "cross_nominee_party.xlsx")
    am = {(r.state.upper(), int(r.year), r.office_district, r.candidate): r.assigned_party for r in x.itertuples()}
    asg = pd.Series([am.get((s.upper(), y, od, c)) for s, y, od, c in zip(d.state, d.year, d.office_district, d.candidate)],
                    index=d.index).map({"Democrat": "D", "Republican": "R"})
    d["PP"] = np.where((d.PP == "X") & asg.notna(), asg, d.PP); d["PP"] = np.where(d.PP == "X", "O", d.PP)
    return d

def chamber_shares(d):
    d = primary_party(d)
    t = d.groupby(["state", "year", "office", "PP"]).votes.sum().unstack(fill_value=0)
    for c in "DRO":
        if c not in t: t[c] = 0
    t["T"] = t.D + t.R + t.O
    for c in "DRO": t[c.lower() + "_pct"] = 100 * t[c] / t["T"]
    return t.reset_index()

_A = None
def A():
    global _A
    if _A is None: _A = analysis_rows(prep("sl24"))
    return _A

def effect(s, o, remove=(), add=None, set_votes=None, y=2024):
    """Share change (points) in a 2024 chamber from removing xrows, adding {party: votes}, or setting {xrow: votes}."""
    x = primary_party(A()[(A().state == s) & (A().year == y) & (A().office == o)])
    def sh(z):
        T = z.votes.sum(); return {p: 100 * z.loc[z.PP == p, "votes"].sum() / T for p in "DRO"}
    cur = sh(x)
    z = x[~x.xrow.isin(list(remove))].copy()
    if set_votes:
        for r, v in set_votes.items(): z.loc[z.xrow == r, "votes"] = v
    if add:
        z = pd.concat([z, pd.DataFrame([{"PP": p, "votes": v} for p, v in add.items()])])
    new = sh(z)
    return "D %+.2f, R %+.2f, Other %+.2f (D %.2f->%.2f, R %.2f->%.2f)" % (
        new["D"] - cur["D"], new["R"] - cur["R"], new["O"] - cur["O"], cur["D"], new["D"], cur["R"], new["R"])

SUFFIX = {"jr", "sr", "ii", "iii", "iv", "v", "jr.", "sr."}
def surname(c):
    c = str(c).strip().strip(",").strip()
    c = re.sub(r"\(.*?\)", "", c); c = re.sub(r'"[^"]*"', "", c)
    if "," in c: c = c.split(",", 1)[0]
    toks = [t for t in re.split(r"[\s\.]+", c.lower()) if t and t.strip(".") not in SUFFIX]
    return re.sub(r"[^a-z\-']", "", toks[-1]) if toks else ""

def normname(c):
    c = str(c).lower(); c = re.sub(r'\(.*?\)|"[^"]*"', "", c)
    toks = [t for t in re.split(r"[^a-z]+", c) if t and t not in SUFFIX and len(t) > 1]
    return " ".join(sorted(toks))

ORD = re.compile(r"(\d+)(st|nd|rd|th)\b")
def normdist(od, state=""):
    s = str(od).lower().replace(str(state).lower(), " ")
    s = ORD.sub(r"\1", s)
    for w in ["state house of representatives", "house of representatives", "house of delegates", "state representative", "state senator",
              "state senate", "representative in state legislature", "state assembly", "assembly district", "assembly", "representative",
              "senate", "senator", "house", "delegate", "legislative district", "district", "dist.", "dist", "county", "position", "seat",
              "rep.", "state", "in", "legislature", "the", "of", "sen.", "no.", "rep", "sen", "no", "sd", "hd", "ld", "general court",
              "floterial", "member"]:
        s = re.sub(r"\b" + re.escape(w) + r"\b", " ", s)
    s = re.sub(r"\b0+(\d)", r"\1", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def save(df, name, k="sl24"):
    df.to_csv(OUT / f"{k}_{name}.csv", index=False)
    return len(df)

COLS = ["xrow", "state", "office", "office_district", "district", "candidate", "party_original", "party_simplified", "votes",
        "total_votes", "special_election", "notes"]
