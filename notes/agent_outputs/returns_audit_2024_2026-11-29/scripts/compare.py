"""Step 2: compare blind official readings (proposer or verifier) with our 2024 files, contest by contest.

usage: python -I compare.py <readings_root> <out_prefix>
  readings_root: folder with one subfolder per state (or 'statewide', 'us_senate', 'us_house'), each holding official_lines.csv
Writes <out_prefix>_district_comparison.csv and <out_prefix>_candidate_comparison.csv.

Comparison unit = contest (state, office, district_id). Within a contest, candidates are compared on total votes summed over
their party lines (fusion), and on primary party (D if any D line, R if any R line, X if both; else O), which is what the
share computation uses. Write-in lines are compared separately (write-ins are handled by the separate write-in pass).
"""
import sys, pathlib, glob, difflib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common24 import *

ROOT = pathlib.Path(sys.argv[1]); PREFIX = sys.argv[2]

# ---------------- district ids
def did_norm(s):
    s = str(s).strip().lower().replace("&", "and")
    s = re.sub(r"\bdistrict\b|\bdist\.?\b|\bno\.?\b", " ", s)
    s = re.sub(r"\bposition\s*", "", s); s = re.sub(r"\bpos\.?\s*", "", s)
    s = re.sub(r"\bseat\s*", "", s)
    s = re.sub(r"\s*-\s*", "-", s); s = re.sub(r"[^a-z0-9\- ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b0+(\d)", r"\1", s)
    s = re.sub(r"^(\d+) ([a-z])$", r"\1\2", s)       # "26 a" -> "26a"
    return s

def our_did(state, office, od):
    od = str(od)
    if office in ("Attorney General", "Secretary of State", "Governor", "US Senate"): return "statewide"
    m = re.search(r"District (\d+)-Position (\d)", od)
    if m: return f"{m.group(1)}-{m.group(2)}"
    if state == "New Hampshire" and office == "State House": return od.split("Representatives", 1)[1]
    if state == "Vermont":
        x = re.sub(r"^Vermont (House of Representatives|State Senate) ", "", od); return re.sub(r" District$", "", x)
    if state == "Massachusetts":
        x = re.sub(r"^Massachusetts (House of Representatives|State Senate) ", "", od); return re.sub(r" District$", "", x)
    if state == "New York":
        m = re.search(r"(\d+)(st|nd|rd|th) (Assembly|Senate) District", od)
        if m: return m.group(1)
    if state == "Alaska" and office == "State Senate":
        m = re.search(r"District ([A-T])\b", od)
        if m: return m.group(1)
    m = re.search(r"District\s+(\d+[A-Za-z]?)\b", od)
    if m: return m.group(1)
    return od

# ---------------- parties
def pclass(p, line_type="candidate"):
    s = str(p).strip().lower()
    if line_type.startswith("writein") or re.search(r"write", s): return "W"
    d = bool(re.search(r"\bdem|democrat|\bdfl\b|^d$|^d/|/d$|\bd\b", s)); r = bool(re.search(r"\brep|republican|\bgop\b|^r$|^r/|/r$|\br\b", s))
    if d and r: return "X"
    return "D" if d else ("R" if r else "O")

def primary(classes):
    c = set(classes) - {"W"}
    if "D" in c and "R" in c or "X" in c: return "X"
    return "D" if "D" in c else ("R" if "R" in c else ("O" if c else "W"))

