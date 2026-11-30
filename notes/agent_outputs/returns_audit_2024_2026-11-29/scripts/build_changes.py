"""Build the cell-level list of verified changes (both official readings agree, or the reconciling read settled it),
with the share effect of each. Nothing is written to the data files.

usage: python -I build_changes.py <SCR/v24> <out_csv>
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import compare as C
from common24 import *

V = pathlib.Path(sys.argv[1]); OUTF = sys.argv[2]
PARTY = {"dem": "D", "democrat": "D", "democratic": "D", "d": "D", "rep": "R", "republican": "R", "r": "R",
         "con": "CON", "conservative": "CON", "crv": "CON", "wor": "WF", "wf": "WF", "working families": "WF", "wfp": "WF",
         "cs": "CS", "common sense": "CS", "lar": "LAR", "lap": "LAR", "lip": "LAR", "larouche": "LAR",
         "independent": "IND", "ind": "IND", "independent party": "IND", "cgg": "CGG", "gre": "GRE", "green": "GRE"}
def pkey(p):
    s = str(p).strip().lower().replace(" party", "")
    return PARTY.get(s, s)

def lines(path, state, office, did):
    r = pd.read_csv(path, dtype=str, keep_default_na=False)
    if "line_type" not in r:   # the reconciling read: keep the final recount version only
        r = r[r.document.str.contains("RECOUNT")].copy()
        r["state"] = r.state.map({"SC": "South Carolina", "NM": "New Mexico"})
        r["line_type"] = np.where(r.candidate.str.contains("Write", case=False), "writein_total", "candidate")
    r = r[(r.state == state) & (r.office == office) & (r.district_id.map(C.did_norm) == did)]
    r = r[r.line_type.isin(["candidate", "writein_named", "writein_total"])].copy()
    r["v"] = pd.to_numeric(r.votes.str.replace(",", ""), errors="coerce")
    return r

# (file key, state, office, our district selector, official source csv, basis)
P = lambda *a: str(V.joinpath(*a))
SPEC = [
    ("sl24", "South Dakota", "State House", "15", P("verifier", "SD", "official_lines.csv"), "SD Election Returns booklet 'Legislative Recounts' p.44 and Minnehaha County Certificate of Recount (Nov 21, 2024); proposer and verifier"),
    ("sl24", "Vermont", "State House", "bennington 1", P("verifier", "VT", "official_lines.csv"), "VT SOS 2024 recount results workbook; proposer and verifier"),
    ("sl24", "Vermont", "State House", "windsor 3", P("verifier", "VT", "official_lines.csv"), "VT SOS 2024 recount results workbook; proposer and verifier"),
    ("sl24", "South Carolina", "State Senate", "29", P("reconcile", "reconcile_lines.csv"), "SC SEC ENR '2024 Statewide General Election RECOUNT' (election 122917, v355190), certified by the State Board of Canvassers Nov 15, 2024; proposer and reconciling read"),
    ("sl24", "New York", "State Senate", "5", P("verifier", "NY", "official_lines.csv"), "NYSBOE amended certification (Nassau amendment 1/7/2025; Nassau BOE official report); verifier; proposer flagged the same gap"),
    ("sl24", "New York", "State Senate", "6", P("verifier", "NY", "official_lines.csv"), "as NY SD5"),
    ("sl24", "New York", "State Senate", "9", P("verifier", "NY", "official_lines.csv"), "as NY SD5 (state county cell 40,422 is an entry error; Nassau BOE report prints 70,422 = 70,405 + 17)"),
    ("sl24", "New York", "State House", "14", P("verifier", "NY", "official_lines.csv"), "as NY SD5"),
    ("sl24", "New Mexico", "State House", "57", P("reconcile", "reconcile_lines.csv"), "NM SOS '2024 General RECOUNT' results (eid 2886, updated 12/12/2024); verifier and reconciling read"),
    ("gov24", "North Carolina", "Governor", "statewide", P("verifier", "statewide", "official_lines.csv"), "NCSBE certification of Nov 26, 2024; proposer and verifier"),
    ("senate24", "Connecticut", "US Senate", "statewide", P("verifier", "us_senate", "official_lines.csv"), "CT Statement of Vote certified Nov 27, 2024; proposer and verifier"),
    ("senate24", "New York", "US Senate", "statewide", P("verifier", "us_senate", "official_lines.csv"), "NYSBOE amended certification (revisions through 1/21/2025); proposer and verifier"),
    ("house24", "New York", "US House", "3", P("verifier", "us_house_NY_CT", "official_lines.csv"), "NYSBOE certification amended 12.11.2024; NY/CT House proposer and verifier"),
    ("house24", "New York", "US House", "4", P("verifier", "us_house_NY_CT", "official_lines.csv"), "as NY-3 (Gillen DEM line 190,602 per amended workbook formula and NYSBOE ElectionStats)"),
    ("house24", "New York", "US House", "21", P("verifier", "us_house_NY_CT", "official_lines.csv"), "as NY-3 (Lewis County CON/WOR swap corrected)"),
    ("house24", "New York", "US House", "23", P("verifier", "us_house_NY_CT", "official_lines.csv"), "as NY-3 (Allegany County revision)"),
    ("house24", "Connecticut", "US House", "2", P("verifier", "us_house_NY_CT", "official_lines.csv"), "CT Statement of Vote certified Nov 27, 2024; NY/CT House proposer and verifier"),
    ("house24", "Connecticut", "US House", "5", P("verifier", "us_house_NY_CT", "official_lines.csv"), "as CT-2"),
]
o = C.ours()
rows = []
for fk, st, off, did, src, basis in SPEC:
    O = o[(o.src_file == fk) & (o.state == st) & (o.office == off) & (o.did == C.did_norm(did))].copy()
    R = lines(src, st, off, C.did_norm(did))
    if fk != "sl24":
        f = load(fk); O = O.merge(f[["xrow", "party_detailed"]], on="xrow", how="left"); O["party_key"] = O.party_detailed.map(pkey)
    else:
        O["party_key"] = O.party_original.map(pkey)
    R["party_key"] = R.party.map(pkey); R["nk"] = R.candidate.map(C.nkey)
    for orow in O.itertuples():
        cand = R[[C.name_match(C.nkey(orow.candidate), k) for k in R.nk]]
        if len(cand) > 1: cand = cand[cand.party_key == orow.party_key] if (cand.party_key == orow.party_key).any() else cand
        if orow.wi and len(cand) == 0:   # aggregate write-in row (Scattering, Write-ins)
            cand = R[R.line_type == "writein_total"]
        if len(cand) != 1:
            rows.append(dict(file=fk, state=st, office=off, district=did, xrow=orow.xrow, candidate=orow.candidate, party=orow.party_key,
                             old=orow.votes, new=None, note=f"no unique official line ({len(cand)})", basis=basis)); continue
        nv = cand.v.iloc[0]
        if pd.notna(nv) and nv != orow.votes:
            rows.append(dict(file=fk, state=st, office=off, district=did, xrow=orow.xrow, candidate=orow.candidate, party=orow.party_key,
                             old=orow.votes, new=nv, note="", basis=basis))
X = pd.DataFrame(rows)
# share effects
def contest_share(fk, st, off, did, changes):
    O = o[(o.src_file == fk) & (o.state == st) & (o.office == off)]
    if fk != "sl24": O = O[O.did == C.did_norm(did)]
    O = O.copy(); ch = {r.xrow: r.new for r in changes.itertuples() if pd.notna(r.new)}
    # fusion rule: every line of a candidate counts for the candidate's major party (any D line -> D, any R line -> R)
    O["nk"] = O.candidate.map(C.nkey)
    prim = O.groupby("nk").pc.agg(lambda s: "D" if (s == "D").any() and not (s == "R").any() else ("R" if (s == "R").any() and not (s == "D").any() else s.iloc[0]))
    O["pc"] = [prim[k] if pc != "W" else pc for k, pc in zip(O.nk, O.pc)]
    def sh(z): T = z.votes.sum(); return {p: 100 * z.loc[z.pc == p, "votes"].sum() / T for p in "DR"}
    a = sh(O); O["votes"] = [ch.get(x, v) for x, v in zip(O.xrow, O.votes)]; b = sh(O)
    return "D %+.3f, R %+.3f (D %.3f->%.3f, R %.3f->%.3f)" % (b["D"] - a["D"], b["R"] - a["R"], a["D"], b["D"], a["R"], b["R"])
eff = []
for (fk, st, off, did), g in X.groupby(["file", "state", "office", "district"]):
    if fk == "sl24":
        e = effect(st, off, set_votes={r.xrow: r.new for r in g.itertuples() if pd.notna(r.new)})
        unit = f"{st} {off} chamber"
    else:
        e = contest_share(fk, st, off, did, g); unit = f"{st} {off} {did} contest (D/R share of all votes)"
    eff.append(dict(file=fk, state=st, office=off, district=did, effect_unit=unit, share_effect=e, used=used(st, 2024, off) if off in RACE else ""))
E = pd.DataFrame(eff)
X = X.merge(E, on=["file", "state", "office", "district"], how="left")
X.to_csv(OUTF, index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 70)
print(X[["file", "state", "office", "district", "xrow", "candidate", "party", "old", "new", "note"]].to_string())
print(E.to_string())
