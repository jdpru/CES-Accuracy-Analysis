"""E2/E3/E4/E13/E17/D2 on the parsed long tables.

Usage: python -I analyze_leg.py <out_dir>   (reads leg_long.csv and leg_long_nyct.csv there)
Writes chamber_stats.csv, party_labels.csv, e3_dr.csv, e2_fusion.csv, d2_pairs.csv into out_dir.
"""
import sys, re, unicodedata
from difflib import SequenceMatcher
import pandas as pd

O = sys.argv[1].rstrip("/") + "/"
d = pd.concat([pd.read_csv(O + "leg_long.csv", dtype={"district": str}),
               pd.read_csv(O + "leg_long_nyct.csv", dtype={"district": str})], ignore_index=True)

WI_NAME = re.compile(r"^(write[- ]?ins?|scattering|all others|others|write-in \(miscellaneous\)|total write-?in.*|tbd|tbc)$", re.I)


def plabel(p):
    if p is None or (isinstance(p, float) and pd.isna(p)):
        return ""
    return str(p).strip()


MAJ_D = {"democratic", "democrat", "dem", "d", "dfl"}
MAJ_R = {"republican", "rep", "r"}


def pclass(party, cand):
    """D/R canonical; FUS_D/FUS_R = combined label with one major + minor (rule 9 fusion);
    VAR_R = 'GOP' spelling (rule 11, precedent coded R); AMB_DR = both majors; AMB_D/AMB_R = names a major
    party without being it (rule 10, e.g. 'Culture Republican'); O other; WI write-in/scatter."""
    p = plabel(party).lower()
    c = str(cand).strip()
    if WI_NAME.match(c) or ("write-in" in c.lower() and len(c) < 25) or "(wi)" in c.lower() or c.lower().startswith("write-in") or p in ("write-in", "write in", "wi", "wri", "writein"):
        return "WI"
    q = re.sub(r"[()]", "", p)
    q = re.sub(r"\bprefers\b|\bparty\b", "", q).strip()
    if "&" in q or "/" in q:
        parts = [x.strip() for x in re.split(r"[&/]", q)]
        dem = any(x in MAJ_D for x in parts); rep = any(x in MAJ_R for x in parts)
        if dem and rep: return "AMB_DR"
        if dem: return "FUS_D"
        if rep: return "FUS_R"
        return "O"
    if q in MAJ_D: return "D"
    if q in MAJ_R: return "R"
    if q == "gop": return "VAR_R"
    toks = set(re.split(r"[^a-z]+", q)) - {""}
    dem = bool(toks & {"democratic", "democrat", "dem", "dfl"}); rep = bool(toks & {"republican", "gop"})
    if dem and rep: return "AMB_DR"
    if dem: return "AMB_D"
    if rep: return "AMB_R"
    return "O"


d["pclass"] = [pclass(p, c) for p, c in zip(d.party, d.candidate)]


def norm(n):
    n = unicodedata.normalize("NFKD", str(n)).encode("ascii", "ignore").decode()
    n = re.sub(r"\(.*?\)", " ", n)  # (I) (Rep) etc.
    n = re.sub(r"^(REP|DEM|LIB|WRK|ALN|UNC|CON|GRN|NON) ", "", n)  # SC party-code prefix
    n = n.lower().replace(".", " ").replace(",", " ").replace("'", "").replace('"', " ")
    toks = [t for t in re.split(r"\s+", n) if t]
    toks = [t for t in toks if t not in ("jr", "sr", "ii", "iii", "iv")]
    if len(toks) >= 3:  # drop middle initials
        toks = [toks[0]] + [t for t in toks[1:-1] if len(t) > 1] + [toks[-1]]
    return " ".join(toks)


def last(n):
    t = norm(n).split()
    return t[-1] if t else ""


d["nname"] = d.candidate.map(norm)
key = ["state", "chamber", "district"]

