"""C3: state key sets across CES, returns, turnout and skip tables. Also B8 NE / offered-party listing."""
import os

import pandas as pd

from common import ABBR, GOV24, OUT, RAW, REPO, SEN24, load_ces, meta, post_citizen

pd.set_option("display.width", 250, "display.max_rows", 300)
CANON = set(ABBR.values())
sets = {}

m = meta(24)
lab = m["value_labels"]["inputstate_post"]
sets["CES24 inputstate_post value labels (excl. 98/99)"] = {v.upper() for k, v in lab.items() if k not in ("98", "99")}
d = load_ces(24, ["tookpost", "inputstate", "inputstate_post", "immstat", "CC24_415c", "CC24_415d",
                  "commonpostweight"] + [f"AttCand{k}Party" for k in (1, 2, 3)]
             + [f"SecCand{k}Party" for k in (1, 2, 3)] + [f"AttCand{k}Name" for k in (1, 2, 3)]
             + [f"SecCand{k}Name" for k in (1, 2, 3)])
sets["CES24 observed inputstate_post (tookpost==2)"] = set(d.loc[d.tookpost == 2, "STATE"].dropna())
unlab = set(d.inputstate_post.dropna().astype(int).astype(str)) - set(lab)
print("unlabelled inputstate_post codes:", unlab)

fed = os.path.join(RAW, "federal")
pres = pd.read_csv(os.path.join(fed, "US_president_state_medsl.csv"), low_memory=False)
sets["MEDSL president 2024"] = set(pres[pres.year == 2024].state)
house = pd.read_csv(os.path.join(fed, "US_house_us_district_medsl.tab"), low_memory=False)
sets["MEDSL house 2024"] = set(house[house.year == 2024].state)
fec = pd.read_excel(os.path.join(fed, "US_president_state_fec.xlsx"), header=None)
sen = pd.read_csv(os.path.join(fed, "US_senate_us_state_medsl.csv"), low_memory=False)
sets["MEDSL senate 2024 (subset expected: 33)"] = set(sen[sen.year == 2024].state)
s24 = pd.read_excel(SEN24)
sets["US_Senate_Returns_2024.xlsx (subset expected: 33)"] = set(s24.state)
g = pd.read_excel(GOV24)
sets["Governor_Returns_2024.xlsx (subset expected: 11)"] = set(g.state)
trk = pd.read_csv(os.path.join(RAW, "tracker.csv"))
ab = set(trk.state) - {"US"}
sets["tracker.csv states (abbrev->name; subset expected: 44)"] = {ABBR.get(a, "??" + a) for a in ab}

tv = pd.read_excel(os.path.join(REPO, "data/Benchmarks/VEP_including_ineligible_felons.xlsx"),
                   sheet_name="Statewide", header=None)
hdr = tv.iloc[1].tolist()
col24 = hdr.index(2024)
body = tv.iloc[2:].copy()
body = body[body[0] != "Source"]
sets["Turnout Statewide (toupper)"] = set(body[0].astype(str).str.upper())
na24 = body[body[col24].isna()][0].tolist()
print("turnout 2024 NA states:", na24, "rows:", len(body))
fab = pd.read_excel(os.path.join(REPO, "data/Benchmarks/VEP_including_ineligible_felons.xlsx"), sheet_name="Felon Add-Back")
sets["Turnout Felon Add-Back 2024 (toupper)"] = set(fab[fab.Year == 2024].State.str.upper())

sk = pd.read_excel(os.path.join(REPO, "data/misc./skip_conditions_final.xlsx"))
sets["skip_conditions_final.xlsx State (all years)"] = set(sk.State)
ws = sk.State[sk.State != sk.State.str.strip()]
print("skip State whitespace:", ws.tolist(), "non-upper:", sk.State[sk.State != sk.State.str.upper()].tolist())

rows = []
for k, v in sets.items():
    rows.append(dict(table=k, n=len(v), missing_vs_51=";".join(sorted(CANON - v)),
                     extra_vs_51=";".join(sorted(v - CANON))))
c3 = pd.DataFrame(rows)
print(c3.to_string())
c3.to_csv(os.path.join(OUT, "c3_state_keys.csv"), index=False)
# raw-case check of returns
print("MEDSL pres DC label:", [s for s in sets["MEDSL president 2024"] if "COLUMBIA" in s])
print("governor file state case sample:", sorted(sets["Governor_Returns_2024.xlsx (subset expected: 11)"])[:3])

# ---------- B8 ----------
p = post_citizen(d)
ne = p[p.STATE == "NEBRASKA"]
for v in ["CC24_415c", "CC24_415d"]:
    vc = ne[v].value_counts(dropna=False).sort_index()
    sub = ne[ne[v].isin([1, 2, 3])]
    w = sub.groupby(v).commonpostweight.sum() / sub.commonpostweight.sum()
    print("NE", v, vc.to_dict(), "weighted shares among D/R/Other:", w.round(3).to_dict())
# offered parties for AG / SoS by state
for pre in ["AttCand", "SecCand"]:
    q = p[p[f"{pre}1Name"].notna() & (p[f"{pre}1Name"].astype(str).str.strip() != "")]
    out = []
    for st, gg in q.groupby("STATE"):
        offered = []
        for k in (1, 2, 3):
            nm = gg[f"{pre}{k}Name"].dropna().astype(str).str.strip()
            pt = gg[f"{pre}{k}Party"].dropna().astype(str).str.strip()
            offered.append(f"{k}:{'|'.join(sorted(set(nm)))} ({'|'.join(sorted(set(pt)))})")
        out.append((st, "; ".join(offered)))
    print(pre)
    for o in out:
        print("  ", o)