# ---------------- our rows
def ours():
    sl = prep("sl24")
    sl = analysis_rows(sl)
    o = sl[["xrow", "state", "office", "office_district", "candidate", "party_original", "party_simplified", "votes", "wi"]].copy()
    o["src_file"] = "sl24"
    fed = []
    for k, off in [("gov24", "Governor"), ("senate24", "US Senate"), ("house24", "US House")]:
        f = load(k).copy()
        f["state"] = f.state.astype(str).str.title().str.replace(" Of ", " of ")
        f["office"] = off
        f["office_district"] = f.district.astype(str) if off == "US House" else np.where(f.special.eq(True), "special", "statewide")
        f["party_original"] = f.party_detailed; f["votes"] = f.candidatevotes
        f["party_simplified"] = f.party_simplified.map({"DEM": "Democrat", "REP": "Republican"}).fillna("Other")
        f["wi"] = f.writein.eq(True) | f.candidate.astype(str).str.contains(WI_RE)
        f["src_file"] = k
        fed.append(f[["xrow", "state", "office", "office_district", "candidate", "party_original", "party_simplified", "votes", "wi", "src_file"]])
    o = pd.concat([o] + fed, ignore_index=True)
    o["did"] = [did_norm(od if f != "sl24" else our_did(s, of, od)) if f != "house24" else did_norm(od)
                for s, of, od, f in zip(o.state, o.office, o.office_district, o.src_file)]
    o["pc"] = [("W" if w else {"Democrat": "D", "Republican": "R"}.get(ps, "O")) for ps, w in zip(o.party_simplified, o.wi)]
    po = o.party_original.astype(str).str.lower()
    o.loc[po.str.contains("dem") & po.str.contains("rep"), "pc"] = "X"
    o["nonvote"] = o.candidate.astype(str).str.contains(NV_RE) & ~o.candidate.astype(str).str.contains(r"(?i)blanken|blankenb")
    return o

# ---------------- names
def nkey(c):
    return normname(re.sub(r"['’`]", "", str(c)))
def name_match(a, b):
    if a == b: return True
    ta, tb = set(a.split()), set(b.split())
    if not ta or not tb: return False
    if ta <= tb or tb <= ta: return True                     # surname-only or missing middle name
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.85

# ---------------- readings
def readings():
    fs = sorted(glob.glob(str(ROOT / "*" / "official_lines.csv")))
    r = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False).assign(reader_dir=pathlib.Path(f).parent.name) for f in fs], ignore_index=True)
    r["votes_n"] = pd.to_numeric(r.votes.str.replace(",", ""), errors="coerce")
    r["did"] = [did_norm("special" if (o == "US Senate" and str(sp).upper() == "TRUE") else d) for d, o, sp in zip(r.district_id, r.office, r.is_special)]
    r["ltype"] = r.line_type.str.strip().str.lower()
    r["pc"] = [pclass(p, lt) for p, lt in zip(r.party, r.ltype)]
    return r

