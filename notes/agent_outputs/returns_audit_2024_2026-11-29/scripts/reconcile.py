"""Three-way check for the contests the verifier re-read: verifier vs our file, and verifier vs proposer.

usage: python -I reconcile.py <proposer_root> <verifier_root> <verify_lists_dir> <out_prefix>
Writes <out_prefix>_verifier_agreement.csv (one row per verified contest) and <out_prefix>_verifier_candidates.csv.
Agreement = the proposer's and the verifier's candidate totals (summed over party lines) and primary parties are identical,
and both readings list the same candidates. Write-in lines are compared separately.
"""
import sys, pathlib, glob
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import compare as C
from common24 import *

P, V, L, PREFIX = map(pathlib.Path, sys.argv[1:5])
def load_root(root, dirs):
    fs = [root / d / "official_lines.csv" for d in dirs if (root / d / "official_lines.csv").exists()]
    r = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False).assign(reader_dir=f.parent.name) for f in fs], ignore_index=True)
    # drop lines a reader recorded only for context: votes from another election date (e.g. OK June primaries),
    # and superseded versions the reader marked as such (e.g. SD Senate 17 booklet figure, SC SD29 original count)
    keep = ~(r.doc_date.astype(str).str.startswith("2024-06") | r.doc_date.astype(str).str.startswith("2024-08") |
             r.reader_note.str.contains(r"not (?:the )?Nov(?:ember)? 5|VERSION B|superseded", case=False, na=False))
    r = r[keep].copy()
    r["votes_n"] = pd.to_numeric(r.votes.str.replace(",", ""), errors="coerce")
    r["did"] = [C.did_norm("special" if (o == "US Senate" and str(sp).upper() == "TRUE") else d) for d, o, sp in zip(r.district_id, r.office, r.is_special)]
    r["ltype"] = r.line_type.str.strip().str.lower(); r["pc"] = [C.pclass(p, lt) for p, lt in zip(r.party, r.ltype)]
    return r
dirs = sorted(p.name for p in V.iterdir() if (p / "official_lines.csv").exists())
lists = pd.concat([pd.read_csv(L / f"{d}.csv", dtype=str).assign(ST=d) for d in dirs if (L / f"{d}.csv").exists()], ignore_index=True)
lists["did"] = lists.district_id.map(C.did_norm)
pr, vr = load_root(P, dirs), load_root(V, dirs)
o = C.ours()
def cands(R):
    Rc = R[R.ltype.isin(["candidate", "writein_named"])]
    g = Rc.assign(nk=Rc.candidate.map(C.nkey), wl=Rc.ltype.eq("writein_named")).groupby(["nk", "wl"]).agg(
        votes=("votes_n", lambda s: s.sum(min_count=1)), pcs=("pc", list), name=("candidate", "first")).reset_index()
    g["pp"] = g.pcs.map(C.primary)
    w = R[R.ltype.eq("writein_total")].votes_n.sum(min_count=1)
    return g, w
rows, crow = [], []
for r in lists.itertuples():
    k = (r.state, r.office, r.did)
    Pr = pr[(pr.state == r.state) & (pr.office == r.office) & (pr.did == r.did)]
    Vr = vr[(vr.state == r.state) & (vr.office == r.office) & (vr.did == r.did)]
    if r.state == "Massachusetts":   # the proposer also recorded an off-date (March) special in 6th Worcester; compare November only
        Pr = Pr[~((Pr.is_special.str.upper() == "TRUE") & Pr.special_note.str.contains("2024-03|March", case=False, na=False))]
        Vr = Vr[~((Vr.is_special.str.upper() == "TRUE") & Vr.special_note.str.contains("2024-03|March", case=False, na=False))]
    pg, pw = cands(Pr); vg, vw = cands(Vr)
    # candidate pairing proposer<->verifier by name
    used = set(); issues = []
    for v in vg.itertuples():
        m = [i for i, p in pg.iterrows() if i not in used and p.wl == v.wl and C.name_match(v.nk, p.nk)] or \
            [i for i, p in pg.iterrows() if i not in used and C.name_match(v.nk, p.nk)]
        if not m:
            issues.append("verifier_only_candidate"); crow.append(dict(state=r.state, office=r.office, district_id=r.district_id, verifier_candidate=v.name, verifier_votes=v.votes, status="verifier_only")); continue
        i = m[0]; used.add(i); p = pg.loc[i]
        same_v = (pd.isna(v.votes) and pd.isna(p.votes)) or (pd.notna(v.votes) and pd.notna(p.votes) and v.votes == p.votes)
        same_p = v.pp == p.pp or v.wl
        st = "agree" if same_v and same_p else ("votes_differ" if not same_v else "party_differs")
        if st != "agree": issues.append(st)
        crow.append(dict(state=r.state, office=r.office, district_id=r.district_id, verifier_candidate=v.name, proposer_candidate=p["name"],
                         verifier_votes=v.votes, proposer_votes=p.votes, verifier_party=v.pp, proposer_party=p.pp, status=st))
    for i, p in pg.iterrows():
        if i not in used:
            issues.append("proposer_only_candidate"); crow.append(dict(state=r.state, office=r.office, district_id=r.district_id, proposer_candidate=p["name"], proposer_votes=p.votes, status="proposer_only"))
    wi_agree = (pd.isna(pw) and pd.isna(vw)) or (pd.notna(pw) and pd.notna(vw) and pw == vw)
    core = [x for x in issues]
    rows.append(dict(state=r.state, office=r.office, district_id=r.district_id, reason=r.reason, verifier_found=len(Vr) > 0, proposer_found=len(Pr) > 0,
                     agreement="agree" if (len(Vr) and not core) else ("not_read_by_verifier" if not len(Vr) else "disagree"),
                     detail=";".join(sorted(set(core))), writein_total_agree=wi_agree, proposer_writein_total=pw, verifier_writein_total=vw,
                     verifier_status="|".join(sorted(set(Vr.certified_status))), verifier_source="|".join(sorted(set(Vr.source_url)))[:250]))
A = pd.DataFrame(rows); CC = pd.DataFrame(crow)
# verifier vs ours, on the verified contests only
vc_d, vc_c = C.compare(o, vr)
vc_d = vc_d.merge(lists[["state", "office", "did"]].rename(columns={"did": "district_id"}), on=["state", "office", "district_id"])
A = A.merge(vc_d[["state", "office", "district_id", "status", "detail"]].rename(columns={"status": "verifier_vs_ours", "detail": "verifier_vs_ours_detail"}),
            left_on=["state", "office", A.district_id.map(C.did_norm)], right_on=["state", "office", "district_id"], how="left", suffixes=("", "_v"))
A = A.drop(columns=[c for c in A.columns if c.endswith("_v")])
A.to_csv(f"{PREFIX}_verifier_agreement.csv", index=False); CC.to_csv(f"{PREFIX}_verifier_candidates.csv", index=False)
vc_c.merge(lists[["state", "office", "did"]].rename(columns={"did": "district_id"}), on=["state", "office", "district_id"]).to_csv(f"{PREFIX}_verifier_vs_ours_candidates.csv", index=False)
print(A.groupby(["state", "agreement"]).size().unstack(fill_value=0).to_string())
print(A.agreement.value_counts().to_string()); print(A.verifier_vs_ours.value_counts().to_string())
