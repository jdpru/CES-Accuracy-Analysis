"""Pick the contests the independent verifier re-reads, per state:
every contest the comparison did not classify as `matches`, every contest with more than 50,000 votes,
step-1 flags, named follow-ups, and a random 10% of the remaining matching contests (seed 20261129).

usage: python -I select_verify.py <district_comparison.csv> <out_dir> [STATE_ABBR ...]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common24 import *
from compare import our_did, did_norm

dc = pd.read_csv(sys.argv[1]); outdir = pathlib.Path(sys.argv[2]); outdir.mkdir(parents=True, exist_ok=True)
only = set(sys.argv[3:])
AB = {"Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL",
      "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY", "Maine": "ME",
      "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH",
      "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA",
      "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT", "Washington": "WA",
      "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY"}
# step-1 flags (state, office, our office_district) -> reason
flags = {}
O = OUT
for f, why in [("sl24_3a_total_vs_median.csv", "step 1: contest total far from chamber median"), ("sl24_3b_vs_2022.csv", "step 1: total far from 2022"),
               ("sl24_6c_party_vs_2020_22.csv", "step 1: D/R label differs from 2020/2022"), ("sl24_4b_generic_and_named.csv", "step 1: generic and named write-ins"),
               ("sl24_4c_writein_not_labelled.csv", "step 1: write-in coded by party")]:
    x = pd.read_csv(O / f)
    labs = x.office_district if "office_district" in x else x.labels24.str.split("|").explode()
    for s, o, od in zip(x.state, x.office, labs if "office_district" in x else x.labels24):
        for l in str(od).split("|"):
            flags.setdefault((s, o, did_norm(our_did(s, o, l))), []).append(why)
rng = np.random.default_rng(20261129)
sel = []
for (st, off), g in dc.groupby(["state", "office"]):
    if off in ("US House",): continue
    g = g.copy()
    g["reason"] = ""
    g.loc[g.status != "matches", "reason"] = "not a match: " + g.status + " " + g.detail.fillna("")
    big = pd.to_numeric(g.official_votes, errors="coerce").fillna(0).clip(lower=0).combine(g.our_votes.fillna(0), max) > 50000
    g.loc[big & (g.reason == ""), "reason"] = "more than 50,000 votes"
    for i, r in g.iterrows():
        k = (st, off, r.district_id)
        if k in flags and not g.at[i, "reason"]: g.at[i, "reason"] = "; ".join(sorted(set(flags[k])))
    rest = g[g.reason == ""]
    n = int(np.ceil(0.10 * len(g[g.status == "matches"])))
    pick = rest.sample(n=min(n, len(rest)), random_state=int(rng.integers(1e9))) if len(rest) else rest
    g.loc[pick.index, "reason"] = "random 10% of matching contests"
    sel.append(g[g.reason != ""])
S = pd.concat(sel)
S["ST"] = S.state.map(AB).fillna("statewide")
S.loc[S.office.isin(["Attorney General", "Secretary of State", "Governor"]), "ST"] = "statewide"
S.loc[S.office.eq("US Senate"), "ST"] = "us_senate"
S["district_label_hint"] = S.official_label.fillna(S.our_label)
for st, g in S.groupby("ST"):
    if only and st not in only: continue
    g[["state", "office", "district_id", "district_label_hint", "reason"]].sort_values(["office", "district_id"]).to_csv(outdir / f"{st}.csv", index=False)
summ = S.groupby(["ST", "office"]).reason.apply(lambda r: r.str.split(":").str[0].value_counts().to_dict())
print(summ.to_string()); print("total contests to verify", len(S))
S.to_csv(outdir / "_all_selected.csv", index=False)
