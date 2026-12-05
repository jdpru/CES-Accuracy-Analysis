"""Escape rates for the contests in data/misc./ces_ballot_list_errors.csv (Dec 3, 2026).

Do respondents choose Other / did not vote in this race / not sure more often when the
CES candidate list did not match the ballot? Same escape definition and comparison
groups as script 14 (2008 on; the 2006 House item recorded party only).

Usage: python -I 15_escape_rates_list_errors.py <ces_side_dir> <repo root>
Writes <ces_side_dir>/escape_rates_list_errors.csv (one row per group).
"""
import re
import sys
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

O, REPO = sys.argv[1], sys.argv[2]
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
l = l[(l.base > 0) & (l.year >= 2008)]
clean = l.mismatch_type.isin(["none", "name_variant_same_person", "only_write_in_difference"])
both = (l.D >= 5) & (l.R >= 5)

OFF = {"US House": "HOUSE", "US Senate": "SENATE", "Governor": "GOVERNOR",
       "Attorney General": "AG", "Secretary of State": "SOS"}
ex = pd.read_csv(REPO + "/data/misc./ces_ballot_list_errors.csv", dtype=str, keep_default_na=False)
grp_of = {(int(r.year), r.state, OFF[r.office], float(r.district) if r.district else -1.0):
          ("list_error_excluded" if r.excluded == "TRUE" else "list_error_kept") for r in ex.itertuples()}
key = [(y, s, o, float(d) if pd.notna(d) else -1.0) for y, s, o, d in zip(l.year, l.state, l.office, l.d)]
lg = pd.Series([grp_of.get(k) for k in key], index=l.index)
found = {k for k in key if k in grp_of}
missing = [k for k in grp_of if k not in found and k[0] >= 2008]
if missing:
    sys.exit(f"list-error contests (2008 on) not in lists.csv: {missing}")

l["group"] = np.where(lg.notna(), lg, np.select([clean & both, clean & ~both],
                                                ["contested_complete", "one_major_complete"], "other"))
d = l[l.group != "other"].copy()
d["rate"] = d.escape / d.base

g = d.groupby("group")
tab = pd.DataFrame({"contests": g.size(), "respondents": g.base.sum(),
                    "escape_pct": 100 * g.escape.sum() / g.base.sum(),
                    "other_pct": 100 * g.other.sum() / g.base.sum(),
                    "dnv_or_notsure_pct": 100 * (g.dnv_race.sum() + g.not_sure.sum()) / g.base.sum()}).round(1)
print(tab.to_string())

d["grp"] = pd.Categorical(d.group, ["one_major_complete", "contested_complete", "list_error_kept", "list_error_excluded"])
fit = smf.glm("rate ~ C(grp) + C(year) + C(office)", data=d, family=sm.families.Binomial(),
              var_weights=d.base).fit(scale="X2")
tab["odds_ratio_vs_one_major_complete"] = np.nan
tab["ci_low"] = np.nan
tab["ci_high"] = np.nan
tab["p"] = np.nan
for lev in ["contested_complete", "list_error_kept", "list_error_excluded"]:
    t = f"C(grp)[T.{lev}]"
    ci = np.exp(fit.conf_int().loc[t])
    tab.loc[lev, ["odds_ratio_vs_one_major_complete", "ci_low", "ci_high", "p"]] = \
        [np.exp(fit.params[t]), ci.iloc[0], ci.iloc[1], fit.pvalues[t]]
    print(f"{lev} vs one_major_complete: odds ratio {np.exp(fit.params[t]):.2f}, "
          f"95% CI [{ci.iloc[0]:.2f}, {ci.iloc[1]:.2f}], p {fit.pvalues[t]:.2g}")
tab.round(3).to_csv(O + "/escape_rates_list_errors.csv")

kept = d[d.group == "list_error_kept"]
print("\nkept list errors by type (2008 on):")
typ = {(int(r.year), r.state, OFF[r.office], float(r.district) if r.district else -1.0): r.type for r in ex.itertuples()}
kept = kept.assign(type=[typ[(y, s, o, float(dd) if pd.notna(dd) else -1.0)]
                         for y, s, o, dd in zip(kept.year, kept.state, kept.office, kept.d)])
t = kept.groupby("type").agg(contests=("rate", "size"), base=("base", "sum"), escape=("escape", "sum"))
t["escape_pct"] = (100 * t.escape / t.base).round(1)
print(t.to_string())

# Same comparison, holding constant whether both major parties had >= 5% (the
# list-error contests mix contested and one-major races).
d["both"] = ((d.D >= 5) & (d.R >= 5)).astype(int)
d["lg"] = pd.Categorical(np.where(d.group.str.startswith("list_error"), d.group, "complete"),
                         ["complete", "list_error_kept", "list_error_excluded"])
fit2 = smf.glm("rate ~ C(lg) + both + C(year) + C(office)", data=d, family=sm.families.Binomial(),
               var_weights=d.base).fit(scale="X2")
print("\nholding both-majors-contested constant:")
for lev in ["list_error_kept", "list_error_excluded"]:
    t = f"C(lg)[T.{lev}]"
    ci = np.exp(fit2.conf_int().loc[t])
    print(f"{lev} vs complete lists: odds ratio {np.exp(fit2.params[t]):.2f}, "
          f"95% CI [{ci.iloc[0]:.2f}, {ci.iloc[1]:.2f}], p {fit2.pvalues[t]:.2g}")
for b in (0, 1):
    q = d[d.both == b].groupby("lg", observed=True).agg(n=("rate", "size"), base=("base", "sum"), esc=("escape", "sum"))
    q["escape_pct"] = (100 * q.esc / q.base).round(1)
    print(f"both majors >= 5%: {bool(b)}\n{q.to_string()}")