# ---- party label inventory
lab = d.assign(label=d.party.map(plabel)).groupby(["state", "label", "pclass"]).agg(rows=("candidate", "size"), votes=("votes", "sum"), example=("candidate", "first")).reset_index()
lab.to_csv(O + "party_labels.csv", index=False)

# ---- E3: same person (normalized) with D and R lines, or AMB_DR label
e3 = []
for k, g in d[d.pclass != "WI"].groupby(key + ["nname"]):
    cl = set(g.pclass)
    if (cl & {"D", "FUS_D"} and cl & {"R", "FUS_R", "VAR_R"}) or any(c == "AMB_DR" for c in cl):
        e3.append(dict(zip(key, k[:3]), candidate="; ".join(sorted(set(g.candidate))), labels="; ".join(sorted(set(g.party.map(plabel)))), votes=g.votes.sum(), src="; ".join(sorted(set(g.src.astype(str))))[:200]))
e3 = pd.DataFrame(e3)

# ---- E2: within district, a non-major row whose normalized name equals/nearly equals a D/R row while raw differs
e2 = []
for k, g in d[d.pclass != "WI"].groupby(key):
    maj = g[g.pclass.isin(["D", "R"])]
    mino = g[~g.pclass.isin(["D", "R"])]
    for _, a in mino.iterrows():
        for _, b in maj.iterrows():
            r = SequenceMatcher(None, a.nname, b.nname).ratio()
            if a.nname == b.nname or r > 0.85:
                e2.append(dict(zip(key, k), minor_name=a.candidate, minor_party=plabel(a.party), minor_votes=a.votes, major_name=b.candidate, major_party=plabel(b.party), major_votes=b.votes,
                               raw_differs=a.candidate.strip() != b.candidate.strip(), ratio=round(r, 3), src=str(a.src)))
e2 = pd.DataFrame(e2)

# ---- D2: near duplicates within contest among distinct raw names
d2 = []
for k, g in d[d.pclass != "WI"].groupby(key):
    names = list(dict.fromkeys(g.candidate.astype(str).str.strip()))
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            na, nb = norm(a), norm(b)
            r = SequenceMatcher(None, na, nb).ratio()
            la, lb = last(a), last(b)
            why = []
            if r > 0.8: why.append(f"ratio={r:.2f}")
            if la == lb and len(la) > 3: why.append("same_last")
            if na and nb and (na in nb or nb in na): why.append("contains")
            if why:
                pa = "; ".join(sorted(set(g[g.candidate.astype(str).str.strip() == a].party.map(plabel))))
                pb = "; ".join(sorted(set(g[g.candidate.astype(str).str.strip() == b].party.map(plabel))))
                d2.append(dict(zip(key, k), name_a=a, party_a=pa, name_b=b, party_b=pb, why=",".join(why), same_normalized=na == nb, src=str(g.src.iloc[0])))
d2 = pd.DataFrame(d2)

