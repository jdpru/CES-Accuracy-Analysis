import json, pandas as pd, sys
SCR = sys.argv[1]
m = json.load(open(SCR + "/out/ces24_meta.json"))
vl = m["value_labels"]
d = pd.read_parquet(SCR + "/out/ces24.parquet", columns=["inputstate_post", "tookpost", "CC24_415c", "CC24_415d", "CC24_414a", "CC24_414b"])
print({k: vl.get(k) for k in ["CC24_415c", "CC24_415d", "CC24_414a", "CC24_414b", "tookpost"]})
st = vl["inputstate_post"]
d = d[d.tookpost == 2]
d["state"] = d.inputstate_post.map(lambda x: st.get(str(int(x))) if pd.notna(x) else None)
out = pd.read_csv(SCR + "/build/leg_a/state_leg_2024_part_a.csv")
have = out.groupby(["state", "office"]).office_district.nunique()
rows = []
for var, off in [("CC24_415c", "State Senate"), ("CC24_415d", "State House"), ("CC24_414a", "Attorney General"), ("CC24_414b", "Secretary of State")]:
    g = d.groupby("state")[var].apply(lambda s: int(s.isin([1, 2, 3]).sum()))
    for s, n in g.items():
        rows.append(dict(state=s, office=off, var=var, n_substantive_DRO=n, contests_in_part_a=int(have.get((s, off), 0))))
r = pd.DataFrame(rows)
r.to_csv(SCR + "/build/leg_a/checks/ces_coverage.csv", index=False)
mine = set(out.state)
print(r[(r.state.isin(mine)) & ((r.n_substantive_DRO > 0) != (r.contests_in_part_a > 0))].to_string())
print("states in part A with answers but no rows / rows but no answers listed above (empty = consistent)")
