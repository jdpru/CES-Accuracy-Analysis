"""B9 / B13 / D3 at state x office: CES item N vs. 2024 contest existence."""
import os

import pandas as pd

from common import (ABBR, AG_UP, GOV24, ITEMS, NAME2ABBR, OUT, RAW, SOS_UP, load_ces,
                    post_citizen)

# ---------------- contests ----------------
fed = os.path.join(RAW, "federal")
pres = pd.read_csv(os.path.join(fed, "US_president_state_medsl.csv"), low_memory=False)
pres = pres[pres.year == 2024]
sen = pd.read_csv(os.path.join(fed, "US_senate_us_state_medsl.csv"), low_memory=False)
sen = sen[sen.year == 2024]
house = pd.read_csv(os.path.join(fed, "US_house_us_district_medsl.tab"), low_memory=False)
house = house[house.year == 2024]
gov = pd.read_excel(GOV24)
trk = pd.read_csv(os.path.join(RAW, "tracker.csv"))

contest = {}  # (STATE, office) -> source string
for s in pres.state.unique():
    contest[(s, "President")] = "MEDSL president 2024"
for s in sen[sen.special == False].state.unique():
    contest[(s, "US Senate")] = "MEDSL senate 2024 special=False"
for s in sen[sen.special == True].state.unique():
    contest[(s, "US Senate 2nd race")] = "MEDSL senate 2024 special=True"
for s in house.state.unique():
    contest[(s, "US House")] = "MEDSL house 2024"
for s in gov.state.unique():
    contest[(s.upper(), "Governor")] = "Governor_Returns_2024.xlsx"
for a in AG_UP:
    contest[(ABBR[a], "Attorney General")] = f"brief list; statewide/{a}/ present={os.path.isdir(os.path.join(RAW,'statewide',a))}"
for a in SOS_UP:
    contest[(ABBR[a], "Secretary of State")] = f"brief list; statewide/{a}/ present={os.path.isdir(os.path.join(RAW,'statewide',a))}"
for i, r in trk.iterrows():
    if r.office == "state_senate":
        contest[(ABBR[r.state], "State Senator")] = f"tracker.csv row {i+2} ({r.chamber}; seats_up={r.seats_up_2024}; status={r.status})"
    elif r.office == "state_house":
        contest[(ABBR[r.state], "State Representative")] = f"tracker.csv row {i+2} ({r.chamber}; seats_up={r.seats_up_2024}; status={r.status})"

# ---------------- CES ----------------
vars24 = [v[0] for v in ITEMS.values()]
d = load_ces(24, ["tookpost", "inputstate", "inputstate_post", "immstat", "cdid119_post",
                  "commonpostweight"] + vars24)
allpost = d[d.tookpost == 2]
p = post_citizen(d)
print("post N", len(allpost), "post citizen N", len(p), "post NA state", p.STATE.isna().sum())

states = sorted(ABBR.values())
rows = []
for office, (v24, v22, sub24, sub22, stem) in ITEMS.items():
    for s in states:
        g = p[p.STATE == s]
        x = g[v24]
        n_post = len(g)
        n_nonmiss = int(x.notna().sum())
        n_sub = int(x.isin(sub24).sum())
        n_norace = int((x == 5).sum()) if office.startswith("State ") else None
        has = (s, office) in contest
        rows.append(dict(state=s, office=office, var=v24, n_post=n_post, n_nonmissing=n_nonmiss,
                         n_substantive=n_sub, n_no_race_code5=n_norace,
                         contest_2024=has, contest_source=contest.get((s, office), "")))
cov = pd.DataFrame(rows)
cov.to_csv(os.path.join(OUT, "b9_state_office_coverage.csv"), index=False)

# House by district (B13 district-level, D3 district anti-join)
hd = p[p["CC24_412"].isin(ITEMS["US House"][2])].groupby(["STATE", "cdid119_post"]).size().rename("n_sub").reset_index()
hd["cd"] = hd.cdid119_post.astype("Int64")
hd["cd_norm"] = hd.cd.where(hd.cd != 0, 1)
house["cd_norm"] = pd.to_numeric(house.district, errors="coerce").astype("Int64")
house.loc[house.cd_norm == 0, "cd_norm"] = 1
hk = house[["state", "cd_norm"]].drop_duplicates()
m = hd.merge(hk, left_on=["STATE", "cd_norm"], right_on=["state", "cd_norm"], how="outer", indicator=True)
m.to_csv(os.path.join(OUT, "house_district_join.csv"), index=False)
print(m._merge.value_counts())
print(m[m._merge != "both"].to_string())
print("house districts with n<10:")
print(hd[hd.n_sub < 10].sort_values("n_sub").to_string())

pd.set_option("display.width", 250, "display.max_rows", 600)
print(cov[(cov.n_nonmissing > 0) & (~cov.contest_2024)].to_string())
print("--- contest but no/low item ---")
print(cov[(cov.contest_2024) & (cov.n_substantive < 10)].to_string())