# ---- E13/E17 per chamber
rec = []
for (s, ch), g in d.groupby(["state", "chamber"]):
    reg = g[~g.special.astype(str).str.lower().eq("true")]
    dist = reg.groupby("district")
    nd = dist.ngroups
    has_d = dist.pclass.apply(lambda x: x.isin(["D", "FUS_D", "AMB_D", "AMB_DR"]).any())
    has_r = dist.pclass.apply(lambda x: x.isin(["R", "FUS_R", "VAR_R", "AMB_R", "AMB_DR"]).any())
    allna = dist.votes.apply(lambda x: x.isna().all() or (x.fillna(0) == 0).all())
    vt = dist.votes.sum()
    namedc = dist.pclass.apply(lambda x: (x != "WI").sum())
    tot = vt.sum()
    nodr = (~has_d) | (~has_r)
    rec.append(dict(state=s, chamber=ch, districts_parsed=nd, special_contests=g[g.special.astype(str).str.lower().eq("true")].district.nunique(),
                    multi_member=int((reg.vote_for.fillna(1).astype(float) > 1).groupby(reg.district).any().sum()),
                    share_no_D=round((~has_d).mean(), 3), share_no_R=round((~has_r).mean(), 3), share_no_D_or_R=round(nodr.mean(), 3),
                    share_single_named=round((namedc <= 1).mean(), 3), share_allNA_or_zero=round(allna.mean(), 3),
                    vote_share_in_no_D_or_R=round(vt[nodr].sum() / tot, 3) if tot else None, total_votes=tot,
                    D_share=round(reg[reg.pclass.isin(["D", "FUS_D"])].votes.sum() / tot, 4) if tot else None,
                    R_share=round(reg[reg.pclass.isin(["R", "FUS_R", "VAR_R"])].votes.sum() / tot, 4) if tot else None,
                    amb_votes=reg[reg.pclass.str.startswith("AMB")].votes.sum(), fus_var_votes=reg[reg.pclass.isin(["FUS_D", "FUS_R", "VAR_R"])].votes.sum()))
cs = pd.DataFrame(rec)

# ---- rule 10 one-point test for chambers with ambiguous labels / D+R candidates
r10 = []
for (s, ch), g in d[~d.special.astype(str).str.lower().eq("true")].groupby(["state", "chamber"]):
    # pipeline PrimaryParty: candidate (district,name) -> D if any D row, else R if any R row, else Other
    g = g.copy()
    amb_c = set()
    for k, h in g[g.pclass != "WI"].groupby(["district", "nname"]):
        cl = set(h.pclass)
        if any(c.startswith("AMB") for c in cl) or (cl & {"D", "FUS_D"} and cl & {"R", "FUS_R", "VAR_R"}):
            amb_c.add(k)
    if not amb_c:
        continue
    g["k"] = list(zip(g.district, g.nname))
    tot = g.votes.sum()
    base_d = g[g.pclass.isin(["D", "FUS_D"]) & ~g.k.isin(amb_c)].votes.sum()
    base_r = g[g.pclass.isin(["R", "FUS_R", "VAR_R"]) & ~g.k.isin(amb_c)].votes.sum()
    av = g[g.k.isin(amb_c)].votes.sum()
    scen = {"amb->D": (base_d + av, base_r), "amb->R": (base_d, base_r + av), "amb->Other": (base_d, base_r)}
    sh = {k: (round(100 * a / tot, 2), round(100 * b / tot, 2)) for k, (a, b) in scen.items()}
    dsh = [v[0] for v in sh.values()]; rsh = [v[1] for v in sh.values()]
    modal = {k: ("D" if v[0] > v[1] else "R") for k, v in sh.items()}
    r10.append(dict(state=s, chamber=ch, n_amb_candidates=len(amb_c), amb_votes=av, amb_vote_pct=round(100 * av / tot, 2), scenarios=str(sh),
                    max_move_pts=round(max(max(dsh) - min(dsh), max(rsh) - min(rsh)), 2), modal_changes=len(set(modal.values())) > 1,
                    exclude_by_rule10=(max(max(dsh) - min(dsh), max(rsh) - min(rsh)) >= 1) or len(set(modal.values())) > 1))
r10 = pd.DataFrame(r10)

cs.to_csv(O + "chamber_stats.csv", index=False)
e3.to_csv(O + "e3_dr.csv", index=False)
e2.to_csv(O + "e2_fusion.csv", index=False)
d2.to_csv(O + "d2_pairs.csv", index=False)
r10.to_csv(O + "rule10_test.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_colwidth", 60)
print(cs.to_string())
print(r10.to_string())
print("E3", len(e3)); print(e3.head(40).to_string())
print("E2", len(e2), "raw differs", e2.raw_differs.sum() if len(e2) else 0)
print(e2[e2.raw_differs].to_string() if len(e2) else "")
print("D2", len(d2)); print(d2.to_string())
