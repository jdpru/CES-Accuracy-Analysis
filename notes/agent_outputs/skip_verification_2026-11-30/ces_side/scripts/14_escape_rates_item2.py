"""Item 2 (Dec 2, 2026): do respondents choose Other / did not vote in this race / not sure
more often when the CES left out (a) a minor-party or independent candidate who finished
first or second, or (b) a D or R candidate in a Louisiana open-ballot race?

Usage: python -I 14_escape_rates_item2.py <ces_side_dir> <most_specific.xlsx>
Same escape definition as script 11. Comparison groups:
  contested_complete       D and R both >= 5%, list matches the returns
  one_major_complete       only one of D/R >= 5%, list matches the returns (nothing omitted)
"""
import re
import sys
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

O, MS = sys.argv[1], sys.argv[2]
OFF = {"HOUSE": "U.S. House", "SENATE": "U.S. Senate", "GOVERNOR": "Governor",
       "AG": "Attorney General", "SOS": "Secretary of State"}
l = pd.read_csv(O + "/blind_lists/lists.csv", low_memory=False)
l = l[l.seat.fillna("main") == "main"].copy()
l["state"] = l.state.str.upper()
l["d"] = pd.to_numeric(l.district, errors="coerce").replace(0, 1)

def codes(s):
    c = {"other": 0, "dnv_race": 0, "not_sure": 0}
    for m in re.finditer(r"\d+\[([^\]]*)\]=(\d+)", str(s)):
        lab, n = m.group(1).lower(), int(m.group(2))
        if lab == "other": c["other"] += n
        elif lab == "i did not vote in this race": c["dnv_race"] += n
        elif lab == "not sure": c["not_sure"] += n
    return pd.Series(c)

def majors(s):
    p = {"D": 0., "R": 0.}
    for m in re.finditer(r"\((DEM|REP)[^)]*\) ([\d.]+)%", str(s)):
        p[m.group(1)[0]] += float(m.group(2))
    return pd.Series(p)

l = pd.concat([l, l.other_answer_codes.apply(codes), l.returns_list.apply(majors)], axis=1)
l["chose"] = l.n_choosing_a_candidate.fillna(0)
l["escape"] = l.other + l.dnv_race + l.not_sure
l["base"] = l.chose + l.escape
l = l[(l.base > 0) & (l.year >= 2008)]  # 2006 House items are party-only with a third-party option
clean = l.mismatch_type.isin(["none", "name_variant_same_person", "only_write_in_difference"])
both = (l.D >= 5) & (l.R >= 5)

# (a) minor-party / independent candidate who finished 1st or 2nd, not offered (scored contests)
m = pd.read_csv(O + "/blind_lists/nonmajor_top2_not_offered_scored.csv")
m["office_code"] = m.office.map({"US House": "HOUSE", "Attorney General": "AG", "Secretary of State": "SOS"})
m["d"] = pd.to_numeric(m.district, errors="coerce")
ex = pd.read_csv(O + "/../../../../data/misc./ces_ballot_list_errors.csv", dtype=str, keep_default_na=False)
exk = {(int(r.year), r.state, {"US House": "HOUSE", "Governor": "GOVERNOR", "Secretary of State": "SOS"}[r.office],
        float(r.district) if r.district else np.nan) for r in ex.itertuples()}
def k(y, s, o, d): return (int(y), s, o, float(d) if pd.notna(d) else np.nan)
def in_ex(y, s, o, d):
    return any(e[0] == int(y) and e[1] == s and e[2] == o and ((pd.isna(e[3]) and pd.isna(d)) or e[3] == d) for e in exk)
m = m[[not in_ex(r.year, r.state, r.office_code, r.d) for r in m.itertuples()]]
mk = {(r.year, r.state, r.office_code, r.d if pd.notna(r.d) else -1) for r in m.itertuples()}
lk = [(y, s, o, d if pd.notna(d) else -1) for y, s, o, d in zip(l.year, l.state, l.office, l.d)]

# (b) Louisiana open-ballot contests where a D or R with >= 5% was not offered
la = (l.state == "LOUISIANA") & l.mismatch_type.isin(["open_primary_partial_list"]) & ~pd.Series(
    [in_ex(y, s, o, d) for y, s, o, d in zip(l.year, l.state, l.office, l.d)], index=l.index)

l["group"] = np.select(
    [[x in mk for x in lk], la, clean & both, clean & ~both],
    ["minor_party_top2_not_offered", "louisiana_open_ballot", "contested_complete", "one_major_complete"],
    "other")
d = l[l.group != "other"].copy()
d["rate"] = d.escape / d.base

g = d.groupby("group")
print(pd.DataFrame({"contests": g.size(), "respondents": g.base.sum(),
                    "escape_pct": 100 * g.escape.sum() / g.base.sum(),
                    "other_pct": 100 * g.other.sum() / g.base.sum(),
                    "dnv_or_notsure_pct": 100 * (g.dnv_race.sum() + g.not_sure.sum()) / g.base.sum()}).round(1).to_string())

d["grp"] = pd.Categorical(d.group, ["one_major_complete", "contested_complete",
                                    "minor_party_top2_not_offered", "louisiana_open_ballot"])
fit = smf.glm("rate ~ C(grp) + C(year) + C(office)", data=d, family=sm.families.Binomial(),
              var_weights=d.base).fit(scale="X2")
for t in ["C(grp)[T.contested_complete]", "C(grp)[T.minor_party_top2_not_offered]", "C(grp)[T.louisiana_open_ballot]"]:
    print(f"{t} vs one_major_complete: odds ratio {np.exp(fit.params[t]):.2f}, "
          f"95% CI {np.exp(fit.conf_int().loc[t]).round(2).tolist()}, p {fit.pvalues[t]:.2g}")

# errors from the latest run (CES weights, most specific)
ms = pd.read_excel(MS)
ms = ms[(ms.Class == "Candidate Choice") & (ms.Weighting_Method == "CES-Provided Weights") & (ms.Validity_Scheme == "All")]
ms["d"] = pd.to_numeric(ms.District.astype(str).str.replace("District ", ""), errors="coerce")
inv = {v: kk for kk, v in OFF.items()}
err = {(int(r.Year), r.State, inv.get(r.Variable), r.d if pd.notna(r.d) else -1): r.Error for r in ms.itertuples()}
for grp in ["minor_party_top2_not_offered", "louisiana_open_ballot"]:
    q = d[d.group == grp].copy()
    q["error_ces_wt"] = [err.get((int(y), s, o, dd if pd.notna(dd) else -1)) for y, s, o, dd in zip(q.year, q.state, q.office, q.d)]
    print(f"\n{grp}: mean |error| (CES weights) {q.error_ces_wt.abs().mean():.1f}; corr(escape rate, error) {q.rate.corr(q.error_ces_wt):.2f}")
    cols = ["year", "state", "office", "district", "base", "other", "dnv_race", "not_sure", "rate", "error_ces_wt", "returns_candidates_not_offered"]
    q["returns_candidates_not_offered"] = q.returns_candidates_not_offered.astype(str).str[:70]
    print(q.sort_values("rate", ascending=False)[cols].round(3).to_string(index=False))
    q[cols].to_csv(f"{O}/escape_rates_{grp}.csv", index=False)