def compare(o, r):
    rows, crow = [], []
    keys = set(zip(r.state, r.office, r.did))
    read_chambers = set(zip(r.state, r.office))
    # our contests in chambers that were read (US House: only the sampled districts)
    okeys = {(s, f, d) for s, f, d in zip(o.state, o.office, o.did) if (s, f) in read_chambers and f != "US House"}
    for st, off, did in sorted(keys | okeys):
        R = r[(r.state == st) & (r.office == off) & (r.did == did)]
        O = o[(o.state == st) & (o.office == off) & (o.did == did)]
        Rc = R[R.ltype.isin(["candidate", "writein_named"])].copy(); Rw = R[R.ltype.isin(["writein_total"])]
        Oc = O[~O.wi & ~O.nonvote].copy(); Ow = O[O.wi]
        # named write-ins: compare with our write-in rows by name first
        base = dict(state=st, office=off, district_id=did, our_label="|".join(sorted(set(O.office_district.astype(str)))),
                    official_label="|".join(sorted(set(R.district_printed))), official_source="|".join(sorted(set(R.source_url)))[:300],
                    official_total=next((x for x in R.printed_total if str(x).strip()), ""),
                    our_votes=O.votes.sum(), official_votes=R[R.ltype.isin(["candidate", "writein_named", "writein_total"])].votes_n.sum(),
                    our_rows=len(O), official_lines=len(R), used=used(st, 2024, off) if off in RACE else "")
        if len(R) == 0: rows.append(dict(base, status="extra_in_ours", detail="contest in our file, not in the official reading")); continue
        if len(O) == 0:
            novotes = R.votes_n.isna().all()
            rows.append(dict(base, status="missing_in_ours", detail="no votes printed in official" if novotes else "official contest not in our file")); continue
        # candidate level
        Rg = Rc.assign(nk=Rc.candidate.map(nkey), wl=Rc.ltype.eq("writein_named")).groupby(["nk", "wl"]).agg(
            votes=("votes_n", lambda s: s.sum(min_count=1)), pcs=("pc", list), name=("candidate", "first"), lt=("ltype", "first")).reset_index()
        Og = Oc.assign(nk=Oc.candidate.map(nkey)).groupby("nk").agg(votes=("votes", lambda s: s.sum(min_count=1)), pcs=("pc", list),
                                                                        name=("candidate", "first"), xrows=("xrow", lambda s: ";".join(map(str, s)))).reset_index()
        # also our write-in rows that are named (could match official writein_named)
        Own = Ow[~Ow.candidate.astype(str).str.fullmatch(r"(?i)\s*(write[- ]?ins?|scattering|scattered|all others|miscellaneous|misc\.?|write-in.*|other write-ins|writein)\s*\.?")]
        Wn = Own.assign(nk=Own.candidate.map(nkey)).groupby("nk").agg(votes=("votes", "sum"), pcs=("pc", list), name=("candidate", "first"),
                                                                       xrows=("xrow", lambda s: ";".join(map(str, s)))).reset_index()
        Og_all = pd.concat([Og.assign(kind="cand"), Wn.assign(kind="wi_named")], ignore_index=True)
        used_o = set(); issues = []
        for rr in Rg.itertuples():
            same = "wi_named" if rr.wl else "cand"
            cand = [i for i, oo in Og_all.iterrows() if i not in used_o and oo.kind == same and name_match(rr.nk, oo.nk)]
            cand = cand or [i for i, oo in Og_all.iterrows() if i not in used_o and name_match(rr.nk, oo.nk)]
            if not cand:
                cand = [i for i, oo in Og_all.iterrows() if i not in used_o and pd.notna(rr.votes) and oo.votes == rr.votes]
                how = "votes_only"
            else: how = "name"
            if not cand:
                kind = "writein_named_missing" if rr.lt == "writein_named" else "candidate_missing_in_ours"
                issues.append(kind); crow.append(dict(base, status=kind, candidate=rr.name, official_votes_c=rr.votes, official_party=primary(rr.pcs)))
                continue
            i = cand[0]; oo = Og_all.loc[i]; used_o.add(i)
            pv, ov = rr.votes, oo.votes
            vdiff = (pd.isna(pv) != pd.isna(ov)) or (pd.notna(pv) and pd.notna(ov) and abs(pv - ov) > 0)
            pdiff = primary(rr.pcs) != primary(oo.pcs) and not (rr.lt == "writein_named" or oo.kind == "wi_named")
            ndiff = how == "votes_only"
            st_c = "match" if not (vdiff or pdiff or ndiff) else "+".join([x for x, f in [("votes", vdiff), ("party", pdiff), ("name", ndiff)] if f])
            if st_c != "match": issues.append(("writein_" if (rr.lt == "writein_named" or oo.kind == "wi_named") else "") + st_c)
            crow.append(dict(base, status=st_c, candidate=rr.name, our_candidate=oo["name"], official_votes_c=pv, our_votes_c=ov,
                             official_party=primary(rr.pcs), our_party=primary(oo.pcs), xrows=oo.xrows, match_kind=oo.kind))
        for i, oo in Og_all.iterrows():
            if i not in used_o:
                kind = "writein_named_extra" if oo.kind == "wi_named" else "candidate_extra_in_ours"
                issues.append(kind); crow.append(dict(base, status=kind, our_candidate=oo["name"], our_votes_c=oo.votes, our_party=primary(oo.pcs), xrows=oo.xrows))
        # aggregate write-ins
        rw = Rw.votes_n.sum(min_count=1); ow = Ow[~Ow.index.isin(Own.index)].votes.sum(min_count=1)
        if not ((pd.isna(rw) and pd.isna(ow)) or (pd.notna(rw) and pd.notna(ow) and rw == ow)):
            issues.append("writein_total_diff")
        core = [x for x in issues if not str(x).startswith("writein")]
        status = "matches" if not issues else ("differs" if core else "differs_writein_only")
        rows.append(dict(base, status=status, detail=";".join(sorted(set(map(str, issues)))), official_writein_total=rw, our_writein_total=ow))
    return pd.DataFrame(rows), pd.DataFrame(crow)

if __name__ == "__main__":
    o = ours(); r = readings()
    dc, cc = compare(o, r)
    dc.to_csv(f"{PREFIX}_district_comparison.csv", index=False); cc.to_csv(f"{PREFIX}_candidate_comparison.csv", index=False)
    print(dc.groupby(["state", "office", "status"]).size().unstack(fill_value=0).to_string())
    print(dc.status.value_counts().to_string())
