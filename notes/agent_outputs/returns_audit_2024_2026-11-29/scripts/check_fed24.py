"""Structural checks on the 2024 US House, US Senate, Governor and President files (adapted from check8_federal.py)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common24 import *

NVF = re.compile(r"\bblank|under ?votes?|over ?votes?|spoil|\bvoid\b|none of th|over/under|exhaust|reject|^total|total votes|ballots cast|"
                 r"times (counted|cast)|registered|turnout|precinct|invalid|\bnull\b|^empty|no candidate|no vote|^nota$", re.I)
GEN = r"(?i)\s*(write[- ]?ins?|writein|scattering|scattered|all others|others?|miscellaneous|w/i|write-in votes)\s*\.?"
res = []; HC = ["state", "district", "candidate", "party_detailed", "party_simplified", "writein", "candidatevotes", "totalvotes", "special", "stage"]
for k in ["house24", "senate24", "gov24", "pres24"]:
    d = load(k).copy(); d["cand"] = d.candidate.astype(str); d["nn"] = d.cand.map(normname); d["sn"] = d.cand.map(surname)
    d["dist"] = d.district.astype(str); d["po"] = d.party_detailed.astype(str)
    ck = ["state", "dist", "stage", "special"]
    def rec(name, rule, df):
        df.to_csv(OUT / f"{k}_{name}.csv", index=False); res.append(dict(file=k, check=name, rule=rule, hits=len(df)))
    rec("exact_dup", "exact duplicate rows", d[d.duplicated(ck + ["cand", "po", "candidatevotes"], keep=False)])
    rec("same_cand_same_party", "same candidate and party twice in a contest", d[d.duplicated(ck + ["nn", "po"], keep=False) & (d.nn != "")])
    fl = d[d.duplicated(ck + ["nn"], keep=False) & (d.nn != "") & ~d.cand.str.fullmatch(GEN)]
    g = fl.groupby(ck + ["nn"]); fl = fl.assign(ncs=g.cand.transform("nunique"), nv=g.candidatevotes.transform("nunique"), n=g.cand.transform("count"))
    rec("fusion_lines", "candidate with more than one line in a contest (fusion)", fl)
    rec("fusion_identical_votes", "fusion lines with identical votes", fl[fl.nv < fl.n])
    rec("fusion_name_mismatch", "fusion lines whose candidate strings differ", fl[fl.ncs > 1])
    rec("nonvote_rows", "blank/over/under/void/total/registered rows", d[d.cand.str.contains(NVF) | d.po.str.contains(NVF)])
    gen = d[d.cand.str.fullmatch(GEN)]
    wi = d[d.writein.eq(True) & ~d.index.isin(gen.index)]
    gc = set(map(tuple, gen[ck].values))
    rec("named_wi_with_generic", "named write-in rows in a contest that also has a generic write-in row", wi[[tuple(x) in gc for x in wi[ck].values]])
    gs = d.groupby(ck, dropna=False)
    d["cs"] = gs.candidatevotes.transform("sum"); d["cn"] = gs.candidatevotes.transform("count")
    rec("row_eq_sum_rest", "row equal to the sum of the other rows (>=3 rows)", d[(d.cn >= 3) & (d.candidatevotes > 0) & np.isclose(d.candidatevotes * 2, d.cs)])
    x = d[d.candidatevotes >= 100]
    rec("identical_votes_diff_contest", "identical votes (>=100) for the same state in different contests",
        x[x.duplicated(["state", "candidatevotes"], keep=False) & ~x.duplicated(ck + ["candidatevotes"], keep=False)])
    ct = gs.agg(s=("candidatevotes", "sum"), t=("totalvotes", "max"), tn=("totalvotes", "nunique"), n=("cand", "count")).reset_index()
    nvsum = d[d.cand.str.contains(NVF)].groupby(ck).candidatevotes.sum()
    ct["nonvote_sum"] = [nvsum.get(tuple(r), 0) for r in ct[ck].values]
    ct["s_ex_nonvote"] = ct.s - ct.nonvote_sum
    rec("sum_gt_total", "contest sum of candidate votes > totalvotes (+0.1%)", ct[(ct.s > ct.t * 1.001) & (ct.t > 0)])
    rec("sum_lt_total", "contest sum (excluding non-vote rows) < 97% of totalvotes", ct[(ct.s_ex_nonvote < ct.t * 0.97) & (ct.t > 0)])
    rec("total_multi", "totalvotes takes more than one value in a contest", ct[ct.tn > 1])
    rec("na_votes", "missing candidatevotes", d[d.candidatevotes.isna()])
    rec("zero_or_one_votes", "candidatevotes of 0 or 1 (MEDSL Florida uncontested placeholder is 1)", d[d.candidatevotes.isin([0, 1])])
    MOJ = re.compile(r"Ã|Â|â€|√|≠|©|�")
    rec("mojibake", "mojibake in candidate", d[d.cand.str.contains(MOJ)])
    if k == "house24":
        nd = d[~d.cand.str.fullmatch(GEN) & ~d.cand.str.contains(NVF)].groupby(["state", "dist"]).cand.nunique()
        print("House districts", d.groupby(["state", "dist"]).ngroups, "| districts with one named candidate", int((nd == 1).sum()))
        rec("special_rows", "special == True rows", d[d.special.eq(True)])
        rec("party_label_check", "party_simplified DEM/REP inconsistent with party_detailed",
            d[(d.party_simplified.eq("DEM") & d.po.str.contains("REPUBLICAN") & ~d.po.str.contains("DEMOC")) |
              (d.party_simplified.eq("REP") & d.po.str.contains("DEMOC") & ~d.po.str.contains("REPUB"))])
r = pd.DataFrame(res); r.to_csv(OUT / "fed24_hits.csv", index=False)
print(r.pivot(index="check", columns="file", values="hits").fillna("").to_string())
